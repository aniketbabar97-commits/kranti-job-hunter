"""One email (CV attached) to each specialist IT/SAP recruiter, once.

Research 13.12.2026: in the SAP Commerce niche most hires go through specialist recruiters and contract projects;
a recruiter submits her CV to the client, so no company form or CAPTCHA is involved.
Addresses: only ones published on the agency's own website (imprint / careers page). Sent once each (data/recruiters.json).
"""
import json
import logging
import re
import smtplib
from datetime import date
from pathlib import Path

import yaml

from . import outreach, send_kits

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "data" / "recruiters.json"
log = logging.getLogger(__name__)
RECRUITERS = {  # name: published address (source page in the comment)
    "Naxcon": "info@naxcon.com",                       # naxcon.de/impressum (SAP recruiter)
    "Hirschtec": "info@hirschtec.eu",                  # hirschtec.eu/impressum (SAP personnel consultancy)
    "Etengo": "Bewerbung@etengo.de",                   # etengo.de/karriere
    "GULP (Randstad)": "info@gulp.de",                 # gulp.de/impressum (IT contract projects)
    "Westhouse Group": "contact@westhouse-group.com",  # westhouse-group.com/de/impressum
    "Darwin Recruitment": "info@darwinrecruitment.com",  # darwinrecruitment.com/de/impressum
    "Harvey Nash": "info@harveynash.de",               # harveynash.de/impressum
    "Michael Page": "kontakt@michaelpage.de",          # michaelpage.de/impressum
    "Akkodis": "kontakt@akkodis.com",                  # akkodis.com/de-de/impressum
    "Hays": "info@hays.de",                            # hays.de/impressum
    "Dürenhoff": "meinebewerbung@duerenhoff.de",        # duerenhoff.de SAP job page (English-speaking SAP Commerce in-house role, Mannheim); contact Finn Stumpp
}
SUBJECT = "SAP Commerce Cloud (Hybris) Developer – ab sofort verfügbar, Karlsruhe – Kranti Chavan"
BODY = """Sehr geehrte Damen und Herren,

ich suche eine Festanstellung oder ein Projekt als SAP Commerce Cloud (Hybris) Developer und freue mich, wenn Sie mich für passende Positionen bei Ihren Kunden berücksichtigen.

Kurz zu mir:
- 6+ Jahre SAP Commerce Cloud (Hybris 2105/2211), Java, Spring, OCC REST APIs
- Rockwell Automation: OCC-APIs für Headless-Storefronts, PIM-zu-Hybris-Datenpipelines (Profisee, Hotfolders, DataHub), Integrationen mit SAP ERP und MDM
- Shell: Entwicklung und Support auf SAP Commerce Cloud, CCv2-Deployments
- SAP Certified Commerce Cloud Developer
- Wohnort Karlsruhe, gültige Arbeitserlaubnis, ab sofort verfügbar
- Remote, hybrid oder vor Ort; Deutsch B1, Englisch fließend
- Gehaltsvorstellung: ca. 60.000 € brutto/Jahr

Meinen Lebenslauf finden Sie im Anhang. Ich freue mich über einen kurzen Anruf.

(English: SAP Commerce Cloud developer, 6+ years, Karlsruhe, valid work permit, available immediately – happy to talk in English.)

Mit freundlichen Grüßen
Kranti Chavan"""


def _kit():
    """Newest SAP Commerce kit: its CV is the best-tailored SAP Commerce CV."""
    for k in sorted(send_kits.kits(days=60), key=lambda k: k.get("created", ""), reverse=True):
        if re.search(r"hybris|commerce cloud|sap commerce", k["job"].get("title", ""), re.I):
            return k
    raise SystemExit("no SAP Commerce kit found")


def run():
    user, pw = outreach.credentials()
    if not outreach.ready():
        raise SystemExit("Gmail login or CANDIDATE_* secrets missing")
    sent = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
    todo = {n: a for n, a in RECRUITERS.items() if a.lower() not in {v["to"].lower() for v in sent.values()}}
    if not todo:
        return
    master = yaml.safe_load((ROOT / "profile" / "master.yaml").read_text(encoding="utf-8"))
    kit = _kit()
    j = dict(kit["job"])
    kit["slug"] = "recruiters-sap-commerce"
    j["attachments"] = send_kits.build(kit, master)
    files = [f for f in (outreach._files(j, "de") or []) if f[0] == "cv"]
    if not files:
        raise SystemExit("CV PDF missing")
    j["email_subject"], j["email_body"] = SUBJECT, BODY
    for name, to in todo.items():
        msg = outreach.build_message(j, to, "de", kit["letters"].get("de") or kit["letters"].get("en"), files, user)
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                smtp.login(user, pw)
                smtp.send_message(msg)
        except Exception as ex:
            log.warning("recruiter %s not sent: %s", name, ex)
            continue
        sent[name] = {"to": to, "date": date.today().isoformat(), "message_id": msg["Message-ID"]}
        log.info("recruiter email sent: %s <%s>", name, to)
    LEDGER.write_text(json.dumps(sent, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    run()
