#!/usr/bin/env python3
"""List a new article everywhere it belongs, from the article itself (added 31 December 2026).

    python3 scripts/add-article.py insight-the-slug.html --words "ten to thirty single words" [--first "up to five words"]
                                   [--card "The sentence on its card."] [--label "A shorter name for the practice page"]

Write the article from _article-template.html first. This then
    sets the article's own word count, in its markup, and its reading time, under its title,
    puts it at the head of insights.html, moves the one that stood there into the grid, puts it first in the page's markup, and adds it to the
    line beneath the search that offers the firm's own page on its subject,
    makes the front page name the three newest articles,
    puts it first in feed.xml, in sitemap.xml and under its practice area in llms.txt,
    adds it to the reading list of its practice page, in that page's content file, and builds that page again,
    moves its photograph from Ready to use to Used in playbooks/photographs.md, and
    moves the date of the practice page, the articles page and the front page to the day of the article.
--words are the words a visitor would type for the subject, in small letters, without the words of its title. --first are the few for which
it should come before every other article. --card is left out where the description says what the article answers in one plain sentence.

It reads and checks everything before it writes anything, and stops where the article is listed already, a photograph is missing or belongs
to another article, or a placeholder is left in the page. Links from older pages to the new one, and scripts/check-publish.py, come after it.
"""
import argparse, datetime, glob, html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.spenceralexander.com.au/"
PAGES = {"Commercial Law": "commercial-law", "Wills and Estates": "wills-and-estates", "Family Law": "family-law"}
SIZES = ("-520.webp", ".webp", "-1280.webp", "-2176.webp", ".jpg", "-1200.jpg")


def read(name):
    return open(os.path.join(ROOT, name), encoding="utf-8").read()


def stop(why):
    raise SystemExit("STOPPED, nothing written. " + why)


def once(text, old, new, where):
    if text.count(old) != 1:
        stop("%s holds this %d times and not once: %s" % (where, text.count(old), old[:90]))
    return text.replace(old, new)


def shown(day):
    return "%d %s" % (day.day, day.strftime("%b %Y"))


def words_of(body):
    """The words of an article's body, counted as scripts/check-publish.py counts them."""
    return len(re.sub(r"<[^>]+>", " ", body).split())


