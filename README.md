# Automated Resume Screening Tool

A Python tool that reads resumes (PDF, DOCX, TXT), compares each one with a job description and a list of required skills, then **scores, ranks and shortlists** candidates. It writes CSV reports and a ranking chart, and includes an optional Streamlit dashboard.

> All resumes in `resumes/` are **synthetic**. Names and emails are fictional (`@example.com`). No real personal data is used.

## Why this project
HR teams receive hundreds of resumes per opening. Manual screening is slow and inconsistent. This tool automates the first filter, the same idea ATS (Applicant Tracking Systems) use: match keywords, skills, experience and education against the job requirements.

## Workflow
```
Resume files -> Text extraction -> Cleaning -> Skill extraction
   -> JD matching (skills + TF-IDF cosine similarity) -> Score -> Shortlist / Review / Reject -> CSV + chart
```

## Scoring
`Final Score = 50% skill match + 30% TF-IDF similarity + 10% experience + 10% education`

| Final score | Decision |
|---|---|
| >= 60 and all must-have skills present | **Shortlist** |
| 40 - 59.9, or >= 60 but a must-have skill is missing | **Review** (human check) |
| < 40 | **Reject** |

Weights, thresholds and the skill dictionary live in [`src/config.py`](src/config.py). Must-have skills are marked with `*` in [`data/required_skills.txt`](data/required_skills.txt).

## Tech stack
Python, Pandas, NumPy, scikit-learn (TF-IDF, cosine similarity), pdfplumber / pypdf, python-docx, Regex, Matplotlib, Streamlit (optional).

## Folder structure
```
Automated-Resume-Screening-Tool/
├── resumes/        synthetic sample resumes (PDF, DOCX, TXT)
├── data/           job_description.txt, required_skills.txt
├── src/            extractor, cleaner, skills, scorer, report, generate_samples, config
├── tests/          pytest unit tests
├── outputs/        generated CSV reports, chart, terminal log
├── images/         screenshots for this README
├── docs/           full project guide, interview prep, GitHub steps
├── app.py          optional Streamlit dashboard
├── main.py         command-line entry point
├── requirements.txt
└── .gitignore
```

## Setup
```bash
python -m venv venv
# Windows:    venv\Scripts\activate
# Mac/Linux:  source venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python -m src.generate_samples   # optional: recreate the sample resumes
python main.py                   # screen resumes -> outputs/*.csv
python -m pytest -q              # run tests
streamlit run app.py             # optional dashboard
```

## Sample result (12 synthetic resumes, Python Developer role)
| Rank | Candidate | Skill Match % | Final Score | Decision |
|---|---|---|---|---|
| 1 | Aarav Sharma | 91.7 | 82.8 | Shortlist |
| 2 | Rohan Mehta | 83.3 | 69.8 | Shortlist |
| 3 | Priya Kulkarni | 66.7 | 64.6 | Shortlist |
| 4 | Vikram Singh | 66.7 | 59.3 | Review |
| 5 | Diya Patel | 41.7 | 49.0 | Review |
| 6 | Sneha Iyer | 66.7 | 47.9 | Review |
| 7 | Neha Joshi | 33.3 | 39.3 | Reject |
| ... | ... | ... | ... | ... |
| 12 | Sahil Khan | 0.0 | 18.5 | Reject |

![Ranking chart](images/score_chart.png)

Full output: [`outputs/ranking_report.csv`](outputs/ranking_report.csv), [`outputs/terminal_output.txt`](outputs/terminal_output.txt).

## Limitations
- Skills are found by keyword/alias matching, so a skill phrased in an unlisted way is missed.
- Experience is read from phrases like "4 years"; date ranges and months are not calculated.
- Scanned (image-only) PDFs need OCR, which is not included; such files are skipped with a warning.
- Names are taken from the first line of the resume; unusual layouts can break this.
- Automated scores can carry bias and should support, not replace, human decisions.

## Future improvements
Synonym handling with spaCy, sentence-transformer embeddings instead of TF-IDF, OCR for scanned PDFs, date-range experience parsing, email notifications to shortlisted candidates.
