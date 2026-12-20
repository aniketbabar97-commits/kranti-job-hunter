"""Bridge between Claude Code on her PC and the job data.

  python -m helper.claude_jobs next [n]        -> next n jobs to apply to (JSON: job, link, files, why_us, salary, lang)
  python -m helper.claude_jobs facts           -> candidate facts for forms (incl. email/phone/address from me.env)
  python -m helper.claude_jobs password        -> the account password from me.env (ACCOUNT_PASSWORD)
  python -m helper.claude_jobs code <sender>   -> waits for a verification code/link mail from <sender> (Gmail)
  python -m helper.claude_jobs done <id> confirmed|pending|parked|closed "<note>"   -> logs the result

Builds the job's PDFs on first use (out/helper/...). Logging goes through the same proof/APPLIED.md path as the helper.
"""
import json
import os
import re
import sys
import time
from pathlib import Path

import yaml

from helper.apply import ROOT, SKIPPED, build_pdfs, load_env, queue

LINK_RX = r"verif|activat|confirm|reset|password|passwort|bestätig|aktivier|login|anmeld|sign|token|auth|magic"
STATE = ROOT / "data" / "claude_runs.json"


def _state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}


from contextlib import contextmanager


@contextmanager
def _locked():
    """Two workers run in parallel: read-modify-write of the state file one at a time."""
    lock = STATE.with_suffix(".lock")
    for _ in range(300):
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL)
            break
        except FileExistsError:
            if time.time() - lock.stat().st_mtime > 60:  # stale lock from a crashed worker
                lock.unlink(missing_ok=True)
            time.sleep(0.2)
    else:
        fd = None
    try:
        yield
    finally:
        if fd is not None:
            os.close(fd)
            lock.unlink(missing_ok=True)


def _save(s):
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8")


def _id(kit):
    return kit["job"]["url"]


def _dup_key(kit):
    import re as _re
    norm = lambda x: _re.sub(r"\(.*?\)|gmbh|se|ag|deutsche|[^a-z]", "", (x or "").lower())
    return norm(kit["job"]["company"])[:12] + "|" + norm(kit["job"]["title"])[:30]


GONE_RX = re.compile(r"(no longer (available|accepting|active)|position (has been )?(filled|closed)|job (is )?(closed|expired)|"
                     r"nicht mehr (verfügbar|aktiv|besetzt|online)|bereits besetzt|stelle (ist )?(leider )?besetzt|"
                     r"(anzeige|stellenanzeige|ausschreibung) (ist )?abgelaufen|existiert nicht mehr|seite nicht gefunden)", re.I)


def is_gone(kit):
    """Cheap check before spending ~5 min on a job: posting deleted (404/410) or says it's filled/expired."""
    import requests
    j = kit["job"]
    try:
        if "arbeitsagentur.de/jobsuche" in j["url"] and not (j.get("form_url") or j.get("direct_url")):
            from hunter import sources
            sources.arbeitsagentur_details(dict(j))  # 404 when the BA posting was taken down
            return False
        r = requests.get(j.get("form_url") or j.get("direct_url") or j.get("apply_url") or j["url"], timeout=12,
                         headers={"User-Agent": "Mozilla/5.0"}, allow_redirects=True)
        return r.status_code in (404, 410) or bool(GONE_RX.search(r.text[:200000]))
    except requests.HTTPError as ex:
        return ex.response is not None and ex.response.status_code in (404, 410)
    except Exception:
        return False  # unreachable / blocked: let Claude look at it


