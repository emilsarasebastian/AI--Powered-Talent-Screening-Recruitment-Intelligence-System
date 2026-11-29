"""Phases 8-9 - Scoring, ranking and shortlist decision."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .cleaner import clean_text, extract_email, extract_name
from .config import WEIGHTS, SHORTLIST_THRESHOLD, REVIEW_THRESHOLD
from .skills import extract_skills, extract_experience_years, extract_education


def tfidf_scores(job_text: str, resume_texts: list) -> list:
    """Cosine similarity (0-1) between the job description and each resume."""
    docs = [clean_text(job_text)] + [clean_text(t) for t in resume_texts]
    vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
    matrix = vec.fit_transform(docs)
    return cosine_similarity(matrix[0:1], matrix[1:]).flatten().tolist()


def required_years_from_jd(job_text: str, default: float = 1.0) -> float:
    return extract_experience_years(job_text) or default


def decide(score: float, missing_must: list) -> str:
    """Shortlist / Review / Reject. A missing must-have caps the result at Review."""
    if score >= SHORTLIST_THRESHOLD and not missing_must:
        return "Shortlist"
    if score >= REVIEW_THRESHOLD:
        return "Review"
    return "Reject"


def screen_resumes(resumes: dict, job_text: str, required: list, must_have: list) -> pd.DataFrame:
    """Score every resume against the job and return a ranked DataFrame."""
    names = list(resumes)
    sims = tfidf_scores(job_text, [resumes[n] for n in names])
    need_years = required_years_from_jd(job_text)

    rows = []
    for fname, sim in zip(names, sims):
        raw = resumes[fname]
        found = extract_skills(clean_text(raw))
        matched = [s for s in required if s in found]
        missing = [s for s in required if s not in found]
        missing_must = [s for s in must_have if s not in found]

        skill_pct = 100 * len(matched) / len(required) if required else 0
        sim_pct = min(sim * 100 * 2.5, 100)      # raw cosine is low (~0.1-0.4); rescale to 0-100
        years = extract_experience_years(raw)
        exp_pct = min(years / need_years, 1.0) * 100 if need_years else 100
        edu_label, edu_pct = extract_education(raw)

        final = (WEIGHTS["skill_match"] * skill_pct
                 + WEIGHTS["tfidf_similarity"] * sim_pct
                 + WEIGHTS["experience"] * exp_pct
                 + WEIGHTS["education"] * edu_pct)

        rows.append({
            "Candidate": extract_name(raw, fname.rsplit(".", 1)[0]),
            "File": fname,
            "Email": extract_email(raw),
            "Skill Match %": round(skill_pct, 1),
            "TF-IDF Similarity %": round(sim_pct, 1),
            "Experience (yrs)": years,
            "Education": edu_label,
            "Final Score": round(final, 1),
            "Matched Skills": ", ".join(matched),
            "Missing Skills": ", ".join(missing),
            "Missing Must-Haves": ", ".join(missing_must),
            "Decision": decide(final, missing_must),
        })

    df = pd.DataFrame(rows).sort_values("Final Score", ascending=False).reset_index(drop=True)
    df.insert(0, "Rank", df.index + 1)
    return df
