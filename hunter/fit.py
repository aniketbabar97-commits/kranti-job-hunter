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
DAILY_MAX = 3  # ~15 a week: few, carefully tailored applications beat mass applying


def ok(title):
    t = title or ""
    if NEVER.search(t):
        return False
    return bool(CORE.search(t) or JAVA.search(t))
