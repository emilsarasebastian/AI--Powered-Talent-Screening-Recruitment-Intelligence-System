"""Phase 6 - Text cleaning."""
import re

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"(\+?\d[\d\s().-]{8,}\d)")
URL_RE = re.compile(r"(https?://\S+|www\.\S+)")


def clean_text(text: str) -> str:
    """Lowercase, remove contact details/URLs/punctuation/stop-words.

    Characters that matter in tech skills (+ # . -) are kept so that
    'c++', 'node.js' and 'scikit-learn' survive cleaning.
    """
    text = text.lower()
    text = URL_RE.sub(" ", text)
    text = EMAIL_RE.sub(" ", text)
    text = PHONE_RE.sub(" ", text)
    text = re.sub(r"[^a-z0-9+#.\- \n]", " ", text)   # drop odd symbols
    text = re.sub(r"(?<![a-z0-9])[.\-]+|[.\-]+(?![a-z0-9+#])", " ", text)  # trailing/leading dots
    tokens = [t for t in text.split() if t not in ENGLISH_STOP_WORDS and len(t) > 1]
    return " ".join(tokens)


def extract_email(text: str) -> str:
    m = EMAIL_RE.search(text)
    return m.group(0) if m else ""


def extract_name(text: str, fallback: str) -> str:
    """Assume the first non-empty line of a resume is the candidate's name."""
    for line in text.splitlines():
        line = line.strip()
        if line and len(line.split()) <= 4 and "@" not in line:
            return line.title()
        break
    return fallback
