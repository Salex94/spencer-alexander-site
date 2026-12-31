#!/usr/bin/env python3
"""Builds the three practice pages and the service pages from their content files.

    python3 scripts/build-service-page.py playbooks/service-content/service-probate.json ...
    python3 scripts/build-service-page.py --all

A content file in playbooks/service-content holds a page's words and nothing else, this script holds the order they stand in,
and scripts/parts.py holds the head, the header, the picture and the close that every page shares. To change a page, edit its
content file and build it again, and never edit the page. playbooks/service-pages.md says what each part of a content file is for.
"""
import glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parts import *

BAYS = {1: " bays--one", 2: " bays--two", 3: "", 4: " bays--four"}


def section(body, kind="", at=""):
    return '\n    <section class="section%s"%s>\n      <div class="container">\n%s      </div>\n    </section>\n' % (
        " " + kind if kind else "", ' id="%s"' % at if at else "", body)


def paras(ps):
    return "".join("<p>%s</p>" % p for p in ps)


def heading(x):
    """A piece of work: its name, which is a link where it has a page of its own."""
    return '<h4 class="items__t">%s</h4><p>%s</p>' % ('<a href="%s">%s</a>' % (x["href"], x["t"]) if x.get("href") else x["t"], x["p"])


def opening(c):
    """The title on the page's own ivory, what is urgent, and the photograph. On a computer the photograph is drawn straight beneath the
    title, unless what is urgent names the emergency number, which comes before any view."""
    words = c["urgent"]["text"] if c.get("urgent") else []
    urgent = '''    <section class="urgent wine" id="urgent" aria-label="If it is urgent"><div>
      <strong>%s</strong>
      <div>%s<a class="urgent__call" href="tel:+61391258355">Call (03) 9125 8355</a></div>
    </div></section>
''' % (c["urgent"]["strong"], paras(words if isinstance(words, list) else [words])) if words else ""
    m = '''    <section class="top">
      %s
      <h1 class="top__h">%s%s <span class="top__place">%s</span></h1>
      <p class="top__lead">%s</p>
      <div class="acts">%s %s</div>
    </section>
''' % (crumbs(c["trail"]), c["h1"]["service"], "" if c["h1"]["place"].startswith("in ") else '<span class="unseen">:</span>', c["h1"]["place"], c["lead"], TEL, ENQUIRE) + urgent + band(c["slug"])
    return '    <div class="view">\n%s    </div>\n' % m if urgent and c["slug"] in BANDS and '"tel:000"' not in urgent else m


def brief(c, jump=()):
    """The summary, which must stand on its own wherever it is quoted. The large type says something a client can use, and the small
    type says who the firm is and where, the day and the legislation."""
    named = c["brief"].get("sources") or []
    stray = [a for a in named if ">%s</a>" % a not in c["sources"]]
    if not named or stray:
        raise SystemExit("%s: the summary needs its sources, each from the page's Sources line: %s" % (c["slug"], ", ".join(stray) or "none given"))
    held = [re.sub(r" (\d{4}) \((Vic|Cth)\)$", r"&nbsp;\1&nbsp;(\2)", a) for a in named]
    listed = held[0] if len(held) == 1 else ", ".join(held[:-1]) + " and " + held[-1]
    parts = '        <nav class="jump jump--page" aria-label="On this page">%s</nav>\n' % "".join('<a href="#%s">%s</a>' % x for x in jump) if jump else ""
    return section(parts + '''        <div class="brief">
          <span class="label">In brief</span>
          <p class="brief__say">%s</p>
          <ul>
%s          </ul>
          <p class="brief__by">%s Published by Spencer Alexander Lawyers and updated on %s. Legislation: %s.</p>
        </div>
''' % (c["brief"]["say"], "".join("            <li>%s</li>\n" % b for b in c["brief"]["bullets"]), c["brief"]["entity"], c["updated"], listed))


def work(c, kind="work"):
    groups = "".join('          <div%s>\n            <h3 class="h3">%s</h3>\n            <ul class="items">\n%s            </ul>\n          </div>\n' % (
        ' id="%s"' % g["id"] if g.get("id") else "", g["t"],
        "".join('              <li%s>%s</li>\n' % (' id="%s"' % x["id"] if x.get("id") else "", heading(x)) for x in g["items"])) for g in c["work"]["groups"])
    more = '        <p class="after">%s</p>\n' % c["work"]["more"] if c["work"].get("more") else ""
    return section('        <h2 class="h2">%s</h2>\n        <div class="bays bays--two">\n%s        </div>\n%s' % (c["work"]["h2"], groups, more), kind, "what-we-do")


