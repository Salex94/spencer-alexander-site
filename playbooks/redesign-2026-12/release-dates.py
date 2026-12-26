#!/usr/bin/env python3
"""Moves every page's dates on the day the December 2026 design is published. Run it once, from the repository root:

    python3 playbooks/redesign-2026-12/release-dates.py            today in Melbourne

The FAQ page, the three practice hubs, the fees page and the service pages carry a visible or marked up date for their
own words, so they are stamped, and the month their law was read stays as it is. The articles and checklists whose
statements of law were made exact on 25 December 2026 carry that day already. The others, and the other pages, changed only
in what they say about the firm, so their sitemap date moves, with the About page's date in its markup, and nothing says
their law was read again. An article dated within the last fortnight keeps the date it has, because the gate holds a new
article's sitemap date to its dateModified. The privacy page says in words which day its version is dated, so that sentence
moves too.
"""
import glob, os, re, subprocess, sys
from datetime import datetime, timedelta, timezone
try:
    from zoneinfo import ZoneInfo
    NOW = datetime.now(ZoneInfo("Australia/Melbourne"))
except Exception:
    NOW = datetime.now(timezone(timedelta(hours=11)))

DAY = sys.argv[1] if len(sys.argv) > 1 else NOW.strftime("%Y-%m-%d")
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def modified(name):
    m = re.search(r'"dateModified":\s*"(\d{4}-\d\d-\d\d)', open(name, encoding="utf-8").read())
    return m.group(1) if m else ""


recent = (datetime.strptime(DAY, "%Y-%m-%d") - timedelta(days=14)).strftime("%Y-%m-%d")
stamped = ["faq.html", "commercial-law.html", "wills-and-estates.html", "family-law.html", "fees.html"] + sorted(glob.glob("service-*.html"))
moved = [f for f in sorted(glob.glob("insight-*.html") + glob.glob("resource-*.html")) if modified(f) < recent]
kept = [f for f in sorted(glob.glob("insight-*.html")) if f not in moved]
moved += ["index.html", "insights.html", "about.html", "contact.html", "privacy.html", "referrals.html", "resources.html"]
for command in (["stamp", DAY] + stamped, ["lastmod", DAY] + moved):
    done = subprocess.run([sys.executable, "-B", "scripts/fees.py"] + command)
    if done.returncode:
        sys.exit(done.returncode)
privacy = open("privacy.html", encoding="utf-8").read()
said = "This version is dated %d %s." % (int(DAY[8:10]), datetime.strptime(DAY, "%Y-%m-%d").strftime("%B %Y"))
privacy, found = re.subn(r"This version is dated \d{1,2} [A-Z][a-z]+ \d{4}(?=[.,])", said[:-1], privacy)
if found != 1:
    sys.exit("privacy.html should say once which day its version is dated, and says it %d times" % found)
open("privacy.html", "w", encoding="utf-8").write(privacy)
print("privacy.html: %s" % said)
about = open("about.html", encoding="utf-8").read()
about, found = re.subn(r'("dateModified":\s*")\d{4}-\d\d-\d\d', r"\g<1>" + DAY, about)
if found != 1:
    sys.exit("about.html should carry one dateModified in its markup, and carries %d" % found)
open("about.html", "w", encoding="utf-8").write(about)
print("about.html: dateModified %s" % DAY)
print("kept as they are, published since %s: %s" % (recent, ", ".join(kept) or "none"))
