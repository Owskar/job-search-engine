#!/usr/bin/env python3
"""Job search tracker (.xlsx). All output is JSON.

  tracker.py init FILE [--profile profile.json]
  tracker.py add FILE TAB --json '{"Company": "..."}'      (or --json-file; one object or a list)
  tracker.py update FILE TAB --company C --role R --json '{"Status": "Interview"}' [--force]
  tracker.py contacted FILE --company C [--domain example.com]
  tracker.py show FILE TAB
  tracker.py stats FILE [--today YYYY-MM-DD]
  tracker.py profile-get FILE
  tracker.py profile-set FILE --json-file profile.json
"""
import argparse, datetime as dt, json, os, re, sys, tempfile
from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

APP_STATUS = ["Draft", "Waiting for reply", "Reply received", "Assessment", "Interview",
              "Offer", "Rejected", "Closed", "Address failed"]
TABS = {
    "Applications": ["Company", "Role", "Location", "Applied on", "Applied through", "Status",
                     "Last update", "Reply or notes", "Next step", "Contact", "Link"],
    "Jobs to apply": ["Found on", "Company", "Role", "Location", "Pay", "Experience", "Source",
                      "Link", "Fit", "Your status", "Notes"],
    "To do": ["Due", "Task", "Company", "Type", "Status", "Notes", "Link"],
    "Offers": ["Company", "Role", "Offered on", "Stage", "Yearly pay", "Joining date", "Reply by",
               "Your decision", "Notes", "Link"],
    "Portal log": ["Date", "Portal", "Jobs applied", "Role named", "Company named", "Link"],
}
CHOICES = {
    ("Applications", "Status"): APP_STATUS,
    ("Jobs to apply", "Fit"): ["Good", "OK"],
    ("Jobs to apply", "Your status"): ["To apply", "Applied", "Skipped"],
    ("To do", "Status"): ["Open", "Done", "Deadline passed", "Cancelled"],
    ("Offers", "Stage"): ["Verbal", "Written", "Accepted", "Declined", "Expired"],
}
DATES = {"Applied on", "Last update", "Found on", "Due", "Offered on", "Joining date", "Reply by", "Date"}
KEYS = {"Applications": ("Company", "Role"), "Jobs to apply": ("Company", "Role"),
        "To do": ("Task", "Company"), "Offers": ("Company", "Role"), "Portal log": ()}
WIDTH = {"Company": 24, "Role": 32, "Location": 20, "Reply or notes": 44, "Next step": 34, "Notes": 44,
         "Task": 40, "Contact": 30, "Link": 16, "Applied through": 18, "Status": 18}
LATE = {"Interview", "Offer", "Rejected", "Closed"}
EARLY = {"Draft", "Waiting for reply"}
HEAD = PatternFill("solid", fgColor="1F4E78")
FONT = "Arial"


def out(obj, code=0):
    print(json.dumps(obj, indent=2, ensure_ascii=False, default=str))
    sys.exit(code)


def fail(msg):
    out({"ok": False, "error": msg}, 1)


def norm(s):
    s = re.sub(r"[^\w]+", " ", str(s or "").lower())
    s = re.sub(r"\b(pvt|private|ltd|limited|inc|llc|llp|gmbh|corp|corporation|plc|co)\b", " ", s)
    return " ".join(s.split())


def put(cell, header, value):
    """Text from postings and emails is untrusted: it is always stored as text, never as a formula."""
    if value in (None, ""):
        cell.value = None
        return
    if header in DATES:
        try:
            cell.value = dt.date.fromisoformat(str(value)[:10])
        except ValueError:
            fail(f"{header} must be YYYY-MM-DD, got {value!r}")
        cell.number_format = "yyyy-mm-dd"
    elif header == "Link":
        url = str(value)
        if not re.match(r"https?://\S+$", url):
            fail(f"Link must be a full http(s) address, got {url!r}")
        cell.value, cell.hyperlink = "Open", url
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        cell.value = value
    else:
        cell.value = str(value)
        cell.data_type = "s"
    cell.font = Font(name=FONT, size=10, color="0563C1" if header == "Link" else "000000",
                     underline="single" if header == "Link" else None)
    cell.alignment = Alignment(vertical="top", wrap_text=True)


