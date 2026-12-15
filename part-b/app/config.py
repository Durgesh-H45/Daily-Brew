import os
from pathlib import Path

from dotenv import load_dotenv


PART_B_DIR = Path(__file__).resolve().parents[1]
load_dotenv(PART_B_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "").strip()

TOP_K = 3
MIN_SCORE = 2.0