def next_jobs(n=1, peek=False):
    """peek=True: only count what is waiting (no claim, no PDFs, no network) - used by autorun.bat."""
    from hunter.kit import salary_answer
    if (Path(__file__).resolve().parent.parent / "PAUSE.txt").exists():
        return []  # kill switch: delete PAUSE.txt to let the PC apply again
    state = _state()
    out = []
    from hunter import fit
    today = time.strftime("%Y-%m-%d")
    done_today = sum(1 for v in state.values() if v.get("status") == "confirmed" and v.get("ts", "").startswith(today))
    if done_today >= fit.DAILY_MAX:
        return out  # daily limit reached: quality over quantity
    n = min(n, fit.DAILY_MAX - done_today)
    applied_keys = set()  # same company + title already applied via another portal -> skip the duplicate
    for kit in queue():
        if state.get(_id(kit), {}).get("status") == "confirmed":
            applied_keys.add(_dup_key(kit))
    # Claude handles every channel, so best fit first (score), not the old helper's channel order
    yesterday = time.strftime("%Y-%m-%d", time.localtime(time.time() - 86400))
    # freshest first (kits made today/yesterday): being among the first applicants matters most; then best fit
    for kit in sorted(queue(), key=lambda k: (k["job"]["title"].startswith("[Post]"), k.get("created", "") < yesterday,
                                              -int(k["job"].get("score") or 0))):
        if _dup_key(kit) in applied_keys:
            continue
        j = kit["job"]
        # finished ones never again; parked ones only in a later run (not again within 6 h)
        d = state.get(_id(kit), {})
        from hunter import fit
        if not fit.ok(j["title"]) or not fit.company_ok(j.get("company")) or not fit.kit_ok(kit):
            continue  # strict: only real-fit roles at real companies
        only = os.environ.get("APPLY_ONLY")  # e.g. "sap commerce|hybris|sap cx": focus run on these titles
        if only and not re.search(only, j["title"], re.I):
            continue
        if (int(j.get("score") or 0) < int(os.environ.get("MIN_SCORE") or 0) and not fit.core(j["title"])) \
                or kit.get("created", "") < os.environ.get("APPLY_SINCE", ""):  # focus run: best fit, recent only
            continue
        recent = d.get("ts", "") >= time.strftime("%Y-%m-%d %H:%M", time.localtime(time.time() - 6 * 3600))
        if d.get("status") == "working" and d.get("ts", "") >= time.strftime("%Y-%m-%d %H:%M", time.localtime(time.time() - 2700)):
            continue  # another worker is on it right now
        if d.get("status") in ("confirmed", "pending", "closed") or (d.get("status") == "parked" and recent and not only) \
                or j.get("channel") == "email":
            continue
        if peek:
            out.append(_id(kit))
            continue
        if is_gone(kit):
            done(_id(kit), "closed", "auto: posting gone (404 or 'no longer available')")
            continue
        with _locked():  # claim it, so a parallel worker takes the next one
            s = _state()
            c = s.get(_id(kit), {})
            if c.get("status") == "working" and c.get("ts", "") >= time.strftime("%Y-%m-%d %H:%M", time.localtime(time.time() - 2700)):
                continue
            s[_id(kit)] = {"status": "working", "note": "claimed", "ts": time.strftime("%Y-%m-%d %H:%M")}
            _save(s)
        cv, letter, _, lang = build_pdfs(kit)
        sal = salary_answer({"salary": j.get("salary", "")})
        out.append({
            "id": _id(kit), "company": j["company"], "title": j["title"], "location": j.get("location", ""),
            "link": j.get("form_url") or j.get("direct_url") or j.get("apply_url") or j["url"],
            "original_posting": j["url"], "language": "German" if lang == "de" else "English",
            "files": {"cv": str(Path(cv).resolve()), "cover_letter": str(Path(letter).resolve())},
            "why_us": kit["tailoring"].get("why_company", ""),
            "offer": kit["tailoring"].get("offer", ""), "insight": kit["tailoring"].get("insight", ""),
            "salary": sal.split(" · DE: ")[-1] if lang == "de" else sal.split(" · DE: ")[0],
        })
        if len(out) >= n:
            break
    return out


def facts():
    import os
    f = yaml.safe_load((ROOT / "profile" / "facts.yaml").read_text(encoding="utf-8"))
    f["contact"] = {"email": os.environ.get("CANDIDATE_EMAIL", ""), "phone": os.environ.get("CANDIDATE_PHONE", ""),
                    "street": os.environ.get("CANDIDATE_STREET", ""), "birthdate": os.environ.get("CANDIDATE_BIRTHDATE", ""),
                    "postcode": os.environ.get("CANDIDATE_POSTCODE", "") or f["location"]["postal_code"]}
    return f


EMAIL_IN_NOTE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def to_email_route(job_id, address):
    """A job whose page offers an application email moves to the email route (sent by the daily run)."""
    for f in (ROOT / "applications").glob("*.json"):
        k = json.loads(f.read_text(encoding="utf-8"))
        if k["job"]["url"] == job_id:
            k["job"]["channel"], k["job"]["contact"] = "email", address
            f.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
            return True
    return False


