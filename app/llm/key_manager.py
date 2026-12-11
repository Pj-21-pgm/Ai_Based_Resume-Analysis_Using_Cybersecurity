import time
import threading
from typing import List, Optional, Dict, Any
from enum import Enum
import logging

logger = logging.getLogger(__name__)

class KeyStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    COOLDOWN = "COOLDOWN"
    DISABLED = "DISABLED"

class GroqKeyEntry:
    def __init__(self, key_id: str, api_key: str):
        self.key_id = key_id
        self.api_key = api_key
        self.status = KeyStatus.AVAILABLE
        self.request_count = 0
        self.failure_count = 0
        self.last_used: Optional[float] = None
        self.cooldown_until: Optional[float] = None
        self.last_error: Optional[str] = None

    def is_available(self, current_time: float) -> bool:
        if self.status == KeyStatus.DISABLED:
            return False
        if self.status == KeyStatus.COOLDOWN:
            if self.cooldown_until and current_time >= self.cooldown_until:
                # Cooldown expired; restore to available
                self.status = KeyStatus.AVAILABLE
                self.cooldown_until = None
                return True
            return False
        return True

    def mark_used(self):
        self.request_count += 1
        self.last_used = time.time()

    def mark_cooldown(self, duration_seconds: int = 60, error: str = ""):
        self.status = KeyStatus.COOLDOWN
        self.cooldown_until = time.time() + duration_seconds
        self.failure_count += 1
        self.last_error = error
        logger.warning(f"Key {self.key_id} placed in COOLDOWN for {duration_seconds}s. Reason: {error}")

    def mark_disabled(self, error: str = ""):
        self.status = KeyStatus.DISABLED
        self.failure_count += 1
        self.last_error = error
        logger.error(f"Key {self.key_id} permanently DISABLED. Reason: {error}")

    def to_dict(self) -> Dict[str, Any]:
        """Safe dict for monitoring (masks the actual key value)"""
        now = time.time()
        remaining_cd = max(0, int(self.cooldown_until - now)) if self.cooldown_until else 0
        return {
            "key_id": self.key_id,
            "masked_key": f"{self.api_key[:8]}...{self.api_key[-4:]}" if len(self.api_key) > 12 else "***",
            "status": self.status.value,
            "request_count": self.request_count,
            "failure_count": self.failure_count,
            "last_used": self.last_used,
            "cooldown_remaining_seconds": remaining_cd,
            "last_error": self.last_error
        }

class KeyPoolManager:
    def __init__(self, api_keys: List[str]):
        self._lock = threading.Lock()
        self.keys: List[GroqKeyEntry] = [
            GroqKeyEntry(f"KEY_{i+1}", key)
            for i, key in enumerate(api_keys)
        ]
        self._current_index = 0

    def get_next_key(self) -> Optional[GroqKeyEntry]:
        """Returns the next available key via health-aware round-robin."""
        with self._lock:
            if not self.keys:
                return None
            
            now = time.time()
            total_keys = len(self.keys)
            
            # Try to find an available key starting from current index
            for _ in range(total_keys):
                candidate = self.keys[self._current_index]
                self._current_index = (self._current_index + 1) % total_keys
                
                if candidate.is_available(now):
                    candidate.mark_used()
                    return candidate
            
            # No immediately available key
            return None

    def record_rate_limit(self, key_id: str, cooldown_seconds: int = 60, error_msg: str = "Rate limited (429)"):
        with self._lock:
            for k in self.keys:
                if k.key_id == key_id:
                    k.mark_cooldown(cooldown_seconds, error_msg)
                    break

    def record_permanent_failure(self, key_id: str, error_msg: str = "Authentication failed (401/403)"):
        with self._lock:
            for k in self.keys:
                if k.key_id == key_id:
                    k.mark_disabled(error_msg)
                    break

    def get_pool_status(self) -> List[Dict[str, Any]]:
        with self._lock:
            return [k.to_dict() for k in self.keys]
