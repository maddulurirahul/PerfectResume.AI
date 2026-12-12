# PerfectResume.AI

### Your Resume. Perfectly Matched.

An AI-powered resume analyzer and job-tailored resume rewriter built with Streamlit and Google Gemini.

PerfectResume.AI analyzes a PDF resume against a specific job description, evaluates their compatibility, identifies ATS keyword gaps, and provides actionable improvement suggestions. It also offers an optional AI-powered resume rewriting feature that produces an ATS-friendly PDF while preserving the candidate's existing experience and qualifications.

> **Project Status:** Working, locally verified, single-user Streamlit application.

---

## 1. What I Built

I built PerfectResume.AI to solve two common problems in job applications:

- Candidates often struggle to understand how well their resumes match a specific job description.
- Generic AI resume rewriting can introduce fabricated skills, achievements, experience, or qualifications.

PerfectResume.AI addresses these problems through resume analysis and factually grounded rewriting.

### Key Features

**Resume Analysis**

- Upload PDF resumes (maximum 10 MB).
- Paste a target job description.
- Extract and validate resume text.
- Generate an AI-powered compatibility analysis.

**ATS Compatibility Evaluation**

A transparent 100-point scoring rubric:

| Evaluation Criterion |  Points |
| -------------------- | ------: |
| Keyword Alignment    |      40 |
| Skills Match         |      30 |
| Experience Relevance |      20 |
| ATS Readability      |      10 |
| **Total**            | **100** |

**AI-Powered Insights**

- Overall compatibility score.
- Matched and missing keywords.
- Recommended keywords.
- Technical and soft skills analysis.
- Resume strengths and weaknesses.
- AI-generated summary.
- Prioritized improvement recommendations.
- Improved resume bullet suggestions.

**AI Resume Rewriter**

- Rewrites existing resume content for a target job.
- Improves wording and professional presentation.
- Preserves factual information.
- Does not invent experience, skills, certifications, dates, or achievements.
- Includes verification warnings where necessary.
- Generates an ATS-friendly PDF.

**Reports and Dashboard**

- Interactive dashboard.
- Score gauge and evaluation breakdown.
- Downloadable JSON analysis report.
- Downloadable rewritten resume PDF.
- Session-state persistence and stale-input detection.
- Responsive desktop and mobile interface.

### Important Design Principle: Factual Accuracy

The rewriter is designed to improve how existing information is presented, not manufacture new qualifications.

It uses structured Pydantic schemas, factual-grounding instructions, and a numeric-grounding validation layer to reduce unsupported claims.

---

## 2. Architecture Diagram

PerfectResume.AI follows a modular architecture that separates the Streamlit interface, PDF processing, validation, AI analysis, rewriting, and report generation.

### Application Workflow

```mermaid
flowchart TD
    A[Upload PDF Resume] --> B[PDF Validation]
    B --> C[Text Extraction]
    D[Paste Job Description] --> E[Input Validation]
    C --> F[Google Gemini Analysis]
    E --> F
    F --> G[Pydantic Schema Validation]
    G --> H[Resume Analysis Dashboard]
    H --> I[JSON Report Download]
    H --> J{Rewrite Resume?}
    J -->|Yes| K[Gemini Resume Rewriter]
    K --> L[Schema Validation]
    L --> M[Numeric Grounding Check]
    M --> N[ReportLab PDF Generation]
    N --> O[ATS-Friendly PDF Download]
    J -->|No| P[Original Resume Unchanged]
```

### Technical Architecture

```mermaid
flowchart LR
    UI[Streamlit UI<br/>app.py]
    CFG[Configuration<br/>config.py]
    PDF[PDF Parser<br/>pdf_parser.py]
    VAL[Input Validation<br/>validation.py]
    AI[AI Analyzer<br/>ai_analyzer.py]
    RW[Resume Rewriter<br/>resume_rewriter.py]
    GEM[Google Gemini API]
    REP[JSON Report Generator<br/>report_generator.py]
    GEN[PDF Generator<br/>resume_pdf.py]

    UI --> CFG
    UI --> PDF
    UI --> VAL
    UI --> AI
    AI <--> GEM
    AI --> UI
    UI --> REP
    UI --> RW
    RW <--> GEM
    RW --> GEN
    GEN --> UI
```

### Technology Stack

| Layer                | Technology        | Purpose                            |
| -------------------- | ----------------- | ---------------------------------- |
| Frontend             | Streamlit         | User interface and dashboard       |
| AI Model             | Google Gemini     | Resume analysis and rewriting      |
| AI SDK               | Google Gen AI SDK | Gemini integration                 |
| Validation           | Pydantic          | Structured response validation     |
| PDF Input            | PyMuPDF           | PDF validation and text extraction |
| PDF Output           | ReportLab         | ATS-friendly PDF generation        |
| Visualization        | Plotly            | Score gauges and charts            |
| Configuration        | python-dotenv     | Environment variable management    |
| Programming Language | Python 3.13       | Application development            |

---

## 3. Results & Evaluation

The application was tested locally using automated test suites, mocked Gemini responses, PDF validation, dashboard checks, and application health verification.

### Verified Testing Results

