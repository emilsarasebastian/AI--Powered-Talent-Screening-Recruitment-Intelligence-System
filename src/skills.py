"""Phase 7 - Skill, experience and education extraction."""
import re
from pathlib import Path

from .config import SKILL_DICTIONARY, EDUCATION_LEVELS


def load_required_skills(path) -> tuple:
    """Read required_skills.txt -> (all_skills, must_have_skills)."""
    skills, must = [], []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip().lower()
        if not line or line.startswith("#"):
            continue
        is_must = line.endswith("*")
        line = line.rstrip("*").strip()
        skills.append(line)
        if is_must:
            must.append(line)
    return skills, must


def _alias_pattern(alias: str) -> re.Pattern:
    # Lookarounds instead of \b so 'c++' and 'node.js' match; 'java' must not match 'javascript'.
    return re.compile(r"(?<![a-z0-9+#])" + re.escape(alias) + r"(?![a-z0-9+#])")


def extract_skills(text: str) -> set:
    """Return the set of canonical skills found in the (lower-cased) text."""
    text = text.lower()
    found = set()
    for skill, aliases in SKILL_DICTIONARY.items():
        if any(_alias_pattern(a).search(text) for a in aliases):
            found.add(skill)
    return found


def extract_experience_years(text: str) -> float:
    """Largest 'N years' / 'N+ years' number mentioned (capped at 30)."""
    nums = re.findall(r"(\d{1,2}(?:\.\d)?)\s*\+?\s*(?:years|yrs|year)", text.lower())
    return min(max((float(n) for n in nums), default=0.0), 30.0)


def extract_education(text: str) -> tuple:
    """Return (label, score 0-100) for the highest degree mentioned."""
    text = text.lower()
    best = ("none", 0)
    for label, (score, keys) in EDUCATION_LEVELS.items():
        if any(_alias_pattern(k).search(text) for k in keys) and score > best[1]:
            best = (label, score)
    return best
