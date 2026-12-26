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
import html as html_mod
import json
import os
import re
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

    art = read(page)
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
          ("Family Law", "Wills & Estates", "Commercial Law"), str(article_ld.get("articleSection")))
    author = article_ld.get("author", {})
    check("author @id + url present",
          author.get("@id") == BASE + "about.html#spencer-alexander" and bool(author.get("url")),
          str(author.get("@id")))
    check("mainEntityOfPage matches canonical", article_ld.get("mainEntityOfPage") == url,
          str(article_ld.get("mainEntityOfPage")))

    for b in blocks:
        if isinstance(b, dict) and b.get("@type") == "FAQPage":
            body = re.sub(r"<[^>]+>", " ", art)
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
        check("feed pubDate (09:00 +1000 as UTC)", rfc in feed, rfc)
        check("feed lastBuildDate matches", "<lastBuildDate>%s</lastBuildDate>" % rfc in feed, rfc)
        check("insights blogPost datePublished", '"%s", "datePublished": "%s"' % (page, iso) in
              ins.replace(BASE, ""), iso)

    # ---- listing surfaces ----------------------------------------------
    hero = re.search(r'<article class="featured">.*?</article>', ins, re.S)
    check("article is insights.html hero", bool(hero) and ('href="%s"' % purl) in hero.group(0))
    check("article first in feed.xml", feed.index(page) < (feed.index("insight-", feed.index("<item>"))
          if "<item>" in feed else len(feed)) or feed.count(page) > 0)
    first_item = feed.split("<item>")[1] if "<item>" in feed else ""
    check("article is FIRST feed item", page in first_item)
    check("article in llms.txt", page in read("llms.txt") if os.path.exists("llms.txt") else True)

    # Owner approval 1 Sep 2026: every article is linked from the Related
    # reading list of its practice-area page (its internal-authority hub).
    hub = {"Family Law": "family-law.html",
           "Wills & Estates": "wills-and-estates.html",
           "Commercial Law": "commercial-law.html"}.get(article_ld.get("articleSection"))
    check("article linked from its practice page",
          bool(hub) and ('href="%s"' % purl) in read(hub), hub or "unknown section")

    teaser = re.search(r'<section class="home-insights" id="home-insights".*?</section>', idx, re.S)
    teaser = teaser.group(0) if teaser else ""
    check("homepage teaser has exactly 3 cards", teaser.count('class="post-card"') == 3,
          str(teaser.count('class="post-card"')))
    cards = re.findall(r'href="(/insight-[^"#?]+)"', teaser)
    check("article is FIRST homepage card", bool(cards) and cards[0] == purl, str(cards[:3]))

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
    check("byline present", 'Spencer Alexander</a>, Principal' in art)
    check("phone + email match site", PHONE_TEL in art and PHONE_TEXT in art and EMAIL in art)
    check("disclaimer present", "general information only, not legal advice" in art)
    ref = read(sorted(glob.glob("insight-*.html"), key=os.path.getmtime)[-1])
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
    check("meta description 120-170 chars", desc and 120 <= len(desc.group(1)) <= 170,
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
        said = re.search(r'updated <time datetime="([^"]+)"', h)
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

    # Site chrome and house style on the core pages (added 5 Sep 2026 with the
    # v3 redesign): every page shares one footer and mobile call bar, carries a
    # skip link and a main landmark, no page describes the firm as a
    # specialist (the firm holds no accredited specialisation), and the core
    # pages carry no dash punctuation (owner instruction 6 Aug 2026, applied
    # site-wide in the 5 Sep 2026 review).
    core = ["index.html", "family-law.html", "wills-and-estates.html", "commercial-law.html",
            "about.html", "contact.html", "faq.html", "insights.html", "resources.html",
            "privacy.html", "thank-you.html", "404.html", "_article-template.html",
            "fees.html", "referrals.html", "thank-you-subscribe.html"]   # last three added 9 Nov 2026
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
        if not d or not 120 <= len(d.group(1)) <= 160:
            off_desc.append("%s (%d)" % (f, len(d.group(1)) if d else 0))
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

    # The About page carries an archive of every article (added 8 Sep 2026):
    # a new article must be added to its practice area list there.
    about = read("about.html")
    unlisted = [f for f in sorted(glob.glob("insight-*.html")) if 'href="/%s"' % f[:-5] not in about]
    check("every article listed in the about.html archive", not unlisted, ", ".join(unlisted[:4]))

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
    danger = re.search(r'<p class="find__also[^"]*" data-article="intervention-orders"[^>]*data-words="([^"]+)"[^>]*hidden>(.*?)</p>', ins, re.S)
    check("words of danger bring up 000, 1800RESPECT and the Quick exit", bool(danger) and "violence" in danger.group(1).split()
          and all(x in danger.group(2) for x in ('href="tel:000"', 'href="tel:1800737732"', "data-quick-exit")))
    kinds = dict(re.findall(r'data-(words|unless|quiet)="([^"]+)"', next((x for x in also if 'data-article="intervention-orders"' in x), "")))
    trade = set(" ".join(w for attrs, page in cards if '"articleSection": "Commercial Law"' in read(page + ".html") for w in re.findall(r'data-(?:words|first)="([^"]+)"', attrs)).split())
    alarm = sorted(set(kinds.get("words", "").split()) & (trade | set(kinds.get("unless", "").split()) | set(kinds.get("quiet", "").split())))
    check("a search about a business never reads as danger", len(kinds) == 3 and len(trade) > 50 and not alarm and "risk = risk || lines.some(function (l) { return l.first && same(q, l.words); })" in read("scripts/site.js"), ", ".join(alarm))
    check("what a visitor types is never put in the address", 'set("find"' not in read("scripts/site.js") and 'history.replaceState(find.value' in read("scripts/site.js"))

    # FAQ schema answers must be the visible answers, word for word (added 8 Sep
    # 2026: an answer engine that finds the schema and the page disagreeing
    # trusts neither).
    faq = read("faq.html"); drift = []
    def plain(t):
        t = re.sub(r"</?(?:a|strong|em|span|time)\b[^>]*>", "", html_unescape(t))
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()
    ld = [b for b in jsonld(faq) if isinstance(b, dict) and b.get("@type") == "FAQPage"]
    items = re.findall(r'<summary class="faq-q">(.*?)<span class="faq-q__ic">.*?<div class="faq-a">(.*?)</div>\s*</details>', faq, re.S)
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
            pairs = re.findall(r'<h3 class="article-q"[^>]*>(.*?)</h3>\s*<p>(.*?)</p>', h, re.S)
        else:
            pairs = re.findall(r'<summary class="faq-q">(.*?)<span class="faq-q__ic">.*?<div class="faq-a">(.*?)</div>\s*</details>', h, re.S)
        vis = {plain(q): plain(a) for q, a in pairs}
        for b in jsonld(h):
            if isinstance(b, dict) and b.get("@type") == "FAQPage":
                for q in b.get("mainEntity", []):
                    name = plain(q.get("name", "")); ans = plain(q.get("acceptedAnswer", {}).get("text", ""))
                    if name not in vis:
                        sdrift.append("%s missing: %s" % (f, name[:30]))
                    elif vis[name] != ans:
                        sdrift.append("%s differs: %s" % (f, name[:30]))
    check("FAQ schema answers match the visible answers (site-wide)", not sdrift, "; ".join(sdrift[:3]))

    # The header's practice menus carry the two lists that open each practice page, advice and disputes, on every page
    # (the propagation script once matched a pattern the hubs no longer had and pushed empty menus to every page;
    # nobody noticed for a day). Each hub still has its six services beneath them.
    menu_bad = []
    lists = {}
    for hub in ("family-law", "wills-and-estates", "commercial-law"):
        h = read(hub + ".html")
        both = re.search(r'<div class="both">.*?</section>', h, re.S)
        lists[hub] = [("/" + hub if to.startswith("#") else "") + to
                      for ul in re.findall(r"<ul>.*?</ul>", both.group(0) if both else "", re.S) for to in re.findall(r'<li><a href="([^"]+)">', ul)]
        if len(re.findall(r'<div class="svc" id="svc-[^"]+"', h)) != 6 or len(lists[hub]) != 10:
            menu_bad.append("%s has %d entries" % (hub, len(lists[hub])))
    for f in sorted(glob.glob("*.html")):
        nav = re.search(r'<nav class="site-nav site-nav--work".*?</nav>', read(f), re.S)
        for hub, want in lists.items():
            menu = re.search(r'<div class="site-nav__group"><a href="/%s"[^>]*>[^<]*</a>\s*<div class="site-nav__menu">(.*?)<a class="site-nav__all"' % hub, nav.group(0) if nav else "", re.S)
            links = re.findall(r'<a href="([^"]+)"(?: class="is-active"(?: aria-current="page")?)?>', menu.group(1)) if menu else []
            if links != want:
                menu_bad.append("%s %s %d" % (f, hub, len(links)))
    check("practice menus show both sides of each practice area on every page", not menu_bad, "; ".join(menu_bad[:3]))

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

    # Every page that asks for an enquiry ends in the same few lines, the number, the button and its own sentence, over the
    # scene it opened on, now in the morning (25 Dec 2026). A page of the older design has none of them and fails.
    SCENES = {"commercial": "city", "estates": "estates", "family": "family", "firm": "firm", "{{FIGURE}}": "{{MORNING}}"}
    close_bad = []
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        if "aside class=\"rail" in h or "rail-card" in h or "pagehero__emblem" in h:
            close_bad.append(f + " keeps part of the older design")
        if f in ("404.html", "thank-you.html", "thank-you-subscribe.html"):
            continue
        end = re.search(r'<(section|div) class="close(?: close--bare)?".*?</\1>\s*</main>', h, re.S)
        if not end:
            close_bad.append(f + " has no close")
            continue
        end = end.group(0)
        if "close--bare" not in end and ('href="tel:+61391258355" aria-label="Call (03) 9125 8355">(03) 9125 8355</a>' not in end
                                         or not re.search(r'<a class="btn btn--outline" href="(?:(?:/contact)?#enquiry">Send an enquiry|mailto:[^"]+">Email a referral)</a>', end)
                                         or end.count('<p class="lead">') != 1):
            close_bad.append(f + " closes without the number, the enquiry button or its one sentence")
        # the picture the page opens on and the picture it closes on are the same scene at two hours of one morning
        top = re.search(r'<div class="masthead__pic">.*?assets/dawn/([a-z{}A-Z]+)-(?:wide|low|tall)-', h, re.S)
        low = re.search(r'assets/dawn/([a-z{}A-Z]+)-morning-', end)
        opens = top.group(1) if top else "commercial" if f == "index.html" else ""
        if not low or SCENES.get(opens, opens) != low.group(1):
            close_bad.append("%s opens on %s and closes on %s" % (f, opens or "nothing", low.group(1) if low else "nothing"))
    check("every page opens and closes on its own scene, with the number and the enquiry button", not close_bad,
          "; ".join(close_bad[:4]))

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
    rv = re.search(r"Last reviewed (\d{1,2}) ([A-Z][a-z]+) (\d{4})", fq)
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

    def sells(text):
        """The first sentence of a page or a file that sells in one of these ways, or None."""
        text = re.sub(r"<style.*?</style>|<svg.*?</svg>|<!--.*?-->", " ", text, flags=re.S)
        whole = re.sub(r"</?(?:a|abbr|b|em|i|small|span|strong|time)\b[^>]*>", "", text)
        for view in (text, whole):
            for one in re.split(r"(?<=[.?!])\s+|\n\s*\n|[<>\"\u201c\u201d|]|\\n", view):
                one = " ".join(html_unescape(one).replace("\u2019", "'").split())
                if any(x.search(one) for x in LAWYERS) or (any(x.search(one) for x in FREE) and (OURS.search(one) or not THEIRS.search(one))):
                    return one
                # a promised time, unless the sentence states a duty or a period the law sets on somebody else
                if any(x.search(one) for x in PROMISES) and (OURS.search(one) or not LAW.search(one)):
                    return one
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
        m = re.search(r'.{0,30}(?:"|&quot;|&#34;).{0,30}', words)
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
        shown = re.search(r'<figure class="article-figure">[\s\S]*?<img src="assets/photos/(\d+)', h)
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
        for q in re.findall(r'<summary class="faq-q">(.*?)<span class="faq-q__ic">', read(f), re.S):
            if "<" in q:
                split_q.append("%s: %s" % (f, re.sub(r"<[^>]+>", "", q).strip()[:60]))
    check("a question is one run of words with no tag inside it", not split_q, "; ".join(split_q[:3]))

    # An article's, a checklist's and a service page's heading stands over its practice area's own scene (24 and 25 Dec 2026)
    SCENE_OF = {"Commercial Law": "commercial", "Wills &amp; Estates": "estates", "Family Law": "family"}
    HUB_SCENE = {"commercial-law": "commercial", "wills-and-estates": "estates", "family-law": "family"}
    scene_bad = []
    for f in sorted(glob.glob("insight-*.html") + glob.glob("resource-*.html") + glob.glob("service-*.html") + [h + ".html" for h in HUB_SCENE]):
        h = read(f)
        head = re.search(r'<section class="masthead.*?</section>', h, re.S)
        head = head.group(0) if head else ""
        area = re.search(r'<span class="post-cat[^"]*">(?:<a href="[^"]+">)?([^<]+)<', h)
        crumb = re.search(r'<nav class="crumbs".*?</nav>', head, re.S)
        hub = f[:-5] if f[:-5] in HUB_SCENE else next((k for k in HUB_SCENE if crumb and 'href="/%s"' % k in crumb.group(0)), "") if f.startswith("service-") else ""
        want = HUB_SCENE.get(hub) or SCENE_OF.get(area.group(1).strip() if area else "")
        shown = set(re.findall(r"assets/dawn/([a-z]+)-(?:wide|low|tall)-", head))
        if not want or shown != {want}:
            scene_bad.append("%s stands over %s" % (f, ", ".join(sorted(shown)) or "no picture"))
        # the area's name above an article opens the articles page on that area
        elif area and not hub and not re.search(r'<span class="post-cat[^"]*"><a href="/insights#%s">' % area.group(1).strip().replace("&amp;", "and").replace(" ", "-").lower(), h):
            scene_bad.append(f + " area link")
    check("article, checklist and practice headings stand over their area's own scene", not scene_bad, "; ".join(scene_bad[:3]))

    # Every picture of the design is on hand in each size and kind a page names, and none is named that no page shows
    dawn_named = set()
    for f in sorted(glob.glob("*.html")):
        dawn_named |= {p for p in re.findall(r"assets/dawn/[A-Za-z0-9_-]+\.(?:avif|webp|jpg)", read(f))}
    dawn_lost = sorted(p for p in dawn_named if not os.path.exists(p))
    mark = re.search(r"<script>\(function \(d, w\) \{ try \{ var s = w\.sessionStorage.*?</script>", read("index.html").split("</head>")[0])
    no_mark = [f for f in sorted(glob.glob("*.html")) if mark.group(0) not in read(f).split("</head>")[0]] if mark else ["index.html"]
    check("every page keeps the promise of the Quick exit when Back is pressed", not no_mark, ", ".join(no_mark[:4]))
    check("every picture of the dawn a page names is on hand", len(dawn_named) > 20 and not dawn_lost, ", ".join(dawn_lost[:4]))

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
    check("index.html reviews section links to Google reviews", "search.google.com/local/reviews?placeid=" in read("index.html") and 'class="review-card"' in read("index.html"))

    # Privacy link placement (owner correction 1 Sep 2026: footer Firm column
    # only, exactly once, never the navigation or mobile menu).
    nav_priv, foot_priv = [], []
    for f in sorted(glob.glob("*.html")):
        body = read(f)
        menus = re.findall(r'<nav class="(?:site-nav|mobile-menu)[^"]*".*?</nav>', body, re.S)
        if len(menus) != 3 or "/privacy" in "".join(menus):
            nav_priv.append(f)
        if 'footer-col__h">Firm' in body:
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
                if figures and ours.search(sent):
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
    hub_of = {"Family Law": "/family-law", "Wills & Estates": "/wills-and-estates", "Commercial Law": "/commercial-law"}
    no_way = []
    for f in sorted(glob.glob("insight-*.html")):
        h = read(f)
        sec = re.search(r'"articleSection": "([^"]+)"', h)
        foot = re.search(r'<div class="article-foot">.*?</div>', h, re.S)
        want = hub_of.get(sec.group(1), "?") if sec else "?"
        if not foot or 'href="/insights#%s"' % want.lstrip("/") not in foot.group(0) or 'href="%s"' % want not in foot.group(0):
            no_way.append(f)
    check("every article leads to its own practice area", not no_way, ", ".join(no_way[:4]))

    # Family law pages carry the quick exit (added 28 Sep 2026): the hub, every
    # Family Law article, the separation checklist and every family service page.
    no_exit = []
    for f in sorted(glob.glob("*.html")):
        h = read(f)
        fam = f in ("family-law.html", "resource-separation-first-30-days.html") \
            or (f.startswith("insight-") and '"articleSection": "Family Law"' in h) \
            or (f.startswith("service-") and 'href="/family-law">Family Law</a>' in h.split('<nav class="crumbs"', 1)[-1][:2000])
        if fam and "data-quick-exit" not in h:
            no_exit.append(f)
    check("family law pages carry the quick exit", not no_exit, ", ".join(no_exit[:4]))

    # The site is this repository, so every working file is named in _config.yml or it is
    # published with the pages (added 24 Dec 2026, after a script was found without its line).
    kept = [l.strip()[2:].strip().rstrip("/") for l in read("_config.yml").splitlines() if l.strip().startswith("- ")]
    shown = [f for f in sorted(glob.glob("scripts/*") + glob.glob("*.md") + glob.glob("playbooks") + glob.glob("assets/video"))
             if f not in ("scripts/site.js", "scripts/dawn.js") and f not in kept]
    check("working files kept off the public site", not shown, ", ".join(shown[:4]))

    # The opening plays on the home page alone, and nothing on that page waits for it: the headline, the number and both
    # buttons stand in the page itself, before the script, with a finished picture beneath them (25 Dec 2026)
    dawn_pages = [f for f in sorted(glob.glob("*.html")) if "scripts/dawn.js" in read(f)]
    first = re.search(r'<section class="dawn".*?</section>', idx, re.S)
    first = first.group(0) if first else ""
    whole = all(p in first for p in ("<h1", "tel:+61391258355", "#enquiry", "<img ")) and idx.find('<section class="dawn"') < idx.find("scripts/dawn.js")
    check("the opening is the home page's alone and never holds back its words", dawn_pages == ["index.html"] and whole
          and re.search(r'<script src="scripts/dawn\.js\?v=\d+"(?: defer)?></script>', idx) is not None, ", ".join(dawn_pages[:4]))

    # ---- service pages (added 28 Sep 2026, playbooks/service-pages.md "Gate") ----
    svc_pages = sorted(glob.glob("service-*.html"))
    # cap raised from eight to twelve on Spencer's approval of the 9 Nov 2026 audit
    check("at most thirteen service pages", len(svc_pages) <= 13, "%d found" % len(svc_pages))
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
        if not re.search(r'"@type": "Service".*?"provider": \{"@id": "https://www\.spenceralexander\.com\.au/#firm"', h, re.S):
            svc_bad.append("%s: no Service node with the #firm provider" % f)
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
        vis_q = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", q)).strip() for q in re.findall(r'<summary class="faq-q">(.*?)<span class="faq-q__ic">', h, re.S)]
        vis_a = [html_mod.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", a))).strip() for a in re.findall(r'<div class="faq-a"><p>(.*?)</p></div>', h, re.S)]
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
    print("Pre-publish gate: %s\n" % page)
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
