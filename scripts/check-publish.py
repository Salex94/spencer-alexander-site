#!/usr/bin/env python3
"""Pre-publish gate for a new insight article.

    python3 scripts/check-publish.py            # checks the newest article
    python3 scripts/check-publish.py <slug>     # e.g. child-support-australia

Encodes the mechanical parts of the weekly publishing specification so
compliance does not depend on anyone remembering them. Every check that can be
verified by machine is verified here. Exit status 0 = safe to publish.

Judgement calls this CANNOT check, which still need a human or a careful read:
  - whether every legal claim is actually true
  - whether the topic genuinely avoids rehashing an existing article
  - whether the writing is any good
"""

import glob
import hashlib
import html as html_mod
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

PHONE_TEL = "tel:+61391258355"
PHONE_TEXT = "(03) 9125 8355"
EMAIL = "contact@spenceralexander.com.au"
BASE = "https://www.spenceralexander.com.au/"

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def html_unescape(t):
    import html as _h
    return _h.unescape(t)


def read(path):
    return open(path, encoding="utf-8").read()


def jsonld(html):
    out = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            out.append(json.loads(block))
        except json.JSONDecodeError as e:
            out.append(e)
    return out


def newest_article():
    best = (None, "")
    for f in glob.glob("insight-*.html"):
        m = re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})"', read(f))
        if m and m.group(1) > best[1]:
            best = (f, m.group(1))
    return best[0]


def service_law_month(page):
    """The month a service page's law was read, as YYYY-MM, where its content file gives it apart from the day the
    page was updated. None for any other page, and for a content file that does not give one."""
    path = os.path.join("playbooks", "service-content", page[:-5] + ".json")
    if not (page.startswith("service-") and os.path.exists(path)):
        return None
    return json.load(open(path, encoding="utf-8")).get("law_month")


