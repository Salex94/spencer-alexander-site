#!/usr/bin/env python3
"""Build one service page from its content file (added 28 Sep 2026).

    python3 scripts/build-service-page.py playbooks/service-content/service-probate.json

Every service page is assembled from the same parts so that none can drift from
the approved design: the head, top bar, header, menus, footer and phone call bar
are copied from the page's practice hub exactly, with no navigation link marked
active; the rail call card is the hub's own; and the body uses only components
the hubs already use, namely the single column page hero with breadcrumbs, the
urgent strip, the In brief box, section heads with prose, service blocks, the
three step process row, the fee note, related reading, the questions and the
closing call. The content file holds the words; this script holds the design.
The page is written to the repository root as <slug>.html.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.spenceralexander.com.au/"
ARROW = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>')
CHEVRON = ('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>')
# each practice area has its own engraved figure, set large on its hub and small on its service pages
FIGURE = {"commercial-law": ("", "commercial"), "wills-and-estates": (" pagehero__emblem--estates", "estates"), "family-law": ("", "family")}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def text(h):
    """Visible text of an HTML fragment, as the FAQ schema must carry it."""
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h))).strip()


def urgent_words(u):
    """The words of the urgent notice: one passage, or one paragraph for each item where the content file gives a list."""
    if isinstance(u["text"], str):
        return '<span class="reach__text"><strong>%s</strong> %s</span>' % (u["strong"], u["text"])
    return '<div class="reach__text"><strong>%s</strong>\n%s            </div>' % (
        u["strong"], "".join("              <p>%s</p>\n" % p for p in u["text"]))


def attr(s):
    return html.escape(s, quote=True)


def main(path, outdir=None):
    c = json.load(open(path, encoding="utf-8"))
    hub = open(os.path.join(ROOT, c["hub"] + ".html"), encoding="utf-8").read()
    slug, url = c["slug"], SITE + c["slug"] + ".html"
    date = c["date"]
    y, m, d = (int(x) for x in date.split("-"))
    # the month the page's law was read, kept apart from the day the page was updated, as on the hubs
    law_y, law_m = (int(x) for x in c.get("law_month", date[:7]).split("-"))
    month = "%s %d" % (MONTHS[law_m - 1], law_y)
    long_date = "%d %s %d" % (d, MONTHS[m - 1], y)
    # A fee note that quotes a price opens by saying whose fees these are, where, in what currency and as at
    # what day, so the paragraph can be quoted alone. It is written here and never in a content file.
    fees_line = ('These are the fees of Spencer Alexander Lawyers in Box Hill, Victoria, in Australian dollars, as at '
                 '<time class="fees-asat" datetime="%s">%s</time>, published by Spencer Alexander, Principal, at '
                 '<a href="/fees">spenceralexander.com.au/fees</a>.' % (date, long_date))
    # An answer that quotes one of the firm's fees ends with the same sentence, in the page and in its markup,
    # because an answer is the passage most often lifted for a question about cost.
    # What each figure in an answer is comes from the fee tool, which reads the record of sentences, so a court
    # charge that comes to equal one of the firm's fees is still told from it.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fees as fee_tool
    if "fee" in fee_tool.note_kinds(path):      # a note left with only a court or ASIC charge is not the firm's fee
        if c["fee"].get("rows"):
            c["fee"]["rows"][0][1] = fees_line + " " + c["fee"]["rows"][0][1]
        else:
            c["fee"]["p"] = fees_line + " " + c["fee"]["p"]
    kinds = fee_tool.answer_kinds(path)
    for n, q in enumerate(c["faqs"]):
        a = q["a"].rstrip()
        figures = list(re.finditer(r"\$\d{1,3}(?:,\d{3})*(?:\.\d\d)?", a))
        if n >= len(kinds) or len(kinds[n]) != len(figures):
            raise SystemExit("%s: the fee tool could not match the answer to %r with its reading of the content file. "
                             "Write each question as q and then a, with nothing between them, so that the dated fee "
                             "sentence is never left out of an answer" % (path, q["q"]))
        kind = kinds[n]
        ours = [m for m, k in zip(figures, kind) if k == "fee"]
        if not ours:
            continue
        # the sentence goes straight after the last sentence that quotes one of the firm's own fees
        stop = a.find(". ", ours[-1].end())
        at = len(a) if stop < 0 else stop + 1
        early = [m.group(0) for m, k in zip(figures, kind) if m.start() < at and k in ("charge", "derived")]
        if early:
            raise SystemExit("%s: the answer to %r quotes a court or ASIC charge (%s) before the last of the firm's own "
                             "fees. Put the firm's fees first, so that the sentence that dates them cannot be read as "
                             "covering the charge" % (path, q["q"], ", ".join(early)))
        q["a"] = a[:at] + " " + fees_line + a[at:]

    # ---- head: the hub's, with this page's own title, description and addresses
    head_end = hub.index('  <script type="application/ld+json">')
    head = hub[:head_end]
    t, desc = c["title"], c["description"]
    head = re.sub(r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(t, quote=False), head)
    for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        head = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(k), lambda mm: mm.group(1) + attr(desc) + mm.group(2), head)
    for k in ('property="og:title"', 'name="twitter:title"'):
        head = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(k), lambda mm: mm.group(1) + attr(t) + mm.group(2), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r"\g<1>%s\2" % url, head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r"\g<1>%s\2" % url, head)
    if c.get("og_image"):
        for k in ('property="og:image"', 'name="twitter:image"'):
            head = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(k), lambda mm: mm.group(1) + attr(c["og_image"]) + mm.group(2), head)
        head = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(")', lambda mm: mm.group(1) + attr(c["og_image_alt"]) + mm.group(2), head)

    # ---- schema: Service with the hub's provider and areaServed, breadcrumbs, FAQPage
    hub_service = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{\s*"@context": "https://schema.org",\s*"@type": "Service".*?)\s*</script>', hub, re.S).group(1))
    service = {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service", "url": url,
               "name": c["service_name"], "serviceType": c["service_name"], "provider": hub_service["provider"],
               "areaServed": hub_service["areaServed"], "description": desc}
    if c.get("offers"):
        # a from price is marked as a minimum, as the fees page marks it, and never as a flat price
        fee_source = fee_tool.load()

        def spec(o):
            fee = fee_tool.offer_fee(fee_source, o["name"])
            key = "minPrice" if fee and fee["from"] else "price"
            return {"@type": "PriceSpecification", key: o["price"], "priceCurrency": "AUD", "valueAddedTaxIncluded": True}
        service["offers"] = [{"@type": "Offer", "name": o["name"], "price": o["price"], "priceCurrency": "AUD",
                              "url": SITE + "fees.html", "priceSpecification": spec(o)} for o in c["offers"]]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": text(c["hub_label"]), "item": SITE + c["hub"] + ".html"},
        {"@type": "ListItem", "position": 3, "name": c["service_name"], "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "dateModified": date,
           "author": {"@id": SITE + "about.html#spencer-alexander"}, "publisher": {"@id": SITE + "#firm"},
           "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "assets/cards/%s-figure.jpg" % c["hub"], "width": 1200, "height": 1200},
           "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".brief > p:first-of-type", ".brief li"]},
           "mainEntity": [{"@type": "Question", "name": text(q["q"]), "acceptedAnswer": {"@type": "Answer", "text": text(q["a"])}} for q in c["faqs"]]}
    ld = "".join('  <script type="application/ld+json">\n  %s\n  </script>\n' % json.dumps(o, ensure_ascii=False) for o in (service, crumbs, faq))

    # ---- chrome from the hub, marked as propagate-chrome.py marks it: this page, and the practice area it belongs to
    chrome = re.search(r'<body>.*?</header>\n', hub, re.S).group(0).replace(' class="is-active" aria-current="page"', "").replace(' class="is-active"', "")
    chrome = chrome.replace('<a href="/%s">' % c["hub"], '<a href="/%s" class="is-active">' % c["hub"])
    chrome = chrome.replace('<a href="/%s">' % slug, '<a href="/%s" class="is-active" aria-current="page">' % slug)
    if c["hub"] == "family-law" and "data-quick-exit" not in chrome:
        chrome = chrome.replace('<a class="skip-link" href="#main">Skip to content</a>\n',
                                '<a class="skip-link" href="#main">Skip to content</a>\n  <aside class="exit" aria-label="Quick exit"><a class="quick-exit" href="https://www.bom.gov.au/" data-quick-exit>Quick exit</a></aside>\n', 1)
    tail = hub[hub.index("  <footer class=\"site-footer\">"):]
    rail_call = re.search(r'<div class="rail-card">.*?<p class="rail-card__meta">.*?</p>\n          </div>', hub, re.S).group(0)
    # the side card speaks to this page's own visitor, in the closing band's first sentence after the free call
    ask = [s for s in re.split(r"(?<=\.)\s+", c["cta"]["lead"]) if not s.startswith("Your first call is free")][0]
    rail_call = re.sub(r'(<p class="rail-card__d">).*?(</p>)', lambda m: m.group(1) + ask + m.group(2), rail_call, count=1, flags=re.S)

    out = [head, ld, "</head>\n", chrome, "\n  <main id=\"main\">\n"]
    # hero
    # the free call has its own line above the buttons, so it is on the first screen; the rest sits beneath them
    meta = "".join("<span>%s</span>" % s for s in c["meta"] if not s.startswith("Your first call is free"))
    out.append('''    <section class="field-dark">
      <div class="container pagehero">
        <img class="pagehero__emblem pagehero__emblem--small%s" src="assets/emblems/%s.svg" alt="" width="800" height="800" decoding="async">
        <nav class="crumbs" aria-label="Breadcrumb">
          <a href="/">Home</a>
          %s
          <a href="/%s">%s</a>
          %s
          <span>%s</span>
        </nav>
        <span class="eyebrow-light eyebrow-light--repeat">%s</span>
        <h1 class="pagehero__title">%s</h1>
        <p class="pagehero__lead">%s</p>
        <p class="pagehero__free">Your first call is free, and you speak with a lawyer</p>
        <div class="pagehero__actions">
          <a class="btn btn--accent btn--lg" href="tel:+61391258355">Call (03) 9125 8355</a>
          <a class="btn btn--ghost btn--lg" href="/contact#enquiry">Send an enquiry</a>
          <div class="pagehero__who">
            <picture><source type="image/webp" srcset="assets/principal-portrait-240.webp"><img src="assets/principal-portrait-240.jpg" alt="Spencer Alexander" width="52" height="52"></picture>
            <span><strong>Spencer Alexander</strong> Principal, overseeing every matter</span>
          </div>
        </div>
        <div class="pagehero__meta">%s</div>
      </div>
    </section>
''' % (FIGURE[c["hub"]][0] + (" pagehero__emblem--long" if len(c["h1"].split(" in Box Hill")[0]) > 28 else ""), FIGURE[c["hub"]][1], CHEVRON, c["hub"], c["hub_label"], CHEVRON, c["crumb"], c["hub_label"],
       c["h1"].replace("Box Hill", '<span class="nowrap">Box Hill</span>'), c["lead"], meta))

    # main column
    body = ['    <section class="section section--page">\n      <div class="container hub">\n        <div class="hub__main">\n']
    if c.get("urgent"):
        body.append('''          <div class="reach reach--urgent" style="margin-top:0;margin-bottom:clamp(24px,3vw,32px);">
            <span class="reach__mark" aria-hidden="true">!</span>
            %s
            <a href="tel:+61391258355">Call (03) 9125 8355</a>
          </div>
''' % urgent_words(c["urgent"]))
    # The summary ends by saying who published it, when, and the legislation its statements rest on, so that
    # it can be quoted alone. The names are the page's own Sources, and the line is written here from the page's
    # date and "sources" under "brief" in the content file, each of which must be in the page's Sources line.
    named = c["brief"].get("sources") or []
    if not named:
        raise SystemExit("%s: brief needs sources, the legislation behind the In brief block's statements, taken "
                         "from the page's claims register" % path)
    stray = [a for a in named if ">%s</a>" % a not in c.get("sources", "")]
    if stray:
        raise SystemExit("%s: brief sources not in the page's Sources line: %s" % (path, ", ".join(stray)))
    # the year and the jurisdiction stay on the same line as the last word of the title
    held = [re.sub(r" (\d{4}) \((Vic|Cth)\)$", r"&nbsp;\1&nbsp;(\2)", a) for a in named]
    listed = held[0] if len(held) == 1 else ", ".join(held[:-1]) + " and " + held[-1]
    by = ('Published by Spencer Alexander, Principal, and updated on <time datetime="%s">%s</time>. Legislation: %s.'
          % (date, long_date, listed))
    body.append('          <div class="brief">\n            <span class="brief__k">In brief</span>\n            <p>%s</p>\n            <ul>\n%s            </ul>\n            <p class="brief__by">%s</p>\n          </div>\n'
                % (c["brief"]["entity"], "".join("              <li>%s</li>\n" % b for b in c["brief"]["bullets"]), by))
    for i, sec in enumerate(c["sections"]):
        body.append('''
          <div class="section-head svc-head"%s>
            <span class="sa-eyebrow">%s</span>
            <h2 class="h2">%s</h2>
          </div>
''' % (' id="%s"' % sec["id"] if sec.get("id") else "", sec["eyebrow"], sec["h2"]))
        if sec.get("items"):
            body.append('          <div class="svc-grid">\n%s          </div>\n' % "".join(
                '            <div class="svc">\n              <h3 class="svc__title">%s</h3>\n              <p>%s</p>\n            </div>\n' % (it["t"], it["p"]) for it in sec["items"]))
        if sec.get("paras"):
            body.append('          <div class="prose">\n%s          </div>\n' % "".join("            <p>%s</p>\n" % p for p in sec["paras"]))
    body.append("        </div>\n\n        <aside class=\"rail\" aria-label=\"Talk to a lawyer\">\n          %s\n" % rail_call)
    if c.get("rail_quiet"):
        q = c["rail_quiet"]
        links = "".join('\n            <a class="card-link" href="%s"%s>%s %s</a>' % (l["href"], ' style="margin-top:10px;"' if j else "", l["label"], ARROW) for j, l in enumerate(q["links"]))
        body.append('          <div class="rail-card rail-card--quiet">\n            <div class="rail-card__t">%s</div>\n            <p class="rail-card__d">%s</p>%s\n          </div>\n' % (q["t"], q["d"], links))
    body.append("        </aside>\n      </div>\n    </section>\n")
    out += body

    # process and fee note
    steps = "".join('''            <div class="step">
              <span class="step__n">%d</span>
              <h3 class="step__t">%s</h3>
              <div class="step__d">%s</div>
            </div>
''' % (i + 1, s["t"], s["d"]) for i, s in enumerate(c["process"]["steps"]))
    # the fee note: one paragraph, or, where it has several parts, a ruled row for each, so a careful reader finds theirs
    if c["fee"].get("rows"):
        fee_note = '<dl class="fee-rows">\n%s            </dl>' % "".join(
            "              <div><dt>%s</dt><dd>%s</dd></div>\n" % (k, v) for k, v in c["fee"]["rows"])
    else:
        fee_note = '<p class="fee-note__d">%s</p>' % c["fee"]["p"]
    out.append('''
    <section class="section section--sunken">
      <div class="container">
        <div class="section-head">
          <span class="sa-eyebrow">%s</span>
          <h2 class="h2">%s</h2>
        </div>
        <div class="steps process-row">
%s        </div>
        <div class="fee-note">
          <div>
            <h3 class="fee-note__t">%s</h3>
            %s
          </div>
        </div>
      </div>
    </section>
''' % (c["process"]["eyebrow"], c["process"]["h2"], steps, c["fee"]["t"], fee_note))

    # related reading and questions
    rel = "".join('            <a class="related__link" href="%s">%s %s</a>\n' % (r["href"], r["label"], ARROW) for r in c["related"])
    qs = "".join('''          <details class="faq-item">
            <summary class="faq-q">%s<span class="faq-q__ic"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14"/><path d="M5 12h14"/></svg></span></summary>
            <div class="faq-a"><p>%s</p></div>
          </details>
''' % (q["q"], q["a"]) for q in c["faqs"])
    sources = ""
    if c.get("sources"):
        sources = '        <p class="article-sources" style="margin-top:28px;font-size:var(--text-sm);color:var(--text-subtle);">Sources: %s</p>\n' % c["sources"]
    out.append('''
    <section class="section section--page">
      <div class="container">
        <div class="related">
          <span class="sa-eyebrow">Related reading</span>
          <div class="related__links">
%s          </div>
        </div>

        <div class="section-head">
          <span class="sa-eyebrow">Good to know</span>
          <h2 class="h2">%s</h2>
        </div>
        <div class="faq-grid">
%s        </div>
        <a class="faq-more" href="/faq">More questions answered on our FAQ page %s</a>
%s        <p class="page-close" style="margin-top:28px;font-size:var(--text-sm);color:var(--text-subtle);">Published by Spencer Alexander, Principal, and updated on <time datetime="%s">%s</time>. This page reflects the law applying in Victoria as at %s. It is general information only, not legal advice, and does not take your circumstances into account.</p>
      </div>
    </section>
''' % (rel, c["faq_h2"], qs, ARROW, sources, date, long_date, month))

    # the closing band says how soon an enquiry is answered, and that the first call is free where its lead does not
    promise = "Enquiries are answered within one business day."
    if "first call is free" not in c["cta"]["lead"]:
        promise = "Your first call is free, and you speak with a lawyer. " + promise
    out.append('''
    <section class="field-wine cta">
      <div class="container container--lg">
        <span class="eyebrow-light">%s</span>
        <h2 class="cta__title">%s</h2>
        <p class="cta__lead">%s</p>
        <div class="cta__actions">
          <a class="btn btn--accent btn--lg" href="tel:+61391258355">Call (03) 9125 8355</a>
          <a class="btn btn--ghost btn--lg" href="/contact#enquiry">Send an enquiry</a>
        </div>
        <div class="cta__meta">%s</div>
      </div>
    </section>
  </main>

''' % (c["cta"]["eyebrow"], c["cta"]["title"], c["cta"]["lead"], promise))
    out.append(tail)
    page = "".join(out)
    open(os.path.join(outdir or ROOT, slug + ".html"), "w", encoding="utf-8").write(page)
    print("built %s.html, %d words visible" % (slug, len(text(re.search(r"<main.*?</main>", page, re.S).group(0)).split())))


if __name__ == "__main__":
    args = sys.argv[1:]
    out = None
    if args and args[0] == "--out":        # build somewhere else, which is how the fee check compares a fresh build
        out, args = args[1], args[2:]
    for p in args:
        main(p, out)
