# ResumeScore.AI

ResumeScore.AI is a modular resume analysis platform currently in Phase 1.
Phase 1 provides the Streamlit frontend foundation and FastAPI backend foundation.
Resume uploading, parsing, analysis, ATS scoring, and job matching are intentionally not implemented yet.

## Prerequisites

- Python 3.13 or a compatible Python 3.10+ runtime
- The project virtual environment at `.venv`

## Setup

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

## Run the backend

```powershell
.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --port 8000
```

API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Run the frontend

Open a separate terminal:

```powershell
.venv\Scripts\python.exe -m streamlit run app.py
```

Streamlit will typically open at http://localhost:8501.

## Run tests

```powershell
.venv\Scripts\python.exe -m pytest -q
```

## Configuration

Environment values are documented in `.env.example`. Important settings include:

- `BACKEND_API_URL`: FastAPI base URL used by Streamlit
- `API_TIMEOUT_SECONDS`: frontend request timeout
- `CORS_ORIGINS`: comma-separated allowed frontend origins
- `MAX_UPLOAD_SIZE_MB`: Phase 2 upload limit preparation
- `ALLOWED_RESUME_EXTENSIONS`: Phase 2 extension allowlist
- `ALLOWED_RESUME_MIME_TYPES`: Phase 2 MIME allowlist

Keep real secrets in `.env`; `.env` is excluded from Git.
