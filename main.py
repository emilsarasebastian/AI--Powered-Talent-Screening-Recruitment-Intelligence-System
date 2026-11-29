"""Automated Resume Screening Tool - command line entry point.

Usage:
    python main.py
    python main.py --resumes resumes --jd data/job_description.txt --skills data/required_skills.txt
"""
import argparse
from pathlib import Path

from src.extractor import load_resumes
from src.report import save_reports, print_summary
from src.scorer import screen_resumes
from src.skills import load_required_skills


def main():
    p = argparse.ArgumentParser(description="Automated Resume Screening Tool")
    p.add_argument("--resumes", default="resumes", help="folder with PDF/DOCX/TXT resumes")
    p.add_argument("--jd", default="data/job_description.txt", help="job description text file")
    p.add_argument("--skills", default="data/required_skills.txt", help="required skills list")
    p.add_argument("--out", default="outputs", help="folder for reports")
    args = p.parse_args()

    print("=" * 70)
    print(" AUTOMATED RESUME SCREENING TOOL")
    print("=" * 70)

    job_text = Path(args.jd).read_text(encoding="utf-8")
    required, must_have = load_required_skills(args.skills)
    print(f"[1/4] Job description loaded ({len(job_text.split())} words)")
    print(f"      Required skills ({len(required)}): {', '.join(required)}")
    print(f"      Must-have: {', '.join(must_have) or '-'}")

    resumes = load_resumes(args.resumes)
    if not resumes:
        raise SystemExit(f"No readable resumes found in '{args.resumes}'. "
                         "Run `python -m src.generate_samples` first.")
    print(f"[2/4] Extracted text from {len(resumes)} resumes")

    df = screen_resumes(resumes, job_text, required, must_have)
    print("[3/4] Scoring and ranking complete\n")
    print_summary(df)

    paths = save_reports(df, args.out)
    print("\n[4/4] Reports saved:")
    for name, path in paths.items():
        print(f"      {name:<12} -> {path}")


if __name__ == "__main__":
    main()
