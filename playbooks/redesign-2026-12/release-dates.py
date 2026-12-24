#!/usr/bin/env python3
"""Moves every page's dates on the day the December 2026 design is published. Run it once, from the repository root:

    python3 playbooks/redesign-2026-12/release-dates.py            today in Melbourne

The FAQ page, the three practice hubs, the fees page and the service pages carry a visible or marked up date for their
own words, so they are stamped. Articles, checklists and the other pages changed only in what they say about the firm,
so their sitemap date moves and nothing says their law was read again. An article published within the last fortnight
keeps the date it has, because the gate holds a new article's sitemap date to its dateModified.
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
print("kept as they are, published since %s: %s" % (recent, ", ".join(kept) or "none"))