def article(name):
    """What the lists need to know about an article, read from its own page."""
    page = read(name)
    if "{{" in page:
        stop("%s still holds the placeholder %s" % (name, re.search(r"\{\{[^}]*\}*", page).group(0)))
    node = next(n for n in map(json.loads, re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', page)) if n.get("@type") == "Article")
    body = page[page.index('<div class="article__body">'):]
    figure = re.search(r'<img src="assets/photos/([\w-]+)\.jpg" alt="([^"]*)"', body)
    count = words_of(body[:body.index('<p class="article-sources">')])
    work = re.search(r'<p class="article-work"><a class="more" href="([^"]+)">Our work: ([^<]+)</a></p>', body)
    if not work:
        stop("%s has no line to the firm's own page beneath its opening, as _article-template.html sets out" % name)
    return {"file": name, "slug": name[:-5], "page": page, "title": node["headline"], "about": node["description"], "area": node["articleSection"],
            "work": work.groups(), "day": datetime.date.fromisoformat(node["datePublished"]), "photo": figure.group(1), "alt": figure.group(2),
            "count": count, "minutes": max(3, round(count / 230))}


def photograph(photo, alt, place):
    head = place == "head"
    offered = ", ".join("assets/photos/%s%s %dw" % (photo, end, wide) for end, wide in (("-520.webp", 520), (".webp", 800), ("-1280.webp", 1280)) + ((("-2176.webp", 2176),) if head else ()))
    sizes = {"head": "(min-width: 56.25em) 56vw, 92vw", "grid": "(min-width: 62.5em) 30vw, (min-width: 40em) 45vw, 104px", "front": "(min-width: 80em) 384px, (min-width: 56.25em) 30vw, 90vw"}[place]
    return ('<picture><source type="image/webp" srcset="%s" sizes="%s"><img src="assets/photos/%s.jpg" alt="%s" %s width="800" height="500"></picture>'
            % (offered, sizes, photo, alt, 'fetchpriority="high"' if head else 'loading="lazy"'))


def at_head(a, card, attrs):
    return '''<article class="featured">
          <div class="featured__media featured__media--photo">
            %s
            <span class="post-cat">%s</span>
          </div>
          <div class="featured__body"%s>
            <span class="label">Newest</span>
            <h2 class="featured__title"><a href="/%s">%s</a></h2>
            <p class="featured__excerpt">%s</p>
            <div class="featured__foot">
              <span class="card-link" aria-hidden="true">Read article</span>
              <span class="post-meta">%s · %d min read</span>
            </div>
          </div>
        </article>''' % (photograph(a["photo"], a["alt"], "head"), a["area"], attrs, a["slug"], html.escape(a["title"], quote=False), html.escape(card, quote=False), shown(a["day"]), a["minutes"])


def in_grid(old):
    """The article that stood at the head, as a card. Everything on the card is what stood at the head."""
    pick = lambda rx: re.search(rx, old, re.S).group(1)
    day, minutes = re.search(r'<span class="post-meta">([^<·]+) · (\d+ min read)</span>', old).groups()
    area = pick(r'<span class="post-cat">([^<]+)</span>')
    return '''          <article class="post-card">
            <div class="post-card__media post-card__media--photo">
              %s
              <span class="post-cat">%s</span>
            </div>
            <div class="post-card__body"%s>
              <h3 class="post-card__title">%s</h3>
              <p class="post-card__excerpt">%s</p>
              <span class="post-card__meta"><span class="post-card__area">%s<span class="dot"> · </span></span><span class="nowrap">%s</span> · <span class="nowrap">%s</span></span>
            </div>
          </article>
''' % (photograph(pick(r'src="assets/photos/([\w-]+)\.jpg"'), pick(r'alt="([^"]*)"'), "grid"), area, pick(r'<div class="featured__body"([^>]*)>'),
       pick(r'<h2 class="featured__title">(.*?)</h2>'), pick(r'<p class="featured__excerpt">(.*?)</p>'), area, day.strip(), minutes)


def main():
    p = argparse.ArgumentParser(description="List a new article everywhere it belongs.")
    p.add_argument("article"); p.add_argument("--words", required=True); p.add_argument("--first", default="")
    p.add_argument("--card"); p.add_argument("--label")
    o = p.parse_args()
    a = article(os.path.basename(o.article))
    url, card = SITE + a["file"], (o.card or a["about"]).strip()
    words, first = o.words.lower().split(), o.first.lower().split()

    # everything is read and checked first
    insights, front, feed, sitemap, llms = (read(n) for n in ("insights.html", "index.html", "feed.xml", "sitemap.xml", "llms.txt"))
    if a["area"] not in PAGES:
        stop("the article's section is %r, and it must be one of %s" % (a["area"], ", ".join(PAGES)))
    listed = [n for n, t in (("insights.html", insights), ("index.html", front), ("feed.xml", feed), ("sitemap.xml", sitemap), ("llms.txt", llms)) if "/" + a["slug"] in t]
    if listed:
        stop("%s is listed already in %s" % (a["file"], ", ".join(listed)))
    missing = [a["photo"] + end for end in SIZES if not os.path.exists(os.path.join(ROOT, "assets/photos", a["photo"] + end))]
    if missing:
        stop("the photograph lacks %s. python3 scripts/make-webp.py --photo writes all six" % ", ".join(missing))
    if 'src="assets/photos/%s.jpg"' % a["photo"] in insights:
        stop("the photograph %s belongs to another article" % a["photo"])
    title = set(re.findall(r"[a-z0-9]+", a["title"].lower()))
    if not 10 <= len(words) <= 30 or len(first) > 5 or any(not re.fullmatch(r"[a-z0-9]+", w) for w in words + first) or title & set(words):
        stop("--words takes ten to thirty single words in small letters that its title does not hold, and --first at most five. In the title already: %s"
             % (", ".join(sorted(title & set(words))) or "none"))
    if not card.endswith((".", "?")) or len(card) > 200:
        stop("the sentence on the card is one sentence of at most 200 characters, with its full stop")
    earlier = re.findall(r'<url>\s*<loc>%s(insight-[^<]+)</loc>' % re.escape(SITE), sitemap)
    if max(article(n)["day"] for n in earlier) >= a["day"]:
        stop("an article of that day, or a later one, is published already")
    content = "playbooks/service-content/%s.json" % PAGES[a["area"]]
    practice = json.loads(read(content))

    out = {}
    # the article: the count in its markup and the time under its title
    page = re.sub(r'("wordCount":\s*)\d+', r"\g<1>%d" % a["count"], a["page"], count=1)
    out[a["file"]] = re.sub(r"(</time> · )\d+( min read)", r"\g<1>%d\2" % a["minutes"], page, count=1)
    # the articles page
    old = re.search(r'(?s)<article class="featured">.*?</article>', insights).group(0)
    attrs = (' data-first="%s"' % " ".join(first) if first else "") + ' data-words="%s"' % " ".join(words)
    grid = '<div class="post-grid" data-insights-grid>\n'
    insights = once(once(insights, old, at_head(a, card, attrs), "insights.html"), grid, grid + in_grid(old), "insights.html")
    # the firm's own page on the subject, offered beneath the search
    short, (link, name) = a["slug"][len("insight-"):], a["work"]
    line = next(filter(None, (re.search(r'<p class="find__also" data-after="([^"]+)" hidden>Our work: <a href="%s">' % re.escape(l), insights) for l in (link, link.split("#")[0]))), None)
    if line:
        insights = once(insights, line.group(0), line.group(0).replace(line.group(1), line.group(1) + " " + short), "insights.html")
    else:
        mark = next(l for l in insights.splitlines(True) if "There is a checklist too:" in l)
        insights = insights.replace(mark, '          <p class="find__also" data-after="%s" hidden>Our work: <a href="%s">%s</a></p>\n' % (short, link, name) + mark, 1)
    entry = {"@type": "Article", "@id": url + "#article", "headline": a["title"], "url": url, "datePublished": a["day"].isoformat(), "articleSection": a["area"], "publisher": {"@id": SITE + "#firm"}}
    out["insights.html"] = once(insights, '"blogPost": [', '"blogPost": [%s, ' % json.dumps(entry, ensure_ascii=False), "insights.html")
    # the front page
    three = re.search(r'(?s)(<div class="bays reads">\n)((?:          <article>.*?</article>\n){3})', front)
    kept = three.group(2).splitlines(True)[:2]
    mine = '          <article><div class="reads__pic">%s</div><span class="label">%s</span><h3 class="reads__t"><a href="/%s">%s</a></h3><p class="reads__m">%s</p></article>\n' % (
        photograph(a["photo"], a["alt"], "front"), a["area"], a["slug"], html.escape(a["title"], quote=False), shown(a["day"]))
    out["index.html"] = once(front, three.group(2), mine + "".join(kept), "index.html")
    # the feed, the sitemap and the list for search and answer engines
    stamp = (a["day"] - datetime.timedelta(1)).strftime("%a, %d %b %Y 23:00:00 +0000")      # nine in the morning at +1000
    item = '''    <item>
      <title>%s</title>
      <link>%s</link>
      <guid isPermaLink="true">%s</guid>
      <pubDate>%s</pubDate>
      <dc:creator>Spencer Alexander Lawyers</dc:creator>
      <category>%s</category>
      <description>%s</description>
    </item>
''' % (html.escape(a["title"], quote=False), url, url, stamp, a["area"], html.escape(a["about"], quote=False))
    feed = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", "<lastBuildDate>%s</lastBuildDate>" % stamp, feed)
    out["feed.xml"] = feed.replace("    <item>\n", item + "    <item>\n", 1)
    row = "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n  </url>\n"
    before = "  <url>\n    <loc>%s%s</loc>" % (SITE, earlier[0])
    out["sitemap.xml"] = once(sitemap, before, row % (url, a["day"].isoformat()) + before, "sitemap.xml")
    head = "## %s articles\n\n" % a["area"]
    line = "- [%s](%s): Published %d %s. %s\n" % (a["title"], url, a["day"].day, a["day"].strftime("%B %Y"), a["about"])
    out["llms.txt"] = once(llms, head, head + line, "llms.txt")
    # the practice page, in its content file
    practice["related"].append({"href": "/" + a["slug"], "label": o.label or a["title"]})
    out[content] = json.dumps(practice, ensure_ascii=False, indent=2) + "\n"

    # the list of photographs
    photos = read("playbooks/photographs.md")
    ready, rest = photos.split("## How to add one", 1)
    photos = re.sub(r"(?m)^\| %s \|.*\n" % re.escape(a["photo"]), "", ready) + "## How to add one" + rest
    used = "| Photograph | Article | Alt text |\n|---|---|---|\n"
    out["playbooks/photographs.md"] = once(photos, used, used + "| %s | %s | %s |\n" % (a["photo"], a["title"], html.unescape(a["alt"])), "playbooks/photographs.md")

    for name, text in out.items():
        open(os.path.join(ROOT, name), "w", encoding="utf-8").write(text)
    pages = [PAGES[a["area"]] + ".html", "insights.html", "index.html"]
    for args in (["scripts/build-service-page.py", content], ["scripts/fees.py", "stamp", a["day"].isoformat()] + pages):
        run = subprocess.run([sys.executable, "-B"] + args, cwd=ROOT, capture_output=True, text=True)
        print((run.stdout + run.stderr).strip())
        if run.returncode:
            raise SystemExit("the lists are written, and this step did not finish: %s" % " ".join(args))
    print("%s is listed on the articles page, the front page, %s.html, the feed, the sitemap and llms.txt: %d words, %d min read" % (a["file"], PAGES[a["area"]], a["count"], a["minutes"]))
    print("Next: link it from the pages that already discuss its subject, then run python3 scripts/check-publish.py")


if __name__ == "__main__":
    main()
