import re
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# This starter skill list can be expanded as you learn more.

SKILL_KEYWORDS = {
    "python": ["python"],
    "java": ["java"],
    "c++": ["c++"],
    "c": ["c programming", " c "],
    "sql": ["sql", "mysql", "postgresql"],
    "mongodb": ["mongodb"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "artificial intelligence": ["artificial intelligence"],
    "data analysis": ["data analysis", "data analytics"],
    "data visualization": ["data visualization"],
    "statistics": ["statistics", "statistical analysis"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"],
    "power bi": ["power bi"],
    "tableau": ["tableau"],
    "excel": ["excel", "microsoft excel"],
    "matplotlib": ["matplotlib"],
    "seaborn": ["seaborn"],
    "plotly": ["plotly"],
    "nlp": ["natural language processing", "nlp"],
    "generative ai": ["generative ai"],
    "llm": ["large language model", "llm"],
    "html": ["html"],
    "css": ["css"],
    "javascript": ["javascript"],
    "react": ["react"],
    "git": ["git", "github"],
    "streamlit": ["streamlit"],
    "flask": ["flask"],
    "fastapi": ["fastapi"],
    "communication": ["communication skills", "communication"],
    "problem solving": ["problem solving", "problem-solving"],
}



def extract_text_from_pdf(pdf_file):
    """Extract selectable text from an uploaded PDF file."""
    reader = PdfReader(pdf_file)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n".join(pages).strip()


def find_skills(text):
    """Return known skills found in text, using case-insensitive matching."""
    normalized_text = f" {text.lower()} "
    found = []

    for skill, aliases in SKILL_KEYWORDS.items():
        for alias in aliases:
            # Word boundaries prevent short terms matching inside other words.
            if alias.strip() in {"c++", " ai "}:
                matched = alias in normalized_text
            else:
                pattern = r"(?<![a-z0-9+#])" + re.escape(alias.lower()) + r"(?![a-z0-9+#])"
                matched = re.search(pattern, normalized_text) is not None

            if matched:
                found.append(skill)
                break

    return sorted(found)


def calculate_similarity(resume_text, job_description):
    """Calculate TF-IDF cosine similarity between two text documents."""
    documents = [resume_text, job_description]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(documents)
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return round(float(score) * 100)


def analyze_resume(resume_text, job_description):
    """Compare resume text with a job description and return analysis results."""
    if not resume_text.strip():
        raise ValueError("Resume text is empty.")
    if not job_description.strip():
        raise ValueError("Job description is empty.")

    try:
        match_score = calculate_similarity(resume_text, job_description)
    except ValueError:
        match_score = 0

    resume_skills = set(find_skills(resume_text))
    job_skills = set(find_skills(job_description))

    matched_skills = sorted(resume_skills & job_skills)
    missing_skills = sorted(job_skills - resume_skills)

    suggestions = []
    if missing_skills:
        suggestions.append(
            "If you genuinely have these skills, make them easier to find in your resume: "
            + ", ".join(missing_skills)
            + "."
        )
    if match_score < 30:
        suggestions.append(
            "Review the job description and make sure your resume clearly describes "
            "relevant projects, education, and experience."
        )
    else:
        suggestions.append(
            "Tailor your project and experience descriptions to the responsibilities "
            "in the job description, using accurate examples."
        )
    suggestions.append(
        "Use clear section headings such as Education, Skills, Projects, and Experience."
    )

    return {
        "match_score": match_score,
        "resume_skills": sorted(resume_skills),
        "job_skills": sorted(job_skills),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions,
    }
