"""Strict role filter: apply ONLY where Kranti is a real fit (research 13.12.2026: scattered applications = 0 interviews).

Fits: SAP Commerce Cloud / Hybris / Spartacus / SAP CX developer or consultant, or Java backend developer roles.
Never: managers, product owners, leads/heads, other shop systems (Shopware, Shopify, Odoo, Magento, Pimcore ...),
pure frontend, non-developer e-commerce jobs.
"""
import re

CORE = re.compile(r"hybris|commerce cloud|sap commerce|sap cx|spartacus|\bcx\b.*sap|sap.*\bcx\b|\bocc\b", re.I)
JAVA = re.compile(r"\bjava\b.*(developer|entwickler|engineer|consultant|berater)|(developer|entwickler|engineer)\b.*\bjava\b"
                  r"|backend.*(developer|entwickler|engineer)", re.I)
NEVER = re.compile(r"manager|product owner|\bpo\b|owner|head of|\blead\b|leiter|teamlead|team lead|director|architect"
                   r"|shopware|shopify|odoo|magento|pimcore|salesforce|wordpress|php|\.net|c#|frontend|front-end"
                   r"|werkstudent|praktik|intern\b|trainee|azubi|ausbildung|mitarbeiter|sachbearbeiter|marketing"
                   r"|business analyst|projektmanager|project manager|allrounder|sales|vertrieb", re.I)
STUDENT = re.compile(r"werkstudent|praktik|intern\b|trainee|azubi|ausbildung|sales|vertrieb", re.I)
DAILY_MAX = 20  # safety cap only; the strict role filter keeps quality. User 13.12.2026: never miss an SAP Commerce,
# remote or English-language job that fits.


def core(title):
    """SAP Commerce / Hybris roles: always applied to, whatever the score."""
    return bool(CORE.search(title or "")) and not STUDENT.search(title or "")


def ok(title):
    t = title or ""
    if core(t):
        return True  # every SAP Commerce job: developer, consultant, senior, lead, architect
    if NEVER.search(t):
        return False
    return bool(CORE.search(t) or JAVA.search(t))


BAD_COMPANY = re.compile(r"^\s*(see posting|linkedin recruiter post|unknown|n/?a|confidential|-+)?\s*$|\(he/him|\(she/her|\(they/them|"
                         r"\[post\]|recruiter post|^\d+ jobs? ", re.I)


def _rejected():
    import json
    from pathlib import Path
    try:
        r = json.loads((Path(__file__).resolve().parent.parent / "data" / "responses.json").read_text(encoding="utf-8"))
    except Exception:
        return set()
    return {v["company"].lower() for v in r.values() if v.get("category") == "rejection" and v.get("company")}


AGGREGATOR = re.compile(r"^\d+ jobs? ", re.I)


def placeholder(name):
    """Company not named in the posting ('see posting', LinkedIn poster name ...): letters must not name any company."""
    return bool(BAD_COMPANY.search((name or "").strip())) and not AGGREGATOR.search((name or "").strip())


def prompt_company(name):
    """What the kit writer sees as the company: the real name, or an instruction not to invent one."""
    return ("the hiring company (its name is NOT given in the posting: never name a company; write 'your company' / "
            "'Ihr Unternehmen' and keep company remarks generic)") if placeholder(name) else name


def company_ok(name):
    """False for aggregator pages and for companies that already rejected her. Unnamed companies are allowed:
    the letter then stays generic (see prompt_company)."""
    name = (name or "").strip()
    if AGGREGATOR.search(name):
        return False
    low = name.lower()
    if placeholder(name):
        return True
    return not any(low == r or (len(r) >= 5 and (r in low or low in r)) for r in _rejected())


WRONG_NAME = re.compile(r"see posting|maify|he/him|she/her|recruiter post", re.I)


def kit_ok(kit):
    """False when a finished kit's texts still name a placeholder or a company that is not the target."""
    import json
    blob = (kit.get("tailoring", {}).get("why_company", "") + json.dumps(kit.get("letters", {}), ensure_ascii=False))
    return not (placeholder(kit.get("job", {}).get("company")) and WRONG_NAME.search(blob))
