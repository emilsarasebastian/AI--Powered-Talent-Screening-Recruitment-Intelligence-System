# Project Guide: Automated Resume Screening Tool

## 1. Project explanation

**Simple explanation.** Imagine 200 people apply for one job. An Automated Resume Screening Tool reads all 200 resumes in seconds, checks which ones contain the skills, experience and education the job asks for, gives each a score, and produces a ranked list. A recruiter then spends time on the top candidates instead of reading everything.

**Problem it solves.** Manual screening is slow (about 6-8 seconds per resume at best, much more in practice), inconsistent (different reviewers, different standards, tired reviewers), and does not scale.

**Why it matters.** Companies cut time-to-hire and cost, apply the same criteria to everyone, and recruiters focus on interviews. It is a core feature of HR Tech products.

**How ATS systems shortlist.** An ATS parses each resume into fields (skills, job titles, years of experience, education), then compares them with the job description: keyword and skill overlap, required qualifications, experience level. Candidates are scored, ranked and filtered; knock-out rules (a missing must-have skill) can auto-reject or flag a candidate.

**Technical explanation.**
1. *Text extraction*: pdfplumber (PDF) and python-docx (DOCX) turn files into raw text.
2. *Cleaning*: lowercase, remove emails/phones/URLs/punctuation/stop-words while keeping `c++`, `node.js`, `scikit-learn`.
3. *Skill extraction*: a dictionary of skills and aliases (`sklearn` = `scikit-learn`) matched with regex lookarounds, so `java` does not match inside `javascript`.
4. *TF-IDF + cosine similarity*: the job description and resumes become vectors (uni- and bi-grams). TF-IDF down-weights words common to all documents; cosine similarity measures the angle between the job vector and each resume vector (1 = identical direction, 0 = nothing shared).
5. *Scoring*: weighted sum of skill match %, TF-IDF similarity, experience and education.
6. *Decision and report*: thresholds give Shortlist / Review / Reject; results are written to CSV and a chart.

**Workflow.**
```
resume upload -> text extraction -> cleaning -> skill extraction -> JD matching
   -> score calculation -> shortlist/reject decision -> report generation
```

## 2. Tech stack options

| | Option A: Easy | Option B: Intermediate (chosen) | Option C: Advanced |
|---|---|---|---|
| Tools | Python, regex, pandas, TXT files only | + pdfplumber, python-docx, scikit-learn TF-IDF, cosine similarity, matplotlib, pytest | + spaCy NER, sentence-transformers (BERT), OCR (Tesseract), FastAPI + Streamlit/React, database |
| Difficulty | Beginner | Intermediate | Advanced |
| Output | Keyword-count score, CSV | Weighted score, ranking, shortlist/review/reject, CSV, chart, optional dashboard | Semantic matching, structured parsing, web app with login and history |

**Best for students: Option B.** It uses exactly the libraries named in the course brief, produces a real working system, is explainable in an interview (every score can be traced), and needs no GPU or paid APIs. Streamlit is the optional extra.

## 3. Architecture

```
 INPUT                          PROCESSING                                   OUTPUT
┌──────────────┐   ┌────────────────────────────────────────────────┐   ┌───────────────────────┐
│ resumes/     │──▶│ extractor.py  PDF/DOCX/TXT -> raw text         │   │ ranking_report.csv    │
│ (PDF/DOCX/   │   │        │                                       │   │ shortlisted_*.csv     │
│  TXT)        │   │        ▼                                       │   │ rejected_*.csv        │
├──────────────┤   │ cleaner.py    lowercase, strip noise, stopwords│──▶│ score_chart.png       │
│ job_         │──▶│        │                                       │   │ terminal summary      │
│ description  │   │        ▼                                       │   └───────────────────────┘
├──────────────┤   │ skills.py     skills, years, education         │
│ required_    │──▶│        │                                       │
│ skills.txt   │   │        ▼                                       │
└──────────────┘   │ scorer.py     TF-IDF cosine + weighted score   │
                   │        │      -> rank -> Shortlist/Review/Reject│
                   │        ▼                                       │
                   │ report.py     write CSVs + chart               │
                   └────────────────────────────────────────────────┘
```

