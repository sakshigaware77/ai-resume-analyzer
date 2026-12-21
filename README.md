# 📄 AI Resume Analyzer

### An intelligent resume analysis tool built using Python, Machine Learning, and NLP techniques.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![Machine Learning](https://img.shields.io/badge/ML-TF--IDF%20%7C%20Cosine%20Similarity-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## 🚀 Overview

**AI Resume Analyzer** is a Python-based web application that helps job seekers analyze their resumes against specific job descriptions.

The application extracts text from PDF resumes, identifies relevant technical and professional skills, and calculates a similarity score using **TF-IDF Vectorization and Cosine Similarity**.

It also identifies missing skills and provides suggestions to help candidates improve their resume relevance for their desired job roles.

## ✨ Key Features

- **PDF Resume Upload:** Upload resumes in PDF format.
- **Automated Text Extraction:** Extract resume content using PyPDF.
- **Skill Detection:** Identify technical and professional skills through keyword matching.
- **Job Description Matching:** Compare resume content with job requirements.
- **Similarity Score:** Calculate resume and job-description similarity using TF-IDF and Cosine Similarity.
- **Missing Skills Detection:** Identify important skills mentioned in the job description but not detected in the resume.
- **Resume Improvement Suggestions:** Generate recommendations to improve resume relevance.
- **Interactive Dashboard:** Display analysis results through a user-friendly Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application development |
| PyPDF | PDF text extraction |
| Scikit-learn | TF-IDF and Cosine Similarity |
| Pandas | Data processing and analysis |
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
      Skill Detection  Job Description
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
          +--------+--------+
          |        |        |
          v        v        v
        Score   Skills  Suggestions
                   |
                   v
             Display Results
```

## 📂 Project Structure

```text
ai-resume-analyzer/
│
├── app.py
├── analyzer.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── tests/
    └── test_analyzer.py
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

**Windows PowerShell:**

```bash
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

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

Open the following URL in your browser:

```text
http://localhost:8501
```

## 🧠 How It Works

The application follows these steps to analyze a resume:

**1. Resume Upload and Text Extraction**

The user uploads a PDF resume. PyPDF extracts readable text from the document.

**2. Skill Detection**

The extracted resume text is checked against a predefined collection of technical and professional skills.

**3. Text Preprocessing and Vectorization**

TF-IDF (Term Frequency-Inverse Document Frequency) converts the resume and job description into numerical vectors.

**4. Similarity Calculation**

Cosine Similarity measures how closely the resume content matches the job description.

**5. Result Generation**

The application generates an analysis containing:

- Resume similarity percentage.
- Matched skills.
- Missing skills.
- Resume improvement suggestions.

## 📊 Analysis Output

| Output | Description |
|---|---|
| Match Score | Percentage representing text similarity |
| Matched Skills | Skills detected in both resume and job description |
| Missing Skills | Job-related skills not detected in the resume |
| Suggestions | Recommendations for improving resume relevance |

**Important Note:** The match score is a text-similarity estimate. It is not an official ATS score and does not measure a candidate's actual knowledge or abilities. Skill detection is based on predefined keywords and may not recognize every synonym or contextual meaning.

## 🔮 Future Enhancements

- [ ] Support for DOCX resume uploads.
- [ ] Advanced NLP-based skill extraction.
- [ ] AI-powered resume improvement recommendations.
- [ ] Resume section analysis.
- [ ] Enhanced ATS compatibility analysis.
- [ ] Downloadable resume analysis reports.
- [ ] Semantic similarity using advanced NLP models.
- [ ] Cloud deployment.

## 🎯 Project Objectives

- Develop a practical Machine Learning-based application.
- Simplify the initial resume-review process.
- Help job seekers identify relevant and missing skills.
- Apply NLP and text similarity techniques to real-world problems.
- Gain hands-on experience with Python and web application development.

## 👩‍💻 Author

**Sakshi Gaware**

AI & ML Engineering Student

GitHub: [@sakshigaware77](https://github.com/sakshigaware77)

## 🤝 Contributions

Suggestions, improvements, and contributions are welcome!

Feel free to open an issue or submit a pull request.

## 📜 License

This project is licensed under the MIT License.

---

⭐ If you find this project useful, consider giving the repository a star!

**Repository:** [AI Resume Analyzer](https://github.com/sakshigaware77/ai-resume-analyzer)
