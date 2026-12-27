
import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY", ""
).strip()

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL", "gemini-2.5-flash"
).strip()


# AI generation configuration

AI_TEMPERATURE = 0.2

AI_MAX_OUTPUT_TOKENS = 4096

AI_TIMEOUT_MS = 20000

AI_MAX_RETRIES = 1

AI_RETRY_DELAY_SECONDS = 2

AI_MAX_CONTEXT_CHARS = 60000


def validate_ai_config():

    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. "
            "Please configure your .env file."
        )

    if not GEMINI_MODEL:
        raise ValueError(
            "GEMINI_MODEL is missing."
        )
