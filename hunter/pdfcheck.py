"""Parse-back test: read the finished PDF like an ATS (pdftotext) and make sure the essentials survive (research 13.12.2026)."""
import logging
import re
import shutil
import subprocess

log = logging.getLogger(__name__)
HEADINGS = {"cv_en": ["professional summary", "key skills", "work experience", "education"],
            "cv_de": ["profil", "kenntnisse", "berufserfahrung", "ausbildung"]}


def text(pdf):
    if not shutil.which("pdftotext"):
        return None
    return subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, timeout=60).stdout


def check(pdf, name="Kranti Chavan", lang="en"):
    """Returns a list of problems (empty = fine). Skipped silently when pdftotext is missing."""
    t = text(pdf)
    if t is None:
        return []
    low, bad = t.lower(), []
    if len(t.strip()) < 400:
        bad.append("almost no extractable text (image-only PDF?)")
    if name.lower() not in low:
        bad.append("name not found in text")
    if not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", t):
        bad.append("email not found in text")
    if not re.search(r"\+?\d[\d ()/-]{7,}", t):
        bad.append("phone not found in text")
    if "�" in t or re.search(r"[-]", t):
        bad.append("garbled characters (icon font / bad encoding)")
    if "cv" in str(pdf).lower() or "lebenslauf" in str(pdf).lower():
        for h in HEADINGS["cv_de" if lang == "de" else "cv_en"]:
            if h not in low:
                bad.append(f"heading '{h}' missing")
    for d in re.findall(r"\b\d{1,2}/\d{1,2}/\d{4}\b", t):
        bad.append(f"day/month date '{d}' (use MM/YYYY)")
    for p in bad:
        log.warning("PDF check %s: %s", str(pdf).rsplit("/", 1)[-1], p)
    return bad