**Data flow.** `main.py` loads the JD and skills, `extractor.load_resumes` returns `{filename: text}`, `scorer.screen_resumes` computes all scores for every resume and returns one ranked DataFrame, and `report.save_reports` splits that DataFrame into files.

## 4. Implementation plan (phase by phase)

| Phase | What to do | Why | Expected output | Common beginner mistake |
|---|---|---|---|---|
| 1 Setup | Install Python 3.9+, create venv, install requirements | Isolated, reproducible environment | `pip list` shows libraries | Installing globally; forgetting to activate venv |
| 2 Folder creation | Create the folder tree from section 5 | GitHub-ready, easy to navigate | Empty structure | Putting everything in one file |
| 3 Sample resumes | Run `python -m src.generate_samples` | No real ATS data available, so use synthetic data | 12 resumes in `resumes/` | Using real people's resumes (privacy) |
| 4 Job description | Write `job_description.txt` and `required_skills.txt` | Defines the target to match | Two text files | Vague JD with no concrete skills |
| 5 Extraction | `extractor.py` | You cannot score what you cannot read | Raw text per resume | Not handling scanned PDFs or empty text |
| 6 Cleaning | `cleaner.py` | Noise lowers similarity accuracy | Clean lowercase text | Stripping `+` and `.` and destroying `C++`/`Node.js` |
| 7 Skill matching | `skills.py` with alias dictionary | Turns free text into comparable skills | Set of skills per resume | Plain `"java" in text` matching `javascript` |
| 8 Scoring | `scorer.py` weighted formula | One comparable number per candidate | Score 0-100 | Weights that do not sum to 1; not explaining the formula |
| 9 Ranking/shortlisting | Sort and apply thresholds | Turns scores into decisions | Ranked table with decisions | Hard-coding thresholds in many places |
| 10 Reports | `report.py` | HR needs files, not terminal text | CSVs and chart in `outputs/` | Not saving outputs or screenshots |
| 11 GitHub upload | See section 10 below | Proof of work | Public repo with README | Committing `venv/`, no README, no screenshots |

## 5. Folder structure explained

| Path | Purpose |
|---|---|
| `resumes/` | Input resumes. Synthetic only. |
| `data/` | Job description and required skills (edit these to screen for another role). |
| `src/` | All logic, one module per pipeline stage. |
| `tests/` | Unit tests that prove the logic works. |
| `outputs/` | Generated CSV reports, chart and terminal log. |
| `images/` | Screenshots used in the README. |
| `docs/` | This guide and extra notes. |
| `README.md` | The first thing recruiters see. |
| `requirements.txt` | Libraries needed. |
| `.gitignore` | Files Git should skip (venv, caches). |
| `main.py` | Run the whole pipeline. |
| `app.py` | Optional Streamlit dashboard. |

## 6. Installation

1. Install Python 3.9+ from python.org (Windows: tick **Add Python to PATH**).
2. Check: `python --version` (Mac may need `python3`).
3. Virtual environment and libraries:

| | Windows | Mac / Linux |
|---|---|---|
| Create | `python -m venv venv` | `python3 -m venv venv` |
| Activate | `venv\Scripts\activate` | `source venv/bin/activate` |
| Install | `pip install -r requirements.txt` | `pip3 install -r requirements.txt` |

Libraries: pandas, numpy, scikit-learn, pdfplumber, pypdf, python-docx, matplotlib, reportlab (sample PDF generation), streamlit (optional).

## 7. Full project code

The complete, tested code is in this repository. Read it in this order:
`src/config.py` -> `src/extractor.py` -> `src/cleaner.py` -> `src/skills.py` -> `src/scorer.py` -> `src/report.py` -> `main.py` -> `app.py`.

## 8. Virtual simulation