def check(tab, row):
    unknown = [k for k in row if k not in TABS[tab]]
    if unknown:
        fail(f"Unknown column(s) {unknown} for {tab}. Columns: {TABS[tab]}")
    for k, v in row.items():
        allowed = CHOICES.get((tab, k))
        if allowed and v not in (None, "") and v not in allowed:
            fail(f"{k} must be one of {allowed}, got {v!r}")


def read(ws, tab):
    rows = []
    for r in range(2, ws.max_row + 1):
        d = {}
        for i, h in enumerate(TABS[tab], 1):
            c = ws.cell(r, i)
            v = c.hyperlink.target if h == "Link" and c.hyperlink else c.value
            if isinstance(v, dt.datetime):
                v = v.date()
            d[h] = v
        if any(v not in (None, "") for v in d.values()):
            rows.append((r, d))
    return rows


def find(ws, tab, key):
    return [(r, d) for r, d in read(ws, tab)
            if KEYS[tab] and all(norm(d[k]) == norm(key.get(k)) for k in KEYS[tab])]


def save(wb, path):
    wb.calculation.fullCalcOnLoad = True
    fd, tmp = tempfile.mkstemp(suffix=".xlsx", dir=os.path.dirname(os.path.abspath(path)))
    os.close(fd)
    try:
        wb.save(tmp)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def stamp(wb):
    wb["Overview"]["B2"].value = dt.datetime.now().replace(microsecond=0)
    wb["Overview"]["B2"].number_format = "yyyy-mm-dd hh:mm"


def header(ws, row, values):
    for i, v in enumerate(values, 1):
        c = ws.cell(row, i, v)
        c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
        c.fill = HEAD
        c.alignment = Alignment(vertical="center")


def write_profile(wb, profile):
    ws = wb["Profile"]
    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row)
    for i, (k, v) in enumerate(profile.items(), 2):
        ws.cell(i, 1, k).font = Font(name=FONT, size=10, bold=True)
        if isinstance(v, list):
            v = "\n".join(str(x) for x in v)
        elif isinstance(v, bool):
            v = "yes" if v else "no"
        put(ws.cell(i, 2), k, v)


LISTS = {"target_titles", "skills", "proof_points", "locations", "work_authorization", "links",
         "exclude_companies", "never_mention"}


def read_profile(wb):
    p = {}
    for k, v in wb["Profile"].iter_rows(min_row=2, max_col=2, values_only=True):
        if not k:
            continue
        if k in LISTS:
            v = [x.strip() for x in str(v or "").split("\n") if x.strip()]
        elif k in ("years_experience", "min_salary", "daily_limit") and v not in (None, ""):
            try:
                v = float(v)
                v = int(v) if v == int(v) else v
            except ValueError:
                pass
        elif k == "remote_ok":
            v = str(v).lower() in ("yes", "true", "1")
        p[k] = v
    return p


