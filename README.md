# PerfectResume.AI

### Your Resume. Perfectly Matched.

PerfectResume.AI is a local Streamlit application that reviews a PDF resume
against a specific job description, explains how well the two align, and
optionally produces a job-tailored rewrite with an ATS-friendly PDF download.

It combines Google Gemini, deterministic input validation, Pydantic response
schemas, and a deliberately conservative factual-grounding layer so the rewrite
rephrases what is already in the resume instead of inventing experience.

> **Project status:** a working, single-user Streamlit application. It is not a
> hosted service, does not include authentication, and does not store resumes or
> analyses on a server.

---

## Table of contents

- [Overview](#overview)
- [Problem statement](#problem-statement)
- [Key features](#key-features)
- [How PerfectResume.AI works](#how-perfectresumeai-works)
- [Technology stack](#technology-stack)
- [Project architecture](#project-architecture)
- [Project folder structure](#project-folder-structure)
- [Installation prerequisites](#installation-prerequisites)
- [Installation on Windows](#installation-on-windows)
- [Virtual environment setup](#virtual-environment-setup)
- [Dependency installation](#dependency-installation)
- [Gemini API key setup](#gemini-api-key-setup)
- [Run the application](#run-the-application)
- [Analyze a resume](#analyze-a-resume)
- [Rewrite a resume](#rewrite-a-resume)
- [Downloads](#downloads)
- [Testing](#testing)
- [Security and privacy](#security-and-privacy)
- [Known limitations](#known-limitations)
- [Future enhancements](#future-enhancements)
- [License](#license)

---

## Overview

Most resume tools return a vague score or rewrite bullets without checking
whether the claims are true. PerfectResume.AI is built around two ideas:

1. **Explain the match.** A transparent 100-point rubric breaks the result into
   keyword alignment, skills match, experience relevance, and ATS readability.
2. **Never invent facts.** The optional rewriter may reorganize and rephrase
   existing content, but it may not add employers, titles, dates, skills,
   projects, certifications, achievements, or metrics.

The application runs locally. Uploaded PDFs are processed in memory, and the
only external request is to the Google Gemini API using the key in your local
`.env` file.

## Problem statement

Job seekers often submit the same resume to every role. Applicant Tracking
Systems and recruiters look for role-specific language, but manually comparing
a resume with a job description is slow and subjective. Generic AI rewriting
introduces a second risk: plausible-sounding but fabricated experience.

PerfectResume.AI addresses both problems by:

- showing exactly which job terms are present, missing, or worth adding;
- separating a transparent compatibility score from an official ATS score;
- offering a grounded rewrite that preserves the candidate's real history;
- exporting the rewrite as clean, single-column, selectable text.

## Key features

- **PDF-only resume upload** with a 10 MB limit and clear validation errors for
  corrupted, password-protected, empty, and image-only PDFs.
- **Job-description validation** with minimum and maximum length checks.
- **100-point compatibility rubric:**

  | Criterion | Points |
  |---|---:|
  | Keyword alignment | 40 |
  | Skills match | 30 |
  | Experience relevance | 20 |
  | ATS readability and structure | 10 |

- **ATS keyword intelligence:** matched, missing, and recommended keywords,
  plus technical and soft skills.
- **Grounded bullet-point suggestions** with a **Verify before use** flag when a
  suggestion depends on a detail only the candidate can confirm.
- **Strengths, weaknesses, prioritised recommendations, and an AI summary.**
- **Interactive dashboard** with a score gauge, rubric breakdown, and metric
  cards.
- **AI Resume Rewriter:** an opt-in, post-analysis rewrite of the existing
  resume tailored to the target job.
- **Factual safeguards:** strict schemas, a factual-accuracy system prompt, and
  a numeric-grounding check that rejects new numbers or metrics.
- **ATS-friendly PDF export:** single column, standard margins, professional
  typography, selectable text, real bullets, and automatic page breaks.
- **JSON report download** containing every analysis section.
- **Session-state persistence** with stale-input detection and a clear-results
  action.
- **Branded, responsive interface** designed for desktop and mobile.

## How PerfectResume.AI works

1. The uploaded PDF is validated and read in memory with PyMuPDF.
2. Extracted resume text and the pasted job description are validated.
3. The analysis request is sent to Google Gemini with a structured response
   schema.
4. Gemini's JSON is validated with Pydantic and rendered in the dashboard.
5. After a successful analysis, the optional **Rewrite My Resume** action sends
   the same resume text and job description back to Gemini for a separate,
   grounded rewrite.
6. The rewrite is schema-validated, checked for unsupported numbers, and
   rendered as an ATS-friendly PDF with ReportLab. The PDF exists only in
   memory and is offered through a download button.

```mermaid
flowchart TD
    A[Upload PDF resume] --> B[Validate file and extract text]
    C[Paste job description] --> D[Validate job description]
    B --> E[Gemini analysis request]
    D --> E
    E --> F[Pydantic schema validation]
    F --> G[Analysis dashboard]
    G --> H[JSON report download]
    G --> I{User clicks Rewrite My Resume}
    I -->|Yes| J[Gemini rewrite request]
    J --> K[Schema validation and numeric grounding]
    K --> L[ReportLab PDF generation]
    L --> M[Rewritten PDF download]
    I -->|No| N[Original resume unchanged]
```

## Technology stack

| Layer | Technology | Purpose |
|---|---|---|
| UI | [Streamlit](https://streamlit.io/) 1.68.0 | Application shell, widgets, session state, downloads |
| AI | [Google Gen AI SDK](https://github.com/googleapis/python-genai) 3.9.0 | Gemini requests and structured JSON output |
| Validation | [Pydantic](https://docs.pydantic.dev/) 2.14.4 | Strict response models and schema checks |
| PDF input | [PyMuPDF](https://pymupdf.readthedocs.io/) 2.2 | Text extraction and PDF validation |
| PDF output | [ReportLab](https://www.reportlab.com/) 4.4.9 | Selectable, single-column rewritten-resume PDFs |
| Charts | [Plotly](https://plotly.com/python/) 7.2.0 | Score gauge and rubric breakdown |
| Configuration | [python-dotenv](https://pypi.org/project/python-dotenv/) 1.2.4 | Load `GEMINI_API_KEY` and `GEMINI_MODEL` from `.env` |
| Runtime | Python 3.13 (3.11+ recommended) | Local application runtime |

## Project architecture

PerfectResume.AI is intentionally modular:

- **`app.py`** owns the interface, session state, dashboard rendering, and the
  rewrite workflow.
- **`config.py`** loads environment variables and centralises application,
  upload, validation, and report settings.
- **`modules/pdf_parser.py`** validates uploads and extracts text.
- **`modules/ai_analyzer.py`** defines the analysis schema, prompt, Gemini call,
  response parsing, and shared error mapping.
- **`modules/resume_rewriter.py`** defines the rewrite schema, factual-accuracy
  prompt, Gemini call, and numeric-grounding guard.
- **`modules/resume_pdf.py`** renders the rewritten resume with ReportLab.
- **`modules/report_generator.py`** builds the downloadable JSON report.
- **`utils/validation.py`** validates and normalises job descriptions.
- **`tests/`** contains the verification suites.

```mermaid
flowchart LR
    UI[Streamlit UI<br/>app.py] --> Parser[PDF parser<br/>modules/pdf_parser.py]
    UI --> Validate[Input validation<br/>utils/validation.py]
    UI --> Analyzer[AI analyzer<br/>modules/ai_analyzer.py]
    Parser --> Analyzer
    Validate --> Analyzer
    Analyzer <--> Gemini[Google Gemini API]
    Analyzer --> UI
    UI --> Report[JSON report<br/>modules/report_generator.py]
    UI --> Rewriter[Resume rewriter<br/>modules/resume_rewriter.py]
    Rewriter <--> Gemini
    Rewriter --> PDF[PDF builder<br/>modules/resume_pdf.py]
    PDF --> Download[PDF download]
```

Gemini is the only external service. The application requires an internet
connection for analysis and rewriting; the rest of the UI works offline.

## Project folder structure

```text
PerfectResume.AI/                 (local folder: D:\AI Resume Analyzer)
├── app.py                        # Streamlit UI, dashboard, rewrite workflow
├── config.py                     # Environment and application configuration
├── requirements.txt              # Pinned Python dependencies
├── .env.example                  # Safe template for local Gemini settings
├── .gitignore                    # Secrets, caches, environments, PDFs
├── CLEANUP_REPORT.md             # Final project cleanup record
├── README.md
├── .streamlit/
│   └── config.toml               # Theme, upload limit, telemetry setting
├── modules/
│   ├── __init__.py
│   ├── ai_analyzer.py            # Analysis schema, prompt, Gemini client
│   ├── pdf_parser.py             # PDF validation and text extraction
│   ├── report_generator.py       # JSON report construction
│   ├── resume_pdf.py             # ATS-friendly PDF rendering
│   └── resume_rewriter.py        # Grounded rewrite schema and client
├── utils/
│   ├── __init__.py
│   └── validation.py             # Job-description validation
└── tests/
    ├── test_core.py              # 59 core checks
    ├── test_flow.py              # End-to-end upload and analysis flow
    ├── test_dashboard.py         # Dashboard rendering and stale state
    └── test_rewriter.py          # Rewriter, PDF, and UI tests
```

Local-only files excluded from Git: `.env`, `.venv/`, `.temp/`, `.pip-cache/`,
`__pycache__/`, logs, and generated PDFs.

## Installation prerequisites

- Windows 10 or 11 (the commands below use PowerShell).
- Python 3.11 or newer (developed and verified with Python 3.13).
- Internet access for Gemini requests.
- A Google Gemini API key from
  [Google AI Studio](https://aistudio.google.com/apikey).
- Git is optional, but recommended if you plan to publish the project.

Confirm Python is available:

```powershell
python --version
```

## Installation on Windows

Open PowerShell and change to the project directory:

```powershell
cd "D:\AI Resume Analyzer"
```

The Windows folder name is intentionally unchanged; the application's displayed
identity is **PerfectResume.AI**.

If PowerShell blocks virtual-environment activation, allow it for the current
session only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Virtual environment setup

```powershell
cd "D:\AI Resume Analyzer"

python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

Your prompt should now start with `(.venv)`.

## Dependency installation

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Installed packages:

```text
streamlit==1.68.0
pymupdf==2.2
google-genai==3.9.0
python-dotenv==1.2.4
pydantic==2.14.4
plotly==7.2.0
reportlab==4.4.9
```

## Gemini API key setup

The application reads `GEMINI_API_KEY` and `GEMINI_MODEL` from a local `.env`
file. Never commit that file.

1. Copy the safe template:

   ```powershell
   Copy-Item .env.example .env
   ```

2. Open `.env` in an editor:

   ```powershell
   notepad .env
   ```

3. Add your own key and model:

   ```dotenv
   GEMINI_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-3.5-flash
   ```

4. Save the file and restart Streamlit.

The sidebar shows **API key configured** or **API key missing**. The key is never
printed in the UI, reports, logs, or error messages. `.env` is ignored by Git.

> A placeholder value such as `your_gemini_api_key_here` is treated as missing.
> Use a real key from Google AI Studio.

## Run the application

With the virtual environment activated:

```powershell
cd "D:\AI Resume Analyzer"
streamlit run app.py
```

Streamlit prints a local URL, typically `http://localhost:8501`. Open it in your
browser. Stop the server with `Ctrl+C`.

## Analyze a resume

1. Open the **Analyzer** page in the sidebar.
2. Upload a text-based PDF resume (maximum 10 MB).
3. Paste the full job description. At least 50 characters are required.
4. Click **Analyze Resume**.
5. Review the score, rubric breakdown, keyword gaps, skills, bullet suggestions,
   strengths, weaknesses, recommendations, and AI summary.
6. Download the JSON report if you want a machine-readable copy.

The dashboard warns you if the uploaded resume or job description changes after
the analysis, and offers **Clear analysis** in the sidebar.

## Rewrite a resume

1. Complete an analysis first. The rewriter appears below the dashboard.
2. Click **Rewrite My Resume**.
3. Wait for the status indicator to finish. This makes one additional Gemini
   request.
4. Review the formatted preview and any **Verify before use** notes.
5. Download the rewritten PDF, or click **Rewrite again** to regenerate it.

The rewriter only rephrases facts already present in the resume. It does not add
skills from the job description, change dates, or invent metrics. A numeric
grounding check rejects new numbers before the PDF is built.

## Downloads

| Download | Format | Contents |
|---|---|---|
| **Download JSON report** | `.json` | Score, rubric breakdown, keyword sections, skills, bullet suggestions, strengths, weaknesses, recommendations, summary, metadata, and disclaimer |
| **Download Rewritten Resume (PDF)** | `.pdf` | Single-column rewrite with contact details, summary, skills, experience, achievements, projects, education, and certifications |

Both downloads are generated in memory. The application does not store them on
disk. The rewritten PDF uses an embedded system font and plain selectable text
so ATS software can read it.

## Testing

The suites use mocked Gemini responses and do not consume API quota. Run them
from the project root with the virtual environment activated.

```powershell
cd "D:\AI Resume Analyzer"

python tests\test_rewriter.py
python tests\test_dashboard.py

# These legacy checks assert the missing-key startup state.
$env:GEMINI_API_KEY=" "
python tests\test_core.py
python tests\test_flow.py
```

Expected results:

- `test_core.py` — 59 checks passed.
- `test_flow.py` — 4 flows passed.
- `test_dashboard.py` — dashboard render test passed.
- `test_rewriter.py` — all 9 test groups passed, including PDF text extraction
  and selectable-text checks.

The `GEMINI_API_KEY=" "` override is only for the two suites that verify the
missing-key UI. Remove it afterward or open a new PowerShell session.

## Security and privacy

- **Your key stays local.** `GEMINI_API_KEY` lives in `.env`, which is ignored by
  Git. No API key is hardcoded in the source, README, or tests.
- **No secret logging.** Error messages are mapped to friendly text and redact
  the key.
- **In-memory processing.** Uploaded PDFs and generated PDFs are handled in
  memory and are not written to disk by the application.
- **External AI processing.** Extracted resume text and the job description are
  sent to Google Gemini for analysis and rewriting. Do not upload documents you
  are not comfortable sending to that API.
- **No account or history.** There is no login, database, or server-side history.
  Session state is cleared when the browser session ends or when you clear the
  analysis.
- **Private documents stay out of Git.** `.gitignore` excludes `.env`, generated
  PDFs, caches, logs, and local tooling files.

Before publishing a fork, run:

```powershell
git status
git check-ignore -v .env .venv .temp
```

## Known limitations

- **Text-based PDFs only.** Scanned image-only resumes require OCR, which is not
  included.
- **PDF limit:** 10 MB per upload; extracted text is capped at 60,000 characters.
- **Job-description limit:** 20,000 characters.
- **Single-user local app.** There is no authentication, multi-tenancy, or hosted
  deployment configuration.
- **No persistence.** Analyses and rewrites disappear when the session ends.
- **AI can still be wrong.** The rubric and rewrite are AI-generated guidance,
  not an official ATS score. Verify every claim before submitting.
- **Numeric guard is conservative.** A number written in an unusual format may
  be rejected even when it is truthful; regenerate the rewrite in that case.
- **Font coverage.** The PDF embeds a common system font. If none is available,
  it falls back to Helvetica, which may not render every non-Latin character.
- **Layout extraction.** Complex multi-column PDFs may extract in a different
  reading order from the visual page.
- **English-oriented prompt.** The analysis and rewrite prompts are written in
  English; other languages are not formally supported.

## Future enhancements

- DOCX and plain-text resume input.
- Optional OCR for scanned PDFs.
- DOCX export of the rewritten resume.
- Side-by-side diff highlighting for every rewrite.
- A user-selectable rubric or industry-specific scoring profiles.
- Optional encrypted local history with explicit user consent.
- Multi-language prompts and locale-aware phone/date formatting.
- Cover-letter generation using the same grounding rules.
- Automated accessibility and responsive-layout regression tests.
- Containerised deployment with authentication for shared environments.

These are proposals, not current features.

## License

**License not yet selected.**

No `LICENSE` file is included in this repository. Before distributing or
publishing the project, add a license that matches your intended use — for
example, the MIT License for permissive open-source use. Until a license is
added, do not assume that others may copy, modify, or redistribute the code.

---

**PerfectResume.AI** — Your Resume. Perfectly Matched.
#   P e r f e c t R e s u m e . A I  
 