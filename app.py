"""Optional Streamlit dashboard.  Run with:  streamlit run app.py"""
import tempfile
from pathlib import Path

import streamlit as st

from src.extractor import extract_text
from src.scorer import screen_resumes
from src.skills import load_required_skills

st.set_page_config(page_title="Automated Resume Screening Tool", layout="wide")
st.title("📄 Automated Resume Screening Tool")

default_jd = Path("data/job_description.txt").read_text(encoding="utf-8")
default_skills = Path("data/required_skills.txt").read_text(encoding="utf-8")

with st.sidebar:
    st.header("Job setup")
    jd = st.text_area("Job description", default_jd, height=300)
    skills_txt = st.text_area("Required skills (one per line, * = must-have)", default_skills, height=250)

files = st.file_uploader("Upload resumes (PDF / DOCX / TXT)", type=["pdf", "docx", "txt"],
                         accept_multiple_files=True)

if st.button("Screen resumes", type="primary") and files:
    resumes = {}
    with tempfile.TemporaryDirectory() as tmp:
        for f in files:
            p = Path(tmp) / f.name
            p.write_bytes(f.getbuffer())
            try:
                text = extract_text(p)
                if text.strip():
                    resumes[f.name] = text
            except Exception as e:
                st.warning(f"Could not read {f.name}: {e}")
        skills_file = Path(tmp) / "skills.txt"
        skills_file.write_text(skills_txt, encoding="utf-8")
        required, must = load_required_skills(skills_file)

    if resumes:
        df = screen_resumes(resumes, jd, required, must)
        c1, c2, c3 = st.columns(3)
        c1.metric("Shortlisted", (df.Decision == "Shortlist").sum())
        c2.metric("Review", (df.Decision == "Review").sum())
        c3.metric("Rejected", (df.Decision == "Reject").sum())
        st.dataframe(df, use_container_width=True)
        st.bar_chart(df.set_index("Candidate")["Final Score"])
        st.download_button("Download ranking CSV", df.to_csv(index=False), "ranking_report.csv", "text/csv")
elif not files:
    st.info("Upload one or more resumes, then click **Screen resumes**.")