def course(c):
    """The stages the law sets for this matter, numbered in the order a client meets them."""
    rows = "".join('          <li><h3 class="items__t">%s</h3><p>%s</p></li>\n' % (x["t"], x["d"]) for x in c["process"]["steps"])
    return section('        <h2 class="h2">%s</h2>\n        <ol class="bays%s items course">\n%s        </ol>\n' % (c["process"]["h2"], BAYS[len(c["process"]["steps"])], rows), "work", "steps")


def columns(rows, kind="", each=lambda x: '<h3 class="h3">%s</h3><p>%s</p>' % (x["t"], x["p"])):
    return '        <div class="bays%s%s">\n%s        </div>\n' % (BAYS[len(rows)], " " + kind if kind else "", "".join('          <div>%s</div>\n' % each(x) for x in rows))


def fees(c):
    links = " ".join('<a class="more" href="%s">%s</a>' % (x["href"], x["label"]) for x in c["fee"].get("links", []))
    return section('        <h2 class="h2">%s</h2>\n%s%s' % (c["fee"]["h2"], columns(c["fee"]["cols"], "fees3"), "        <p>%s</p>\n" % links if links else ""), at="fees")


def asked(c):
    """The questions, then the page's authorities and the month its law was read."""
    return section('''        <h2 class="h2">%s</h2>
        %s
        <p class="after"><a class="more" href="/faq">More questions and answers</a></p>
        <p class="article-sources">Sources: %s</p>
        <p class="page-close">Published by Spencer Alexander Lawyers and updated on %s. This page reflects the law applying in Victoria as at %s. It is general information only, not legal advice, and does not take your circumstances into account.</p>
''' % (c["faq_h2"], questions(c["faqs"]), c["sources"], c["updated"], month_of(c.get("law_month", c["date"]))), "linen", "questions")


def reading(rows, kind=""):
    return '<ul class="links%s">\n%s            </ul>' % (kind, "".join('              <li><a href="%s">%s</a></li>\n' % (x["href"], x["label"]) for x in rows))


def service(c):
    """One kind of matter: what the work is, the stages the law sets, how it is approached, an example, the first engagement, the
    time limits and the fees."""
    m = [opening(c), brief(c, [("what-we-do", "What we do")] + ([("steps", "The process")] if c.get("process") else []) + [
        ("example", "An example"), ("first", "The first steps")] + ([("time-limits", "Time limits")] if c.get("limits") else []) + [
        ("fees", "Fees"), ("questions", "Questions")]), work(c)] + ([course(c)] if c.get("process") else [])
    two = lambda a, b: '        <div class="bays bays--two pair">\n          <div>%s</div>\n          <div>%s</div>\n        </div>\n' % (a, b)
    m.append(section(two('<h2 class="h3">%s</h2><div class="prose">%s</div>' % (c["approach"]["h2"], paras(c["approach"]["paras"])),
                         '<h2 class="h3">%s</h2><div class="prose">%s</div>' % (c["value"]["h2"], paras(c["value"]["paras"]))), "linen"))
    m.append(section('        <span class="label">A hypothetical example</span>\n        <h2 class="h2">%s</h2>\n%s' % (
        c["example"]["title"], columns(c["example"]["cols"], each=lambda x: "<h3>%s</h3><p>%s</p>" % (x["t"], x["p"]))), "night example", "example"))
    m.append(section(two('<h2 class="h3">%s</h2><ol class="steps">%s</ol>' % (c["first"]["h2"], "".join(
        '<li><h3 class="steps__t">%s</h3><p>%s</p></li>' % (x["t"], x["d"]) for x in c["first"]["steps"])),
        '<h2 class="h3">%s</h2><ul class="gets">%s</ul>' % (c["receive"]["h2"], "".join("<li>%s</li>" % x for x in c["receive"]["items"]))), at="first"))
    if c.get("limits"):
        m.append(section('        <h2 class="h2">%s</h2>\n%s' % (c["limits"]["h2"], columns(c["limits"]["items"], "figures figures--long" if any(len(x["figure"]) > 12 for x in c["limits"]["items"]) else "figures", lambda x:
            '<p class="figure__n">%s</p><h3 class="figure__t">%s</h3><p>%s</p>' % (x["figure"], x["t"], x["p"]))), "linen", "time-limits"))
    m += [fees(c), asked(c), section(two('<div class="wider"><h2 class="h3">%s</h2><p>%s</p></div>' % (c["wider"]["h2"], c["wider"]["p"]),
                                         '<h2 class="h3">Related reading</h2>%s' % reading(c["related"])))]
    return m