| Test / Evaluation                | Actual Result |
| -------------------------------- | ------------: |
| Core validation tests            |     59 passed |
| End-to-end flow tests            |      4 passed |
| Resume rewriter test groups      |      9 passed |
| Dashboard rendering              |        Passed |
| Branding verification            |        Passed |
| Gemini configuration loading     |        Passed |
| Python compilation checks        |        Passed |
| Streamlit health endpoint        |      HTTP 200 |
| PDF generation                   |        Passed |
| PDF selectable-text verification |        Passed |

### PDF Generation Results

| Metric               |  Measured Result |
| -------------------- | ---------------: |
| Generated PDF size   |     42,400 bytes |
| PDF pages            |                1 |
| PDF creator metadata | PerfectResume.AI |
| Selectable text      |         Verified |
| PDF generation       |       Successful |

### What Improved

The final implementation provides:

- A structured 100-point resume-to-job compatibility evaluation.
- Separate analysis and rewriting workflows.
- Schema-validated AI responses.
- Additional protection against unsupported numerical claims.
- Downloadable JSON reports.
- Professionally formatted, single-column PDF output.
- Responsive dashboard styling.
- Improved project organization and permanent test coverage.

**Evaluation note:** These results demonstrate successful application and functional testing. They do not represent a measured improvement in hiring success, ATS acceptance rates, resume quality percentages, or processing speed.

---

## 4. How It Works

1. Upload a text-based PDF resume.
2. Paste the target job description.
3. Click **Analyze Resume**.
4. Review the compatibility score and detailed insights.
5. Identify missing keywords and improvement opportunities.
6. Optionally click **Rewrite My Resume**.
7. Review the rewritten content and verification notes.
8. Download the rewritten PDF or JSON report.

The original resume remains unchanged.

---

## 5. Project Folder Structure

```text
PerfectResume.AI/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── CLEANUP_REPORT.md
├── .env.example
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── modules/
│   ├── __init__.py
│   ├── ai_analyzer.py
│   ├── pdf_parser.py
│   ├── report_generator.py
│   ├── resume_pdf.py
│   └── resume_rewriter.py
│
├── utils/
│   ├── __init__.py
│   └── validation.py
│
└── tests/
    ├── test_core.py
    ├── test_dashboard.py
    ├── test_flow.py
    └── test_rewriter.py
```

Local-only files such as `.env`, `.venv/`, and temporary development files are excluded from Git.

---

## 6. Installation and Setup

### Prerequisites

- Windows 10 or 11.
- Python 3.11 or newer.
- Google Gemini API key.
- Internet connection for AI analysis and rewriting.

### Clone the Repository

```powershell
git clone https://github.com/maddulurirahul
cd "AI Resume Analyzer"
```

If you are working from your existing local project, use:

```powershell
cd "D:\AI Resume Analyzer"
```

### Create a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Configure Gemini API

Create your local environment file:

```powershell
Copy-Item .env.example .env
notepad .env
```

Add your Gemini API key and the supported model configured for your project:

```dotenv
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=your_supported_gemini_model
```

Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Never commit your `.env` file or expose your API key.

### Run the Application

```powershell
streamlit run app.py
```

Open the local Streamlit URL, typically:

```text
http://localhost:8501
```

---

## 7. Running Tests

Run the test suites from the project root:

```powershell
python tests\test_rewriter.py
python tests\test_dashboard.py
```

The following legacy tests verify the missing-API-key startup state:

```powershell
$env:GEMINI_API_KEY=" "
python tests\test_core.py
python tests\test_flow.py
```

These test suites use mocked AI responses and do not require additional Gemini requests.

---

## 8. Security and Privacy

- API keys are stored in the local `.env` file.
- `.env` is excluded from Git.
- Uploaded resumes are processed in memory by the application.
- Generated reports and rewritten PDFs are prepared in memory.
- Extracted resume text and job descriptions are sent to Google Gemini for AI processing.
- The application does not provide user accounts, server-side resume storage, or persistent analysis history.

Only upload documents you are comfortable sending to the external AI service.

---

## 9. Known Limitations

- Supports text-based PDF resumes only.
- Scanned image-only PDFs are not supported because OCR is not implemented.
- Maximum PDF upload size is 10 MB.
- Resume text is limited to 60,000 characters.
- Job descriptions are limited to 20,000 characters.
- Designed as a single-user local application.
- No authentication, database, or hosted deployment configuration.
- AI-generated scores are guidance, not official ATS scores.
- Complex multi-column PDFs may produce extraction-order issues.
- English-oriented prompts; other languages are not formally supported.

---

## 10. Future Enhancements

- DOCX and plain-text resume support.
- OCR for scanned resumes.
- DOCX export.
- Side-by-side resume comparison and rewrite highlighting.
- Industry-specific scoring profiles.
- Optional encrypted local analysis history.
- Multilingual support.
- AI-powered cover letter generation.
- Automated accessibility and UI regression testing.
- Authenticated cloud deployment.

These are planned enhancements, not currently implemented features.

---

## 11. License

License not yet selected.

A suitable open-source license should be added before distributing or publishing the project. Until then, do not assume that others may copy, modify, or redistribute the code.

---

**PerfectResume.AI**

*Your Resume. Perfectly Matched.*
