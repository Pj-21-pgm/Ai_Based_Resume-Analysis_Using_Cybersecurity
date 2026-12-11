import os
from pathlib import Path
from dotenv import load_dotenv

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

class Config:
    # Groq API Keys list (comma-separated in env)
    _raw_keys = os.getenv("GROQ_API_KEYS", "")
    GROQ_API_KEYS = [k.strip() for k in _raw_keys.split(",") if k.strip()]
    
    # Model configuration
    GROQ_MODEL = os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b")
    
    # Rate limit & cooldown settings
    KEY_COOLDOWN_SECONDS = int(os.getenv("KEY_COOLDOWN_SECONDS", "60"))
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
    
    # Upload limits
    MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", "10"))
    MAX_CONTENT_LENGTH = MAX_FILE_SIZE_MB * 1024 * 1024
    ALLOWED_EXTENSIONS = {"pdf"}
    
    # Database
    DATABASE_PATH = os.getenv("DATABASE_PATH", str(BASE_DIR / "saferesume.db"))
    
    # Security limits
    PROMPT_VERSION = "1.0.0"
    SECRET_KEY = os.getenv("SECRET_KEY", "saferesume-secret-key-production-safety")
