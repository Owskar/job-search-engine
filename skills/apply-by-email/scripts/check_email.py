#!/usr/bin/env python3
"""Check one application email before it is sent. check_email.py --profile profile.json --email email.json

email.json: to, cc, bcc, subject, body (text or HTML), attachments [file names], company, role,
  address_source_url  page where the employer published the address
  address_source_text the exact line on that page that contains the address
  posting_skills [..] skills named in the posting
  asks_salary (bool)  posting asks for salary upfront
  previous_bodies [..] bodies of other recent applications
  sent_today (int)
Exit code 0 = no blockers. Blockers must be fixed; warnings need a decision.
"""
import argparse, difflib, html, json, re, sys

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("--profile", required=True)
a.add_argument("--email", required=True)
a = a.parse_args()
p = json.load(open(a.profile, encoding="utf-8"))
e = json.load(open(a.email, encoding="utf-8"))
block, warn = [], []


def plain(x):
    x = re.sub(r"(?i)<br\s*/?>|</(p|li|div)>", "\n", x or "")
    return html.unescape(re.sub(r"<[^>]+>", "", x))


def co(x):
    x = re.sub(r"[^\w]+", " ", str(x or "").lower())
    return " ".join(re.sub(r"\b(pvt|private|ltd|limited|inc|llc|llp|gmbh|corp|plc)\b", " ", x).split())


def has(term, text):
    return re.search(r"(?<![\w+#])" + re.escape(term.lower()) + r"(?![\w+#])", text.lower()) is not None


body, subject, to = plain(e.get("body")), e.get("subject") or "", (e.get("to") or "").strip()
both = subject + "\n" + body

if not re.fullmatch(r"[^@\s,;<>]+@[^@\s,;<>]+\.[A-Za-z]{2,}", to):
    block.append("'to' must be exactly one email address")
elif re.match(r"(no-?reply|do-?not-?reply)", to, re.I):
    block.append("the address does not accept replies")
elif re.search(r"@(gmail|yahoo|outlook|hotmail|proton(mail)?|rediffmail)\.", to, re.I):
    warn.append("free-mail address: confirm on the company's own site or page that it is theirs")
if e.get("cc") or e.get("bcc"):
    block.append("no cc or bcc on applications")
if not re.match(r"https?://", e.get("address_source_url") or ""):
    block.append("no page given where the employer published this address")
if to and to.lower() not in (e.get("address_source_text") or "").lower():
    block.append("the address does not appear in the quoted source line; do not send to guessed addresses")

if m := re.search(r"\[[A-Z][^\]\n]{0,40}\]|\{\{.*?\}\}|<[A-Z_ ]{3,}>|\bTODO\b|\bXXX+\b|lorem ipsum", both + (e.get("body") or "")):
    block.append(f"placeholder left in the text: {m.group(0)}")
if not subject.strip():
    block.append("empty subject")
company, role = e.get("company") or "", e.get("role") or ""
if not company or co(company) not in co(both):
    block.append("company name is missing from the email")
if not role or co(role) not in co(both):
    block.append("role is missing from the subject and body")
for c in [p.get("current_employer"), *p.get("exclude_companies", [])]:
    if c and co(c) == co(company):
        block.append(f"{c} is the current employer or excluded")
if p.get("name") and p["name"].lower() not in body.lower():
    block.append("sender's name is missing from the signature")
for t in p.get("never_mention", []):
    if t and has(t, both):
        block.append(f"mentions '{t}', which is on the never-mention list")

resume = p.get("resume_file")
files = e.get("attachments") or []
if not files:
    block.append("no resume attached")
elif resume and resume not in files:
    warn.append(f"attached {files}, but the profile's resume is {resume}")

mine = {s.lower() for s in p.get("skills", [])}
for s in e.get("posting_skills") or []:
    if s.lower() not in mine and has(s, body):
        warn.append(f"mentions '{s}', which is not in the profile: keep only if it honestly says so")
if not e.get("asks_salary") and re.search(r"\b(ctc|lpa|expected salary|salary expectation)", body, re.I):
    warn.append("mentions salary although the posting did not ask")
wc = len(body.split())
if wc < 70 or wc > 260:
    warn.append(f"{wc} words; aim for 120-200")
if re.search(r"https?://\S{45,}", body):
    warn.append("long raw link in the text; use a short named link")
for i, old in enumerate(e.get("previous_bodies") or []):
    r = difflib.SequenceMatcher(None, body.lower().split(), plain(old).lower().split(), autojunk=False).ratio()
    if r > 0.8:
        block.append(f"{round(r * 100)}% the same as earlier application {i + 1}; write it for this job")
try:
    limit = min(int(p.get("daily_limit") or 5), 10)
except (TypeError, ValueError):
    limit = 5
if (e.get("sent_today") or 0) >= limit:
    block.append(f"daily limit of {limit} applications reached")

print(json.dumps({"ok": not block, "blockers": block, "warnings": warn, "words": wc}, indent=2, ensure_ascii=False))
sys.exit(1 if block else 0)