This project simulates an HR screening desk without a real ATS:
- **Sample resumes**: `src/generate_samples.py` writes 12 fictional candidates in PDF, DOCX and TXT, from strong matches (Python/Pandas/SQL/ML) through partial matches (data analyst, fresher, Java developer) to irrelevant ones (HR, marketing, frontend). A mix of formats tests the extractors.
- **Job description**: `data/job_description.txt`, a Python Developer (Data & Automation) opening.
- **Required skills**: `data/required_skills.txt`, 12 skills; `*` marks must-haves (python, pandas, sql).
- **Text extraction**: pdfplumber / python-docx / plain read.
- **Matching score**: skill match % (50%), TF-IDF cosine similarity (30%), experience (10%), education (10%).
- **Ranking**: sort by final score.
- **Shortlist decision**: >= 60 and no missing must-have -> Shortlist; 40-60 -> Review; < 40 -> Reject.

**Screenshots to capture** (save in `images/`): (1) terminal after `python main.py`, (2) `ranking_report.csv` opened in Excel, (3) `score_chart.png`, (4) Streamlit dashboard with results, (5) project folder tree in VS Code.
**Outputs to upload**: everything in `outputs/`.
**Experiment to show depth**: change a weight or the JD, rerun, and describe how the ranking changed.

## 9. How to run

```bash
python -m src.generate_samples
python main.py
```
Expected terminal output (abridged):
```
[1/4] Job description loaded (156 words)
[2/4] Extracted text from 12 resumes
[3/4] Scoring and ranking complete
 Rank      Candidate  Skill Match %  TF-IDF Similarity %  Final Score  Decision
    1   Aarav Sharma           91.7                 65.0         82.8 Shortlist
    2    Rohan Mehta           83.3                 30.4         69.8 Shortlist
    3 Priya Kulkarni           66.7                 40.9         64.6 Shortlist
 ...
Summary: Shortlist: 3 | Review: 3 | Reject: 6
```
Generated: `outputs/ranking_report.csv`, `shortlisted_candidates.csv`, `rejected_candidates.csv`, `score_chart.png`.

## 10. GitHub upload steps

```bash
cd Automated-Resume-Screening-Tool
git init
git add .
git commit -m "Add automated resume screening tool"
git branch -M main
# create an empty repo named Automated-Resume-Screening-Tool on github.com, then:
git remote add origin https://github.com/<your-username>/Automated-Resume-Screening-Tool.git
git push -u origin main
```
Then: add a repo description and topics (`python`, `nlp`, `tf-idf`, `hr-tech`, `resume-parser`), pin the repo on your profile, and check that screenshots show in the README.

## 11. Interview preparation

**Q: Explain the project in 30 seconds.** It reads resumes in PDF/DOCX/TXT, extracts skills, experience and education, compares each resume with a job description using skill matching and TF-IDF cosine similarity, and outputs a ranked shortlist as CSV.

**Q: What is TF-IDF?** Term frequency times inverse document frequency. Words frequent in one document but rare across documents get high weight, so distinctive terms like "pandas" matter more than "team".

**Q: What is cosine similarity and why use it?** The cosine of the angle between two vectors. It ignores document length, so a long resume is not unfairly favoured over a short one.

**Q: Why rescale the TF-IDF score by 2.5?** Raw cosine similarity between a JD and a resume is low even for good matches (about 0.1-0.4), so I scaled it to a 0-100 range and capped it at 100. This is a tuning choice that I would validate with labelled data.

**Q: How did you choose the weights?** They are judgement-based starting points: skills matter most for this role. They are in one config file and easy to tune. With real hiring outcomes I would fit them with logistic regression.

**Q: Limitations?** Keyword matching misses unlisted synonyms; experience is regex-based; scanned PDFs need OCR; scores can reflect bias in the JD or dictionary, so a human reviews the "Review" band.

**Q: How would you improve it?** Sentence-transformer embeddings for semantic matching, spaCy NER for names/companies, OCR, date-range experience parsing, evaluation against human labels (precision/recall of the shortlist).

**Q: How did you handle bad input?** Unreadable or empty files are skipped with a warning instead of crashing.

**Q: How did you test it?** pytest unit tests for skill extraction edge cases (`c++`, `javascript` vs `java`), cleaning, ranking order and the must-have rule.

**Q: Ethics / bias?** Only synthetic data. In real use, avoid features that proxy for protected attributes (name, gender, age, photo), keep a human in the loop, and log decisions for audit.
