"""Central settings: skill dictionary, score weights and decision thresholds."""

# Canonical skill -> list of aliases found in resumes.
SKILL_DICTIONARY = {
    "python": ["python", "python3"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "sql": ["sql", "mysql", "postgresql", "postgres", "sqlite"],
    "git": ["git", "github", "gitlab"],
    "scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "machine learning": ["machine learning", "ml"],
    "nlp": ["nlp", "natural language processing"],
    "deep learning": ["deep learning", "tensorflow", "pytorch", "keras"],
    "flask": ["flask"],
    "fastapi": ["fastapi"],
    "django": ["django"],
    "rest api": ["rest api", "rest apis", "restful", "rest"],
    "regex": ["regex", "regular expressions"],
    "streamlit": ["streamlit"],
    "excel": ["excel", "ms excel"],
    "power bi": ["power bi", "powerbi"],
    "tableau": ["tableau"],
    "data analysis": ["data analysis", "data analytics", "data analyst"],
    "matplotlib": ["matplotlib", "seaborn"],
    "java": ["java"],
    "javascript": ["javascript", "js", "node.js", "nodejs"],
    "html/css": ["html", "css"],
    "c++": ["c++"],
    "docker": ["docker"],
    "aws": ["aws", "amazon web services"],
    "linux": ["linux", "bash"],
    "agile": ["agile", "scrum"],
    "web scraping": ["web scraping", "beautifulsoup", "selenium", "scrapy"],
}

# Final score = weighted sum of four components (each 0-100). Weights sum to 1.
WEIGHTS = {
    "skill_match": 0.50,   # % of required skills found in the resume
    "tfidf_similarity": 0.30,  # cosine similarity between resume and JD text
    "experience": 0.10,
    "education": 0.10,
}

# Decision thresholds on the final score (0-100).
SHORTLIST_THRESHOLD = 60
REVIEW_THRESHOLD = 40   # between REVIEW and SHORTLIST -> "Review"; below -> "Reject"

# Education levels, higher = better (matched against resume text).
EDUCATION_LEVELS = {
    "phd": (100, ["phd", "ph.d", "doctorate"]),
    "master": (90, ["master", "m.tech", "mtech", "m.sc", "msc", "mca", "mba", "m.s."]),
    "bachelor": (75, ["bachelor", "b.tech", "btech", "b.e.", "b.sc", "bsc", "bca", "b.s."]),
    "diploma": (50, ["diploma"]),
}
