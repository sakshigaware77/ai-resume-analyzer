from analyzer import analyze_resume, find_skills


def test_find_skills():
    text = "I use Python, SQL, and machine learning in projects."
    assert find_skills(text) == ["machine learning", "python", "sql"]


def test_analyze_resume_finds_missing_skills():
    resume = "I have used Python and SQL for data analysis projects."
    job = "We need Python, SQL, and Power BI skills."
    result = analyze_resume(resume, job)

    assert "python" in result["matched_skills"]
    assert "sql" in result["matched_skills"]
    assert "power bi" in result["missing_skills"]


def test_empty_resume_is_rejected():
    try:
        analyze_resume("   ", "Python developer")
    except ValueError:
        return
    assert False, "Expected ValueError for empty resume text"
