# AI Resume Analyzer

A beginner-friendly Python web app that compares a PDF resume with a job description.

## Features

- Upload a text-based PDF resume.
- Extract text from the PDF.
- Identify skills from a starter keyword list.
- Show skills found in both documents and skills mentioned only in the job description.
- Calculate a TF-IDF cosine-similarity score.
- Display practical resume-improvement suggestions.

## Tech stack

- Python
- Streamlit
- pypdf
- scikit-learn

## Important note about the score

The displayed percentage is a text-similarity estimate based on TF-IDF and cosine similarity. It is **not** a validated hiring score, does not measure a candidate's true ability, and should not be used as an automated hiring decision. Skill detection uses a small editable keyword list and may miss synonyms or context.

## Run locally

### 1. Install Python

Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/).

### 2. Open this folder in VS Code

Open the project folder in Visual Studio Code.

### 3. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the app

```bash
python -m streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

## Project structure

```text
ai-resume-analyzer/
├── app.py
├── analyzer.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_analyzer.py
```

## GitHub upload

Create a new empty repository on GitHub, then run these commands in the project folder:

```bash
git init
git add .
git commit -m "Build AI Resume Analyzer"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/ai-resume-analyzer.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Limitations and next improvements

- Scanned/image-only PDFs need OCR, which is not included yet.
- The skill dictionary is intentionally small and can be expanded.
- The similarity score compares wording, not actual job performance.
- Future improvements could include DOCX support, OCR, better skill extraction, downloadable reports, and deployment.