def init(a):
    if os.path.exists(a.file):
        fail("File already exists; refusing to overwrite a tracker.")
    wb = Workbook()
    ov = wb.active
    ov.title = "Overview"
    ov["A1"] = "Job search overview"
    ov["A1"].font = Font(name=FONT, size=14, bold=True)
    ov["A2"] = "Last updated"
    header(ov, 4, ["Applications by status", "Count"])
    r = 5
    for s in APP_STATUS:
        ov.cell(r, 1, s)
        ov.cell(r, 2, f"=COUNTIF(Applications!F$2:F$5000,A{r})")
        r += 1
    ov.cell(r, 1, "Total")
    ov.cell(r, 2, f"=SUM(B5:B{r-1})")
    r += 2
    header(ov, r, ["Other", "Count"])
    for label, f in [
        ("Open tasks", "=COUNTIF('To do'!E$2:E$5000,\"Open\")"),
        ("Jobs waiting for you to apply", "=COUNTIF('Jobs to apply'!J$2:J$5000,\"To apply\")"),
        ("Offers", "=COUNTA(Offers!A$2:A$5000)"),
        ("Applied on job portals", "=SUM('Portal log'!C$2:C$5000)"),
    ]:
        r += 1
        ov.cell(r, 1, label)
        ov.cell(r, 2, f)
    r += 2
    ov.cell(r, 1, "Counts update by themselves. Edit the other tabs freely; use the dropdowns for status.")
    for row in ov.iter_rows(min_row=2):
        for c in row:
            if c.value is not None and not c.fill.fgColor.rgb == "001F4E78":
                c.font = Font(name=FONT, size=10)
    ov.column_dimensions["A"].width, ov.column_dimensions["B"].width = 34, 20

    for tab, cols in TABS.items():
        ws = wb.create_sheet(tab)
        header(ws, 1, cols)
        ws.freeze_panes = "B2"
        ws.auto_filter.ref = f"A1:{L(len(cols))}1"
        for i, h in enumerate(cols, 1):
            ws.column_dimensions[L(i)].width = WIDTH.get(h, 15)
            if (tab, h) in CHOICES:
                dv = DataValidation(type="list", formula1='"' + ",".join(CHOICES[(tab, h)]) + '"', allow_blank=True)
                ws.add_data_validation(dv)
                dv.add(f"{L(i)}2:{L(i)}5000")
    ws = wb["Applications"]
    for color, names in {"C6EFCE": ["Offer", "Interview"], "FFEB9C": ["Assessment", "Reply received"],
                         "F8CBAD": ["Address failed"], "D9D9D9": ["Rejected", "Closed"]}.items():
        cond = ",".join(f'$F2="{n}"' for n in names)
        ws.conditional_formatting.add("F2:F5000", FormulaRule(formula=[f"OR({cond})"],
                                      fill=PatternFill("solid", bgColor=color)))
    pf = wb.create_sheet("Profile")
    header(pf, 1, ["Field", "Value (one item per line for lists)"])
    pf.column_dimensions["A"].width, pf.column_dimensions["B"].width = 24, 90
    if a.profile:
        write_profile(wb, json.load(open(a.profile, encoding="utf-8")))
    stamp(wb)
    save(wb, a.file)
    out({"ok": True, "file": a.file, "tabs": wb.sheetnames})


def payload(a):
    try:
        return json.load(open(a.json_file, encoding="utf-8")) if a.json_file else json.loads(a.json or "")
    except (ValueError, OSError) as e:
        fail(f"Could not read JSON: {e}")


def add(a):
    rows = payload(a)
    rows = rows if isinstance(rows, list) else [rows]
    wb = load_workbook(a.file)
    ws = wb[a.tab]
    added, skipped = [], []
    for row in rows:
        check(a.tab, row)
        missing = [k for k in KEYS[a.tab][:1] if not row.get(k)]
        if missing:
            fail(f"Missing {missing} in {row}")
        label = " | ".join(str(row.get(k) or "") for k in KEYS[a.tab]) or str(row.get("Date"))
        if find(ws, a.tab, row):
            skipped.append(label)
            continue
        r = max([x for x, _ in read(ws, a.tab)], default=1) + 1
        for i, h in enumerate(TABS[a.tab], 1):
            put(ws.cell(r, i), h, row.get(h))
        added.append(label)
    stamp(wb)
    save(wb, a.file)
    out({"ok": True, "added": added, "already_there": skipped})