def done(job_id, status, note=""):
    from helper import proof
    m = EMAIL_IN_NOTE.search(note or "")
    if status == "parked" and m and to_email_route(job_id, m.group(0).rstrip(".")):
        note = f"{note} → email route"
    with _locked():
        s = _state()
        s[job_id] = {"status": status, "note": note, "ts": time.strftime("%Y-%m-%d %H:%M")}
        for site in ("linkedin", "xing"):
            if status == "confirmed" and f"{site} easy apply" in (note or "").lower():
                s[job_id]["via"] = site
        _save(s)
    kit = next((k for k in queue(days=365) if _id(k) == job_id), None)
    job = kit["job"] if kit else {"url": job_id, "company": "?", "title": "?"}
    if status == "confirmed":
        proof.log_submission(job, job.get("ats", "own"), None, True, "claude")
    elif status == "pending":
        proof.log_submission(job, job.get("ats", "own"), None, False, "claude")
    elif status == "closed":
        with open(SKIPPED, "a", encoding="utf-8") as fh:
            fh.write(job_id + "\n")
    return {"logged": status}


def playbook(hint=""):
    """The PLAYBOOK is large; return only 'General' plus sections whose title shares a word/domain with the hint."""
    text = (ROOT / "helper" / "PLAYBOOK.md").read_text(encoding="utf-8")
    parts = re.split(r"(?m)^(?=## )", text)
    host = re.sub(r"^https?://(www\.)?", "", hint.lower()).split("/")[0]
    words = {w for w in re.split(r"[^a-z0-9]+", host) if len(w) >= 4 and w not in ("careers", "jobs", "karriere", "com", "myworkdayjobs")}
    out = []
    for part in parts[1:]:
        title = part.split("\n", 1)[0].lower()
        if title.startswith("## general") or any(w in title for w in words):
            out.append(part.strip())
    return "\n\n".join(out)[:6000] or "(no section for this system yet; add one with 'learn' after the job)"


def main():
    load_env()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "next"
    if cmd == "next":
        res = next_jobs(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    elif cmd == "count":  # how many jobs are waiting (autorun.bat starts Claude only if > 0)
        res = len(next_jobs(10 ** 6, peek=True))
    elif cmd == "playbook":  # playbook <job link or system name>: General + only the matching sections (saves tokens)
        res = {"playbook": playbook(sys.argv[2] if len(sys.argv) > 2 else "")}
    elif cmd == "facts":
        res = facts()
    elif cmd == "password":  # password [linkedin|xing] -> that platform's login, else the default account password
        import os
        site = (sys.argv[2] if len(sys.argv) > 2 else "").upper()
        if site in ("LINKEDIN", "XING"):
            used = sum(1 for v in _state().values() if v.get("via") == site.lower() and v["ts"][:10] == time.strftime("%Y-%m-%d"))
            res = {"email": os.environ.get(f"{site}_EMAIL", ""), "password": os.environ.get(f"{site}_PASSWORD", ""),
                   "left_today": max(0, 10 - used)}
        else:
            res = {"password": os.environ.get("ACCOUNT_PASSWORD", "")}
    elif cmd == "code":  # code <company> [site-domain]: link first (they expire fast), then a numeric code
        from helper import mailcodes
        since, hints, res = time.time() - 600, [h for h in sys.argv[2:4] if h], {}
        hints += [h for h in ("myworkday", "workday", "successfactors", "noreply", "no-reply") if h not in hints]
        for _ in range(12):
            for h in hints:
                link = mailcodes.wait_for_link(h, LINK_RX, since_ts=since, timeout=5)
                code = None if link else mailcodes.wait_for_code(h, since, timeout=5)
                if link or code:
                    res = {"link": link, "code": code, "from": h}
                    break
            if res:
                break
        res = res or {"link": None, "code": None, "note": "nothing yet: request a new mail and call again"}
    elif cmd == "parked":  # list everything she can still finish by hand (CAPTCHA, unclear submit, …)
        st = _state()
        res = [{"link": k, "note": v["note"]} for k, v in st.items() if v["status"] == "parked"]
    elif cmd == "learn":  # learn <system> <lesson>: appended to helper/PLAYBOOK.md (public: no personal data)
        pb = ROOT / "helper" / "PLAYBOOK.md"
        text = pb.read_text(encoding="utf-8")
        head, line = f"## {sys.argv[2]}", f"- {sys.argv[3].strip()}"
        if line not in text:
            text = text.replace(head, head + "\n" + line, 1) if head in text else text.rstrip() + f"\n\n{head}\n{line}\n"
            pb.write_text(text, encoding="utf-8")
        res = {"learned": True}
    elif cmd == "answer":  # answer <id> <question> <answer>: self-written answers, reviewed later to improve
        with open(ROOT / "data" / "answers.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M"), "id": sys.argv[2], "q": sys.argv[3],
                                 "a": sys.argv[4]}, ensure_ascii=False) + "\n")
        res = {"logged": True}
    elif cmd == "done":
        res = done(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "")
    else:
        res = {"error": f"unknown command {cmd}"}
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
