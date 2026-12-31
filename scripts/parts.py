"""The parts every page of the site is made from, kept in one place so that no page drifts from another.

build-service-page.py makes the service pages from these, propagate-chrome.py copies the shared ones from index.html to every
other page, and check-publish.py reads the names below. Change the header, menus, footer or the shared lines of the head on
index.html, change a band's picture in BANDS, and run propagate-chrome.py.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.spenceralexander.com.au/"
TEL = '<a class="btn btn--primary" href="tel:+61391258355">Call (03) 9125 8355</a>'
ENQUIRE = '<a class="btn" href="/contact#enquiry">Send an enquiry</a>'
EXIT = ('  <aside class="exit" aria-label="Quick exit"><a class="quick-exit" href="https://www.bom.gov.au/" rel="noreferrer" '
        'data-quick-exit>Quick exit</a></aside>\n')
SAFE = ('If you are in immediate danger, call <a href="tel:000">000</a>. '
        "If it is not safe for us to email you or leave a message, the enquiry form lets you say so, and we reply only in the way "
        "you tell us is safe. The Quick exit button leaves this site at once, though it does not clear your browsing history.")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
AREAS = [("commercial-law", "Commercial Law"), ("wills-and-estates", "Wills and Estates"), ("family-law", "Family Law")]

# The photograph across the head of each page, and what it shows. Each is a real Melbourne building, cut in December 2026 to one
# shape and given the colours of the city at night on the front page; the source and licence of each are in playbooks/photographs.md. A page that a
# person may read in danger has none, because the next step matters more than a view.
BANDS = {
    "commercial-law": ("tower-face", "The stone and dark glass at the foot of a Melbourne tower"),
    "service-commercial-disputes": ("court", "The entrance of the Supreme Court of Victoria in William Street, Melbourne"),
    "service-shareholder-disputes": ("stair", "Two people on a stair that divides, seen from above, in Melbourne"),
    "service-business-succession": ("shot-tower", "The brick shot tower kept beneath the glass cone of Melbourne Central"),
    "service-buying-or-selling-a-business": ("glass", "The corner of a glass building against the clouds in Melbourne"),
    "service-commercial-leases": ("tower-floors", "Rows of windows rising up the face of a Melbourne tower"),
    "service-shareholder-agreements": ("spokes", "The ribs of a glass roof meeting at one centre in a Melbourne arcade"),
    "service-debt-recovery": ("edge", "The edge of a Melbourne building against a dark sky"),
    "wills-and-estates": ("octagon", "The octagonal glass at the centre of the State Library of Victoria's dome"),
    "service-wills-and-estate-planning": ("library", "The white galleries of the State Library of Victoria"),
    "service-powers-of-attorney": ("galleries", "Three arches in the white galleries of the State Library of Victoria"),
    "service-probate": ("arches", "The arches and lamps beneath the dome of the State Library of Victoria"),
    "service-contested-estates": ("dome", "The dome and lamps of the State Library of Victoria"),
    "service-contesting-a-will": ("shelves", "Shelves of bound volumes around the State Library of Victoria's reading room"),
    "family-law": ("house", "The cornice and windows of a white nineteenth century house in East Melbourne"),
    "service-divorce": ("windows", "Shuttered windows of a white house in East Melbourne"),
    "service-property-settlement": ("terraces", "A pair of Victorian terrace houses that share one wall in Melbourne"),
    "service-complex-property-settlements": ("terraces-high", "The arches of a row of old terrace houses in Melbourne"),
    "service-parenting-arrangements": ("verandah", "The iron verandahs of a pair of Victorian terrace houses in Melbourne"),
    "service-binding-financial-agreements": ("cornice", "The carved cornice of a white house in East Melbourne"),
}


def read(name):
    return open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, text, before=None):
    if text == before:
        return False
    open(os.path.join(ROOT, name), "w", encoding="utf-8").write(text)
    return True


def text(h):
    """The visible words of a piece of markup, as structured data must carry them."""
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " " if "</p>" in h else "", h))).strip()


def attr(s):
    return html.escape(s, quote=True)


def long_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "%d %s %d" % (d, MONTHS[m - 1], y)


def month_of(ym):
    y, m = (int(x) for x in ym.split("-")[:2])
    return "%s %d" % (MONTHS[m - 1], y)


def band(slug, first=True):
    """The photograph across a page: one shape for a wide screen and one for a phone, so that neither is sent the other's."""
    if slug not in BANDS:
        return ""
    name, alt = BANDS[slug]
    f = "assets/melbourne/" + name
    wide = ", ".join("%s-%d.avif %dw" % (f, w, w) for w in (1200, 1800, 2400) if os.path.exists(os.path.join(ROOT, "%s-%d.avif" % (f, w))))
    return ('    <div class="band"><picture>'
            '<source media="(max-width: 47.99em)" type="image/avif" srcset="%s-phone-780.avif 780w, %s-phone-1170.avif 1170w" sizes="100vw" width="1170" height="731">'
            '<source type="image/avif" srcset="%s" sizes="100vw">'
            '<source type="image/webp" srcset="%s-1800.webp"><img src="%s-1200.jpg" alt="%s" width="1200" height="462" %s decoding="async">'
            '</picture></div>\n' % (f, f, wide, f, f, attr(alt), 'fetchpriority="high"' if first else 'loading="lazy"'))