def update(a):
    ch = payload(a)
    check(a.tab, ch)
    wb = load_workbook(a.file)
    ws = wb[a.tab]
    key = {"Company": a.company, "Role": a.role, "Task": a.task}
    hits = find(ws, a.tab, key)
    if len(hits) != 1:
        fail(f"Expected one matching row, found {len(hits)}: {[d for _, d in hits]}")
    r, old = hits[0]
    if a.tab == "Applications" and old["Status"] in LATE and ch.get("Status") in EARLY and not a.force:
        fail(f"Status is {old['Status']}; not moving it back to {ch['Status']}. Use --force only if the user asked.")
    for k, v in ch.items():
        cell = ws.cell(r, TABS[a.tab].index(k) + 1)
        if k == "Link":
            cell.hyperlink = None
        put(cell, k, v)
    stamp(wb)
    save(wb, a.file)
    out({"ok": True, "row": r, "changed": {k: [old[k], v] for k, v in ch.items()}})


def contacted(a):
    wb = load_workbook(a.file)
    dom = (a.domain or "").lower().lstrip("@")
    hits = [d for _, d in read(wb["Applications"], "Applications")
            if norm(d["Company"]) == norm(a.company)
            or (dom and re.search(r"@(?:[\w-]+\.)*" + re.escape(dom) + r"(?![\w.-]*\w)", str(d["Contact"] or "").lower()))]
    out({"ok": True, "already_contacted": bool(hits), "rows": hits})


def show(a):
    out([d for _, d in read(load_workbook(a.file)[a.tab], a.tab)])


def stats(a):
    wb = load_workbook(a.file)
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    apps = [d for _, d in read(wb["Applications"], "Applications")]
    sent = [d for d in apps if d["Status"] not in ("Draft", "Address failed", None)]
    replied = [d for d in sent if d["Status"] in ("Reply received", "Assessment", "Interview", "Offer", "Rejected")]
    quiet = [{"Company": d["Company"], "Role": d["Role"], "Applied on": d["Applied on"],
              "Days": (today - d["Last update"]).days if isinstance(d["Last update"], dt.date) else None}
             for d in apps if d["Status"] == "Waiting for reply"
             and isinstance(d["Last update"] or d["Applied on"], dt.date)
             and (today - (d["Last update"] or d["Applied on"])).days >= 7]
    tasks = [d for _, d in read(wb["To do"], "To do") if d["Status"] == "Open"]
    out({"by_status": {s: sum(d["Status"] == s for d in apps) for s in APP_STATUS},
         "sent": len(sent), "replied": len(replied),
         "reply_rate_percent": round(100 * len(replied) / len(sent), 1) if sent else None,
         "sent_today": sum(d["Applied on"] == today and d["Status"] != "Draft" for d in apps),
         "no_reply_7_days_or_more": quiet,
         "open_tasks": sorted(tasks, key=lambda d: str(d["Due"] or "9999"))})


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest="cmd", required=True)
for name in ("init", "add", "update", "contacted", "show", "stats", "profile-get", "profile-set"):
    q = s.add_parser(name)
    q.add_argument("file")
    if name in ("add", "update", "show"):
        q.add_argument("tab", choices=list(TABS))
    if name in ("add", "update", "profile-set"):
        q.add_argument("--json")
        q.add_argument("--json-file")
    if name in ("update", "contacted"):
        q.add_argument("--company", default="")
    if name == "init":
        q.add_argument("--profile")
    if name == "update":
        q.add_argument("--role", default="")
        q.add_argument("--task", default="")
        q.add_argument("--force", action="store_true")
    if name == "contacted":
        q.add_argument("--domain")
    if name == "stats":
        q.add_argument("--today")
a = p.parse_args()
if a.cmd != "init" and not os.path.exists(a.file):
    fail("Tracker file not found.")
if a.cmd == "profile-get":
    out(read_profile(load_workbook(a.file)))
elif a.cmd == "profile-set":
    wb = load_workbook(a.file)
    write_profile(wb, payload(a))
    save(wb, a.file)
    out({"ok": True})
else:
    {"init": init, "add": add, "update": update, "contacted": contacted, "show": show, "stats": stats}[a.cmd](a)
