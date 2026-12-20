
import streamlit as st
from analyzer import analyze_resume, extract_text_from_pdf

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
)

st.title("📄 AI Resume Analyzer")
st.write(
    "Upload a PDF resume and compare it with a job description. "
    "Get a text-similarity score, skill matches, and practical suggestions."
)

with st.sidebar:
    st.header("About this project")
    st.write("A beginner-friendly Python project using Streamlit and scikit-learn.")
    st.caption(
        "The score is an automated text-similarity estimate, not a hiring decision "
        "or a guarantee of job suitability."
    )

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_description = st.text_area(
    "Paste the job description",
    height=220,
    placeholder="Paste the responsibilities, required skills, and qualifications here...",
)

if st.button("Analyze resume", type="primary", use_container_width=True):
    if uploaded_file is None:
        st.error("Please upload a PDF resume first.")
    elif not job_description.strip():
        st.error("Please paste a job description first.")
    else:
        with st.spinner("Reading and analyzing your resume..."):
            try:
                resume_text = extract_text_from_pdf(uploaded_file)
                if not resume_text.strip():
                    st.error(
                        "No selectable text was found in this PDF. "
                        "It may be a scanned image. Try a text-based PDF."
                    )
                else:
                    result = analyze_resume(resume_text, job_description)

                    st.subheader("Analysis results")
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Text similarity", f"{result['match_score']}%")
                    col2.metric("Matched skills", len(result["matched_skills"]))
                    col3.metric("Skills to develop", len(result["missing_skills"]))

                    st.progress(result["match_score"] / 100)

                    left, right = st.columns(2)
                    with left:
                        st.markdown("#### ✅ Skills found in both")
                        if result["matched_skills"]:
                            for skill in result["matched_skills"]:
                                st.write(f"• {skill}")
                        else:
                            st.info("No skills from the current skill list were matched.")

                    with right:
                        st.markdown("#### 📌 Skills in the job description but not found")
                        if result["missing_skills"]:
                            for skill in result["missing_skills"]:
                                st.write(f"• {skill}")
                        else:
                            st.success("All detected job-description skills were found.")

                    st.markdown("#### 💡 Suggestions")
                    for suggestion in result["suggestions"]:
                        st.write(f"• {suggestion}")

                    with st.expander("View extracted resume text"):
                        st.text(resume_text)

                    st.caption(
                        "Tip: Only include skills and experience you genuinely have. "
                        "This tool does not verify the truth of resume claims."
                    )
            except Exception as exc:
                st.error(f"Something went wrong while analyzing the PDF: {exc}")

st.divider()
st.caption("Built with Python • Streamlit • scikit-learn • pypdf")
