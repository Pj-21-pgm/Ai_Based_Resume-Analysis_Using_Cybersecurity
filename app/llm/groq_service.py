import json
import logging
import re
from typing import Dict, Any, List, Optional
import requests

from ..config import Config
from .key_manager import KeyPoolManager
from .prompts import RESUME_EXTRACTION_SYSTEM_PROMPT, JOB_MATCHING_SYSTEM_PROMPT

logger = logging.getLogger(__name__)

class LLMServiceUnavailableError(Exception):
    pass

class GroqService:
    def __init__(self, key_pool: Optional[KeyPoolManager] = None):
        self.key_pool = key_pool or KeyPoolManager(Config.GROQ_API_KEYS)
        self.model = Config.GROQ_MODEL
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"

    def _call_groq_api(self, key: str, payload: Dict[str, Any]) -> requests.Response:
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        }
        return requests.post(self.api_url, headers=headers, json=payload, timeout=45)

    def execute_chat_completion(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.1,
        max_tokens: int = 3500
    ) -> Dict[str, Any]:
        """
        Executes chat completion with health-aware key rotation, cooldown on 429,
        and automatic JSON extraction.
        """
        attempts = 0
        last_error = "Unknown error"

        while attempts < Config.MAX_RETRIES:
            attempts += 1
            key_entry = self.key_pool.get_next_key()
            if not key_entry:
                logger.error("No available Groq API keys in pool (all on cooldown or disabled)")
                raise LLMServiceUnavailableError("All LLM API keys are currently in cooldown or unavailable.")

            payload = {
                "model": self.model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "response_format": {"type": "json_object"}
            }

            try:
                response = self._call_groq_api(key_entry.api_key, payload)
                
                if response.status_code == 200:
                    resp_json = response.json()
                    content = resp_json["choices"][0]["message"]["content"]
                    return self._parse_json_content(content)

                elif response.status_code == 429:
                    # Rate limit encountered
                    err_msg = response.text[:200]
                    self.key_pool.record_rate_limit(key_entry.key_id, Config.KEY_COOLDOWN_SECONDS, err_msg)
                    last_error = f"Rate limited on key {key_entry.key_id}"
                    logger.warning(f"Groq API 429 on {key_entry.key_id}: rotating to next key.")
                    continue

                elif response.status_code in (401, 403):
                    # Authentication failure
                    err_msg = response.text[:200]
                    self.key_pool.record_permanent_failure(key_entry.key_id, err_msg)
                    last_error = f"Auth error on key {key_entry.key_id}"
                    logger.error(f"Groq API {response.status_code} on {key_entry.key_id}: key disabled.")
                    continue

                else:
                    err_msg = f"HTTP {response.status_code}: {response.text[:200]}"
                    self.key_pool.record_rate_limit(key_entry.key_id, 30, err_msg)
                    last_error = err_msg
                    logger.warning(f"Groq API error on {key_entry.key_id}: {err_msg}")
                    continue

            except requests.exceptions.RequestException as e:
                err_msg = str(e)
                self.key_pool.record_rate_limit(key_entry.key_id, 30, err_msg)
                last_error = f"Network exception: {err_msg}"
                logger.warning(f"Network error calling Groq with key {key_entry.key_id}: {e}")
                continue

        logger.error(f"Exhausted {attempts} attempts to call Groq API. Last error: {last_error}")
        raise LLMServiceUnavailableError("Analysis service is temporarily unavailable. Please try again in a few moments.")

    def _parse_json_content(self, text: str) -> Dict[str, Any]:
        """Extracts and parses JSON even if wrapped in markdown codeblocks."""
        clean = text.strip()
        if clean.startswith("```"):
            clean = re.sub(r"^```(?:json)?\s*", "", clean)
            clean = re.sub(r"\s*```$", "", clean)
        try:
            return json.loads(clean)
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse LLM JSON output: {e}\nRaw output:\n{text[:500]}")
            # Try to locate JSON braces
            first_brace = clean.find("{")
            last_brace = clean.rfind("}")
            if first_brace != -1 and last_brace != -1:
                try:
                    return json.loads(clean[first_brace:last_brace+1])
                except Exception:
                    pass
            raise ValueError(f"Invalid JSON returned from model: {clean[:100]}")

    def extract_resume_data(self, resume_text: str) -> Dict[str, Any]:
        """Extracts structured resume data via Groq with prompt injection boundaries."""
        user_message = f"<RESUME_CONTENT>\n{resume_text}\n</RESUME_CONTENT>"
        messages = [
            {"role": "system", "content": RESUME_EXTRACTION_SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ]
        return self.execute_chat_completion(messages, temperature=0.1)

    def match_job_description(self, resume_summary_text: str, job_description: str) -> Dict[str, Any]:
        """Matches candidate resume against provided job description."""
        user_message = (
            f"<RESUME_CONTENT>\n{resume_summary_text}\n</RESUME_CONTENT>\n\n"
            f"<JOB_DESCRIPTION>\n{job_description}\n</JOB_DESCRIPTION>"
        )
        messages = [
            {"role": "system", "content": JOB_MATCHING_SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ]
        return self.execute_chat_completion(messages, temperature=0.2)

# Global singleton
groq_service = GroqService()
