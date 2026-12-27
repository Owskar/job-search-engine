#!/usr/bin/env python3
"""Score jobs against a profile. fit_score.py --profile profile.json --jobs jobs.json [--today YYYY-MM-DD]

Each job (leave a field out when the posting does not say; never guess):
  company, title, location, remote (bool), remote_regions [..], must_have [..], nice_to_have [..],
  min_years, max_years, salary_max, salary_currency, posted (YYYY-MM-DD), closes (YYYY-MM-DD),
  closed (bool), needs_authorization "country", url
Prints jobs sorted by score, with reasons, gaps, unknowns and blockers.
"""
import argparse, datetime as dt, json, re

ALIAS = {"js": "javascript", "ts": "typescript", "node": "nodejs", "node js": "nodejs", "node.js": "nodejs",
         "react.js": "react", "reactjs": "react", "vue.js": "vue", "vuejs": "vue", "next.js": "nextjs",
         "next js": "nextjs", "postgres": "postgresql", "psql": "postgresql", "k8s": "kubernetes",
         "golang": "go", "amazon web services": "aws", "google cloud": "gcp", "ms excel": "excel",
         "microsoft excel": "excel", "power bi": "powerbi", "rest": "rest api", "rest apis": "rest api",
         "restful apis": "rest api", "ml": "machine learning", "springboot": "spring boot",
         "bangalore": "bengaluru", "bombay": "mumbai", "gurgaon": "gurugram", "madras": "chennai"}
STOP = {"senior", "junior", "sr", "jr", "lead", "the", "a", "of", "and", "i", "ii", "iii", "1", "2", "3"}
SAME = {"developer": "engineer", "programmer": "engineer", "dev": "engineer", "back": "backend", "front": "frontend",
        "fullstack": "full"}


def n(x):
    x = " ".join(str(x).lower().split())
    return ALIAS.get(x, x)


def co(x):
    x = re.sub(r"[^\w]+", " ", str(x or "").lower())
    return " ".join(re.sub(r"\b(pvt|private|ltd|limited|inc|llc|llp|gmbh|corp|plc)\b", " ", x).split())


def words(t):
    t = re.sub(r"(back|front)[\s-]end", r"\1end", t.lower())
    w = {SAME.get(x, x) for x in re.findall(r"[a-z+#]+", t)} - STOP
    if "full" in w:
        w.add("stack")
    return w


def score(p, j, today):
    pts, why, gaps, unknown, block = 0.0, [], [], [], []
    have = {n(s) for s in p.get("skills", [])}

    must, nice = j.get("must_have") or [], j.get("nice_to_have") or []
    if must:
        hit = [s for s in must if n(s) in have]
        gaps += [s for s in must if n(s) not in have]
        pts += 40 * len(hit) / len(must)
        why.append(f"{len(hit)} of {len(must)} required skills: {', '.join(hit) or 'none'}")
        if len(hit) == 0:
            block.append("matches none of the required skills")
    else:
        pts += 20
        unknown.append("required skills")
    if nice:
        pts += 5 * sum(n(s) in have for s in nice) / len(nice)
    else:
        pts += 2.5

    jt = words(j.get("title", ""))
    best = max((len(jt & words(t)) / len(words(t)) for t in p.get("target_titles", []) if words(t)), default=0)
    pts += 20 * best
    why.append(f"title match {round(best * 100)}%")

    yrs, lo, hi = p.get("years_experience"), j.get("min_years"), j.get("max_years")
    if yrs is None or (lo is None and hi is None):
        pts += 10
        unknown.append("experience range")
    else:
        short, over = max(0, (lo or 0) - yrs), max(0, yrs - hi) if hi is not None else 0
        pts += 20 if not short and not over else max(0, 20 - 10 * short - 4 * over)
        if short:
            gaps.append(f"asks {lo}+ years, has {yrs}")
        if short > 1.5:
            block.append(f"needs {lo}+ years, profile has {yrs}")

    where = n(j.get("location", ""))
    spots = [n(x) for x in p.get("locations", [])]
    auth = [n(x) for x in p.get("work_authorization", [])]
    regions = [n(x) for x in j.get("remote_regions") or []]
    in_place = any(s in ("anywhere", "any") or (s and (s in where or any(s in n(w) for w in where.split(",") if w.strip())))
                   for s in spots) if where else False
    if j.get("remote"):
        open_to = not regions or any(r in ("worldwide", "anywhere", "global") or r in auth for r in regions)
        if regions and not open_to:
            block.append(f"remote only for {', '.join(j['remote_regions'])}")
        elif p.get("remote_ok") or in_place:
            pts += 10 if regions or in_place else 5
            if not regions:
                unknown.append("which countries the remote role accepts")
        else:
            block.append("remote role, and remote is not wanted")
    elif where:
        if in_place:
            pts += 10
        else:
            block.append(f"location {j['location']} is not in the preferred list")
    else:
        pts += 5
        unknown.append("location")

    need = j.get("needs_authorization")
    if need and n(need) not in auth:
        block.append(f"needs work authorization in {need}")
    if p.get("min_salary") and j.get("salary_max"):
        if not j.get("salary_currency") or j["salary_currency"] != p.get("salary_currency"):
            unknown.append("pay is in a different or unstated currency")
        elif j["salary_max"] < p["min_salary"]:
            block.append("pays below the minimum salary")

    if j.get("posted"):
        age = (today - dt.date.fromisoformat(j["posted"])).days
        pts += 5 if age <= 7 else 3 if age <= 21 else 1 if age <= 45 else 0
        if age > 45:
            gaps.append(f"posted {age} days ago; confirm it is still open")
    else:
        pts += 2
        unknown.append("posting date")
    if j.get("closed") or (j.get("closes") and dt.date.fromisoformat(j["closes"]) < today):
        block.append("closed")
    if co(j.get("company")) in {co(c) for c in [p.get("current_employer"), *p.get("exclude_companies", [])] if c}:
        block.append("current employer or excluded company")

    total = round(pts)
    fit = "Skip" if block else "Good" if total >= 70 else "OK" if total >= 50 else "Weak"
    return {"company": j.get("company"), "title": j.get("title"), "fit": fit, "score": total, "blockers": block,
            "reasons": why, "gaps": gaps, "unknown": unknown, "url": j.get("url")}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--profile", required=True)
    a.add_argument("--jobs", required=True)
    a.add_argument("--today")
    a = a.parse_args()
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    prof = json.load(open(a.profile, encoding="utf-8"))
    res = [score(prof, j, today) for j in json.load(open(a.jobs, encoding="utf-8"))]
    order = {"Good": 0, "OK": 1, "Weak": 2, "Skip": 3}
    print(json.dumps(sorted(res, key=lambda r: (order[r["fit"]], -r["score"])), indent=2, ensure_ascii=False))