def crumbs(trail):
    """trail is a list of (label, address), the last with no address."""
    return '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>' % "".join(
        '<a href="%s">%s</a>' % (to, label) if to else "<span>%s</span>" % label for label, to in trail)


def crumb_data(trail, url):
    items = []
    for n, (label, to) in enumerate(trail, 1):
        at = SITE if to == "/" else SITE + to.strip("/") + ".html" if to else url
        items.append({"@type": "ListItem", "position": n, "name": text(label), "item": at})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def close(h2, lead, safe=False, more=""):
    return '''
    <section class="close night" aria-labelledby="close-h">
      <div class="container close__in">
        <h2 class="h2" id="close-h">%s</h2>
        <p class="lead">%s</p>
        <p><a class="close__call" href="tel:+61391258355" aria-label="Call (03) 9125 8355">(03) 9125 8355</a></p>
        <div class="acts"><a class="btn btn--primary" href="/contact#enquiry">Send an enquiry</a> <a class="btn" href="/contact#appointment">Request an appointment</a></div>
        <p class="close__mail"><a href="mailto:contact@spenceralexander.com.au">contact@spenceralexander.com.au</a></p>%s
      </div>
    </section>
''' % (h2, lead, ('\n        <p class="close__safe">%s</p>' % SAFE if safe is True else '\n        <p class="close__safe">%s</p>' % safe if safe else "") + more)


def questions(faqs, h3=False):
    return '<div class="faq">\n%s        </div>' % "".join(
        '          <details class="faq-item"><summary class="faq-q">%s</summary><div class="faq-a"><p>%s</p></div></details>\n' % (q["q"], q["a"]) for q in faqs)


def shared_head():
    """The lines of the head that are the same on every page, from the security policy to the stylesheets, as index.html has them."""
    return re.search(r'  <!-- shared -->.*?<!-- /shared -->\n', read("index.html"), re.S).group(0)


def head(title, description, url, card, card_alt, kind="website", extra=""):
    t, d = html.escape(title, quote=False), attr(description)
    return '''<!DOCTYPE html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>%s</title>
  <meta name="description" content="%s">
  <link rel="canonical" href="%s">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta property="og:type" content="%s">
  <meta property="og:title" content="%s">
  <meta property="og:description" content="%s">
  <meta property="og:url" content="%s">
  <meta property="og:site_name" content="Spencer Alexander Lawyers">
  <meta property="og:locale" content="en_AU">
  <meta property="og:image" content="%s">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="%s">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="%s">
  <meta name="twitter:description" content="%s">
  <meta name="twitter:image" content="%s">
%s%s''' % (t, d, url, kind, attr(title), d, url, card, attr(card_alt), attr(title), d, card, extra, shared_head())


def data(*nodes):
    return "".join('  <script type="application/ld+json">\n  %s\n  </script>\n' % json.dumps(n, ensure_ascii=False) for n in nodes)


def marked(header, here):
    """The header with this page, and the part of the site it belongs to, marked in the menus."""
    m = re.match(r"/(insight-|resource|_article)", here)
    service = re.match(r"/service-", here)
    section = "/insights" if m else next((hub for hub in ("/" + a for a, _ in AREAS) if service and re.search(
        r'<div class="site-nav__group"><a href="%s">(?:(?!site-nav__group).)*?<a href="%s["#]' % (hub, re.escape(here)), header, re.S)), here)
    for to in {here, section}:
        mark = ' class="is-active"' + (' aria-current="page"' if to == here else "")
        header = header.replace('<a href="%s">' % to, '<a href="%s"%s>' % (to, mark))
    return header


def chrome():
    """The header with its menus, the footer and the call bar, as index.html has them."""
    home = read("index.html")
    take = lambda pat: re.search(pat, home, re.S).group(0)
    return (take(r'<header class="site-header.*?</header>'), take(r'<footer class="site-footer">.*?</footer>'),
            take(r'<div class="mobile-bar".*?</div>'))


def page(here, head_html, nodes, main, family=False, scripts=()):
    """A whole page, from its head to its scripts."""
    header, footer, bar = chrome()
    tail = "".join('  <script src="%s"></script>\n' % s for s in
                   [re.search(r'<script src="(scripts/site\.js\?v=\d+)"', read("index.html")).group(1), *scripts])
    return (head_html + data(*nodes) + '</head>\n<body>\n  <a class="skip-link" href="#main">Skip to content</a>\n' + (EXIT if family else "")
            + "\n  " + marked(header, here) + '\n\n  <main id="main">\n' + main + "  </main>\n\n  " + footer + "\n\n  " + bar + "\n\n" + tail + "</body>\n</html>\n")
