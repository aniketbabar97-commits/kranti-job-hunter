"""Application kits for strong jobs: tailored ATS-friendly CV + cover letter(s) as PDF, copy-paste answers for
application forms, LinkedIn note and email draft.

Nothing is sent or submitted automatically. PDFs contain phone/email/photo, so they are written to the git-ignored
out/ folder and attached to the (private) digest email — never committed to the public repository.
"""
import json
import logging
import os
import re
import time
from datetime import date
from pathlib import Path

import requests
import yaml

from . import documents, score

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "applications"          # kit notes (no personal contact data) — committed
OUT = ROOT / "out"                   # PDFs with contact data/photo — git-ignored, emailed
MIN_SCORE = 60   # we apply; rejecting is the hiring team's job
MAX_PER_RUN = 40  # never miss a fitting job
log = logging.getLogger(__name__)

# Technologies worth flagging if a letter mentions them but her CV doesn't.
TECH = ["Kafka", "Kotlin", "TypeScript", "React", "Angular", "Vue", "Node.js", "Python", "Golang", "AWS", "Azure", "GCP",
        "Terraform", "GraphQL", "MongoDB", "PostgreSQL", "Elasticsearch", "Spryker", "Salesforce", "SFCC",
        "commercetools", "Magento", "Shopware", "Intershop", "Spartacus", "Composable Storefront", "Next.js", "PHP",
        "Kubernetes", "Docker", "Hybris", "S/4HANA", "SAP CPI", "Integration Suite", "BTP", "Akeneo", "Salsify"]

PROMPT = """You write job applications that win interviews. A CV and cover letter are SALES documents: their only job
is to make the recruiter think "we must talk to her". Lead with her strongest, most relevant proof; be confident,
concrete and specific to this company. NEVER mention weaknesses, missing skills, language level, "keen to learn",
"not yet", "no experience with" — screening is the recruiter's job, not ours. Where the job wants something she lacks,
say nothing about it; instead stress the closest real strength she has (e.g. Java/Spring/API depth, hands-on work across
SAP Commerce 2105 and 2211, PIM/ERP/MDM integration) without claiming the missing skill.
For business-analyst, consultant, product-owner or project roles, frame her real work in techno-functional language:
analysing integration problems with business and technical teams, designing data flows between PIM/ERP/MDM and the
shop, planning API migrations, supporting the business in production, working with international stakeholders.
Mirror the posting's keywords everywhere they truthfully fit (ATS and AI screening must score her high).
Keyword gaps: for every important posting keyword she lacks, find her nearest REAL experience and describe it in the
posting's wording (e.g. "API integration" for her OCC/REST work, "data migration" for her PIM/ERP pipelines) — never
claim the missing tool itself.
TRUTH RULES (never break — selling is not inventing):
- Use ONLY facts from her master CV below. Never invent employers, numbers, projects, tools or certificates.
- Keep her own verbs ("developed", "configured", "executed", "led database query refactoring" ...). Do not upgrade.
  Example: she EXECUTED CI/CD deployment cycles on CCv2 — never write that she set up / built / introduced CI/CD pipelines.
- Never claim a skill, tool or role she does not have in the master CV.
- She left Rockwell Automation on 11.12.2026 (last working day) and lives in Karlsruhe, Germany. She is AVAILABLE IMMEDIATELY; no notice period.
- STYLE (German recruiters reject text that reads as AI-written): plain, concrete, short sentences. No buzzwords
  ("passionate", "dynamic", "leverage", "seamless", "robust", "spearheaded", "begeistert", "leidenschaftlich",
  "gewinnbringend", "maßgeblich"), no flattery of the company, no superlatives. Name ONE real project detail per letter
  (Rockwell: OCC REST APIs, PIM-to-Hybris pipelines with Profisee/Hotfolders/DataHub; Shell: SAP Commerce 2105).
  Whole letter max 220 words. German letters: simple, correct German a B1-B2 speaker could write; no fancy phrases.
- Do not mention her German level in letters or messages (it is on the CV). Never claim more than B1 anywhere.
- German letters: salutation "Sehr geehrte Damen und Herren," unless the posting names a contact person
  ("Sehr geehrte Frau <Nachname>," / "Sehr geehrter Herr <Nachname>," — surname only). English letters: "Dear Hiring Team,"
  unless a person is named ("Dear Ms <Surname>,"). The "closing" field must NOT contain a sign-off or her name.

MASTER CV (YAML):
{master}
{metrics}
JOB:
Title: {title}
Company: {company}
Location: {location}
Posting language: {lang}
Posting text: {description}

Return ONLY a JSON object:
{{
 "headline": "CV headline, max 110 chars, mirror the job title words where truthful",
 "summary": "CV summary 60-90 words, mirror the job's keywords that she truly has (ATS), only master-CV facts",
 "skills": {{"<label from master>": ["items copied EXACTLY from that master list, most relevant first"], ...}}  (order the labels by relevance; keep 5-7 labels),
 "bullet_order": {{"rockwell": [indexes 0-5 most relevant first], "shell": [0-5], "cognizant": [0-3]}},
 "keywords_matched": ["job keywords her CV truly covers"],
 "keywords_missing": ["important job keywords she does NOT have"],
 "cover_en": {{"subject": "Application: <exact job title>", "salutation": "Dear Hiring Team, (or named person from posting)",
   "hook": "2-3 sentences: why this company/role specifically + 5+ years SAP Commerce at Rockwell Automation and Shell",
   "bullets": [{{"label": "short bold label", "text": "1-2 sentences mapping her real experience to a job requirement"}} x4],
   "gap": "",
   "logistics": "Karlsruhe, valid work permit, available immediately, invitation to talk",
   "closing": ""}},
 "cover_de": {de_rule},
 "why_company": "answer for 'Why do you want to work for us?' in English, 300-500 characters, specific to this company",
 "motivation_short": "max 300 characters motivation statement",
 "linkedin_message": "max 280 characters to recruiter/team lead",
 "offer": "2 sentences, English: the concrete value she brings to THIS company in her first months (only master-CV facts, e.g. CCv2 upgrades, OCC/Spartacus integration, PIM/ERP interfaces, production support)",
 "insight": "1-2 sentences, English: one specific observation about this company's commerce platform, product or project from the posting text, plus how she would help with it. Never invent facts about the company; if the posting gives nothing specific, return an empty string",
 "email_subject": "subject for an email application",
 "email_body": "70-110 words in the posting language: who she is (1 sentence), why this company (specific), what she offers, the insight if any, says CV and cover letter are attached. Short, no essay"
}}"""


