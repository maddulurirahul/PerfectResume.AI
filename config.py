import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _required_positive_int(name: str, default: int) -> int:
    raw_value = os.getenv(name)
    if raw_value is None or raw_value.strip() == "":
        return default
    try:
        value = int(raw_value)
    except ValueError as exc:
        raise ValueError(f"{name} must be a positive integer") from exc
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return value


def _csv_list(name: str, default: list[str]) -> list[str]:
    raw_value = os.getenv(name)
    if raw_value is None or raw_value.strip() == "":
        return default
    return [item.strip() for item in raw_value.split(",") if item.strip()]


APP_NAME = os.getenv("APP_NAME", "ResumeScore.AI").strip() or "ResumeScore.AI"
APP_VERSION = os.getenv("APP_VERSION", "1.0.0").strip() or "1.0.0"
APP_ENV = os.getenv("APP_ENV", "development").strip() or "development"
BACKEND_API_URL = os.getenv("BACKEND_API_URL", "http://127.0.0.1:8000").rstrip("/")
API_TIMEOUT_SECONDS = _required_positive_int("API_TIMEOUT_SECONDS", 5)
MAX_UPLOAD_SIZE_MB = _required_positive_int("MAX_UPLOAD_SIZE_MB", 10)
CORS_ORIGINS = _csv_list(
    "CORS_ORIGINS",
    ["http://localhost:8501", "http://127.0.0.1:8501"],
)
ALLOWED_RESUME_EXTENSIONS = _csv_list(
    "ALLOWED_RESUME_EXTENSIONS",
    [".pdf", ".doc", ".docx"],
)
ALLOWED_RESUME_MIME_TYPES = _csv_list(
    "ALLOWED_RESUME_MIME_TYPES",
    [
        "application/pdf",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ],
)
