"""
WebLens Configuration - Central configuration management.
"""
import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "weblens.db"

# Ensure data directory exists
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Database
DATABASE_URL = f"sqlite:///{DB_PATH}"

# HTTP settings
REQUEST_TIMEOUT = 15  # seconds
MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB max page size
USER_AGENT = (
    "Mozilla/5.0 (compatible; WebLens/1.0; +https://weblens.app) "
    "AppleWebKit/537.36 (KHTML, like Gecko)"
)

# CORS
ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:3000",
    "*",
]

# Analytics
MAX_TOPICS = 5
MIN_WORDS_FOR_TOPIC = 50
MAX_KEYWORDS_PER_TOPIC = 8

# Rate limiting
MAX_REQUESTS_PER_SESSION = 50
RATE_LIMIT_WINDOW = 3600  # 1 hour
