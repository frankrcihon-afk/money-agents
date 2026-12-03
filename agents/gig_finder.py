#!/usr/bin/env python3
"""Gig Finder Agent — scans public freelance/contract boards for paid gigs
matching Frank's real skills (Python, SQL, Excel, data analysis) and writes a
ranked report with a draft proposal for each. Frank approves and sends —
platforms ban fully automated bidding, and proposals in his name need his OK.
Sources: RemoteOK + Remotive public APIs (no key needed).
Usage: python3 gig_finder.py [report_path]"""
import json, sys, urllib.request
from datetime import date

SKILLS = ["python", "sql", "excel", "data analysis", "data analyst", "analytics",
          "dashboard", "spreadsheet", "pandas", "data entry", "web scraping",
          "data visualization", "power query", "statistics"]
GIG_WORDS = ["freelance", "contract", "part-time", "part time", "gig", "consultant"]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "money-agents/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

def main():
    jobs = []
    try:
        for j in fetch("https://remoteok.com/api")[1:]:
            jobs.append({"title": j.get("position", ""), "company": j.get("company", ""),
                         "url": j.get("url", ""), "tags": " ".join(j.get("tags", [])).lower(),
                         "desc": (j.get("description", "") or "")[:400].lower(),
                         "source": "RemoteOK"})
    except Exception as e:
        print("RemoteOK failed:", e)
    try:
        for j in fetch("https://remotive.com/api/remote-jobs?limit=100").get("jobs", []):
            jobs.append({"title": j.get("title", ""), "company": j.get("company_name", ""),
                         "url": j.get("url", ""), "tags": (j.get("category", "") + " " + " ".join(j.get("tags", []))).lower(),
                         "desc": (j.get("description", "") or "")[:400].lower(),
                         "source": "Remotive"})
    except Exception as e:
        print("Remotive failed:", e)
    picks = []
    for j in jobs:
        hay = (j["title"] + " " + j["tags"] + " " + j["desc"]).lower()
        skill_hits = [s for s in SKILLS if s in hay]
        gig = any(g in hay or g in j["title"].lower() for g in GIG_WORDS)
        if len(skill_hits) >= 2 or (skill_hits and gig):
            picks.append({**j, "hits": skill_hits, "gig": gig,
                          "score": len(skill_hits) * 2 + (3 if gig else 0)})
    picks.sort(key=lambda x: -x["score"])
    out = sys.argv[1] if len(sys.argv) > 1 else f"reports/gigs-{date.today().isoformat()}.md"
    lines = [f"# Gig Finder report — {date.today().isoformat()}", "",
             f"{len(picks)} gigs match Frank's confirmed skills (Python, basic SQL, Excel, data analysis).", ""]
    for p in picks[:15]:
        senior = " ⚠️ senior-level — stretch role" if any(w in p["title"].lower() for w in ["senior", "lead", "principal", "staff"]) else ""
        lines += [f"## {p['title']} — {p['company']} ({p['source']}){senior}",
                  f"- Link: {p['url']}",
                  f"- Matched skills: {', '.join(p['hits'])}",
                  f"- Type: {'contract/freelance signal' if p['gig'] else 'job post — check contract terms'}",
                  f"- Draft proposal: \"Hi — I'm a data analyst (Rutgers Data Analytics cert, "
                  f"Rider B.S. 3.93 GPA) with hands-on Python, SQL and Excel work including a "
                  f"customer-churn analysis (80.6% model accuracy) and a phishing-detection "
                  f"project (91%). I'd scope this in one message and deliver a first pass within "
                  f"48 hours. Happy to share the project write-ups. — Frank\"",
                  ""]
    open(out, "w").write("\n".join(lines))
    print(f"{len(picks)} matches -> {out}")

if __name__ == "__main__":
    main()
