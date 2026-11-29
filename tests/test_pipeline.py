"""Run with:  python -m pytest -q   (or simply: python tests/test_pipeline.py)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.cleaner import clean_text
from src.scorer import screen_resumes, decide
from src.skills import extract_skills, extract_experience_years, extract_education


def test_skill_extraction_handles_special_names():
    found = extract_skills("Worked with C++, Node.js, scikit-learn and JavaScript")
    assert {"c++", "javascript", "scikit-learn"} <= found
    assert "java" not in found          # 'java' must not match inside 'javascript'


def test_experience_and_education():
    assert extract_experience_years("I have 3+ years of Python and 5 years total") == 5
    assert extract_education("B.Tech in CS")[0] == "bachelor"
    assert extract_education("M.Tech in AI")[0] == "master"


def test_clean_text_removes_contact_info():
    out = clean_text("Email me at a.b@example.com or call +91 98765 43210. Python!")
    assert "example" not in out and "python" in out


def test_ranking_order_and_decisions():
    jd = "Python developer with pandas and sql"
    resumes = {
        "good.txt": "Jane Doe\nPython pandas sql developer 3 years B.Tech",
        "bad.txt": "John Roe\nChef with 10 years cooking experience",
    }
    df = screen_resumes(resumes, jd, ["python", "pandas", "sql"], ["python"])
    assert df.iloc[0]["File"] == "good.txt"
    assert df.iloc[-1]["Decision"] == "Reject"


def test_missing_must_have_blocks_shortlist():
    assert decide(90, ["python"]) == "Review"
    assert decide(90, []) == "Shortlist"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