def main():
    if not os.path.exists("insights.html"):
        print("error: run from the repo root")
        return 1

    page = ("insight-%s.html" % sys.argv[1]) if len(sys.argv) > 1 else newest_article()
    if not page or not os.path.exists(page):
        print("error: article not found: %s" % page)
        return 1

    art, newest_name = read(page), page
    ins = read("insights.html")
    idx = read("index.html")
    feed = read("feed.xml")
    smap = read("sitemap.xml")
    url = BASE + page          # canonical .html URL (SEO surfaces keep this)
    purl = "/" + page[:-len(".html")]  # clean URL used by clickable links

    # ---- JSON-LD -------------------------------------------------------
    blocks = jsonld(art)
    bad = [b for b in blocks if isinstance(b, json.JSONDecodeError)]
    check("article JSON-LD parses", not bad, str(bad[0]) if bad else "%d blocks" % len(blocks))
    types = [b.get("@type") for b in blocks if isinstance(b, dict)]
    check("article has Article + BreadcrumbList", "Article" in types and "BreadcrumbList" in types, str(types))

    article_ld = next((b for b in blocks if isinstance(b, dict) and b.get("@type") == "Article"), {})
    iso = article_ld.get("datePublished", "")
    check("datePublished present", bool(iso), iso)
    check("dateModified >= datePublished", article_ld.get("dateModified", "") >= iso if iso else False,
          article_ld.get("dateModified", ""))
    check('inLanguage is en-AU', article_ld.get("inLanguage") == "en-AU", str(article_ld.get("inLanguage")))
    check("articleSection set", article_ld.get("articleSection") in
          ("Commercial Law", "Wills and Estates", "Family Law"), str(article_ld.get("articleSection")))
    # The firm publishes every article and the principal answers for it (Spencer, 31 Dec 2026: "Shift the website away
    # from revolving around me personally"), so the firm is the author and he is the accountable person.
    who_bad = []
    for f in sorted(glob.glob("insight-*.html")):
        a = next((b for b in jsonld(read(f)) if isinstance(b, dict) and b.get("@type") == "Article"), {})
        if (a.get("author") or {}).get("@id") != BASE + "#firm" or not a["author"].get("url") \
                or (a.get("accountablePerson") or {}).get("@id") != BASE + "about.html#spencer-alexander":
            who_bad.append(f)
    check("every article's author is the firm and its accountable person the principal", not who_bad, ", ".join(who_bad[:4]))
    check("mainEntityOfPage matches canonical", article_ld.get("mainEntityOfPage") == url,
          str(article_ld.get("mainEntityOfPage")))

    for b in blocks:
        if isinstance(b, dict) and b.get("@type") == "FAQPage":
            body = re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", " ", art, flags=re.S))      # the words, and not the markup that repeats them
            body = re.sub(r"\s+", " ", body.replace("&#39;", "'").replace("&amp;", "&"))
            missing = [q["name"] for q in b.get("mainEntity", [])
                       if q.get("name", "").replace("&", "&")[:45] not in body]
            check("FAQ questions appear in visible body", not missing, "; ".join(missing[:2]))

    # ---- dates consistent across every surface --------------------------
    if iso:
        d = datetime.strptime(iso, "%Y-%m-%d")
        visible = "%d %s %d" % (d.day, MONTHS[d.month - 1], d.year)
        utc = d.replace(hour=9) - timedelta(hours=10)
        rfc = "%s, %02d %s %d %02d:00:00 +0000" % (
            ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][utc.weekday()],
            utc.day, MONTHS[utc.month - 1], utc.year, utc.hour)
        check("visible date in article meta", visible in art, visible)
        # The sitemap entry for THIS article must carry a lastmod equal to
        # the article's dateModified (strengthened 5 Sep 2026: the old check
        # only looked for the published date anywhere in the file).
        entry = re.search(r"<url>\s*<loc>%s</loc>\s*<lastmod>([^<]+)</lastmod>" % re.escape(url), smap)
        want = article_ld.get("dateModified", iso)
        check("sitemap lastmod matches dateModified", bool(entry) and entry.group(1) == want,
              "%s vs %s" % (entry.group(1) if entry else "missing", want))
        check("feed pubDate (09:00 +1000 as UTC)", "<pubDate>%s</pubDate>" % rfc in (feed.split("<item>") + [""])[1], rfc)
        check("feed lastBuildDate matches", "<lastBuildDate>%s</lastBuildDate>" % rfc in feed, rfc)
        check("insights blogPost datePublished", '"%s", "datePublished": "%s"' % (page, iso) in
              ins.replace(BASE, ""), iso)

    # ---- listing surfaces ----------------------------------------------
    hero = re.search(r'<article class="featured">.*?</article>', ins, re.S)
    check("article is insights.html hero", bool(hero) and ('href="%s"' % purl) in hero.group(0))
    items = feed.find("<item>")
    check("article first in feed.xml", items > 0 and feed.find("insight-", items) == feed.find(page, items) > 0)
    first_item = feed.split("<item>")[1] if "<item>" in feed else ""
    check("article is FIRST feed item", page in first_item)
    check("article in llms.txt", page in read("llms.txt") if os.path.exists("llms.txt") else True)

    # Owner approval 1 Sep 2026: every article is linked from the Related
    # reading list of its practice-area page (its internal-authority hub).
    # Since 31 Dec 2026 the list stands in the hub's content file under "related", and every article is held to it.
    HUBS = {"Commercial Law": "commercial-law", "Wills and Estates": "wills-and-estates", "Family Law": "family-law"}
    unlinked = []
    for f in sorted(glob.glob("insight-*.html")):
        sec = re.search(r'"articleSection": "([^"]+)"', read(f))
        hub = HUBS.get(sec.group(1) if sec else "")
        if not hub or 'href="/%s"' % f[:-5] not in re.search(r"<main.*?</main>", read(hub + ".html"), re.S).group(0):
            unlinked.append("%s from %s" % (f, hub or "an unknown section"))
    check("every article is linked from its practice page", not unlinked, ", ".join(unlinked[:4]))

    teaser = re.search(r'<section class="[^"]*" id="home-insights".*?</section>', idx, re.S)
    teaser = teaser.group(0) if teaser else ""
    cards = re.findall(r'<article>(<div class="reads__pic"><picture>(?:(?!</div>).)*</picture></div>)<span class="label">([^<]+)</span><h3 class="reads__t"><a href="(/insight-[^"#?]+)">([^<]+)</a></h3><p class="reads__m">([^<]+)</p></article>', teaser, re.S)
    beneath, cards = [c[0] for c in cards], [c[1:] for c in cards]
    check("the front page names exactly three articles", len(cards) == 3 == teaser.count("<article>"), str(len(cards)))
    check("article is the first the front page names", bool(cards) and cards[0][1] == purl, str([x[1] for x in cards]))
    # and they are the three newest, each with its own area, headline and day (31 Dec 2026)
    newest, told = [], []
    for f in glob.glob("insight-*.html"):
        a = next((b for b in jsonld(read(f)) if isinstance(b, dict) and b.get("@type") == "Article"), {})
        day = a.get("datePublished", "")
        newest.append((day, a.get("articleSection"), "/" + f[:-5], a.get("headline"), "%d %s %s" % (int(day[8:]), MONTHS[int(day[5:7]) - 1], day[:4]) if day else ""))
    newest.sort(reverse=True)
    told = [(sec, to, html_mod.unescape(t), day) for sec, to, t, day in cards]
    check("the front page names the three newest articles as they name themselves", told == [x[1:] for x in newest[:3]], str(told[:1]))
    # each stands beneath its own article's photograph, with the same words for a visitor who cannot see it (31 Dec 2026)
    own = []
    for (sec, to, t, day), pic in zip(cards, beneath):
        body = read(to[1:] + ".html").split('<figure class="article-figure">')[-1]
        want = re.search(r'<img src="(assets/photos/[\w-]+\.jpg)" alt="([^"]*)"', body)
        if not want or '<img src="%s" alt="%s"' % want.groups() not in pic:
            own.append(to)
    check("each article the front page names stands beneath its own photograph", len(cards) == 3 and not own, ", ".join(own))

    order = re.findall(r'"datePublished": "(\d{4}-\d{2}-\d{2})"', ins)
    check("insights blogPost newest-first", order == sorted(order, reverse=True), str(order[:3]))

    # ---- well-formedness, links, assets ---------------------------------
    for f in ("feed.xml", "sitemap.xml"):
        try:
            ET.parse(f)
            check("%s well-formed" % f, True)
        except ET.ParseError as e:
            check("%s well-formed" % f, False, str(e))

    # Clean links ("/contact") are served by GitHub Pages from contact.html,
    # so resolve them against the file that will actually be served.
    def resolves(href):
        path = href.split("#")[0].split("?")[0]
        if path in ("", "/"):
            return os.path.exists("index.html")
        path = path.lstrip("/")
        return os.path.exists(path) or ("." not in os.path.basename(path)
                                        and os.path.exists(path + ".html"))

    broken = [h for h in set(re.findall(r'href="(?!https?:|tel:|mailto:)([^"]+)"', art))
              if not resolves(h)]
    check("internal links resolve", not broken, ", ".join(broken))
    missing_img = [s for s in set(re.findall(r'src="(?!https?:)([^"]+)"', art))
                   if not os.path.exists(s.split("?")[0])]
    check("local assets exist", not missing_img, ", ".join(missing_img))
    check("no external in-page <img>", not re.search(r'<img[^>]+src="https?:', art))

    # Owner instruction 15 Aug 2026 (confirmed same day: applies to every
    # future edit and new page): clickable links show clean URLs with no
    # .html ("/contact", "/insight-<slug>"), while canonical, og:url, JSON-LD,
    # sitemap, feed and llms.txt keep the indexed .html addresses. GitHub
    # Pages serves both forms, so the indexed URLs never move.
    leaky = []
    for f in sorted(glob.glob("*.html")):
        n = len(re.findall(r'<a\s[^>]*href="(?!https?:)[^"]*\.html', read(f)))
        if n:
            leaky.append("%s: %d" % (f, n))
    check("clickable links extension-free (site-wide)", not leaky, "; ".join(leaky))
    check("canonical + og:url keep .html", ('rel="canonical" href="%s"' % url) in art
          and ('content="%s"' % url) in art, url)

    # The article template ships with a noindex robots meta (the template page
    # itself must not be indexed). A published article must have flipped it,
    # or the article silently never appears in search.
    rmeta = re.search(r'<meta name="robots" content="([^"]+)"', art)
    check("article robots meta allows indexing",
          bool(rmeta) and "index" in rmeta.group(1) and "noindex" not in rmeta.group(1),
          rmeta.group(1) if rmeta else "missing")

    # ---- house style ----------------------------------------------------
    check("byline present", 'Published by <a href="/about">Spencer Alexander Lawyers</a>' in art)
    check("phone + email match site", PHONE_TEL in art and PHONE_TEXT in art and EMAIL in art)
    check("disclaimer present", "general information only, not legal advice" in art)
    ref = read("index.html")
    check("stylesheet links match a current article",
          re.findall(r'<link rel="stylesheet"[^>]+>', art) == re.findall(r'<link rel="stylesheet"[^>]+>', ref))
    placeholders = [p for p in ("TODO", "Lorem", "{{", "PLACEHOLDER", "XXX") if p in art]
    check("no template placeholders", not placeholders, ", ".join(placeholders))

    # Owner instruction 6 Aug 2026: no dashes in the writing. Em dashes, en
    # dashes and spaced hyphens are banned everywhere in the article (title,
    # description, body, JSON-LD). Hyphenated compound words are still fine.
    # Articles published on or before 2026-08-06 predate the rule.
    if iso > "2026-08-06":
        dashes = [d for d in ("—", "–", " - ") if d in art]
        check("no dashes in writing (em/en/spaced hyphen)", not dashes,
              ", ".join(repr(d) for d in dashes))

    title = re.search(r"<title>(.*?)</title>", art)
    desc = re.search(r'<meta name="description" content="(.*?)">', art)
    check("title ends with firm suffix", title and title.group(1).endswith("| Spencer Alexander Lawyers"))
    check("meta description 120-160 chars", desc and 120 <= len(desc.group(1)) <= 160,
          str(len(desc.group(1)) if desc else 0))

    # Currency line: "as at <Month YYYY>" must be the month of dateModified
    # (added 5 Sep 2026: the template literal had propagated "July 2026" onto
    # articles published in March and onto ones modified in September).
    cm = re.search(r"reflects the law applying in Victoria as at ([A-Z][a-z]+ \d{4})", art)
    dm = article_ld.get("dateModified", iso)
    want_month = "%s %s" % (["January", "February", "March", "April", "May", "June", "July",
                              "August", "September", "October", "November", "December"][int(dm[5:7]) - 1], dm[:4]) if dm else ""
    check("currency line month matches dateModified", bool(cm) and cm.group(1) == want_month,
          "%s vs %s" % (cm.group(1) if cm else "missing", want_month))

    m = re.search(r'<div class="article__body">(.*?)<p class="article-sources"', art, re.S)
    words = len(re.sub(r"<[^>]+>", " ", m.group(1)).split()) if m else 0
    check("body word count 1100-1900", 1100 <= words <= 1900, "%d words" % words)

    # ---- one photograph per article -------------------------------------
    rc = os.system("python3 scripts/check-article-images.py >/dev/null 2>&1")
    check("every article has its own photograph", rc == 0,
          "run scripts/check-article-images.py for detail")

    # A page marked as changed after it was published shows readers the same day (25 Dec 2026)
    unseen, notes = [], []
    for f in sorted(glob.glob("insight-*.html") + glob.glob("resource-*.html")):
        h = read(f)
        # the template explains itself in long comments, one of which gives an updated line as its example (26 Dec 2026)
        notes += [f for c in re.findall(r"<!--(.*?)-->", h, re.S) if len(c.split()) > 12][:1]
        h = re.sub(r"<!--.*?-->", "", h, flags=re.S)
        first, last = [re.search(r'"%s":\s*"([^"]+)"' % k, h).group(1) for k in ("datePublished", "dateModified")]
        said = re.search(r'Updated <time datetime="([^"]+)"', h)
        if (said.group(1) if said else first) != last:
            unseen.append(f)
    check("articles and checklists show the day they were updated", not unseen, "; ".join(unseen[:3]))
    check("no article or checklist keeps the template's working notes", not notes,
          "; ".join(notes[:3]) + ": take out the long comments that came with _article-template.html" if notes else "")

    # ---- resource pages (added 1 Sep 2026: the gate was blind to them) ---
    for rf in sorted(glob.glob("resource-*.html")):
        res = read(rf)
        rurl = BASE + rf
        rblocks = jsonld(res)
        rbad = [b for b in rblocks if isinstance(b, json.JSONDecodeError)]
        rtypes = [b.get("@type") for b in rblocks if isinstance(b, dict)]
        check("%s JSON-LD parses" % rf, not rbad, str(rbad[0]) if rbad else "%d blocks" % len(rblocks))
        check("%s has BreadcrumbList + a main type" % rf,
              "BreadcrumbList" in rtypes and any(t in rtypes for t in ("HowTo", "FAQPage", "Article")),
              str(rtypes))
        check("%s canonical + og:url keep .html" % rf,
              ('rel="canonical" href="%s"' % rurl) in res and ('content="%s"' % rurl) in res, rurl)
        rmeta2 = re.search(r'<meta name="robots" content="([^"]+)"', res)
        check("%s robots meta allows indexing" % rf,
              bool(rmeta2) and "noindex" not in rmeta2.group(1), rmeta2.group(1) if rmeta2 else "missing")
        rtitle = re.search(r"<title>(.*?)</title>", res)
        check("%s title ends with firm suffix" % rf,
              rtitle and rtitle.group(1).endswith("| Spencer Alexander Lawyers"))
        check("%s disclaimer present" % rf, "general information only, not legal advice" in res)
        check("%s in sitemap" % rf, ("<loc>%s</loc>" % rurl) in smap)
        check("%s in llms.txt" % rf, rf in read("llms.txt") if os.path.exists("llms.txt") else True)
        check("%s listed on resources hub" % rf,
              os.path.exists("resources.html") and 'href="/%s"' % rf[:-len(".html")] in read("resources.html"))
        rdate = re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})"', res)
        if rdate and rdate.group(1) > "2026-08-06":
            rdashes = [d for d in ("—", "–", " - ") if d in res]
            check("%s no dashes in writing" % rf, not rdashes, ", ".join(repr(d) for d in rdashes))

    # ---- faq.html schema (added 1 Sep 2026: edited weekly, was ungated) --
    if os.path.exists("faq.html"):
        fq = read("faq.html")
        fblocks = jsonld(fq)
        fbad = [b for b in fblocks if isinstance(b, json.JSONDecodeError)]
        check("faq.html JSON-LD parses", not fbad, str(fbad[0]) if fbad else "")
        fpage = next((b for b in fblocks if isinstance(b, dict) and b.get("@type") == "FAQPage"), {})
        qs = fpage.get("mainEntity", [])
        visible = len(re.findall(r"<details", fq))
        check("faq.html question count matches visible entries", len(qs) == visible,
              "%d in JSON-LD, %d visible" % (len(qs), visible))
        unanswered = [q.get("name", "?")[:40] for q in qs
                      if not q.get("acceptedAnswer", {}).get("text", "").strip()]
        check("faq.html every question answered", not unanswered, "; ".join(unanswered[:2]))
        names = [q.get("name", "").strip().lower() for q in qs]
        dups = sorted({n for n in names if names.count(n) > 1})
        check("faq.html no duplicate questions", not dups, "; ".join(dups[:2]))

    # ---- site-wide link and asset resolution (added 1 Sep 2026) ----------
    wide_broken, wide_missing = [], []
    for f in sorted(glob.glob("*.html")):
        if f == "_article-template.html":
            continue
        body = read(f)
        for h in set(re.findall(r'href="(?!https?:|tel:|mailto:|#)([^"]+)"', body)):
            if not resolves(h):
                wide_broken.append("%s -> %s" % (f, h))
        for s in set(re.findall(r'src="(?!https?:|data:)([^"]+)"', body)):
            if not os.path.exists(s.split("?")[0].lstrip("/")):
                wide_missing.append("%s -> %s" % (f, s))
    check("internal links resolve (site-wide)", not wide_broken, "; ".join(wide_broken[:4]))

    # Fragment links land on a real id (added 9 Nov 2026, when the audit linked
    # every quoted price to its own row on /fees): /page#id and #id must find
    # id="id" on the target page, or the reader lands at the top of the page.
    ids_of, frag_bad = {}, []
    def page_ids(name):
        if name not in ids_of:
            ids_of[name] = set(re.findall(r'\sid="([^"]+)"', read(name))) if os.path.exists(name) else None
        return ids_of[name]
    for f in sorted(glob.glob("*.html")):
        if f == "_article-template.html":
            continue
        body = read(f)
        for path, frag in set(re.findall(r'href="(/[a-z0-9-]*|)#([^"]+)"', body)):
            target = f if path == "" else ("index.html" if path == "/" else path.lstrip("/") + ".html")
            ids = page_ids(target)
            if ids is not None and frag not in ids:
                frag_bad.append("%s -> %s#%s" % (f, path, frag))
    check("fragment links land on a real id (site-wide)", not frag_bad, "; ".join(sorted(frag_bad)[:4]))

    # Spencer's condition of 26 Sep 2026 for publishing Sources lines: an Act relied on for
    # more than eight provisions is named alone, so no line becomes a wall of numbers. The
    # playbook never carried it and twelve live lines had drifted past it by 9 Nov 2026.
    def _provisions(spec):
        spec = re.sub(r"\b(sections?|clauses?|rules?|regulations?|items?|Orders?|Divisions?|Parts?|Schedule \w+|Subdivision \S+)\b", " ", spec)
        n = 0
        for it in [x.strip() for x in re.split(r",| and ", spec) if x.strip()]:
            m = re.match(r"^(\d+)([A-Z]*)\s+to\s+(\d+)([A-Z]*)", it)
            if m:
                a, b = int(m.group(1)), int(m.group(3))
                n += (ord(m.group(4)[-1]) - ord(m.group(2)[-1]) + 1) if (a == b and m.group(2) and m.group(4)) else max(2, b - a + 1)
            elif re.search(r"\w", it):
                n += 1
        return n
    walls = []
    for f in sorted(glob.glob("insight-*.html") + glob.glob("resource-*.html") + glob.glob("service-*.html")):
        h = read(f)
        m = re.search(r'class="article-sources"[^>]*>(.*?)</p>', h, re.S) or re.search(r"<p[^>]*>\s*Sources:(.*?)</p>", h, re.S)
        if not m:
            continue
        t = re.sub(r"^Sources:\s*", "", html_mod.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()).rstrip(".")
        for entry in t.split(";"):
            em = re.match(r"\s*(.*?\(\w+\))\s*,?\s*(.*)$", entry)
            if em and em.group(2) and _provisions(em.group(2)) > 8:
                walls.append("%s: %s" % (f, em.group(1)))
    check("Sources lines name an Act alone past eight provisions", not walls, "; ".join(walls[:3]))
    check("local assets exist (site-wide)", not wide_missing, "; ".join(wide_missing[:4]))

    # A page, a picture or a script that git has not been given is missing from the live site, however well the page looks here (1 Jan 2027: two new pictures of the first screen had not been given
    # to it). Where git does not answer, as in a plain copy of the folder, nothing is said.
    held = set(subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split("\n"))
    asked = set(glob.glob("*.html")) | set(glob.glob("assets/film/*"))
    for f in sorted(glob.glob("*.html")) + sorted(glob.glob("styles/*.css") + glob.glob("scripts/*.js")):
        asked |= {a for a in re.findall(r"(?<![\w-])(?:assets|styles|scripts)/[\w./-]+\.\w+", read(f)) if os.path.exists(a)}
    lacking = sorted(asked - held) if len(held) > 1 else []
    check("git holds every file the pages ask for", not lacking, ", ".join(lacking[:4]) + " would be missing from the live site. Run git add first")

    # Site chrome and house style on the core pages (added 5 Sep 2026 with the
    # v3 redesign): every page shares one footer and mobile call bar, carries a
    # skip link and a main landmark, no page describes the firm as a
    # specialist (the firm holds no accredited specialisation), and the core
    # pages carry no dash punctuation (owner instruction 6 Aug 2026, applied
    # site-wide in the 5 Sep 2026 review).
    core = ["index.html", "family-law.html", "wills-and-estates.html", "commercial-law.html",
            "about.html", "contact.html", "faq.html", "insights.html", "resources.html",
            "privacy.html", "thank-you.html", "404.html", "_article-template.html",
            "fees.html", "referrals.html"]   # added 9 Nov 2026
    ref_foot = re.search(r'<footer class="site-footer">.*?</footer>', idx, re.S)
    odd_foot, no_skip, specialist, dashed = [], [], [], []
    for f in sorted(glob.glob("*.html")):
        body = read(f)
        foot = re.search(r'<footer class="site-footer">.*?</footer>', body, re.S)
        if ref_foot and (not foot or foot.group(0) != ref_foot.group(0)):
            odd_foot.append(f)
        if body.count('class="skip-link"') != 1 or body.count('<main id="main">') != 1:
            no_skip.append(f)
        if f in core:
            if re.search(r"specialis", body, re.I):
                specialist.append(f)
        if "\u2014" in body or "\u2013" in body:
            dashed.append(f)
    check("footer identical on every page", not odd_foot, ", ".join(odd_foot[:4]))
    check("exactly one skip link + main landmark on every page", not no_skip, ", ".join(no_skip[:4]))
    check("no specialist wording on core pages", not specialist, ", ".join(specialist[:4]))
    check("no dashes on any page", not dashed, ", ".join(dashed[:4]))

    # Meta descriptions on indexable pages other than articles sit between
    # 120 and 160 characters (added 8 Sep 2026: eight pages had drifted to
    # between 165 and 180 and were being truncated in results).
    off_desc = []
    for f in sorted(glob.glob("*.html")):
        if f.startswith("insight-") or f == "_article-template.html":
            continue
        body = read(f)
        if re.search(r'<meta name="robots" content="[^"]*noindex', body):
            continue
        d = re.search(r'<meta name="description" content="(.*?)">', body)
        if not d or not 120 <= len(html_mod.unescape(d.group(1))) <= 160:
            off_desc.append("%s (%d)" % (f, len(html_mod.unescape(d.group(1))) if d else 0))
    check("page descriptions 120-160 chars (site-wide)", not off_desc, ", ".join(off_desc[:4]))

    # Every article lead answers the title question first and stays short:
    # at most 70 words in the article__lead paragraph (added 8 Sep 2026 when
    # every lead was rewritten to open with the direct answer).
    long_lead = []
    for f in sorted(glob.glob("insight-*.html")):
        m = re.search(r'<p class="article__lead">(.*?)</p>', read(f), re.S)
        words = len(re.sub(r"<[^>]+>", " ", m.group(1)).split()) if m else 0
        if not m or words > 70:
            long_lead.append("%s (%d)" % (f, words))
    check("article lead at most 70 words (site-wide)", not long_lead, ", ".join(long_lead[:4]))

    # Each article opening is lifted whole by answer engines, which fill a gap
    # with another country's law, so it names Victoria, Australia, a court or an
    # Act with its year (added 24 Dec 2026, when every opening already did).
    whose = re.compile(r"Victoria|Australia|(?:Act|Rules|Regulations) (?:19|20)\d\d|(?:Supreme|Family) Court|VCAT")
    unnamed = []
    for f in sorted(glob.glob("insight-*.html")):
        m = re.search(r'<p class="article__lead">(.*?)</p>', read(f), re.S)
        if m and not whose.search(re.sub(r"<[^>]+>", " ", m.group(1))):
            unnamed.append(f)
    check("article lead says whose law it states (site-wide)", not unnamed, ", ".join(unnamed[:4]))

    # Every article carries a related reading block and an honest read time
    # (added 8 Sep 2026 with the top tier benchmark round).
    no_related, bad_time = [], []
    for f in sorted(glob.glob("insight-*.html")):
        body = read(f)
        if 'class="related__link"' not in body:
            no_related.append(f)
        m = re.search(r'<div class="article__body">(.*?)<p class="article-sources"', body, re.S)
        rt = re.search(r"(\d+) min read", body)
        if not (m and rt):
            bad_time.append("%s: no body or no read time found" % f)
        else:
            words = len(re.sub(r"<[^>]+>", " ", m.group(1)).split())
            want = max(3, round(words / 230))
            if abs(int(rt.group(1)) - want) > 1:
                bad_time.append("%s (%s vs %d)" % (f, rt.group(1), want))
    check("every article has related reading", not no_related, ", ".join(no_related[:4]))
    check("article read times match their length", not bad_time, ", ".join(bad_time[:4]))

    # A listing card shows the article's own read time (added 28 Sep 2026, when
    # fourteen cards on insights.html were found a minute or two behind).
    arts_rt = {f[:-5]: (re.search(r"(\d+) min read", read(f)) or [None, None])[1] for f in glob.glob("insight-*.html")}
    card_drift = []
    for lp in ("insights.html", "index.html"):
        cards = re.split(r'<(?:article|a) class="(?:post-card|feature|insight-card|teaser)[^"]*"', read(lp))[1:]
        for c in cards:
            h = re.search(r'href="/(insight-[a-z0-9-]+)"', c); t = re.search(r"(\d+) min read", c)
            if h and t and arts_rt.get(h.group(1)) != t.group(1):
                card_drift.append("%s %s" % (lp, h.group(1)))
    check("listing read times match the articles", not card_drift, ", ".join(card_drift[:4]))

    ins = read("insights.html"); wordless = []
    cards = re.findall(r'<div class="(?:post-card|featured)__body"([^>]*)>.*?href="/(insight-[^"]+)"', ins, re.S)
    for attrs, page in cards:
        b = re.search(r'data-words="([a-z0-9 ]+)"', attrs)
        if not b or len(b.group(1).split()) < 6:
            wordless.append(page)
    check("every card on the articles page carries the words clients use", len(cards) == len(glob.glob("insight-*.html")) and not wordless,
          ", ".join(wordless[:4]) or "%d cards" % len(cards))
    also = re.findall(r'<p class="find__also[^"]*"([^>]*)>', ins)
    named = [s for a in also for s in " ".join(re.findall(r'data-(?:article|after)="([^"]+)"', a)).split()]
    astray = [s for s in named if not os.path.exists("insight-%s.html" % s)]
    lines = re.findall(r'<p class="find__also[^"]*"[^>]*>(.*?)</p>', ins)
    check("the lines beneath the articles search stand once each and name real articles", len(also) > 3 and len(named) > 3 and not astray and len(lines) == len(set(lines)), ", ".join(astray) or "%d lines" % len(lines))
    astray = []
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f); top = re.findall(r'<p class="article-work"><a class="more" href="([^"]+)">Our work: ([^<]+)</a></p>', h)
        foot = re.search(r'<div class="article-foot">\s*<a class="more" href="([^"]+)">([^<]+)</a>', h)
        offered = re.findall(r'<p class="find__also" data-after="(?:[^"]* )?%s(?: [^"]*)?" hidden>Our work: <a href="([^"]+)">' % re.escape(f[8:-5]), ins)
        if len(top) != 1 or not foot or foot.groups() != top[0] or not set(offered) & {top[0][0], top[0][0].split("#")[0]}:
            astray.append(f)
    check("every article leads to the firm's own page on its subject, at its head, at its foot and in the search", not astray, ", ".join(astray[:4]))
    astray = [f for f in sorted(glob.glob("resource-*.html")) if len(re.findall(r'<p class="article-work"><a class="more" href="/service-[^"]+">Our work: [^<]+</a></p>', read(f))) != 1]
    check("every checklist leads to the firm's own page on its subject near its opening", not astray and glob.glob("resource-*.html"), ", ".join(astray))
    danger = re.search(r'<p class="find__also[^"]*" data-article="intervention-orders"[^>]*data-words="([^"]+)"[^>]*hidden>(.*?)</p>', ins, re.S)
    check("words of danger bring up 000, 1800RESPECT and the Quick exit", bool(danger) and "violence" in danger.group(1).split()
          and all(x in danger.group(2) for x in ('href="tel:000"', 'href="tel:1800737732"', "data-quick-exit")))
    kinds = dict(re.findall(r'data-(words|unless|quiet)="([^"]+)"', next((x for x in also if 'data-article="intervention-orders"' in x), "")))
    trade = set(" ".join(w for attrs, page in cards if '"articleSection": "Commercial Law"' in read(page + ".html") for w in re.findall(r'data-(?:words|first)="([^"]+)"', attrs)).split())
    alarm = sorted(set(kinds.get("words", "").split()) & (trade | set(kinds.get("unless", "").split()) | set(kinds.get("quiet", "").split())))
    check("a search about a business never reads as danger", len(kinds) == 3 and len(trade) > 50 and not alarm and "risk = risk || lines.some(function (l) { return l.first && same(q, l.words); })" in read("scripts/insights.js"), ", ".join(alarm))
    check("what a visitor types is never put in the address", 'set("find"' not in read("scripts/insights.js") and 'history.replaceState(find.value' in read("scripts/insights.js") and "find.value" not in read("scripts/site.js"))

    # FAQ schema answers must be the visible answers, word for word (added 8 Sep
    # 2026: an answer engine that finds the schema and the page disagreeing
    # trusts neither).
    faq = read("faq.html"); drift = []
    def plain(t):
        t = re.sub(r"</?(?:a|strong|em|span|time)\b[^>]*>", "", html_unescape(t))
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()
    ld = [b for b in jsonld(faq) if isinstance(b, dict) and b.get("@type") == "FAQPage"]
    items = re.findall(r'<summary class="faq-q">(.*?)</summary>\s*<div class="faq-a">(.*?)</div>\s*</details>', faq, re.S)
    visible = {plain(q): plain(a) for q, a in items}
    for q in (ld[0].get("mainEntity", []) if ld else []):
        name = plain(q.get("name", "")); ans = plain(q.get("acceptedAnswer", {}).get("text", ""))
        if name not in visible:
            drift.append("missing on page: %s" % name[:40])
        elif visible[name] != ans:
            drift.append("differs: %s" % name[:40])
    check("FAQ schema answers match the visible answers", ld and not drift, "; ".join(drift[:3]))

    # ---- 9 Sep 2026: GEO verification round ------------------------------
    # The same FAQ equality on every article (h3.article-q + p) and hub.
    sdrift = []
    for f in sorted(glob.glob("insight-*.html")) + ["family-law.html", "commercial-law.html", "wills-and-estates.html"]:
        h = read(f)
        if f.startswith("insight-"):
            pairs = [(q, " ".join(re.findall(r'<p>(.*?)</p>', a, re.S)))     # an answer may run to more than one paragraph
                     for q, a in re.findall(r'<h3 class="article-q"[^>]*>(.*?)</h3>((?:\s*<p>.*?</p>)+)', h, re.S)]
        else:
            pairs = re.findall(r'<summary class="faq-q">(.*?)</summary>\s*<div class="faq-a">(.*?)</div>\s*</details>', h, re.S)
        vis = {plain(q): plain(a) for q, a in pairs}
        if vis and not any(isinstance(b, dict) and b.get("@type") == "FAQPage" for b in jsonld(h)):
            sdrift.append("%s has questions and no FAQPage" % f)
        for b in jsonld(h):
            if isinstance(b, dict) and b.get("@type") == "FAQPage":
                for q in b.get("mainEntity", []):
                    name = plain(q.get("name", "")); ans = plain(q.get("acceptedAnswer", {}).get("text", ""))
                    if name not in vis:
                        sdrift.append("%s missing: %s" % (f, name[:30]))
                    elif vis[name] != ans:
                        sdrift.append("%s differs: %s" % (f, name[:30]))
    check("FAQ schema answers match the visible answers (site-wide)", not sdrift, "; ".join(sdrift[:3]))
    # A reader is never asked the same question twice on one page (31 Dec 2026)
    twice = []
    same = lambda t: re.sub(r"[^a-z0-9 ]", "", plain(t).lower())
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f)
        heads = {same(x) for x in re.findall(r"<h[12][^>]*>(.*?)</h[12]>", h, re.S)}
        twice += ["%s: %s" % (f, plain(q)[:50]) for q in re.findall(r'<h3 class="article-q"[^>]*>(.*?)</h3>', h, re.S) if same(q) in heads]
    check("no closing question repeats a heading of its article", not twice, "; ".join(twice[:3]))

    # The menus (31 Dec 2026). Spencer's order is always Commercial Law, Wills and Estates, Family Law. The header is one set
    # of menus on every page, each with the area's advice, its disputes and a way in by what has happened, and every service
    # page stands in the menu of its own area. The phone menu, the footer and the front page keep the same order.
    ORDER = ["/commercial-law", "/wills-and-estates", "/family-law"]
    def unmarked(h, tag):
        nav = re.search(tag, h, re.S)
        return re.sub(r' class="is-active"| aria-current="page"', "", nav.group(0)) if nav else ""
    menu_bad = []
    work_nav, firm_nav, phone_nav = r'<nav class="site-nav site-nav--work".*?</nav>', r'<nav class="site-nav site-nav--firm".*?</nav>', r'<nav class="mobile-menu".*?</nav>'
    home_menus = [unmarked(idx, t) for t in (work_nav, firm_nav, phone_nav)]
    groups = re.findall(r'<div class="site-nav__group"><a href="([^"]+)">[^<]+</a>\s*<div class="site-nav__menu">(.*?)</div>\s*</div></div>', home_menus[0], re.S)
    if [g[0] for g in groups] != ORDER:
        menu_bad.append("the header's order is %s" % [g[0] for g in groups])
    for hub, menu in groups:
        cols = [(re.search(r"<span>([^<]+)</span>", x), re.findall(r'<a href="([^"]+)"', x)) for x in re.split(r"<div>", menu)[1:]]
        if len(cols) != 3 or [x[0].group(1) if x[0] else "" for x in cols][1:] != ["Disputes and litigation", "If this has happened"] or min(len(x[1]) for x in cols) < 3:
            menu_bad.append(hub + " does not show advice, disputes and what has happened")
        for f in glob.glob("service-*.html"):
            crumb = re.search(r'<nav class="crumbs".*?</nav>', read(f), re.S)
            if crumb and 'href="%s"' % hub in crumb.group(0) and '"/%s"' % f[:-5] not in menu:
                menu_bad.append("%s is not in the menu of %s" % (f, hub))
    for f in sorted(glob.glob("*.html")):
        if [unmarked(read(f), t) for t in (work_nav, firm_nav, phone_nav)] != home_menus or not all(home_menus):
            menu_bad.append("%s has menus of its own" % f)
    for where, part in (("the phone menu", home_menus[2]), ("the footer", (re.search(r'<footer.*?</footer>', idx, re.S) or [""])[0]),
                        ("the front page", (re.search(r'<section class="areas.*?</section>', idx, re.S) or [""])[0])):
        if [x for x in re.findall(r'href="(/[a-z-]+)"', part) if x in ORDER] != ORDER:
            menu_bad.append(where + " keeps another order")
    check("the menus are one set on every page, in the firm's order, and hold every service page", not menu_bad, "; ".join(menu_bad[:3]))

    # Any other "as at Month YYYY" inside an article must agree with its
    # currency line (the child support article once carried two months).
    cur_bad = []
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f)
        cm = re.search(r"reflects the law applying in Victoria as at ([A-Z][a-z]+ \d{4})", h)
        # case-insensitive from 9 Nov 2026: a sentence opening "As at August 2026"
        # escaped the check and left the child support article two months behind.
        others = set(re.findall(r"(?i)\bas at ([A-Z][a-z]+ \d{4})", h))
        if cm and others - {cm.group(1)}:
            cur_bad.append("%s: %s" % (f, ", ".join(sorted(others - {cm.group(1)}))))
    check("every dated currency phrase matches the currency line", not cur_bad, "; ".join(cur_bad[:3]))

    # The currency line's month equals the month of dateModified on every article, checklist and
    # service page, not only on the newest article (added 23 Nov 2026: a price change dated in a
    # later month could leave forty pages saying the law was read in an earlier one, unseen).
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
              "October", "November", "December"]
    cur_all = []
    for f in sorted(glob.glob("insight-*.html") + glob.glob("resource-*.html") + glob.glob("service-*.html")):
        h = read(f)
        cm = re.search(r"reflects the law applying in Victoria as at ([A-Z][a-z]+ \d{4})", h)
        dms = {"%s %s" % (months[int(mo) - 1], y) for y, mo in re.findall(r'"dateModified":\s*"(\d{4})-(\d{2})-\d{2}"', h)}
        if service_law_month(f):
            continue            # its content file says the month its law was read; held to the ledger further down
        if cm and dms and dms != {cm.group(1)}:
            cur_all.append("%s: line %s, dates %s" % (f, cm.group(1), ", ".join(sorted(dms))))
    check("currency line month matches dateModified on every page", not cur_all, "; ".join(cur_all[:3]))

    # A practice hub's closing line makes two statements: the day the page was updated and the month its law
    # was read. The weekly article routine adds a link to a hub and moves its date without reading its law
    # again, so the day follows the page's date and the month only has to be no later than it. The month moves
    # when the hub's law is read again and the page is dated with --law-read.
    hub_close = []
    for f in ("family-law.html", "wills-and-estates.html", "commercial-law.html"):
        h = read(f)
        fp = next((b for b in jsonld(h) if isinstance(b, dict) and b.get("@type") == "FAQPage"), {})
        day = fp.get("dateModified", "")
        shown = re.findall(r'updated on <time datetime="(\d{4}-\d{2}-\d{2})">([^<]*)</time>', h)
        cm = re.findall(r"reflects the law applying in Victoria as at ([A-Z][a-z]+) (\d{4})", h)
        fix = "run python3 scripts/fees.py stamp with today's date in Melbourne and %s" % f
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day) or not shown or len(cm) != 1 or cm[0][0] not in months:
            hub_close.append("%s: needs one closing line with its updated day and the month its law was read" % f)
        elif any(s != (day, "%d %s %s" % (int(day[8:10]), months[int(day[5:7]) - 1], day[:4])) for s in shown):
            hub_close.append("%s: the page says updated on %s, and its date is %s: %s"
                             % (f, ", ".join(sorted({s[1] for s in shown})), day, fix))
        elif (int(cm[0][1]), months.index(cm[0][0]) + 1) > (int(day[:4]), int(day[5:7])):
            hub_close.append("%s: law read in %s %s, after the page's date %s" % (f, cm[0][0], cm[0][1], day))
    check("hub closing line gives the page's date, and a month for its law no later", not hub_close,
          "; ".join(hub_close[:3]))

    # An Article's wordCount is the gate's own count of its body (added 23 Nov 2026)
    wc_bad = []
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f)
        m = re.search(r'<div class="article__body">(.*?)<p class="article-sources"', h, re.S)
        wc = re.search(r'"wordCount":\s*(\d+)', h)
        if not (m and wc):
            wc_bad.append("%s: no body or no count found" % f)
        elif len(re.sub(r"<[^>]+>", " ", m.group(1)).split()) != int(wc.group(1)):
            wc_bad.append("%s: %s in the schema, %d counted" % (f, wc.group(1), len(re.sub(r"<[^>]+>", " ", m.group(1)).split())))
    check("Article wordCount equals the body count", not wc_bad, "; ".join(wc_bad[:3]))

    # Every page loads the stylesheets and the script at the keys the home page carries, and every rail card
    # ends with the line the article template carries (added 23 Nov 2026: an article merged from an older
    # main kept the old keys and the old line, and nothing stopped it).
    def keys_of(h):
        return tuple(re.findall(r'(?:styles/styles\.css|styles/site\.css|scripts/site\.js)\?v=(\d+)', h))
    home_keys = keys_of(read("index.html"))
    key_bad = [f for f in sorted(glob.glob("*.html")) if keys_of(read(f)) != home_keys]
    check("every page carries the home page's stylesheet and script keys", len(home_keys) == 3 and not key_bad,
          ", ".join(key_bad[:4]))

    # A browser keeps a file for ten minutes under the number it was asked for by, so a file that has changed never goes out under the number it has on the live site, or a visitor who was here a moment ago
    # meets the new page with the old styles (1 Jan 2027: a copy made before another change of that evening carried the very number the live site had just given to a different file). It is measured against
    # origin/main, so fetch that first. Where there is no such branch, as in a plain copy of the folder, nothing is said.
    def live(f):
        r = subprocess.run(["git", "show", "origin/main:" + f], capture_output=True)
        return r.stdout if r.returncode == 0 else None
    number_bad = []
    for f, page in (("styles/styles.css", "index.html"), ("styles/site.css", "index.html"), ("scripts/site.js", "index.html"), ("scripts/city.js", "index.html"), ("scripts/film.js", "index.html"),
                    ("scripts/enquiry.js", "contact.html"), ("scripts/insights.js", "insights.html")):
        was, key = live(f), re.compile(re.escape(f) + r"\?v=(\d+)")
        now, then = key.search(read(page)), key.search((live(page) or b"").decode("utf-8", "replace"))
        if not now:
            number_bad.append("%s is linked from %s without a number" % (f, page))
        elif was is not None and then and was != open(f, "rb").read() and int(now.group(1)) <= int(then.group(1)):
            number_bad.append("%s has changed and is still number %s" % (f, now.group(1)))
    reel, then = re.search(r'"\.mp4\?v=(\d+)"', read("scripts/film.js")), re.search(r'"\.mp4\?v=(\d+)"', (live("scripts/film.js") or b"").decode("utf-8", "replace"))
    if not reel:
        number_bad.append("the footage has no number in scripts/film.js")
    elif then and int(reel.group(1)) <= int(then.group(1)) and any((live(f) or b"") != open(f, "rb").read() for f in sorted(glob.glob("assets/film/*.mp4"))):
        number_bad.append("the footage has changed and is still number %s" % reel.group(1))
    check("a file that has changed has a new number", not number_bad, "; ".join(number_bad[:3]))

    # Every page that asks for an enquiry ends in the same few lines: a heading, one calm sentence, the number, the enquiry
    # button beside a request for an appointment, and the address (31 Dec 2026). The contact page is itself the form, and the
    # privacy policy and the pages an enquirer lands on afterwards ask for nothing. A page of the older design fails.
    close_bad = []
    OLDER = ("masthead", "assets/dawn/", "aside class=\"rail", "rail-card", "pagehero", "related__arrow", "faq-q__ic", "article-author", "close__say")
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        kept = [x for x in OLDER if x in h]
        if kept:
            close_bad.append("%s keeps %s from an older design" % (f, kept[0]))
        if f in ("404.html", "contact.html", "privacy.html", "thank-you.html"):
            continue
        end = re.search(r'<section class="close (?:close--river )?night" aria-labelledby="close-h">(?:(?!</section>).)*</section>\s*</main>', h, re.S)
        end = end.group(0) if end else ""
        asks = re.findall(r'<a class="btn(?: btn--primary)?" href="([^"]+)">([^<]+)</a>', end)
        want = [("/contact#enquiry", "Send an enquiry"), ("/contact#appointment", "Request an appointment")]
        if f == "referrals.html":       # an adviser writes an email with the matter in it
            want, asks = "Email a referral", asks[0][1] if asks and asks[0][0].startswith("mailto:contact@spenceralexander.com.au?subject=") else ""
        if 'href="tel:+61391258355" aria-label="Call (03) 9125 8355">(03) 9125 8355</a>' not in end or asks != want \
                or end.count('<p class="lead">') != 1 or 'href="mailto:contact@spenceralexander.com.au' not in end:
            close_bad.append(f + " closes without the number, the two buttons, the address or its one sentence")
    check("every page closes on one sentence, the number, the enquiry button and the address", not close_bad, "; ".join(close_bad[:4]))

    # Security (31 Dec 2026). The host sends no security headers, so every page carries the policy itself, and it allows no
    # style or script written into a page but the few lines in the head, each named by its own hash.
    import base64
    import hashlib
    safe_bad, policies = [], set()
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        body = re.sub(r"<!--.*?-->", "", h, flags=re.S)
        pol = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]+)">', body)
        policies.add(pol.group(1) if pol else f)
        inline = [s for t, s in re.findall(r"<script(?![^>]*\ssrc=)([^>]*)>(.*?)</script>", body, re.S) if "application/ld+json" not in t]
        hashes = ["'sha256-%s'" % base64.b64encode(hashlib.sha256(s.encode()).digest()).decode() for s in inline]
        if not pol or body.index(pol.group(0)) > body.index('rel="preload"') or [x for x in hashes if x not in pol.group(1)] or "unsafe" in (pol.group(1) if pol else ""):
            safe_bad.append(f + ": the policy is missing, late or does not name a script of the page")
        if re.search(r"<[a-z][^>]*\s(?:style|on[a-z]+)=[\"']", re.sub(r"<script.*?</script>", "", body, flags=re.S)) or "<style" in body:
            safe_bad.append(f + ": a style or a handler is written into the page, which the policy blocks")
        if re.search(r'<(?:script|iframe|img|source|link rel="(?:stylesheet|preload)")[^>]*(?:src|href|srcset)="(?:https?:)?//', body):
            safe_bad.append(f + ": loads something from another site")
        for a in re.findall(r"<a\b[^>]*target=\"_blank\"[^>]*>", body):
            if "noopener" not in a:
                safe_bad.append(f + ": a new window without noopener")
    check("every page carries one security policy and nothing it blocks", len(policies) == 1 and not safe_bad, "; ".join(sorted(set(safe_bad))[:3]) or "%d policies" % len(policies))

    # The principal's admission date stands nowhere (Spencer, 31 Dec 2026: "Remove my admission date throughout the entire
    # website"). The year 2018 stays only where it belongs to an Act, Rules or Regulations, or is a day of publication.
    adm_bad = []
    ADM = re.compile(r"(?i)\b(?:admitted (?:as an? |to practi|on|since|in (?:19|20))|admission (?:year|date|to practi|as a)|year of admission|(?:since|in|from) 2018\b|practi[cs](?:ed|ing) (?:law )?since)")
    for f in sorted(glob.glob("*.html")) + ["llms.txt", "feed.xml", "sitemap.xml"] + glob.glob("assets/*.vcf"):
        raw = html_unescape(read(f))
        for m in ADM.finditer(re.sub(r"<[^>]+>", " ", raw) + " " + " ".join(re.findall(r'content="([^"]*)"', raw))):
            around = m.string[max(0, m.start() - 60):m.end() + 60]
            if not re.search(r"(?i)admitted (?:to|in|into) (?:evidence|hospital)|of a debt", around):
                adm_bad.append("%s: %s" % (f, " ".join(around.split())))
        for m in re.finditer(r"\b2018\b", re.sub(r"<[^>]+>", "", raw)):
            around = m.string[max(0, m.start() - 90):m.end() + 8].replace("\u00a0", " ")
            if not re.search(r"(?:Act|Rules|Regulations|Code)[ -]?2018|acts?/[a-z0-9-]*2018|rules/[a-z0-9-]*2018|\w-2018", around):
                adm_bad.append("%s: %s" % (f, " ".join(around.split())))
    check("the principal's admission date stands nowhere on the site", not adm_bad, "; ".join(adm_bad[:3]))

    # What the feed, llms.txt and the articles page say of an article is what its own page says of itself, because those copies are
    # the ones nobody reads again when a page is corrected. A card may instead carry one plain sentence of its own.
    said_bad = []
    words_of = lambda t: " ".join(html_unescape(re.sub(r"<[^>]+>", "", t)).replace("\u00a0", " ").split())
    feed_all, llms_all, cards_all = read("feed.xml"), read("llms.txt"), read("insights.html")
    for f in sorted(glob.glob("insight-*.html") + glob.glob("resource-*.html")):
        d = re.search(r'<meta name="description" content="([^"]*)"', read(f))
        d = words_of(d.group(1)) if d else ""
        line = re.search(r"\]\([^)]*/%s\): (?:Published [^.]*\. )?(.*)" % re.escape(f), llms_all)
        if not line or words_of(line.group(1)) != d:
            said_bad.append("llms.txt describes %s in other words than its page" % f)
        item = re.search(r"<item>(?:(?!</item>).)*?/%s(?:(?!</item>).)*</item>" % re.escape(f), feed_all, re.S)
        if item and words_of(re.search(r"<description>(.*?)</description>", item.group(0), re.S).group(1)) != d:
            said_bad.append("feed.xml describes %s in other words than its page" % f)
    for t in re.findall(r'<p class="(?:post-card|featured)__excerpt">(.*?)</p>', cards_all, re.S):
        if len(words_of(t)) > 160:
            said_bad.append("a card runs past 160 characters: " + words_of(t)[:60])
    check("the feed, llms.txt and the cards say what each article says of itself", not said_bad and "<item>" in feed_all, "; ".join(said_bad[:3]))

    # The enquiry form (31 Dec 2026). It writes the enquiry out as an email of the visitor's own to the firm, so no outside
    # company ever holds one, and none can be lost by a service that has stopped. Its fields and the four answers about safety
    # keep the names and the words the firm's mailbox and its automatic reply know.
    form = re.search(r"<form.*?</form>", read("contact.html"), re.S)
    form = form.group(0) if form else ""
    names = re.findall(r'\sname="([^"]+)"', form)
    need = ("request", "appointment", "best_time_to_call", "name", "phone", "email", "matter", "safe_to_contact", "message")
    safe = [html_unescape(x) for x in re.findall(r'<option value="([^"]*)"', (re.search(r'<select[^>]*name="safe_to_contact".*?</select>', form, re.S) or [""])[0]) if x]
    script = read("scripts/enquiry.js")
    check("the enquiry form keeps its fields and its safety answers, and offers the words to copy",
          not [x for x in need if x not in names]
          and safe == ["Yes, email or a message is fine", "Phone me, but do not leave a message", "Email only", "Phone only, please do not email"]
          and "data-ready" in form and "data-copy" in form and 'href="tel:+61391258355"' in form
          and 'to = "contact@spenceralexander.com.au"' in script and "A copy stays in your sent mail" in form,
          "missing: %s; %d safety answers" % (", ".join(x for x in need if x not in names) or "nothing", len(safe)))
    # Without its script the form still opens an email, from the address on its button. An email address on the form itself
    # makes many versions of Chrome tell the visitor, beside the field, that the form is not secure.
    out_bad = [] if re.search(r'<button[^>]*type="submit"[^>]*formaction="mailto:contact@spenceralexander\.com\.au\?subject=Website%20enquiry"', form) else ["the form's button does not open an email when its script is missing"]
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        for tag in re.findall(r"<form\b[^>]*>", h):
            to = re.search(r'\saction="([^"]*)"', tag)
            if to:
                out_bad.append("%s sends a form to %s, and the address belongs on its button" % (f, to.group(1)[:60]))
        for to in re.findall(r'\sformaction="([^"]*)"', h):
            if not to.startswith("mailto:contact@spenceralexander.com.au"):
                out_bad.append("%s sends a form to %s" % (f, to[:60]))
        if re.search(r"formsubmit\.co|formspree|web3forms", h, re.I):
            out_bad.append(f + " names an outside form service")
        pol = re.search(r'Content-Security-Policy" content="([^"]+)"', h)
        if pol and ("http" in pol.group(1) or "form-action 'self' mailto:;" not in pol.group(1)):
            out_bad.append(f + ": the policy lets a page reach another site")
    # The footage of the film is the one thing a script asks for. It comes from this site, and nothing goes out with the asking but the place to go on from
    asking = 'fetch(src, have ? { headers: { Range: "bytes=" + have + "-" } } : {})'
    for f in glob.glob("scripts/*.js"):
        text = read(f)
        if f == "scripts/film.js" and text.count("film.open(") == text.count('film.open(file("h264"), ') == text.count('file = function (k) { return "/assets/film/film-" + ') == 1:
            text = text.replace(asking, "", 1)
        if re.search(r"formsubmit|XMLHttpRequest|sendBeacon|\bfetch\s*\(|[.'\x22]fetch\b|WebSocket|EventSource|importScripts", text):
            out_bad.append(f + " sends something from the page")
    check("nothing a visitor types goes to any outside company", not out_bad, "; ".join(out_bad[:3]))

    # One firm entity: every JSON-LD object carrying the #firm @id must agree
    # with the full node on index.html on every property it repeats.
    FIRM = BASE + "#firm"
    canon = next((b for b in jsonld(read("index.html")) if isinstance(b, dict) and b.get("@id") == FIRM), None)
    def _walk(o, out):
        if isinstance(o, dict):
            if o.get("@id") == FIRM and len(o) > 1:
                out.append(o)
            for v in o.values():
                _walk(v, out)
        elif isinstance(o, list):
            for v in o:
                _walk(v, out)
    firm_bad = []
    for f in sorted(glob.glob("*.html")):
        nodes = []
        _walk(jsonld(read(f)), nodes)
        for n in nodes:
            for k, v in n.items():
                if k in ("@id", "@context") or canon is None or k not in canon:
                    continue
                if isinstance(v, dict) and set(v) == {"@id"}:
                    continue
                if canon[k] != v:
                    firm_bad.append("%s %s" % (f, k))
    check("firm node consistent across pages", canon is not None and not firm_bad, "; ".join(sorted(set(firm_bad))[:4]))

    # Dates that answer engines read: the FAQ page's visible reviewed date,
    # the FAQPage nodes on faq.html and the hubs against the sitemap, the
    # llms.txt Last updated line, and the Open Graph article dates.
    FULL = ["January", "February", "March", "April", "May", "June", "July",
            "August", "September", "October", "November", "December"]
    smap_all = read("sitemap.xml")
    fq = read("faq.html")
    fld = next((b for b in jsonld(fq) if isinstance(b, dict) and b.get("@type") == "FAQPage"), {})
    rv = re.search(r"<span>Updated (\d{1,2}) ([A-Z][a-z]+) (\d{4})</span>", fq)
    got = "%s-%02d-%02d" % (rv.group(3), FULL.index(rv.group(2)) + 1, int(rv.group(1))) if rv and rv.group(2) in FULL else ""
    check("faq.html reviewed date matches its FAQPage dateModified", got and got == fld.get("dateModified"),
          "%s vs %s" % (got, fld.get("dateModified")))
    hub_bad = []
    for hub in ("faq.html", "family-law.html", "commercial-law.html", "wills-and-estates.html"):
        fp = next((b for b in jsonld(read(hub)) if isinstance(b, dict) and b.get("@type") == "FAQPage"), {})
        entry = re.search(r"<url>\s*<loc>%s</loc>\s*<lastmod>([^<]+)</lastmod>" % re.escape(BASE + hub), smap_all)
        if not (fp.get("dateModified") and fp.get("author") and fp.get("publisher") and entry and entry.group(1) == fp["dateModified"]):
            hub_bad.append(hub)
    check("FAQPage nodes carry author, publisher and the sitemap date", not hub_bad, ", ".join(hub_bad))
    lu = re.search(r"Last updated: (\d{1,2}) ([A-Z][a-z]+) (\d{4})", read("llms.txt"))
    lu_iso = "%s-%02d-%02d" % (lu.group(3), FULL.index(lu.group(2)) + 1, int(lu.group(1))) if lu and lu.group(2) in FULL else ""
    newest = max(re.findall(r"<lastmod>(\d{4}-\d{2}-\d{2})</lastmod>", smap_all))
    check("llms.txt Last updated matches the newest sitemap lastmod", lu_iso == newest, "%s vs %s" % (lu_iso, newest))
    og_bad = []
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f)
        a = next((b for b in jsonld(h) if isinstance(b, dict) and b.get("@type") == "Article"), {})
        pt = re.search(r'property="article:published_time" content="([^"]+)"', h)
        mt = re.search(r'property="article:modified_time" content="([^"]+)"', h)
        if not (pt and mt and pt.group(1) == a.get("datePublished") and mt.group(1) == a.get("dateModified", a.get("datePublished"))):
            og_bad.append(f)
    check("Open Graph article dates match the Article schema", not og_bad, ", ".join(og_bad[:3]))

    # Sources (26 Sep 2026): an article dated from 28 Sep 2026 must end with a
    # Sources line linking the authorised legislation, and any article carrying
    # one must mirror it in its Article schema as citation entries, one per link.
    src_bad = []
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f)
        a = next((b for b in jsonld(h) if isinstance(b, dict) and b.get("@type") == "Article"), {})
        line = re.search(r'<p class="article-sources"[^>]*>(.*?)</p>', h, re.S)
        cites = a.get("citation") or []
        if a.get("datePublished", "") >= "2026-09-28" and not line:
            src_bad.append(f + " has no Sources line")
            continue
        if line:
            links = re.findall(r'href="(https://www\.legislation\.(?:vic\.)?gov\.au/[^"]+)"', line.group(1))
            urls = [c.get("url") for c in cites if isinstance(c, dict)]
            if not links or sorted(set(links)) != sorted(set(urls)):
                src_bad.append(f + " Sources links and citation entries differ")
    check("article Sources lines link legislation and match the schema", not src_bad, "; ".join(src_bad[:3]))

    # English only (Spencer, 28 Sep 2026: "We are an Australian law firm based in English and
    # should only provide English content / services"). No page in another language, no language
    # alternates, no text in a non Latin script, and no offer of a translator or interpreter.
    lang_bad = []
    if glob.glob("zh/*.html") or os.path.isdir("zh"):
        lang_bad.append("zh/ exists")
    for f in sorted(glob.glob("*.html")) + ["llms.txt", "sitemap.xml", "feed.xml"]:
        if not os.path.exists(f):
            continue
        h = read(f)
        if f.endswith(".html") and '<html lang="en-AU"' not in h:
            lang_bad.append(f + " not lang en-AU")
        if "hreflang" in h:
            lang_bad.append(f + " has hreflang")
        if re.search(r"[\u2e80-\u9fff\uac00-\ud7af\uff00-\uffef]", h):
            lang_bad.append(f + " has text in another script")
        txt = re.sub(r"<[^>]+>", " ", h)
        if re.search(r"(?i)\b(mandarin|cantonese)\b", txt) or re.search(
                r"(?i)\b(translators?|interpreters?|translation services?)\s+(is |are )?available|\b(provide|arrange|offer)s?\s+(a |an )?(translators?|interpreters?)\b", txt):
            lang_bad.append(f + " offers another language")
    check("English only: no other language, alternates or translator offer", not lang_bad, "; ".join(lang_bad[:4]))

    # Nothing about AI (Spencer, 28 Sep 2026: "I don't want any comments re AI on the website"). No
    # page, llms.txt, feed or contact card mentions AI or any AI product, in text or in schema.
    ai_bad = []
    AI_RX = re.compile(r"\bAI\b|(?i:artificial intelligence|machine learning|chatgpt|chatbot|large language model|generative|openai|anthropic)")
    for f in sorted(glob.glob("*.html")) + ["llms.txt", "feed.xml", "robots.txt"] + glob.glob("assets/*.vcf"):
        if not os.path.exists(f) or f.startswith("_"):
            continue
        txt = re.sub(r"<[^>]+>", " ", read(f)) if f.endswith(".html") else read(f)
        txt += " " + " ".join(re.findall(r'content="([^"]*)"', read(f)))
        m = AI_RX.search(txt)
        if m:
            ai_bad.append("%s mentions %r" % (f, m.group(0)))
    check("no mention of AI anywhere on the site", not ai_bad, "; ".join(ai_bad[:4]))

    # Nothing sells (Spencer, 25 December 2026). No page, content file, llms.txt, feed, script or contact card says that a
    # call or a meeting with the firm is free or carries no obligation, that a visitor speaks with a lawyer, or that a reply
    # comes by a promised time. Each sentence is read by itself, in the page and in its markup, so that ordinary words pass:
    # a period of business days in a statement of law, what happens at a first meeting with a lawyer, a tax-free lump sum,
    # the duty lawyer at a court, and a helpline that is free to call.
    MEET = r"\b(?:call|conversation|consultation|meeting|appointment|chat|discussion)s?\b"
    LAWYER = r"(?:a|an|our|one of our|the firm's|senior)\s+(?!(?:duty|independent|separate|different|legal aid)\b)(?:\w+\s+){0,2}?lawyers?\b(?!\s+of\s+(?:your|their)\s+own\b)"
    FREE = [re.compile(x, re.I) for x in (
        MEET + r"[^.?!]{0,50}?\b(?:is|are|comes?)\s+(?:\w+\s+){0,2}?(?:free|complimentary)\b(?!\s+(?:to|from)\b)",
        r"\b(?:free|complimentary)(?:,?\s+(?:and|first|initial|introductory|confidential|phone|telephone|video|legal|no[- ]obligation|\d+[- ]minute))*\s+" + MEET,
        MEET + r"[^.?!]{0,30}?\b(?:(?:carr(?:y|ies)|with|at|of|is)\s+no|without(?:\s+any)?)\s+(?:obligation|cost|charge)\b",
        r"\bno[- ]obligation\s+(?:\w+\s+)?(?:" + MEET + r"|enquir|quote|assessment|review|advice)|\bobligation[- ]free\b",
        MEET + r"[^.?!]{0,30}?\b(?:costs?\s+(?:you\s+)?nothing|nothing\s+to\s+pay)\b",
        r"\b(?:no\s+(?:charge|cost|fee)|(?:not|never|don't)\s+charge(?:\s+you)?)\s+for\s+(?:\w+\s+){1,3}?" + MEET)]
    LAWYERS = [re.compile(x, re.I) for x in (
        r"(?:^|\b(?:you|and|or|then|callers?|clients?|visitors?|(?<!right )to)\s+)(?:(?:please|you'll|will|can|may|should|always|also|first|then)\s+)*"
        r"(?:speaks?|talks?|deals?)\s+(?:(?:directly|straight|immediately|first|today|now|it|things|this|through|over)\s+)*(?:with|to)\s+" + LAWYER,
        r"\b(?:a|our|one of our)\s+(?:\w+\s+)?lawyers?\s+(?:(?:will|can|may|always|personally|then)\s+)*(?:(?:calls?|rings?|phones?)\s+you\b|picks?\s+up\b|"
        r"(?:answers?|reads?|returns?|takes?)\s+(?:(?:the|your|every|each|all)\s+(?:\w+\s+)?(?:phone|telephone|calls?|enquir\w+)|(?:your|every|each|all)\s+(?:emails?|messages?))\b|"
        r"repl(?:y|ies)\b(?=\s*$|[.,;]|\s+(?:to\s+(?:you|every|each|all)\b|within|the\s+same|the\s+next)))",
        r"\b(?:enquir\w+|calls?|emails?|messages?|telephone|phone)\b[^.?!]{0,40}?\b(?:(?:answered|read|returned|taken|handled)\s+by|(?:goes|go|comes?)\s+(?:straight\s+|directly\s+)?to)\s+" + LAWYER)]
    WHEN = (r"(?:(?:(?:within|in|inside|under|by|on)\s+)?(?:the\s+)?(?:same|next)\s+(?:business\s+|working\s+)?day\b|(?:within|in|inside|under)\s+(?:just\s+|only\s+)?"
            r"(?:(?:one|two|three|[123]|a|a\s+single|a\s+few)\s+(?:business\s+|working\s+)?days?|(?:an|one|the|a\s+few|24|48)\s+hours?)\b)")
    PROMISES = [re.compile(x, re.I) for x in (
        r"(?<!\bus )\b(?:within|in|inside|under)\s+(?:just\s+|only\s+)?(?:one|1|a(?:\s+single)?)\s+(?:business|working)\s+day\b",
        r"^(?:one|1|a\s+single)\s+(?:business|working)\s+day\W*$|\b(?:one|1|single|24|same)[- ](?:business[- ]|working[- ])?(?:day|hour)[- ](?:reply|response|answer|turn\s?-?around)\b",
        r"\b(?:we|enquir\w+|calls?|emails?|messages?)\b[^.?!]{0,60}?\b(?:repl(?:y|ies|ied)|respond(?:s|ed)?|answer(?:s|ed)?|return(?:s|ed)?|get\s+back|be\s+in\s+touch|(?:call|phone|ring)\s+you)\b[^.?!]{0,40}?" + WHEN,
        r"\b(?:(?:an?|our|the)\s+(?:\w+\s+)?(?:reply|response|answer)|hear\s+from\s+us)\b[^.?!]{0,30}?" + WHEN)]
    OURS = re.compile(r"\b(?:we|us|our|enquir\w+|your\s+(?:call|email|message))\b", re.I)
    LAW = re.compile(r"\b(?:must|ha(?:s|ve)\s+to|requires?|required|Act|Regulations|Rules|sections?|[Cc]ourt|[Rr]egistry|[Rr]egistrar|[Tt]ribunal|VCAT|ASIC|landlord|tenant|employer|bank|fund|creditor)\b")
    THEIRS = re.compile(r"\b(?:1800|1300|Legal\s+Aid|Public\s+Advocate|Lifeline|[Hh]elpline|community\s+legal|Relationship\s+Centre)")

    HINT, calm = re.compile(r"lawyer|free|complimentary|obligation|charge|cost|nothing|fee|day|hour", re.I), set()

    def sells(text):
        """The first sentence of a page or a file that sells in one of these ways, or None."""
        text = re.sub(r"<style.*?</style>|<svg.*?</svg>|<!--.*?-->", " ", text, flags=re.S)
        whole = re.sub(r"</?(?:a|abbr|b|em|i|small|span|strong|time)\b[^>]*>", "", text)
        for view in (text, whole):
            for one in re.split(r"(?<=[.?!])\s+|\n\s*\n|[<>\"\u201c\u201d|]|\\n", view):
                if one in calm:
                    continue
                raw, one = one, " ".join(html_unescape(one).replace("\u2019", "'").split())
                if not HINT.search(one):
                    calm.add(raw)
                    continue
                if any(x.search(one) for x in LAWYERS) or (any(x.search(one) for x in FREE) and (OURS.search(one) or not THEIRS.search(one))):
                    return one
                # a promised time, unless the sentence states a duty or a period the law sets on somebody else
                if any(x.search(one) for x in PROMISES) and (OURS.search(one) or not LAW.search(one)):
                    return one
                calm.add(raw)
        return None

    sell_bad = []
    for f in sorted(glob.glob("*.html")) + sorted(glob.glob("playbooks/service-content/*.json")) + ["llms.txt", "feed.xml", "scripts/site.js"] + glob.glob("assets/*.vcf"):
        said = sells(read(f)) if os.path.exists(f) else None
        if said:
            sell_bad.append("%s says %r" % (f, said[:110]))
    check("nothing says a call is free, that you speak with a lawyer or when a reply comes", not sell_bad, "; ".join(sell_bad[:4]))

    # Quotation marks (24 Dec 2026). The site's fonts draw the keyboard apostrophe as a curly one, but a font cannot tell an
    # opening quotation mark from a closing one, so the words themselves carry the curly pair.
    quote_bad = []
    for f in sorted(glob.glob("*.html")):
        if f.startswith("_"):
            continue
        words = re.sub(r"<[^>]*>", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", read(f), flags=re.S))
        m = re.search(r'"|&quot;|&#34;', words)
        m = m and re.search(r'.{0,30}(?:"|&quot;|&#34;).{0,30}', words[max(0, m.start() - 40):])
        if m:
            quote_bad.append("%s: %s" % (f, " ".join(m.group(0).split())))
    check("quotation marks in the words of every page are curly", not quote_bad, "; ".join(quote_bad[:4]))

    # A paragraph of 180 words is half a phone screen past what can be read at a glance (24 Dec 2026), so a long answer is
    # broken at its natural turns, with the words unchanged.
    long_bad = []
    for f in sorted(glob.glob("*.html")):
        if f.startswith("_"):
            continue
        for p in re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", re.sub(r"<script.*?</script>", " ", read(f), flags=re.S), re.S):
            n = len(re.sub(r"<[^>]+>", " ", p).split())
            if n > 180:
                long_bad.append("%s: %d words, %s" % (f, n, " ".join(re.sub(r"<[^>]+>", " ", p).split())[:60]))
    check("no paragraph runs past 180 words", not long_bad, "; ".join(long_bad[:4]))

    # Firm voice (Spencer, 8 Sep 2026, confirmed 9 Nov 2026: "the wording on the website is to refer
    # to lawyers, not to myself"). The site speaks of the firm's lawyers and never calls the firm a
    # sole practice or Spencer its only lawyer. "One lawyer" is not matched, because the articles use
    # it correctly: one lawyer cannot advise both parties to an agreement.
    voice_bad = []
    VOICE_RX = re.compile(r"(?i)\b(sole (practitioner|practice|lawyer|solicitor)|only (lawyer|solicitor)|single lawyer|lone lawyer|just one lawyer|one[- ]lawyer (firm|practice)|one[- ](person|man) (firm|practice)|(i|he) handles? every matter|handling every matter)\b")
    for f in sorted(glob.glob("*.html")) + ["llms.txt", "feed.xml"] + glob.glob("assets/*.vcf"):
        if not os.path.exists(f) or f.startswith("_"):
            continue
        txt = re.sub(r"<[^>]+>", " ", read(f)) if f.endswith(".html") else read(f)
        txt += " " + " ".join(re.findall(r'content="([^"]*)"', read(f)))
        m = VOICE_RX.search(txt)
        if m:
            voice_bad.append("%s says %r" % (f, m.group(0)))
    check("firm voice: never a sole practice or an only lawyer (site-wide)", not voice_bad, "; ".join(voice_bad[:4]))

    # Whether the site gives the firm's own fees is said once, in playbooks/fees.json. With prices withheld
    # (Spencer, 24 Dec 2026) the page explains how the firm charges, and this gate holds it to that in its own
    # words, apart from scripts/fees.py, so that a fault in one reading does not let a price through the other.
    withheld = json.load(open(os.path.join("playbooks", "fees.json"), encoding="utf-8")).get("prices") == "withheld"
    fees_html = read("fees.html")
    if withheld:
        body = re.sub(r"<table class=\"charges\">.*?</table>", " ", fees_html, flags=re.S)
        left = sorted(set(re.findall(r"\$\s?\d[\d,.]*\d|\$\d", body)))
        rows = re.findall(r'<tr id="charge-', fees_html)
        check("fees page gives no price of the firm's, and the table of court and ASIC charges",
              not left and len(rows) >= 5 and 'class="fee"' not in fees_html and "OfferCatalog" not in fees_html,
              "figures outside the table: %s; %d charges" % (", ".join(left[:4]) or "none", len(rows)))
    # Each price on fees.html shows the total including GST and, beneath it and less prominent, the
    # amount before GST (Spencer, 28 Sep 2026); the two must agree, so a price change moves both.
    from decimal import Decimal, ROUND_HALF_UP
    gst_bad = [] if withheld or re.search(r'<p class="fee__price">', fees_html) else ["fees.html shows no price"]
    for fid, total, before in re.findall(r'<div class="fee" id="(fee-[^"]+)">.*?<p class="fee__price">([^<]+)</p>(?:<p class="fee__gst">([^<]+)</p>)?', read("fees.html"), re.S):
        if fid == "fee-company-set-up":
            continue
        if not before:
            gst_bad.append(fid + " has no amount before GST"); continue
        t = Decimal(re.sub(r"[^\d.]", "", total))
        want = (t / Decimal("1.1")).quantize(Decimal("0.01"), ROUND_HALF_UP)
        want_s = ("from " if total.startswith("from") else "") + ("${:,.0f}".format(want) if want == want.to_integral() else "${:,.2f}".format(want)) + " plus GST"
        if before != want_s:
            gst_bad.append("%s shows %r, expected %r" % (fid, before, want_s))
    if not withheld:
        check("fees page amounts before GST match the totals", not gst_bad, "; ".join(gst_bad[:3]))

    # Every inline photograph is served as WebP with the JPEG as fallback
    # (9 Sep 2026: about half the image bytes above the fold). scripts/make-webp.py
    # writes the siblings; the <picture> form is in the template.
    webp_bad = []
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        for m in re.finditer(r'<img\b[^>]*\ssrc="(assets/[^"]+\.(?:jpg|jpeg|png))"', h):
            src = m.group(1)
            if src.startswith("assets/video/"):
                continue
            if f == "_article-template.html" and "{{" in src:
                continue   # the template's photograph placeholder (9 Nov 2026), filled per article
            if src.startswith("assets/melbourne/"):
                continue   # the building photographs of the design, held to their own check below
            sib = src.rsplit(".", 1)[0] + ".webp"
            before = h[max(0, m.start() - 600):m.start()]
            # the sibling may be one width among several in the source's srcset (28 Sep 2026)
            if not os.path.exists(sib) or not re.search(r'srcset="(?:[^"]*, )?%s(?: \d+w)?[",]' % re.escape(sib), before):
                webp_bad.append("%s %s" % (f, src))
            # an article's photograph also has a copy at 1280 pixels, so it stays sharp on a dense screen (24 Dec 2026)
            big = src.rsplit(".", 1)[0] + "-1280.webp"
            if src.startswith("assets/photos/") and not (os.path.exists(big) and big + " 1280w" in before):
                webp_bad.append("%s %s has no 1280 pixel copy: python3 scripts/make-webp.py --photo" % (f, src))
            # and on the home page and the articles page, where it is small, one at 520 pixels
            wee = src.rsplit(".", 1)[0] + "-520.webp"
            if src.startswith("assets/photos/") and f in ("index.html", "insights.html") and not (os.path.exists(wee) and wee + " 520w" in before):
                webp_bad.append("%s %s has no 520 pixel copy: python3 scripts/make-webp.py --photo" % (f, src))
    check("every in-page photograph has a WebP sibling", not webp_bad, "; ".join(webp_bad[:3]))

    # The picture an article names for a shared link and in its markup is its own photograph, 1200 by 630, on the firm's
    # own site, so a search engine credits the firm with it and it cannot vanish with its source (24 Dec 2026).
    share_bad = []
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f)
        named = set(re.findall(r'<meta (?:property="og:image"|name="twitter:image") content="([^"]+)"', h)) | set(re.findall(r'"image": "([^"]+)"', h))
        shown = re.search(r'<figure class="article-figure">[\s\S]*?<img src="assets/photos/((?:melbourne-)?[a-z0-9]+)(?:-\d)?\.jpg"', h)
        want = "https://www.spenceralexander.com.au/assets/photos/%s-1200.jpg" % (shown.group(1) if shown else "?")
        if named != {want} or not os.path.exists(want.split(".com.au/")[1]):
            share_bad.append("%s names %s" % (f, ", ".join(sorted(named - {want})) or "a picture that is not there"))
    check("an article's shared picture is its own photograph on this site", not share_bad, "; ".join(share_bad[:3]))

    # A screen reader hears a card by its title, so every card names itself by its own article, and no page uses one id
    # twice or points at one it does not have (24 Dec 2026)
    names_bad = []
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        ids = re.findall(r'\sid="([^"{]+)"', h)
        twice = sorted({i for i in ids if ids.count(i) > 1})
        lost = sorted({x for a in re.findall(r'aria-(?:labelledby|describedby|controls)="([^"{]+)"', h) for x in a.split()} - set(ids))
        if twice or lost:
            names_bad.append("%s %s" % (f, " ".join((twice + lost)[:3])))
        # an article's card is a block with one link, its title, which reaches over the whole card
        for card in re.findall(r'<(?:article|a) class="(?:post-card|featured)[^"]*".*?(?=<(?:article|a) class="post-card|</article>|</main>)', h, re.S):
            title = re.search(r'<h[23] class="(?:post-card|featured)__title"><a href="[^"]+">[^<]', card)
            if not title or len(re.findall(r"<a\b", card)) != 1:
                names_bad.append("%s card %s" % (f, (re.findall(r'href="([^"]+)"', card) or ["with no link"])[0]))
    check("every id is used once and every card's title is its one link", not names_bad, "; ".join(names_bad[:3]))

    # A question stands in the middle of three columns, so a tag set round some of its words would make a column of them and
    # break the rest letter by letter. The words of a question carry no tag of any kind (25 Dec 2026).
    split_q = []
    for f in sorted(glob.glob("*.html")):
        for q in re.findall(r'<summary class="faq-q">(.*?)</summary>', read(f), re.S):
            if "<" in q:
                split_q.append("%s: %s" % (f, re.sub(r"<[^>]+>", "", q).strip()[:60]))
    check("a question is one run of words with no tag inside it", not split_q, "; ".join(split_q[:3]))

    # The buildings (31 Dec 2026). Each practice and service page stands beneath its own photograph of Melbourne, and no two
    # share one, except that the page on intervention orders has none, because a person who reads it in danger needs the next
    # step and not a view. Every size and kind a page names is on hand, in AVIF and WebP with a JPEG behind them, with words
    # for a visitor who cannot see it, and nothing lies in the folder that no page shows.
    view_bad, views = [], {}
    for f in sorted(glob.glob("service-*.html") + [h + ".html" for h in HUBS.values()]):
        band = re.search(r'<div class="band"><picture>(.*?)</picture></div>', read(f), re.S)
        name = re.search(r'src="assets/melbourne/([a-z-]+)-\d+\.jpg"', band.group(1)) if band else None
        if f == "service-intervention-orders.html":
            if band:
                view_bad.append(f + " has a picture")
        elif not name:
            view_bad.append(f + " has no photograph")
        elif name.group(1) in views:
            view_bad.append("%s and %s share %s" % (views[name.group(1)], f, name.group(1)))
        else:
            views[name.group(1)] = f
    built = set()
    for f in sorted(glob.glob("*.html")):
        for pic in re.findall(r"<picture>.*?</picture>", read(f), re.S):
            named = re.findall(r"assets/melbourne/[a-z0-9-]+\.(?:avif|webp|jpg)", pic)
            built |= set(named)
            if f == "index.html" and 'class="hero__soft"' in pic and ' alt=""' in pic:
                continue                        # the city out of focus, for the first instants of the opening. The photograph itself comes over it
            if named and (not {"avif", "webp", "jpg"} <= {n.rsplit(".", 1)[1] for n in named} or not re.search(r'<img [^>]*\salt="(?:[^"]{12,})?"[^>]*\swidth="\d+"[^>]*\sheight="\d+"', pic)):
                view_bad.append("%s %s needs AVIF, WebP and JPEG, its size and words for it" % (f, named[-1]))
    lost, spare = sorted(p for p in built if not os.path.exists(p)), sorted(set(glob.glob("assets/melbourne/*")) - built - set(re.findall(r'"/(assets/melbourne/[a-z-]+\.webp)"', read("scripts/city.js"))))
    check("each practice and service page has its own photograph, and every picture is on hand", not view_bad and len(built) > 60 and not lost and not spare,
          "; ".join(view_bad[:3] + ["missing " + x for x in lost[:3]] + ["no page shows " + x for x in spare[:3]]))
    mark = re.search(r"<script>\(function \(d, w\) \{ try \{ var s = w\.sessionStorage.*?</script>", read("index.html").split("</head>")[0])
    no_mark = [f for f in sorted(glob.glob("*.html")) if mark.group(0) not in read(f).split("</head>")[0]] if mark else ["index.html"]
    check("every page keeps the promise of the Quick exit when Back is pressed", not no_mark, ", ".join(no_mark[:4]))

    # Google rating markup: every page that shows the rating must show the same
    # number, in the shape scripts/refresh-google-rating.py rewrites, and no
    # page may state the number of reviews (owner instruction, 5 Sep 2026).
    ratings, pages, counted = set(), 0, []
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        r = re.findall(r'data-google-rating[^>]*>([^<]*)<', h)
        if r:
            pages += 1
        ratings.update(r)
        if "data-google-reviews" in h or re.search(r"\b\d+ (client )?reviews\b", h):
            counted.append(f)
    ok = pages > 0 and len(ratings) == 1 and re.fullmatch(r"\d\.\d", next(iter(ratings)))
    check("Google rating markup consistent (site-wide)", ok, "%d pages, ratings %s" % (pages, sorted(ratings)))
    check("review count never stated on the site", not counted, ", ".join(counted[:4]))

    # JSON-LD objects must not repeat a key: parsers keep only the last value silently
    def _no_dup(pairs):
        seen = set()
        for k, _ in pairs:
            if k in seen:
                raise ValueError("duplicate JSON-LD key: " + k)
            seen.add(k)
        return dict(pairs)
    dups = []
    for f in sorted(glob.glob("*.html")):
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', read(f), re.S):
            try:
                json.loads(block, object_pairs_hook=_no_dup)
            except ValueError as e:
                dups.append("%s: %s" % (f, e))
    check("JSON-LD has no duplicate keys (site-wide)", not dups, "; ".join(dups[:3]))
    # The reviews (31 Dec 2026) are word for word what stands on Google, kept in playbooks/reviews.json, and none names the
    # principal, because Spencer asked for reviews that speak of the firm.
    kept_reviews = {r["text"]: r["name"] for r in json.load(open(os.path.join("playbooks", "reviews.json"), encoding="utf-8"))["reviews"]}
    sec = re.search(r'<section class="[^"]*" id="home-reviews".*?</section>', idx, re.S)
    sec = sec.group(0) if sec else ""
    shown_reviews = [(html_unescape(q).strip("\u201c\u201d"), html_unescape(n)) for q, n in re.findall(r"<blockquote>(.*?)</blockquote>\s*<figcaption>([^<,]+), Google review</figcaption>", sec, re.S)]
    rev_bad = [n for q, n in shown_reviews if kept_reviews.get(q) != n] + [n for q, n in shown_reviews if "Spencer" in q.replace("Spencer Alexander Lawyers", "")]
    elsewhere = [f for f in glob.glob("*.html") if f != "index.html" and "<blockquote" in read(f)]
    check("the reviews are the ones on record, word for word, and link to Google", len(shown_reviews) >= 3 and not rev_bad and not elsewhere
          and "search.google.com/local/reviews?placeid=" in sec, ", ".join(rev_bad + elsewhere) or "%d reviews" % len(shown_reviews))

    # Privacy link placement (owner correction 1 Sep 2026: footer Firm column
    # only, exactly once, never the navigation or mobile menu).
    nav_priv, foot_priv = [], []
    for f in sorted(glob.glob("*.html")):
        body = read(f)
        menus = re.findall(r'<nav class="(?:site-nav|mobile-menu)[^"]*".*?</nav>', body, re.S)
        if len(menus) != 3 or "/privacy" in "".join(menus):
            nav_priv.append(f)
        foot = re.search(r'<footer class="site-footer".*?</footer>', body, re.S)
        n = foot.group(0).count('<a href="/privacy">') if foot else 0
        if n != 1:
            foot_priv.append("%s: %d" % (f, n))
    check("privacy link never in navigation", not nav_priv, ", ".join(nav_priv[:4]))
    check("privacy link exactly once per footer", not foot_priv, ", ".join(foot_priv[:4]))

    # Any price the firm quotes outside fees.html must be one of its prices
    # (added 28 Sep 2026 when the articles and FAQ began quoting fixed fees):
    # only Spencer changes a price, and a changed price must change everywhere.
    fee_amounts = set(re.findall(r"\$[\d,]+", re.sub(r"<[^>]+>", " ", read("fees.html"))))
    stray_fee = []
    for f in sorted(glob.glob("*.html")):
        if f == "fees.html" or withheld:
            continue
        text = re.sub(r"<[^>]+>", " ", read(f))
        for sent in re.split(r"(?<=[.!?])\s+", text):
            if re.search(r"fixed fee|our own fee|our fee|fees page|including GST", sent, re.I):
                for amt in re.findall(r"\$[\d,]*\d", sent):
                    if amt not in fee_amounts:
                        stray_fee.append("%s %s" % (f, amt))
    if not withheld:
        check("prices quoted elsewhere match fees.html", not stray_fee, ", ".join(stray_fee[:4]))

    # While prices are withheld, no page, description, markup, feed item, llms.txt line, contact card, caption,
    # script or article template gives one. A dollar figure passes only where its own sentence is about a court,
    # a government body, a threshold in an Act or an example, and says nothing of what the firm charges.
    if withheld:
        ours = re.compile(r"\bfixed[- ]fees?\b|\bfixed price|\bour (?:\w+ ){0,2}(?:fee|fees|price|prices|rate|rates|charge|charges)\b(?! page)|\bwe charge\b"
                          r"|\bgst\b|\ban hour\b|\bper hour\b|\bhourly\b|\bper person\b|\bper party\b|\bpriceRange\b|\bminimum fee\b", re.I)
        given, seen_figures = [], 0
        for f in sorted(glob.glob("*.html") + glob.glob("assets/*.vcf") + glob.glob("assets/video/*.vtt")
                        + ["llms.txt", "feed.xml", "scripts/site.js"]):
            raw = read(f)
            for key in re.findall(r'"(price|minPrice|maxPrice|lowPrice|highPrice|priceRange|priceSpecification)"', raw):
                given.append("%s has %s in its markup" % (f, key))
            # a tag ends a sentence only where it ends a block, so a figure cannot hide behind a line break or a link
            text = re.sub(r"</(?:p|li|h[1-6]|td|th|tr|title|item|description|figcaption|summary|a class)[^>]*>|\\n|\"[,}\]]", ". ", raw)
            text = html_mod.unescape(re.sub(r"<[^>]+>", " ", text))
            for sent in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text)):
                figures = re.findall(r"(?:\$|AUD\s?)\s?\d[\d,.]*|\b\d[\d,]* dollars\b", sent)
                seen_figures += len(figures)
                # the line the Retail Leases Act draws at a tenant's occupancy costs is stated before GST, and is no fee
                if figures and ours.search(sent.replace("a year before GST", "a year") if "occupancy costs" in sent else sent):
                    given.append("%s: %s" % (f, sent.strip()[:120]))
        # the table of court charges alone holds figures, so a reading that finds none has stopped reading
        check("no page gives one of the firm's fees while prices are withheld", not given and seen_figures > 10,
              "; ".join(given[:3]) or "%d figures read" % seen_figures)

    # One maintained fee source (added 23 Nov 2026): playbooks/fees.json holds each fee once, and
    # scripts/fees.py ties every quoted figure on every page, in every meta description and JSON-LD
    # string, in llms.txt, feed.xml and the service content files, to the fee named beside it. The
    # check above passes any figure that some fee carries. This one also holds every sentence that
    # quotes a figure against playbooks/fees-renditions.json, the record of what each figure belongs
    # to, so a figure that is right for another fee, two figures swapped, or a new sentence nobody
    # has read fails until scripts/fees.py snapshot records it. It also fails a service page that
    # is not what its content file builds, and dates on the fees page that disagree.
    import importlib.util
    spec = importlib.util.spec_from_file_location("fees", os.path.join("scripts", "fees.py"))
    fees_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fees_mod)
    fee_problems = fees_mod.check(quiet=True)
    check("every fee rendition matches playbooks/fees.json", not fee_problems, "; ".join(fee_problems[:3]))
    # The yearly reading of the court and ASIC charges: shown here from three weeks before the period
    # ends, so that every routine sees it, and failed by the check above a fortnight after it ends.
    check("court and ASIC charges are inside the period they were read for", True, "; ".join(fees_mod.NOTICES))

    # No page's sitemap lastmod may be older than a dateModified in its own
    # schema (added 28 Sep 2026 after a resource page corrected on 24 Sep kept
    # a lastmod of 16 Sep): Google trusts lastmod only while it stays accurate.
    stale_lm = []
    for loc, lm in re.findall(r"<loc>https://www\.spenceralexander\.com\.au/([^<]*)</loc>\s*<lastmod>([^<]+)</lastmod>", read("sitemap.xml")):
        f = (loc or "") + "index.html" if (not loc or loc.endswith("/")) else loc
        if os.path.isfile(f):
            dm = re.findall(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})', read(f))
            if dm and max(dm) > lm:
                stale_lm.append("%s %s < %s" % (f, lm, max(dm)))
    check("sitemap lastmod never older than schema dateModified", not stale_lm, ", ".join(stale_lm[:4]))

    # Every article opens the way to its own practice area at its foot, where the side card used to stand (25 Dec 2026)
    hub_of = {k: "/" + v for k, v in HUBS.items()}
    no_way = []
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f)
        sec = re.search(r'"articleSection": "([^"]+)"', h)
        foot = re.search(r'<div class="article-foot">.*?</div>', h, re.S)
        want = hub_of.get(sec.group(1), "?") if sec else "?"
        # and to the page for the service it is about, or to the part of the practice page that covers it (31 Dec 2026)
        work = re.search(r'<a class="more" href="(/service-[a-z-]+(?:#[a-z-]+)?|%s#[a-z-]+)">' % re.escape(want), foot.group(0)) if foot else None
        if not foot or 'href="/insights#%s"' % want.lstrip("/") not in foot.group(0) or 'href="%s"' % want not in foot.group(0) or not work:
            no_way.append(f)
    check("every article leads to its service, its practice area and more like it", not no_way, ", ".join(no_way[:4]))

    # Family law pages carry the quick exit (added 28 Sep 2026): the hub, every
    # Family Law article, the separation checklist and every family service page.
    no_exit = []
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        fam = f in ("family-law.html", "resource-separation-first-30-days.html") \
            or (f.startswith("insight-") and '"articleSection": "Family Law"' in h) \
            or (f.startswith("service-") and 'href="/family-law">Family Law</a>' in h.split('<nav class="crumbs"', 1)[-1][:2000])
        if fam and not ("data-quick-exit" in h and 'href="tel:000"' in h and "only in the way you tell us is safe" in h):
            no_exit.append(f)
    check("family law pages carry the quick exit, the emergency number and the safe contact words", not no_exit, ", ".join(no_exit[:4]))

    # The site is this repository, so every working file is named in _config.yml or it is
    # published with the pages (added 24 Dec 2026, after a script was found without its line).
    kept = [l.strip()[2:].strip().rstrip("/") for l in read("_config.yml").splitlines() if l.strip().startswith("- ")]
    shown = [f for f in sorted(glob.glob("scripts/*") + glob.glob("*.md") + glob.glob("playbooks") + glob.glob("assets/video"))
             if f not in ("scripts/site.js", "scripts/city.js", "scripts/film.js", "scripts/enquiry.js", "scripts/insights.js", "scripts/404.js") and f not in kept]
    check("working files kept off the public site", not shown, ", ".join(shown[:4]))

    # The top of the front page (Spencer, 1 Jan 2027). The view comes down onto Melbourne and a gold window opens round the firm's name, and the styles alone draw and move
    # it, so that it moves before any script has arrived. The city fills the screen from the first instant, and no plain colour stands beside the window. The headline, the
    # number and both buttons are in the page throughout, and the headline is back within five seconds wherever no film is to follow. The opening is left out where less
    # motion is asked for, in a high contrast theme, on paper and on a phone held sideways, and it gives way at once on a machine with no graphics card.
    first = re.search(r'<section class="hero".*?</section>', idx, re.S)
    first = first.group(0) if first else ""
    css, city, film, top_bad = read("styles/site.css"), read("scripts/city.js"), read("scripts/film.js"), []
    if [f for f in sorted(glob.glob("*.html")) if any(w in read(f) for w in ("scripts/city.js", 'class="hero"', "film--lead"))] != ["index.html"]:
        top_bad.append("the opening belongs to the front page alone")
    if not all(w in first for w in ("<h1", 'href="tel:+61391258355"', "/contact#enquiry", "<img ", 'alt="Melbourne')) or "<script" in re.sub(r"<script>\(function \(p\) \{ if \(!p\.complete\)[^<]*</script>", "", idx[idx.find("<body"):idx.find("</main>")], count=1):
        top_bad.append("the first screen does not hold its headline, its picture, the number and both buttons without a script")
    words = lambda t: {w for c in re.findall(r'class="([^"]*)"', t) for w in c.split()}
    lent = (words(first) & set().union(*(words(read(f)) for f in glob.glob("*.html") if f != "index.html"))) - {"acts", "btn", "btn--primary", "unseen"}
    if lent:
        top_bad.append("the top of the front page and an inner page use the same name for a part, so a rule written for one would change the other: " + ", ".join(sorted(lent)))
    if '<div class="film film--lead" aria-hidden="true">' not in first:
        top_bad.append("the opening is not hidden from a screen reader, which has the headline")
    turns = re.findall(r"--turn: ([\d.]+)s;", css)             # the second at which the view goes through the window and the name leaves
    turn = float(turns[0]) if len(turns) == 1 else 99
    waits = [(sel, float(a), turn + float(b or 0)) for sel, a, b in re.findall(r"([^{}]*)\{ animation: lead-letter ([.\d]+)s (?:calc\()?var\(--turn\)(?: \+ ([.\d]+)s\))?[^;}]*; \}", css)]
    back = {who: a + b for sel, a, b in waits for who in ("hero__words", "sa-logo") if who in sel}
    if len(back) != 2 or sum("sa-logo" in sel for sel, _, _ in waits) != 2 or max(back.values()) > 5 or any(":not(.still, .opened)" not in sel for sel, _, _ in waits):
        top_bad.append("the headline and the wordmark must come back within five seconds, and at once on a machine with no graphics card")
    moves = css.find("@media screen and (prefers-reduced-motion: no-preference) and (min-height: 30.0625em)")
    if not 0 < moves < css.find(".js .film--lead { display: block;") < css.find("@media screen and (min-width: 68.75em) and (min-height: 30.0625em) and (min-aspect-ratio: 1001/1000) and (prefers-reduced-motion: no-preference)") or "\n.film--lead { display: none; }" not in css:
        top_bad.append("the opening is drawn where less motion is asked for or where no script runs")
    passes = re.findall(r"lead-past-[a-z]+ [\d.]+s ([^ ]+) ", css)
    if len(turns) != 1 or len(passes) != 3 or set(passes) != {"var(--turn)"} or 'getPropertyValue("--turn")' not in film or "animation: lead-over .1s calc(var(--turn) + 1.9s) forwards;" not in css:
        top_bad.append("the view must go through the window at the second the script expects, and the opening must be gone within two seconds of it")
    if any(w in css + first + film for w in ("lead__wall", "lead__shut")) or not re.search(r'<section class="hero">\s*<div class="hero__view"><div class="hero__far">\s*<picture><source [^>]*city-tall-soft\.avif"><source [^>]*city-tall-soft\.webp"><source [^>]*city-soft\.avif"><img class="hero__soft" src="assets/melbourne/city-soft\.webp"', first) or len(re.findall(r"\.hero__soft \{ background(?:-image)?: url\(\"data:image/webp;base64,", css)) != 2:
        top_bad.append("the city fills the screen from the first instant of the opening, in its own colours, and nothing plain stands beside the window")
    if "(forced-colors: active) { .film, .js .film--lead, .film-stop { display: none; } }" not in css or not re.search(r"@media \(forced-colors: active\) \{ [^{}]*hero__words > \*[^{}]*sa-logo > \*\)? \{ animation: none; \} \}", css):
        top_bad.append("the opening or the film stands on paper, in a high contrast theme or on a phone held sideways")
    if "  .opened .hero > .film--lead { display: none; }" not in css or not re.search(r'var past = function \(\) \{ root\.classList\.add\("opened"\);', film) or "first.finished.then(past, past)" not in film or "past(); hold();" not in film:
        top_bad.append("the opening is shown once, and a phone that is turned or a window of another shape must not bring it back over the headline")
    if "if (t > CLOSE - .5) over();" not in film or 'if (!root.classList.contains("opened")) { clearTimeout(timer); timer = 0; past(); }' not in film:
        top_bad.append("a visitor who scrolls away during the opening or in the film's last seconds would take a header with no name in it down the page")
    if "during(CLOSE - .7, LONG, function (place) {" not in film:
        top_bad.append("the last passage of the film must leave the stage as the film ends, or printing the page brings the firm's name back over the headline")
    maps = re.findall(r'"/(assets/melbourne/[a-z-]+\.webp)"', city)
    if '(prefers-reduced-motion: reduce)").matches' not in city.split("requestAnimationFrame", 1)[0] or len(maps) != 2 or not all(os.path.exists(m) for m in maps):
        top_bad.append("the city moves where less motion is asked for, or one of its two maps is missing")
    if 'covered = pic.closest(".hero").classList;' not in city or city.count('covered.contains("is-covered")') != 2 or 'hero.classList.toggle("is-covered", ' not in film:
        top_bad.append("the city must rest while the film covers it, or it is drawn again at every movement of the mouse where nobody can see it")
    if "'seen'" in idx:
        top_bad.append("the page keeps a note on the visitor's device that nothing needs")
    tall_enough = re.findall(r"--high: max\(100svh( \+ 1px)?, [\d.]+em\)", css[css.find("\n.hero {"):css.find("\n/* From a small tablet up")])
    older = re.search(r"\n@supports not \(height: 1svh\) \{(.*?)\n\}", css, re.S)
    measures = [m.replace("svh", "vh") for m in re.findall(r"--(?:wide|sky|high): [^;]*svh[^;]*;", css.replace(older.group(0), "") if older else css)]
    if not older or len(measures) != 8 or not all(m in older.group(1) for m in measures) or "overflow: hidden; overflow: clip; margin-top: -93px;" not in css:
        top_bad.append("a browser that does not know the unit svh would lose the photograph and the height of the top, and one that does not know clip would slide sideways")
    if len(tall_enough) != 4 or css.replace(older.group(0) if older else "", "").count("--high:") != 4 or tall_enough.count(" + 1px") < 3 or "html:not(.js) .hero { margin-top: 0; }" not in css or not re.search(r"\n\.hero \{[^}]*--wide: max\(100vw, [\d.]+em, 1[45]\dsvh\)[^}]* height: var\(--high\);", css) or len(re.findall(r"(?<![-\w])(?:max-|min-)?height:", " ".join(re.findall(r"\.hero \{([^}]*)\}", css)))) != 1:
        top_bad.append("the top of the page must fill the whole window on every screen, so that nothing beneath it shows until the page is scrolled")
    if "\n.hero__view { position: absolute; z-index: -1; inset: 0; clip-path: inset(1px 0 0); }" not in css:
        top_bad.append("the photograph fills the window and must be cut a pixel short, or Chrome takes it for a background and times the page by the film")
    # Melbourne is sharp from the first picture. Only a photograph that is still on its way when the page is first seen comes up out of its soft copy, and it is never quite nothing, or Chrome would not count it as seen
    late = re.search(r'</div></div>\s*<script>\(function \(p\) \{ if \(!p\.complete\) \{ p\.className = \'is-late\'; p\.addEventListener\(\'load\', function \(\) \{ p\.className = \'\'; \}\); \} \}\(document\.querySelector\(\'\.hero__pic img\'\)\)\);</script>\s*<div class="film film--lead"', first)
    hides = [sel for sel, rule in re.findall(r"([^{}]*\.hero__pic[^{}]*)\{([^}]*)\}", css) if "canvas" not in sel.split("hero__pic")[-1] and re.search(r"animation(?:-name)?: (?!none)|opacity: (?!1\b)|visibility|filter", rule)]
    if not late or 'fetchpriority="high" decoding="sync"></picture></div>' not in first or ".hero__pic .is-late { opacity: .02; }" not in css or len(hides) != 1 or "is-late" not in hides[0]:
        top_bad.append("the photograph must be seen sharp from the first picture of the page, and only one that arrives late may come up out of its soft copy")
    check("the opening is the front page's alone, needs no script and never keeps back its words for long", not top_bad, "; ".join(top_bad[:3]))

    # The links beneath the three practice areas (1 Jan 2027). A cover that nobody sees makes each photograph part of the link above it. For a
    # day it was measured from the words and not from the whole area, because the words had been given a position of their own, and it took
    # every press meant for a link beneath them and opened the practice page instead. So nothing between the cover and the area may have one.
    plain = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    rules = [(x.strip(), body) for sels, body in re.findall(r"([^{}]+)\{([^{}]*)\}", plain) for x in sels.split(",")]
    between = [body for x, body in rules if re.search(r"\.area__(?:in|name(?: a)?)$", x)]
    held = [body for body in between if re.search(r"(?:^|;)\s*(?:position|transform|translate|scale|rotate|filter|backdrop-filter|perspective|contain|container(?:-type)?|will-change|isolation)\s*:", body)]
    areas_ok = (len(between) >= 4 and not held and ("\n.area { position: relative; isolation: isolate;" in css) and ("\n.area__pic { position: relative; z-index: -1;" in css)
                and re.search(r'\n\.area__name a::before \{ content: ""; position: absolute; inset: 0 0 auto; height:', css))
    check("every link beneath the three practice areas opens its own page", bool(areas_ok), held[0].strip()[:80] if held else "the cover of the photographs is no longer measured from the area itself")

    # A later line overrules an earlier one, so it is not enough that the right lines are there. What moves, colours or hides these parts is counted, and a rule too many or too few fails until the
    # count is changed here, which is done on Spencer's word. The grounds and the second at which the view goes through the window are each given once.
    bare, known = re.sub(r"/\*.*?\*/", "", css, flags=re.S), {}
    for sel, body in re.findall(r"([^{};]+)\{([^{}]*)\}", bare):
        for s in re.split(r",(?![^()]*\))", sel):
            s = " ".join(s.split())
            last = re.split(r"\s*[>+~]\s*|\s+(?![^()]*\))", s[:-4] if re.search(r"\.(?:hero__words|sa-logo) > \*$", s) else s)[-1]
            part = re.search(r"\.(film--lead|hero__view|hero__far|hero__pic|hero__words|sa-logo|site-footer|night|wine|quick-exit)(?![\w-])|(?<![\w-])(h1)(?![\w-])", last)
            for p in re.findall(r"(?:^|;)\s*([\w-]+)\s*:", body) if part and "::" not in last else []:
                if re.match(r"animation|background(?:-color|-image)?$|opacity$|display$|visibility$|filter$|trans(?:form|late)$", p):
                    k = (part.group(1) or part.group(2)) + " " + p
                    known[k] = known.get(k, 0) + 1
    told = {"film--lead animation": 2, "film--lead display": 4, "hero__far animation": 1, "hero__view display": 1, "hero__words animation": 2, "hero__words animation-range": 1, "hero__words animation-timeline": 1, "hero__words display": 1, "hero__words opacity": 1,
            "sa-logo animation": 2, "sa-logo animation-delay": 2, "sa-logo display": 2, "night background": 1, "wine background": 1, "site-footer background": 1, "site-footer display": 1,
            "site-footer visibility": 1, "quick-exit background": 1, "quick-exit display": 2, "quick-exit transform": 2}
    other = ["%s in %d places and not %d" % (k, known.get(k, 0), told.get(k, 0)) for k in sorted(set(known) | set(told)) if known.get(k, 0) != told.get(k, 0)]
    if re.search(r"--(?:night|burgundy|ivory|paper|linen|gold|light)\s*:", bare):
        other.append("a ground or its light is given again in styles/site.css")
    if len(re.findall(r"--turn\s*:", bare)) != 1 or len(re.findall(r"--(?:night|burgundy)\s*:", re.sub(r"/\*.*?\*/", "", read("styles/styles.css"), flags=re.S))) != 2:
        other.append("the turn of the opening, the night and the burgundy are each given once")
    other += ["the burgundy is laid by " + s.strip()[-60:] for s, b in re.findall(r"([^{};]+)\{([^{}]*)\}", bare) if re.search(r"(?<![\w-])background[\w-]*\s*:[^;]*var\(--burgundy\)", b) and s.strip() != ".wine"]
    check("nothing overrules the opening, the grounds or the titles", not other, "; ".join(other[:3]))

    # The grounds (Spencer, 1 Jan 2027). He found the footer "a very very dark red" and parts of the site "very very dark", and the cream backgrounds "the perfect colour". So the
    # night is a burgundy that is seen as one and the sections near it are a shade lighter still, each dark enough for every light word on it, and the creams do not change.
    base, dark = read("styles/styles.css"), []
    lin = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    seen = lambda c: sum(w * lin(int(c[i:i + 2], 16) / 255) for w, i in ((.2126, 0), (.7152, 2), (.0722, 4)))
    tones = {n: re.findall(r"  --%s: #([0-9A-F]{6});" % n, base) for n in ("night", "burgundy", "gold", "light", "ivory", "paper", "linen")}
    if any(len(v) != 1 for v in tones.values()):
        dark.append("a ground is missing from styles/styles.css or stands there twice")
    else:
        t = {n: v[0] for n, v in tones.items()}
        if seen(t["night"]) < .0195 or seen(t["burgundy"]) < .033:
            dark.append("the night or the burgundy is darker than Spencer asked for")
        if (seen(t["gold"]) + .05) / (seen(t["burgundy"]) + .05) < 7 or (seen(t["gold"]) + .05) / (seen(t["night"]) + .05) < 7:
            dark.append("gold words on the night or the burgundy read at less than seven to one")
        if (t["ivory"], t["paper"], t["linen"]) != ("F6F1E8", "FBF8F3", "EEE7DB"):
            dark.append("the creams have changed, and Spencer called them the perfect colour")
    for rule, what in (("\n.night { background: var(--night);", "the night"), ("\n.wine { background: var(--burgundy);", "what clients say"), ("\n.site-footer {", "the footer"), (".quick-exit {", "the Quick exit")):
        at = css.find(rule)
        if at < 0 or ("background" in css[at:at + 420] and not re.search(r"background: var\(--(?:night|burgundy)\)", css[at:at + 420])):
            dark.append(what + " has a ground of its own")
    if [b for b in re.findall(r"(?<![-\w])background(?:-color)?: #([0-9A-Fa-f]{6})", css) if seen(b) < .018]:
        dark.append("something has a ground that is near black")
    check("no ground on the site is near black, and the creams are as Spencer likes them", not dark, "; ".join(dark[:3]))

    # The film (Spencer, 31 Dec 2026 and 1 Jan 2027). scripts/film.js lays it over the finished page, so every word, the number and both
    # buttons are in the page without it. The footage is the site's own and silent, in three forms for a wide screen and an upright one,
    # small enough for a phone. It shows no button, because he asked for none, and a keyboard or a screen reader can always stop it.
    film_bad = []
    if [f for f in sorted(glob.glob("*.html")) if "scripts/film.js" in read(f)] != ["index.html"] or any("<video" in read(f) for f in glob.glob("*.html")):
        film_bad.append("the film is laid over the front page alone, by its script, and no page holds a video of its own")
    footage = {"assets/film/film-%s-%s.mp4" % (shape, kind) for shape in ("wide", "tall") for kind in ("av1", "hevc", "h264")}
    if set(glob.glob("assets/film/*")) != footage:
        film_bad.append("assets/film holds the six forms of the footage and nothing else")
    for f in sorted(footage & set(glob.glob("assets/film/*"))):
        with open(f, "rb") as h:
            data = h.read()
        if len(data) > (11000000 if "wide" in f else 6000000):
            film_bad.append("%s is %.1f MB, which is too much to send" % (f, len(data) / 1e6))
        if b"soun" in data[:4000]:
            film_bad.append(f + " has a sound track, and the film is silent")
        if not 0 <= data.find(b"moov") < data.find(b"mdat"):
            film_bad.append(f + " cannot start until all of it has arrived")
    if '["Commercial Law", "Wills and Estates", "Family Law"]' not in film:
        film_bad.append("the practice areas are not named in their order")
    for need, why in (('"Pause" : "Play"', "a keyboard cannot stop it"), ("prefers-reduced-motion: reduce", "it plays where less motion is asked for"), ("saveData", "it is fetched where less data is asked for"),
                      ('if (asks("(forced-colors: active)").matches) return;', "it plays over a high contrast theme"), ("t < .8 ? HALF", "Chrome on a phone times the page by its first picture"), ("v.muted = true", "it is not silent"), ('photo.addEventListener("load", footage)', "it does not wait for the photograph")):
        if need not in film:
            film_bad.append(why)
    makes, him = read("scripts/make-film.py"), re.search(r'\[([\d, ]+)\]\.map\(function \(w\) \{ return "/assets/principal-portrait-" \+ w \+ "\.webp "', film)
    shown_for = re.search(r"\bon\(him, ([\d.]+), ([\d.]+)\)", film)
    if not shown_for or float(shown_for.group(2)) - float(shown_for.group(1)) < 5:
        film_bad.append("the principal is seen for at least five seconds")
    if "timer = setTimeout(go, REST * 1000);" not in film:
        film_bad.append("it does not begin again by itself")
    held = subprocess.run(["git", "ls-files", "assets"], capture_output=True, text=True).stdout.split("\n")
    sent = ["assets/principal-portrait-%s.webp" % w.strip() for w in him.group(1).split(",")] if him else []
    if len(held) > 1 and [f for f in sent if f not in held]:
        film_bad.append("git does not hold " + ", ".join(f for f in sent if f not in held) + ", so it would be missing from the live site: git add it")
    # The footage that was live on the morning of 1 January 2027 held five seconds of the earlier film of him. These are its six files, and nothing of them returns
    retired = {"b8396b84c62f5495", "a209caad769d1880", "50532e5c9dd41be0", "e77b70be846bc457", "0f67492edafe5822", "7c26077eb377901b"}
    old = [f for f in sorted(footage & set(glob.glob("assets/film/*"))) if hashlib.sha256(open(f, "rb").read()).hexdigest()[:16] in retired]
    if old:
        film_bad.append(", ".join(old) + " holds the footage of the principal that Spencer asked to have taken out")
    if not him or not all(os.path.exists(f) for f in sent) or os.path.exists("scripts/cut-principal.py") or any(w in makes for w in ("assets/video", "principal.npz")) or "assets/video" in film:
        film_bad.append("the principal is shown in the film by his portrait from the About page, and by nothing from the earlier film of him")
    band, lines = re.search(r"\n\.film__him::before \{[^}]*inset: 0 0 auto; height: ([\d.]+)em; background: var\(--door\); \}", css), re.search(r"\.film__rule \{ top: ([\d.]+)em;", css)
    if not band or not lines or band.group(1) != lines.group(1) or not 0 < film.find('"film__shade", stage') < film.find('"film__him", stage'):
        film_bad.append("on a computer the portrait begins where the gold lines do, or its edges run through the words of the menu")
    feet = re.sub(r"(\.film__him::after \{[^{}]*linear-gradient\(0deg, )var\(--night\) 1[25]%", r"\1foot", css)      # the stage's own burgundy begins below him, behind the buttons
    if (re.search(r"\.film__(?:him|who)\b[^{}]*\{[^{}]*(?:rgba?\((?:38, 16, 26|85, 22, 41|74, 18, 34|98, 26, 43|51, 10, 22)|var\(--(?:night|burgundy|wine|wine-deep)\))", feet)
            or "rgba(0, 0, 0, var(--him, 1)) 33.333% 66.667%" not in css or not re.search(r'if \(!tall\) track\(ground, \[\[25\.68, \{ "--him": 1 \}\], \[25\.95, \{ "--him": 0 \}\], \[30\.6, \{ "--him": 0 \}\], \[30\.9, \{ "--him": 1 \}\]\]\)', film)):
        film_bad.append("a shade of wine lies on the portrait, which keeps its own colours")
    if ".film-stop:not(:focus-visible) { min-width: 0; min-height: 0; width: 1px; height: 1px;" not in css:
        film_bad.append("a button is seen on it, which Spencer asked to have taken away")
    if "media-src 'self';" not in idx:
        film_bad.append("the security policy does not keep the footage to this site")
    check("the film is the front page's alone, silent, small, free of buttons and never needed", not film_bad, "; ".join(film_bad[:3]))

    # The film on a phone (Spencer, 1 Jan 2027: "for some reason it is not playing when I open it on my phone"). An iPhone that is saving its battery refuses every film that nobody has
    # touched, and so does an application that will not show one inside a page. There the script takes the footage out of its file and paints it, and everything that needs is held here.
    phone_bad = []
    for need, why in (('if (e.name === "NotAllowedError") return refused(then);', "an iPhone that is saving its battery is left without the film"),
                      ("if (full && (browser || !touch)) { never(); drop(film); } else instead(then);", "a phone that is saving its battery is not told from a visitor who wants no film"),
                      ("if (bound) return codecs ? instead(then) : never();", "an application on an iPhone would open the film over the whole of its screen"),
                      ('if ((e.name === "NotSupportedError" || film.error) && ++broken < 7) {', "a phone that cannot play the first form is not given the next, or a server that refuses for a moment while the film plays ends it for the visit"),
                      ("if (!film.error || film.error.code !== 2) kinds.push(kinds.shift());", "a phone that cannot play the first form is not given the next, or a line that breaks is sent on to a larger file"),
                      ("return void setTimeout(function () { if (film === video) bring(then); }, 300 * (broken * broken - 1));", "a request for the footage that fails is not made again"),
                      ('if (film.open) return film.open(file("h264"), ', "the painted film has no footage"),
                      ("if (film === video && wanted && !ready && !film.buffered.length && !document.hidden) instead(then); }, 6000);", "an iPhone to which nothing of the footage comes waits for it for good, or one whose owner has turned such films off is sent four megabytes it never shows"),
                      ("v.playsInline = true;", "an iPhone would open the film over the whole of its screen"),
                      ("if (own !== maker || f.timestamp <= painted) f.close();", "an older Safari would show its pictures out of their order"),
                      ("while (next < all.length && shots.length + inside < 16 && all[next].to <= have) {\n        var s = all[next++]; inside++;", "an older Safari would take in every picture of the film at once, and fill the phone's memory"),
                      ("output: function (f) { if (own === maker) { silent = 0; if (inside) inside--; } ", "the pictures in the decoder's hands are not counted, and the painted film stops after sixteen"),
                      ("if (!inside || shots.length) nudge = clearTimeout(nudge); else nudge = nudge || setTimeout(function () { nudge = 0; if (!document.hidden) { if (inside > 15) silent++; inside = 0; } if (silent < 6) feed(); else give(); }, 600);", "a phone whose decoder keeps more than sixteen pictures to itself, or loses some, has no film, and one whose decoder never answers does not play it at a touch"),
                      ("var give = function () { if (then) { then = null; never(); } };", "where the painting fails on an iPhone, the first touch no longer brings the film"),
                      ("}, function () { never(); touched(then); });", "where the painting fails on an iPhone, the first touch no longer brings the film"),
                      ("if (!apple || !codecs) { never(); return touch ? touched(then) : drop(film); }", "an iPhone on a version of iOS before 16.4 does not play it at a touch"),
                      ("g.clearRect(0, 0, e.width, e.height); g.drawImage(f, 0, 0, e.width, e.height);", "Safari 16 would paint nothing that can be seen"),
                      ("if (document.hidden) { if (playing) hold(); } else { if (video && video.open) video.wake(); again(); }", "a phone that is locked while the footage is still on its way never has the film"),
                      ("painted = to * 1e6 - 34e3;", "a film taken up again in the middle of a shot runs through pictures already seen"),
                      ("if (data !== into) return r.body.cancel();", "the late answer to an earlier request stops the painted film for good"),
                      ("if (x.done) { if (!all.length || have < all[all.length - 1].to) throw x; return; }", "a file that ends before its last picture is never asked for again"),
                      ("if (video.error && t < CUT - .1) return fail();", "a line that breaks before the first picture leaves the screen dark for three seconds"),
                      ("var aside = function () { if (away) tall = undefined; return away; };", "a phone on its side loses its headline to a film that cannot be seen there"),
                      ("if (apple) settle();\n    if (!stop) { control(); if (!wanted) return; }\n    build();", "a phone turned back keeps the styles of its other shape in Safari"),
                      ('asks(shape).addEventListener("change", turned);', "an iPhone turned while the page is still loading keeps the footage of its other shape"),
                      ("if (low()) { away = true; wide = root.clientWidth; return past(); }", "a phone opened on its side never has the film"),
                      ("if (++fails > 3) { never(); return touched(again); }", "a line that goes quiet for a moment ends the film for good, or an iPhone it has failed on four times does not play it at a touch"),
                      ("got < 34 - 20 * got * 1000 / (now - asked))", "on a line slower than the footage the film stops again and again"),
                      ("var play = function (a) { if (apple) a.startTime = performance.now() - a.currentTime; else a.play(); };", "in Safari from version 26.2 the film may leap ahead by as long as it has been held, and a band of plain wine stands across the phone as it begins"),
                      ("each(function (a) { if (t >= ROLL || !a.late) play(a); });", "a busy phone shows the first picture of the film, takes it away and shows it again"),
                      ("[CUT, there], [CUT, gone]]); tracks[tracks.length - 1].late = true; });", "a busy phone shows the first picture of the film, takes it away and shows it again"),
                      ("else if (at > .3 && now - mended > 400 && ", "the first picture of the film is put back into the dark while it is still coming up")):
        if need not in film:
            phone_bad.append(why)
    if "var low = function () { return asks(SIDE).matches; }, upright = function () { return asks(UP).matches; };" not in film or film.count("asks(SIDE)") != 1 or film.count("asks(UP)") != 1 or len(re.findall(r'"\((?:max-aspect-ratio|max-height|orientation)', film)) != 2:
        phone_bad.append("a question about the window's shape is kept, and Safari answers a kept one with the shape the window had before")
    if film.count("if (aside()) return;") != 3 or film.count("build(); set(0);") != 4:
        phone_bad.append("a stage is built on a phone that lies on its side, and takes the headline away for a film that cannot be seen there")
    if film.count("a.play()") != 1:
        phone_bad.append("something held is let go without being told when it began, and in Safari from version 26.2 it may leap ahead by as long as it was held")
    if "connect-src 'self';" not in idx:
        phone_bad.append("the page's policy does not let the script fetch the footage it paints")
    if "innerWidth" in film:
        phone_bad.append("a page drawn larger with two fingers begins the film again, because Safari gives the width that can be seen")
    if re.search(r"""3\]?g[/|"']""", film) or 'wanted = !(net.saveData || /2g/.test(net.effectiveType || "") || asks("(prefers-reduced-motion: reduce)").matches);' not in film:
        phone_bad.append("an ordinary phone with a slow answer from afar, which Chrome calls 3g, is refused the film")
    # The script reads the table at the head of the file itself, so the two files it paints from must be laid out as it expects: one run of pictures, one even step, no second track
    shown = re.search(r"var ROLL = ([.\d]+), CUT = ([.\d]+);", film)
    for f in ("assets/film/film-tall-h264.mp4", "assets/film/film-wide-h264.mp4"):
        try:
            with open(f, "rb") as h:
                data = h.read()
            n4 = lambda p: int.from_bytes(data[p:p + 4], "big")
            top = n4(0) + 8
            head = data[:top - 8 + n4(top - 8)]
            at = {name: head.index(name.encode(), top) + 4 for name in ("stsz", "ctts", "stss", "avcC", "avc1", "mdhd", "stts", "elst", "stco")}
            sizes = [n4(at["stsz"] + 12 + 4 * i) for i in range(n4(at["stsz"] + 8))]
            late = [n4(at["ctts"] + 12 + 8 * i) for i in range(n4(at["ctts"] + 4)) for _ in range(n4(at["ctts"] + 8 + 8 * i))]
            scale, step, lead_in, first = n4(at["mdhd"] + 12), n4(at["stts"] + 12), n4(at["elst"] + 12), n4(at["stco"] + 8)
            when = sorted(i * step + l - lead_in for i, l in enumerate(late))
            starts, place = set(), first
            for size in sizes:
                starts.add(place)
                place += size
            runs = [n4(at["stco"] + 8 + 4 * i) for i in range(n4(at["stco"] + 4))]
            good = (data[top - 4:top] == b"moov" and head.count(b"trak") == 1 and b"moof" not in data and not any(data[at[k]] for k in ("ctts", "mdhd", "stts", "elst", "stco")) and n4(at["stsz"] + 4) == 0
                    and n4(at["stts"] + 4) == n4(at["elst"] + 4) == 1 and first == min(runs) and set(runs) <= starts and len(sizes) == len(late) == n4(at["stts"] + 8) >= (float(shown.group(2)) - float(shown.group(1))) * scale / step - .5 and when == [i * step for i in range(len(late))]
                    and n4(at["stss"] + 8) == 1 and data[first - 4:first] == b"mdat" and place == len(data) < 9000000 and 29 < scale / step < 31)
        except (OSError, ValueError, IndexError, ZeroDivisionError, AttributeError):
            good = False
        if not good:
            phone_bad.append(f + " is not laid out as scripts/film.js reads it, so an iPhone that is saving its battery would see nothing")
    check("the film plays on a phone that is saving its battery, and survives being turned", not phone_bad, "; ".join(phone_bad[:3]))

    # The headline belongs to the end of the film (Spencer, 2 Jan 2027: it "appears for like a brief second, 2-3 seconds into the video itself, when it's not supposed to be there until the
    # end"). Its styles raise it as the opening ends, for a page that has no film. Where the footage was a moment late or the page was busy, it was seen before the film took it away. So the
    # script holds it back from the moment a film is on its way, and where it has to come first it has as long to itself as at the end.
    early_bad = []
    for need, why in (("if (document.hidden || done() < (TURN + 1.1) * 1000) hush(true);", "its own styles raise it while the film is on its way"),
                      ('if (on) e.style.animation = "none"; e.style.opacity = on ? 0 : "";', "it is not held back on the element itself, so that a busy phone or its browser can bring it up"),
                      ("if (t > .4) hush(t < CLOSE + TURN + 2);", "it is not held back for as long as the film plays, or it is missing when the film has ended"),
                      ('track(e, [[0, back ? gone : there, "ease-in"], [.4, gone], [CLOSE + TURN + 1.1, gone, "ease-out"], [CLOSE + TURN + 2, there]])', "the film shows it as it begins, or not at its end"),
                      ("limit = since + LATE * 1000;", "nothing brings it where the footage never comes"),
                      ("back || t ? 1800 : Math.max(shown + REST * 1000 - performance.now(), 1800)", "one that came first is taken away before it can be read"),
                      ("if (!wanted || !timer && !hindered()) raise(true);", "it comes up while the visitor is elsewhere and is taken away as they come back, or never where no film can come"),
                      ("if (!ready) return due();", "a visitor who comes back before the footage is here has neither the film nor the headline"),
                      ("if (!back || playing || clock() > .4) return;", "it can come up while the film plays"),
                      ("var never = function () { wanted = once = false; label(); due(); };", "it stays away where the film is refused"),
                      ("hold(); strike(); raise(); ready = false;", "it stays away where the footage has stopped"),
                      ("away = low(); if (away) return raise();", "it stays away on a phone turned on its side"),
                      ("if (!back) return again();", "the film begins over a headline that has only just come")):
        if need not in film:
            early_bad.append(why)
    after = re.findall(r"\bLATE = (\d+);", film)
    if len(after) != 1 or not 8 <= int(after[0]) <= 12:
        early_bad.append("the film is given about ten seconds to arrive before the headline comes in its place")
    if film.count("hush(true)") != 2 or film.count("e.style.opacity") != 1 or re.search(r"words\b[^;]*getAnimations|concat\(logo, words\)", film):
        early_bad.append("something else raises the headline or takes it away")
    check("the headline is never seen for a moment before the film", not early_bad, "; ".join(early_bad[:3]))

    # Two pictures that follow one another never show the same scene (Spencer, 1 Jan 2027, of the red sky above the city and the red sky behind a tower straight beneath it).
    first_area = re.search(r'class="area__pic".*?</picture>', idx, re.S)
    check("the picture for Commercial Law is not a second city sky", bool(first_area) and "front-tower" not in idx and "/city" not in first_area.group(0), "it stands straight beneath the city on a phone")

    # ---- service pages (added 28 Sep 2026, playbooks/service-pages.md "Gate") ----
    svc_pages = sorted(glob.glob("service-*.html"))
    # five more on Spencer's brief of 31 Dec 2026, which named the subjects: commercial disputes, shareholder disputes,
    # business succession, contested estates and complex property settlements. Only he raises the number.
    check("at most eighteen service pages", len(svc_pages) <= 18, "%d found" % len(svc_pages))
    idx_firm = re.search(r'"areaServed":\s*\[(.*?)\]\s*,\s*"', read("index.html"), re.S)
    places = [p for p in re.findall(r'"name":\s*"([^"]+)"', idx_firm.group(1) if idx_firm else "") if p not in ("Melbourne", "Box Hill", "Victoria")]
    sm_text, llms_text = read("sitemap.xml"), read("llms.txt")
    hubs_text = "".join(read(h) for h in ("family-law.html", "wills-and-estates.html", "commercial-law.html"))
    svc_bad = []
    for f in svc_pages:
        h = read(f)
        slug = f[:-5]
        title = re.search(r"<title>([^<]*)</title>", h)
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
        tt, hh = (title.group(1) if title else ""), (re.sub(r"<[^>]+>", "", h1.group(1)) if h1 else "")
        if "Box Hill" not in tt or "Box Hill" not in hh:
            svc_bad.append("%s: Box Hill missing from title or h1" % f)
        for p in places:
            if p.lower() in (tt + " " + hh + " " + slug).lower().replace("-", " "):
                svc_bad.append("%s: names %s" % (f, p))
        if not tt.endswith(" | Spencer Alexander Lawyers"):
            svc_bad.append("%s: title suffix" % f)
        node = next((b for b in jsonld(h) if isinstance(b, dict) and b.get("@type") == "Service"), {})
        if (node.get("provider") or {}).get("@id") != BASE + "#firm" or node.get("url") != BASE + f or not node.get("areaServed"):
            svc_bad.append("%s: no Service node with the #firm provider" % f)
        # what every service page holds since 31 Dec 2026: what we do, an example marked as one that never happened, the first
        # engagement, the fees and the questions, each reached from the top of the page
        for part in ("what-we-do", "example", "first", "fees", "questions"):
            if ' id="%s"' % part not in h or 'href="#%s"' % part not in h:
                svc_bad.append("%s: no part called %s, or no way to it from the top" % (f, part))
        if "A hypothetical example" not in h:
            svc_bad.append("%s: its example is not marked as hypothetical" % f)
        if 'href="/%s"' % slug not in hubs_text:
            svc_bad.append("%s: no hub links it" % f)
        if "<form" in h:
            svc_bad.append("%s: carries a form" % f)
        canon = "https://www.spenceralexander.com.au/%s" % f
        if '<link rel="canonical" href="%s">' % canon not in h:
            svc_bad.append("%s: canonical" % f)
        if 'name="robots" content="index' not in h:
            svc_bad.append("%s: robots" % f)
        lm = re.search(r"<loc>%s</loc>\s*<lastmod>([^<]+)</lastmod>" % re.escape(canon), sm_text)
        if not lm:
            svc_bad.append("%s: not in sitemap" % f)
        if canon not in llms_text:
            svc_bad.append("%s: not in llms.txt" % f)
        faqs = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', h, re.S)]
        faqs = [b for b in faqs if b.get("@type") == "FAQPage"]
        vis_q = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", q)).strip() for q in re.findall(r'<summary class="faq-q">(.*?)</summary>', h, re.S)]
        vis_a = [html_mod.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", re.sub(r"</p>\s*<p>", " ", a)))).strip() for a in re.findall(r'<div class="faq-a"><p>(.*?)</p></div>', h, re.S)]
        if len(faqs) != 1 or len(vis_q) != 5:
            svc_bad.append("%s: needs one FAQPage and five questions" % f)
        else:
            fq = faqs[0]
            sq = [html_mod.unescape(q["name"]) for q in fq.get("mainEntity", [])]
            sa = [q["acceptedAnswer"]["text"] for q in fq.get("mainEntity", [])]
            if sq != [html_mod.unescape(q) for q in vis_q] or sa != vis_a:
                svc_bad.append("%s: FAQ schema differs from the visible questions" % f)
            if "author" not in fq or "publisher" not in fq or (lm and fq.get("dateModified") != lm.group(1)):
                svc_bad.append("%s: FAQPage author, publisher or dateModified" % f)
            # The closing line makes two statements: the day the page was updated and the month its law was read.
            # A content file with no law_month makes them one and the same month, as before 24 Dec 2026. One that
            # gives it may be updated later than its law was read, and the month it gives must be the page's, no
            # later than the page's day and no later than the ledger's own record of when the page was verified.
            mon = re.search(r"reflects the law applying in Victoria as at ([A-Z][a-z]+) (\d{4})\.", h)
            day = fq.get("dateModified") or ""
            read_m = "%s-%02d" % (mon.group(2), months.index(mon.group(1)) + 1) if mon and mon.group(1) in months else ""
            own = service_law_month(f)
            verified = re.search(r"(?m)^\| %s \| (\d{4}-\d{2})-\d{2} \|" % re.escape(f), read("scripts/accuracy-ledger.md"))
            if not read_m or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
                svc_bad.append("%s: needs one closing line with its updated day and the month its law was read" % f)
            elif own is None and read_m != day[:7]:
                svc_bad.append("%s: currency line month %s, updated %s" % (f, read_m, day))
            elif own is not None and (own != read_m or read_m > day[:7] or not verified or read_m > verified.group(1)):
                svc_bad.append("%s: law read in %s on the page and %s in its content file, updated %s, verified %s in the ledger"
                               % (f, read_m, own, day, verified.group(1) if verified else "never"))
        if "It is general information only, not legal advice" not in h:
            svc_bad.append("%s: general information sentence" % f)
        if re.search(r"[–—]| - |specialis|specialt|speciality|accredited|expert", h, re.I):
            svc_bad.append("%s: dash or specialist wording" % f)
    check("service pages meet the playbook standard", not svc_bad, "; ".join(svc_bad[:4]))

    # ---- report ----------------------------------------------------------
    width = max(len(n) for n, _, _ in results)
    failed = 0
    print("Pre-publish gate: %s\n" % newest_name)
    for name, ok, detail in results:
        print("  %s  %-*s  %s" % ("ok  " if ok else "FAIL", width, name, detail))
        failed += not ok
    print("\n%d checks, %d failed" % (len(results), failed))
    if failed:
        print("DO NOT PUBLISH until these are fixed.")
    else:
        print("Mechanical checks pass. Accuracy and freshness still need a human read.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