def metrics_block():
    """Real numbers supplied by Kranti (profile/metrics.yaml): the strongest thing a hiring manager looks for."""
    f = ROOT / "profile" / "metrics.yaml"
    if not f.exists():
        return ""
    data = {k: v for k, v in (yaml.safe_load(f.read_text(encoding="utf-8")) or {}).items() if v}
    if not data:
        return ""
    return ("\nVERIFIED METRICS supplied by Kranti (true facts: weave the relevant ones into bullets and summary, "
            "exactly as given, never round up or extend):\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False))


def _call(prompt):
    providers = (("gemini", score._gemini, "GEMINI_API_KEY"),
                 ("groq", lambda p: score._groq(p, json_object=True), "GROQ_API_KEY"),
                 ("groq-plain", score._groq, "GROQ_API_KEY"))  # JSON mode can 400 on malformed output
    for name, fn, key in providers:
        if not os.getenv(key):
            continue
        for attempt in range(3):
            try:
                m = re.search(r"\{.*\}", fn(prompt) or "", re.S)
                data = json.loads(m.group(0)) if m else None
                if data and data.get("cover_en", {}).get("hook"):
                    return data
                log.warning("kit via %s: unusable answer (attempt %d)", name, attempt + 1)
            except requests.HTTPError as ex:
                code = ex.response.status_code if ex.response is not None else 0
                log.warning("kit via %s failed: %s", name, ex)
                if code not in (429, 500, 502, 503):
                    break
                time.sleep(30 * (attempt + 1))
            except Exception as ex:
                log.warning("kit via %s failed: %s", name, ex)
    return None


CRITIC = """You are a strict German hiring manager for SAP Commerce Cloud teams AND an ATS keyword screener.
Below is a DRAFT application (JSON) for the job. Score it 1-10 for: keyword match with the posting, concrete
evidence (real projects, real tools), relevance of the first sentence, plain human tone (no AI buzzwords, no flattery),
length, correct {lang}. Self-check every sentence: could it appear unchanged in a letter to ANY other company? If yes,
rewrite it with a concrete project, tool or number from the master CV. Never open with "I am writing to" / "Hiermit bewerbe ich
mich"; start with the strongest match to the posting. No em dashes. Then REWRITE it so it would score 9-10: mirror the posting's exact keywords she truly has,
open with the strongest match to the posting's main requirement, one concrete project detail per bullet, cut filler.
TRUTH RULES stay absolute: use ONLY facts in the master CV; never add tools, numbers, employers or certificates;
keep her own verbs; she is available immediately, lives in Karlsruhe, valid work permit; never mention her German level.
Return the SAME JSON structure with every key kept, plus "review_score" (your score of the FINAL version) and
"review_notes" (max 3 short points you fixed). JSON only.

MASTER CV (YAML):
{master}
{metrics}
JOB: {title} at {company} ({location})
POSTING:
{description}

DRAFT:
{draft}"""


def critique(t, job, master):
    """Ask the model to review the draft like a hiring manager and return an improved version (truth-checked again)."""
    from . import ats
    score, miss = ats.check(job.get("description"), t)
    log.info("ats %s: %s%% missing %s", job["title"][:40], score, miss)
    hint = (f"\nATS CHECK: the draft covers only {score}% of the posting's hard keywords. Missing words: {', '.join(miss)}. "
            "Add each one ONLY where she truly has the skill (master CV); otherwise leave it out.\n") if miss else ""
    try:
        better = _call(CRITIC.format(
            lang="German" if job.get("lang") == "de" else "English",
            master=yaml.safe_dump(master, allow_unicode=True, sort_keys=False), metrics=metrics_block(), title=job["title"],
            company=__import__("hunter.fit", fromlist=["x"]).prompt_company(job["company"]), location=job.get("location", ""), description=(job.get("description") or "")[:3000],
            draft=json.dumps(t, ensure_ascii=False) + hint))
        if better and all(k in better for k in ("headline", "summary", "cover_en")):
            log.info("critic %s: %s/10 %s", job["title"][:40], better.get("review_score"), better.get("review_notes"))
            better = validate(master, _normalize(better))
            better["ats_score"] = ats.check(job.get("description"), better)[0]
            return better
    except Exception as ex:
        log.warning("critic skipped for %s: %s", job.get("title"), ex)
    return t


def _slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:45]