def practice(c):
    """A practice area: everything it covers, each a link to its own page, and where it meets the other two."""
    return [opening(c), work(c, "work--area"), brief(c),
            section('        <h2 class="h2">%s</h2>\n%s%s' % (c["meets"]["h2"], '        <p class="lead">%s</p>\n' % c["meets"]["lead"] if c["meets"].get("lead") else "",
                                                             columns(c["meets"]["cols"], "fees3 meets")), "linen"),
            fees(c), asked(c), section('        <h2 class="h2">%s</h2>\n        %s\n        <p class="after"><a class="more" href="/insights#%s">All %s insights</a></p>\n' % (
                c["related_h2"], reading(c["related"], " links--two"), c["slug"], c["label"].lower() if c["slug"] != "wills-and-estates" else "wills and estates"))]


def main(path, out=None):
    c = json.load(open(path, encoding="utf-8"))
    slug, url, area = c["slug"], SITE + c["slug"] + ".html", c.get("kind") == "area"
    family = "family-law" in (slug, c.get("hub"))
    c["updated"] = '<time datetime="%s">%s</time>' % (c["date"], long_date(c["date"]))
    c["trail"] = [("Home", "/")] + ([(c["label"], None)] if area else [(dict(AREAS)[c["hub"]], "/" + c["hub"]), (c["crumb"], None)])

    said = "does not clear your browsing history" in json.dumps(c)     # said once on a page, and otherwise in its close
    m = "".join(practice(c) if area else service(c)) + close(c["cta"]["h2"], c["cta"]["lead"], family and (SAFE.split(" The Quick exit")[0] if said else True))

    firm = next(b for b in (json.loads(x) for x in re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', read("index.html"), re.S)) if b.get("@type") == "LegalService")
    picture, alt = BANDS[slug] if slug in BANDS else BANDS[c["hub"]]
    card = SITE + "assets/cards/%s.jpg" % picture
    offered = {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service", "url": url, "name": c["service_name"],
               "serviceType": c["service_name"], "description": c["description"], "areaServed": firm["areaServed"],
               "provider": {"@type": "LegalService", "@id": SITE + "#firm", "name": firm["name"], "url": SITE, "telephone": firm["telephone"], "address": firm["address"]}}
    if area:
        offered["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": c["label"], "itemListElement": [
            {"@type": "Offer", "itemOffered": dict({"@type": "Service", "name": text(x.get("name", x["t"]))}, **(
                {"@id": SITE + x["href"].strip("/").split("#")[0] + ".html#service", "url": SITE + x["href"].strip("/").split("#")[0] + ".html"}
                if x.get("href", "").startswith("/service-") and "#" not in x["href"] else {"url": "%s#%s" % (url, x["id"])} if x.get("id") else {}))}
            for g in c["work"]["groups"] for x in g["items"]]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq", "url": url, "inLanguage": "en-AU", "dateModified": c["date"],
           "author": {"@id": SITE + "#firm"}, "publisher": {"@id": SITE + "#firm"}, "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": url + "#service"},
           "primaryImageOfPage": {"@type": "ImageObject", "url": card, "width": 1200, "height": 630},
           "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".brief__say", ".brief__by", ".brief li"]},
           "mainEntity": [{"@type": "Question", "name": text(q["q"]), "acceptedAnswer": {"@type": "Answer", "text": text(q["a"])}} for q in c["faqs"]]}
    whole = page("/" + slug, head(c["title"], c["description"], url, card, alt), (offered, crumb_data(c["trail"], url), faq), m, family)
    with open(os.path.join(out or ROOT, slug + ".html"), "w", encoding="utf-8") as f:
        f.write(whole)
    return "%s.html, %d words" % (slug, len(text(re.search(r"<main.*?</main>", whole, re.S).group(0)).split()))


if __name__ == "__main__":
    args, out = sys.argv[1:], None
    if args[:1] == ["--out"]:       # build somewhere else, which is how the checks compare a fresh build with the page
        out, args = args[1], args[2:]
    if args == ["--all"]:
        args = sorted(glob.glob(os.path.join(ROOT, "playbooks/service-content/*.json")))
    for p in args:
        print("built", main(p, out))
