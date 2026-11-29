"""Phase 5 - Resume text extraction (PDF, DOCX, TXT)."""
from pathlib import Path

import pdfplumber
from docx import Document

SUPPORTED = {".pdf", ".docx", ".txt"}


def extract_pdf(path: Path) -> str:
    """Read every page of a PDF with pdfplumber; fall back to pypdf if it fails."""
    try:
        with pdfplumber.open(path) as pdf:
            return "\n".join((page.extract_text() or "") for page in pdf.pages)
    except Exception:
        from pypdf import PdfReader
        reader = PdfReader(str(path))
        return "\n".join((page.extract_text() or "") for page in reader.pages)


def extract_docx(path: Path) -> str:
    """Read paragraphs and table cells from a Word file."""
    doc = Document(str(path))
    parts = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        for row in table.rows:
            parts.extend(cell.text for cell in row.cells)
    return "\n".join(parts)


def extract_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def extract_text(path) -> str:
    """Pick the right extractor from the file extension."""
    path = Path(path)
    ext = path.suffix.lower()
    if ext == ".pdf":
        return extract_pdf(path)
    if ext == ".docx":
        return extract_docx(path)
    if ext == ".txt":
        return extract_txt(path)
    raise ValueError(f"Unsupported file type: {ext}")


def load_resumes(folder) -> dict:
    """Return {filename: raw_text} for every supported file in `folder`.

    Unreadable files are reported and skipped so one bad file never stops the run.
    """
    resumes = {}
    for file in sorted(Path(folder).iterdir()):
        if file.suffix.lower() not in SUPPORTED:
            continue
        try:
            text = extract_text(file)
        except Exception as err:
            print(f"[WARN] Could not read {file.name}: {err}")
            continue
        if not text.strip():
            print(f"[WARN] {file.name} has no extractable text (scanned image PDF?) - skipped")
            continue
        resumes[file.name] = text
    return resumes