HYPHENS = str.maketrans({"\u2011": "-", "\u2010": "-", "\u2012": "-", "\u00ad": "", "\u00a0": " "})


def _normalize(obj):
    """ATS keyword matching breaks on non-breaking/soft hyphens ("E‑Commerce" != "E-Commerce")."""
    if isinstance(obj, str):
        return obj.translate(HYPHENS)
    if isinstance(obj, list):
        return [_normalize(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _normalize(v) for k, v in obj.items()}
    return obj


LOGISTICS = {
    "en": "I live in Karlsruhe and hold a valid German residence and work permit. I am available to start "
          "immediately. I would welcome the opportunity to discuss the role with you.",
    "de": "Ich lebe in Karlsruhe und habe eine gültige Aufenthalts- und Arbeitserlaubnis für Deutschland. Ich bin ab sofort "
          "verfügbar. Über ein persönliches Gespräch "
          "freue ich mich sehr.",
}


SIGN_OFF = re.compile(r"(?i)(mit freundlichen gr|kind regards|best regards|sincerely|viele gr)")


def _salutation(text, lang):
    """'Sehr geehrte Frau Annika Jürs,' -> 'Sehr geehrte Frau Jürs,' (German letters use the surname only)."""
    m = re.match(r"^(Sehr geehrte Frau|Sehr geehrter Herr|Dear Ms\.?|Dear Mr\.?|Dear Mrs\.?)\s+(.+?),?\s*$", text.strip())
    if m:
        parts = m.group(2).split()
        titles = [w for w in parts[:-1] if w.rstrip(".").lower() in ("dr", "prof")]
        return f"{m.group(1)} {' '.join(titles + [parts[-1]])},"
    return text.strip()


def complete_letter(cl, lang, job):
    """Return a letter with all parts, or None if the AI answer is too incomplete to use."""
    if not isinstance(cl, dict) or not cl.get("hook") or len(cl.get("bullets") or []) < 2:
        return None
    bullets = [b for b in cl["bullets"] if isinstance(b, dict) and b.get("label") and b.get("text")]
    if len(bullets) < 2:
        return None
    return {"subject": cl.get("subject") or (f"Bewerbung als {job['title']}" if lang == "de" else f"Application: {job['title']}"),
            "salutation": _salutation(cl.get("salutation") or ("Sehr geehrte Damen und Herren," if lang == "de" else "Dear Hiring Team,"), lang),
            "hook": cl["hook"], "bullets": bullets[:4], "gap": "",  # never volunteer weaknesses
            "logistics": cl.get("logistics") or LOGISTICS[lang],
            "closing": "" if SIGN_OFF.search(cl.get("closing", "")) else cl.get("closing", "")}


def validate(master, t):
    """Enforce 'select and reorder only': drop skills/bullets that are not in the master CV."""
    allowed = {label: {s.lower(): s for s in items} for label, items in master["skills"].items()}
    skills = {}
    for label, items in (t.get("skills") or {}).items():
        if label in allowed:
            kept = [allowed[label][i.lower()] for i in items if isinstance(i, str) and i.lower() in allowed[label]]
            if kept:  # the tailored selection only: a focused skills block reads better than a keyword dump
                skills[label] = kept
    if len(skills) < 4:  # too little chosen: fall back to the full master list
        skills = dict(master["skills"])
    t["skills"] = skills
    order = {}
    for job in master["jobs"]:
        n = len(job["bullets"])
        given = [i for i in (t.get("bullet_order") or {}).get(job["key"], []) if isinstance(i, int) and 0 <= i < n]
        seen = list(dict.fromkeys(given))
        order[job["key"]] = seen + [i for i in range(n) if i not in seen]
    t["bullet_order"] = order
    return t


def unverified_tech(master, texts):
    """Technologies mentioned in generated texts that the master CV doesn't contain — for manual review."""
    cv = yaml.safe_dump(master).lower()
    blob = " ".join(texts)
    return [t.strip() for t in TECH if t.strip().lower() in blob.lower() and t.strip().lower() not in cv]


WEAK = re.compile(r"[^.!?]*\b(keen to learn|eager to learn|not yet|no experience|limited experience|lack|"
                  r"although I have not|noch keine|keine Erfahrung|wenig Erfahrung|bisher nicht)\b[^.!?]*[.!?]\s*", re.I)


BUZZ = re.compile(r"excited to apply|with great enthusiasm|mit großer begeisterung|robust|seamless|passionate|leverag\w+|spearhead\w*|"
                  r"dynamic team|begeistert|leidenschaftlich|gewinnbringend|maßgeblich|ideal(e|er|es)? (kandidat|fit)|perfect fit|"
                  # more clichés that read as machine-written (from GitHub resume/cover-letter guides: ResumeSkills, career-ops)
                  r"holistic|orchestrat\w+|stakeholder alignment|data-driven|actionable insights|move the needle|north star|"
                  r"unique opportunity|strong track record|i am pleased to|i am writing to|i am thrilled|i am excited|"
                  r"hiermit bewerbe ich mich|mit großem interesse habe ich|ich freue mich sehr|einzigartige gelegenheit", re.I)


NUMCLAIM = re.compile(r"\b\d+(?:[.,]\d+)?\s?(?:%|prozent|percent|x\b|-fach|times|mal\b|million\w*|mio\b|k\b|users|nutzer|kunden|customers|"
                      r"shops|länder|countries|produkte|products|ms\b|sekunden|seconds)", re.I)


def review(master, cl):
    """Second check before rendering: drop sentences naming tech the master CV lacks, or volunteering weaknesses."""
    cv = yaml.safe_dump(master).lower()

    def clean(text):
        text = WEAK.sub("", text or "").replace(" \u2014 ", ", ").replace("\u2014", ", ")  # em dashes read as AI-written
        for bad in [m.group(0) for m in BUZZ.finditer(text)]:  # AI-sounding filler: cut the whole sentence
            text = re.sub(r"[^.!?]*" + re.escape(bad) + r"[^.!?]*[.!?]\s*", "", text, flags=re.I)
        mt = Path(__file__).resolve().parent.parent / "profile" / "metrics.yaml"
        facts = cv + (mt.read_text(encoding="utf-8").lower() if mt.exists() else "")
        for m in NUMCLAIM.finditer(text):  # a percentage / multiplier / big number she never gave us: cut the sentence
            if m.group(0).lower().replace(" ", "") not in facts.replace(" ", ""):
                text = re.sub(r"[^.!?]*" + re.escape(m.group(0)) + r"[^.!?]*[.!?]\s*", "", text, flags=re.I)
        for claim in ("workshop", "workshops"):  # claims she never made in her CV
            if claim not in cv and claim in text.lower():
                text = re.sub(r"[^.!?]*" + claim + r"[^.!?]*[.!?]\s*", "", text, flags=re.I)
        for tech in unverified_tech(master, [text]):
            text = re.sub(r"[^.!?]*\b" + re.escape(tech) + r"\b[^.!?]*[.!?]\s*", "", text, flags=re.I)
        return text.strip()
    cl["hook"] = clean(cl.get("hook")) or cl.get("hook", "")
    cl["bullets"] = [b for b in ({**b, "text": clean(b.get("text"))} for b in cl.get("bullets", [])) if b["text"]] \
        or cl.get("bullets", [])
    return cl


def _cover_text(cl):
    """Claims of experience — the honest 'gap' paragraph (missing skills) is deliberately excluded."""
    return " ".join([cl.get("hook", ""), cl.get("logistics", "")]
                    + [b.get("text", "") for b in cl.get("bullets", [])])


def render_note(job, t, files, flags):
    lines = [f"# Application kit — {job['title']}", "",
             f"**{job['company']}** · {job['location'] or 'location n/a'} · score {job['score']} · "
             f"[open the job posting]({job['url']})", "",
             "> The tailored **CV and cover letter PDFs are attached to the digest email** (they contain your phone/photo, "
             "so they are not stored in this public repository). Read them once before sending.", ""]
    if flags:
        lines += [f"> ⚠️ **Check before sending:** the letter mentions {', '.join(flags)}, which is not in your CV. "
                  "Make sure it is phrased as *willing to learn*, not as experience.", ""]
    lines += ["## ATS keyword match", "",
              f"- ✅ Covered: {', '.join(t.get('keywords_matched', [])) or '—'}",
              f"- ⚠️ Missing (don't claim; mention willingness to learn): {', '.join(t.get('keywords_missing', [])) or '—'}", "",
              "## Copy-paste answers for the application form", "",
              "| Field | Answer |", "|---|---|",
              "| First name / Last name | Kranti / Chavan |",
              "| City / Country | Karlsruhe, Germany |",
              "| Phone / Email | see the standard answers block in the digest email |",
              "| LinkedIn | https://linkedin.com/in/kranti-chavan-84a155191 |",
              "| Work permit for Germany | Yes — valid residence & work permit, no sponsorship required |",
              "| Earliest start date | Immediately (left Rockwell on 11.12.2026) |",
              "| Notice period | None (available immediately) |",
              "| Years of experience | 5+ years (SAP Commerce Cloud / Hybris since 2020) |",
              "| Languages | English C2, German B1 (improving), Hindi & Marathi native |",
              "| Willing to relocate / work mode | Remote, hybrid or on-site anywhere in Germany |",
              f"| Salary expectation | {salary_answer(job)} |",
              f"| How did you hear about us? | {job['source'].replace(' careers', ' careers page')} |", "",
              "**Why do you want to work for us?**", "", "```", t.get("why_company", "").strip(), "```", "",
              "**Short motivation**", "", "```", t.get("motivation_short", "").strip(), "```", "",
              "## LinkedIn message to the recruiter / team lead", "", "```", t.get("linkedin_message", "").strip(), "```"]
    if job.get("contact"):
        lines += ["", f"## Email application → {job['contact']}", "",
                  f"**Subject:** {t.get('email_subject', '').strip()}", "", "```", t.get("email_body", "").strip(), "```"]
    lines += ["", "## Files in the email", ""] + [f"- {Path(f).name}" for f in files]
    return "\n".join(lines) + "\n"


TARGET_SALARY = 60000


def salary_answer(job, target=TARGET_SALARY):
    """Her target (60k) unless the posting gives a yearly range; then ask in its upper part, never below 60k
    unless the whole range is lower."""
    nums = [int(n.replace(",", "").replace(".", "")) for n in re.findall(r"\d[\d.,]{3,}", job.get("salary") or "")]
    nums = [n for n in nums if 20000 <= n <= 300000]  # yearly figures only; hourly/monthly ignored
    ask = target
    if nums:
        lo, hi = min(nums), max(nums)
        ask = hi if hi < target else max(target, lo + (hi - lo) * 3 // 4)
    ask = round(ask / 1000) * 1000
    de = f"{ask:,}".replace(",", ".")
    return f"€{ask:,} gross per year (negotiable) · DE: {de} € brutto/Jahr (verhandelbar)"


def make_kits(jobs, cv_text=None, today=None, force=False):
    """Create kits for strong new jobs. Sets job['kit'] (repo note) and job['attachments'] (PDF paths)."""
    today = today or date.today().isoformat()
    master = yaml.safe_load((ROOT / "profile" / "master.yaml").read_text(encoding="utf-8"))
    DIR.mkdir(exist_ok=True)
    made = 0
    for job in sorted(jobs, key=lambda j: -j["score"]):
        try:
            made += _make_one(job, master, today, force, made)
        except Exception as ex:  # a kit must never break the daily email
            log.warning("kit for %s failed: %s", job.get("title"), ex)
    log.info("application kits created: %d", made)
    return jobs


def _make_one(job, master, today, force, made):
    """Create one kit; returns 1 if a new kit was made, else 0."""
    from . import fit
    if (job["score"] < MIN_SCORE and not fit.core(job.get("title", ""))) or job.get("applied") == "applied" \
            or made >= MAX_PER_RUN or not fit.company_ok(job.get("company")):
        return 0
    slug = f"{today}-{_slug(job['company'])}-{_slug(job['title'])}"
    existing = sorted(DIR.glob(f"*-{_slug(job['company'])}-{_slug(job['title'])}.md"))
    if existing and not force:  # kit already made on an earlier day
        job["kit"] = str(existing[-1].relative_to(ROOT))
        return 0
    german = job.get("lang") == "de"
    t = _call(PROMPT.format(
        master=yaml.safe_dump(master, allow_unicode=True, sort_keys=False), metrics=metrics_block(), title=job["title"],
        company=__import__("hunter.fit", fromlist=["x"]).prompt_company(job["company"]), location=job["location"], lang="German" if german else "English",
        description=(job.get("description") or "")[:3000],
        de_rule=('the same structure as cover_en, written in professional German (Sie-Form), subject "Bewerbung als <Titel>", '
                 'logistics mentions "ab sofort verfügbar"' if german else '{}')))
    if not t:
        return 0
    t = validate(master, _normalize(t))
    t = critique(t, job, master)  # second pass: strict hiring-manager review and rewrite
    out = OUT / slug
    out.mkdir(parents=True, exist_ok=True)
    htmls = [out / "Kranti_Chavan_CV.html"]
    htmls[0].write_text(documents.render_cv(master, t), encoding="utf-8")
    letters = [(lang, complete_letter(t.get(f"cover_{lang}"), lang, job)) for lang in (["en", "de"] if german else ["en"])]
    letters = [(lang, review(master, cl)) for lang, cl in letters if cl]
    if not letters:
        log.warning("kit for %s skipped: incomplete letters", job["title"])
        return 0
    for lang, cl in letters:
        f = out / f"Kranti_Chavan_Cover_Letter_{lang.upper()}.html"
        f.write_text(documents.render_cover(master, cl, job, lang, t.get("headline") or master["headlines"][0]))
        htmls.append(f)
    try:
        files = documents.to_pdf(htmls)
    except Exception as ex:  # no browser available: send HTML instead (open in browser -> print to PDF)
        log.warning("PDF rendering failed, attaching HTML: %s", ex)
        files = [str(h) for h in htmls]
    flags = unverified_tech(master, [_cover_text(cl) for _, cl in letters])
    note = DIR / f"{slug}.md"
    note.write_text(render_note(job, t, files, flags), encoding="utf-8")
    # Tailoring data (no personal contact data) so the Windows helper can rebuild the PDFs locally.
    keep = ("title", "company", "location", "url", "apply_url", "score", "lang", "source", "posted", "contact", "salary")
    (DIR / f"{slug}.json").write_text(json.dumps(
        {"job": {k: job.get(k, "") for k in keep}, "tailoring": t, "letters": dict(letters), "created": today,
         "lang": job.get("lang") if job.get("lang") in dict(letters) else next(iter(dict(letters)))},
        ensure_ascii=False, indent=1))
    job["kit"] = str(note.relative_to(ROOT))
    # PDFs without her phone/email would look unfinished: only attach them once the secrets are set
    job["attachments"] = files if os.getenv("CANDIDATE_PHONE") and os.getenv("CANDIDATE_EMAIL") else []
    job["letters"] = dict(letters)  # completed letters, reused for the email application
    time.sleep(8)  # long answers: stay under free-tier tokens-per-minute
    return 1
