import re
from typing import Dict, Any, List, Set

class MatchingEngine:
    COMMON_TECH_SKILLS = {
        "python", "javascript", "typescript", "react", "next.js", "vue", "angular", "node.js",
        "express", "fastapi", "flask", "django", "java", "spring boot", "c++", "c#", ".net",
        "golang", "rust", "sql", "postgresql", "mysql", "mongodb", "redis", "elasticsearch",
        "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "ci/cd", "git", "github",
        "graphql", "rest api", "solidity", "web3", "linux", "html", "css", "tailwind",
        "machine learning", "deep learning", "nlp", "pandas", "numpy", "pytorch", "tensorflow",
        "scikit-learn", "data structures", "algorithms", "system design", "microservices"
    }

    def extract_keywords_and_skills(self, text: str) -> Set[str]:
        text_lower = text.lower()
        found = set()
        
        # Check known common skills
        for skill in self.COMMON_TECH_SKILLS:
            # Word boundary search
            pattern = r'(?:\b|_)' + re.escape(skill) + r'(?:\b|_)'
            if re.search(pattern, text_lower):
                found.add(skill)

        # Extract capitalized technical acronyms and tokens
        tokens = re.findall(r'\b[A-Za-z0-9+#.]{2,20}\b', text)
        for t in tokens:
            t_low = t.lower()
            if t_low in self.COMMON_TECH_SKILLS:
                found.add(t_low)

        return found

    def compute_jaccard_similarity(self, set_a: Set[str], set_b: Set[str]) -> float:
        if not set_a or not set_b:
            return 0.0
        intersection = len(set_a.intersection(set_b))
        union = len(set_a.union(set_b))
        return intersection / union if union > 0 else 0.0

    def match(
        self,
        resume_text: str,
        resume_skills_list: List[str],
        job_description: str,
        llm_match_data: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Calculates job match metrics, identifying matched and missing skills.
        """
        # Collect all candidate skills (from LLM categorized list + text scanning)
        candidate_skills = set(s.lower().strip() for s in resume_skills_list if s)
        candidate_skills.update(self.extract_keywords_and_skills(resume_text))

        # Collect job description required skills
        job_skills = self.extract_keywords_and_skills(job_description)

        # Matched vs Missing
        matched = sorted(list(job_skills.intersection(candidate_skills)))
        missing = sorted(list(job_skills.difference(candidate_skills)))

        # Baseline deterministic score
        if job_skills:
            deterministic_score = int(round((len(matched) / len(job_skills)) * 100))
        else:
            deterministic_score = 70

        # Blend with LLM match score if provided
        if llm_match_data and isinstance(llm_match_data.get("match_score"), (int, float)):
            llm_score = int(llm_match_data["match_score"])
            # Weighted average: 40% deterministic keyword match + 60% LLM semantic match
            final_score = int(round(0.4 * deterministic_score + 0.6 * llm_score))
            # Merge LLM missing skills if any (case-insensitive deduplication)
            extra_missing = llm_match_data.get("missing_skills", [])
            existing_missing_lower = set(m.lower() for m in missing)
            matched_lower = set(m.lower() for m in matched)
            for em in extra_missing:
                if em and isinstance(em, str):
                    em_clean = em.strip()
                    if em_clean.lower() not in matched_lower and em_clean.lower() not in existing_missing_lower:
                        missing.append(em_clean.lower())
                        existing_missing_lower.add(em_clean.lower())
            summary = llm_match_data.get("summary", "")
            alignment = llm_match_data.get("experience_alignment", "")
        else:
            final_score = deterministic_score
            summary = f"Identified {len(matched)} matching skill{'s' if len(matched) != 1 else ''} with the target job requirements."
            alignment = "Resume demonstrates technical overlap with target job description requirements."

        # Cap between 0 and 100
        final_score = max(5, min(100, final_score))

        # Acronym helper for clean presentation
        def format_skill_name(s: str) -> str:
            acronyms = {"aws": "AWS", "ci/cd": "CI/CD", "sql": "SQL", "api": "API", "rest api": "REST API", "gcp": "GCP", "nlp": "NLP"}
            return acronyms.get(s.lower(), s.title())

        return {
            "score": final_score,
            "summary": summary,
            "matched_skills": [format_skill_name(s) for s in matched],
            "missing_skills": [format_skill_name(s) for s in missing],
            "experience_alignment": alignment
        }
