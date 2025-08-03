# backend/app/core/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./candidates.db")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    LINKEDIN_COOKIE = os.getenv("LINKEDIN_COOKIE", "")  # Session cookie for scraping

settings = Settings()
