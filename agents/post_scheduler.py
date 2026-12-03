"""Posting Scheduler Bot — builds a week of posts at proven engagement times.
Pulls ready copy from promo/ packs, assigns each listing's posts to the best
slots per platform, and writes a plan + an approval queue. Nothing posts
without Frank's approval; once he approves the week, Muse posts each item
at its slot. Run: python3 agents/post_scheduler.py
"""
import datetime, glob, os, re

ET = datetime.timezone(datetime.timedelta(hours=-5))
SLOTS = [  # (weekday Mon=0, hour, platform, kind)
    (0, 9,  "Reddit", "community"),   # Mon 9:00 — owners plan their week
    (1, 8,  "LinkedIn", "post"),      # Tue 8:00 — pre-work scroll
    (1, 12, "X", "post"),             # Tue 12:00 — lunch scroll
    (2, 9,  "Facebook", "post"),      # Wed 9:00 — FB morning peak
    (2, 19, "Instagram", "reel"),     # Wed 19:00 — evening reels
    (3, 8,  "LinkedIn", "post"),      # Thu 8:00
    (3, 12, "X", "post"),             # Thu 12:00
    (4, 11, "Instagram", "reel"),     # Fri 11:00 — pre-lunch reels
    (4, 17, "Reddit", "community"),   # Fri 17:00 — week wrap-up browsing
    (5, 10, "X", "post"),             # Sat 10:00 — weekend learners
]
def monday_of(d):
    return d - datetime.timedelta(days=d.weekday())
def extract(pack, platform):
    t = open(pack).read()
    if platform == "X":
        m = re.search(r"## X / Twitter posts\n1\. (.+)", t)
    elif platform == "LinkedIn":
        m = re.search(r"## LinkedIn post\n(.+?)\n\n", t, re.S)
    elif platform in ("Reddit",):
        m = re.search(r"Title: (.+)", t)
    else:
        m = None
    return (m.group(1).strip() if m else "(use pack copy)")[:280]

def build():
    today = datetime.datetime.now(ET).date()
    mon = monday_of(today)
    packs = sorted(glob.glob("promo/*.md"))
    packs = [p for p in packs if "SERVICES" not in p]
    lines = [f"# Posting plan — week of {mon.isoformat()}", "",
             "Approve the week and each post goes out at its slot. Store links get filled in once listings publish.", ""]
    queue = []
    for i, (wd, hh, platform, kind) in enumerate(SLOTS):
        pack = packs[i % len(packs)]
        name = os.path.basename(pack)[:-3]
        when = datetime.datetime.combine(mon + datetime.timedelta(days=wd), datetime.time(hh, 0), ET)
        if when < datetime.datetime.now(ET):
            continue
        text = extract(pack, platform if platform in ("X", "LinkedIn", "Reddit") else "X")
        lines.append(f"- **{when.strftime('%a %b %d, %I:%M %p ET')} — {platform}** ({name}): {text}")
        queue.append({"when": when.isoformat(), "platform": platform, "pack": name, "text": text})
    os.makedirs("reports", exist_ok=True)
    path = f"reports/posting-plan-{mon.isoformat()}.md"
    open(path, "w").write("\n".join(lines) + "\n")
    print(f"{path}: {len(queue)} posts queued")
build()
