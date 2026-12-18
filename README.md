# 📄 AI Resume Analyzer

### An intelligent resume analysis tool built with Python and Machine Learning.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red.svg)](https://streamlit.io/)
[![Machine Learning](https://img.shields.io/badge/ML-TF--IDF-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🚀 Overview

**AI Resume Analyzer** is a Python-based web application that helps job seekers evaluate how closely their resumes match a given job description.

The application extracts text from PDF resumes, identifies relevant technical skills, calculates a text-similarity score using TF-IDF and Cosine Similarity, and provides suggestions to improve resume relevance.

It is designed to make the initial resume-review process easier and help candidates identify skills they may need to highlight or develop.

## ✨ Features

- **PDF Resume Upload:** Upload resumes in PDF format.
- **Text Extraction:** Extract readable text from PDF documents.
- **Skill Detection:** Identify technical and professional skills using keyword matching.
- **Resume Matching:** Compare resume content against a job description.
- **Match Score:** Calculate text similarity using TF-IDF and Cosine Similarity.
- **Missing Skills Identification:** Highlight skills found in the job description but not detected in the resume.
- **Improvement Suggestions:** Provide practical recommendations for improving resume relevance.
- **Interactive Dashboard:** View analysis results through a simple Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| PyPDF | PDF text extraction |
| Scikit-learn | TF-IDF and Cosine Similarity |
| Pandas | Data processing library |
| Git & GitHub | Version control and project hosting |

## 🏗️ Project Architecture

```text
              User
                |
                v
        Upload PDF Resume
                |
                v
          Streamlit UI
                |
                v
        PDF Text Extraction
                |
                v
          Resume Analyzer
                |
        +-------+-------+
        |               |
        v               v
   Skill Detection   Job Description
        |               |
        +-------+-------+
                |
                v
       TF-IDF Vectorization
                |
                v
       Cosine Similarity
                |
                v
         Match Analysis
                |
        +-------+-------+
        |       |       |
        v       v       v
      Score  Skills  Suggestions
                |
                v
        Display Results
```

## 📂 Project Structure

```text
ai-resume-analyzer/
│
├── app.py                 # Streamlit application
├── analyzer.py            # Resume analysis logic
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
├── .gitignore             # Ignored files
│
└── tests/
    └── test_analyzer.py   # Basic unit tests
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/sakshigaware77/ai-resume-analyzer.git
```

### 2. Navigate to the project directory

```bash
cd ai-resume-analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🧠 How Does It Work?

### 1. Resume Text Extraction

The application uses PyPDF to extract readable text from the uploaded PDF resume.

### 2. Skill Detection

The extracted resume text is compared against a predefined skill keyword dictionary.

### 3. Text Vectorization

TF-IDF (Term Frequency-Inverse Document Frequency) converts the resume and job description into numerical feature vectors.

### 4. Similarity Calculation

Cosine Similarity measures the similarity between the two text vectors.

### 5. Result Generation

The application displays:

- Resume and job-description text similarity.
- Skills found in both documents.
- Skills in the job description that were not detected in the resume.
- Suggestions for improving resume relevance.

## 📊 Analysis Output

The application provides the following results:

| Output | Description |
|---|---|
| Match Score | Text similarity percentage |
| Matched Skills | Skills detected in both documents |
| Missing Skills | Job-description skills not detected in the resume |
| Suggestions | Recommendations for improving resume relevance |

**Note:** The match percentage is a text-similarity estimate, not a validated ATS score or a measure of a candidate's actual abilities. Skill detection is keyword-based and may miss synonyms or contextual meaning.

## 🔮 Future Enhancements

The following features are planned for future development:

- [ ] Support for DOCX resume uploads.
- [ ] Advanced NLP-based skill extraction.
- [ ] AI-powered resume recommendations.
- [ ] Resume section analysis.
- [ ] ATS-friendly resume evaluation.
- [ ] Downloadable analysis reports.
- [ ] Improved semantic matching.
- [ ] Cloud deployment.

## 🎯 Project Objectives

- Simplify the initial resume-review process.
- Help candidates identify relevant skills.
- Understand the application of Machine Learning in text analysis.
- Build practical experience with Python and web application development.

## 👩‍💻 Author

**Sakshi Gaware**

AI & ML Engineering Student

GitHub: [@sakshigaware77](https://github.com/sakshigaware77)

## 🤝 Contributions

Suggestions and contributions are welcome!

If you find an issue or have an idea to improve this project, feel free to open an issue or submit a pull request.

## 📜 License

This project is licensed under the MIT License.

---

⭐ If you find this project useful, consider giving the repository a star!

**Repository:** [AI Resume Analyzer](https://github.com/sakshigaware77/ai-resume-analyzer)