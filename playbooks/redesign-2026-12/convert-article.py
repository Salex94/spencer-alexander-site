#!/usr/bin/env python3
"""Turns an article or a checklist written in the design of November 2026 into the design of December 2026.

    python3 playbooks/redesign-2026-12/convert-article.py insight-new-article.html [more files]

For a page the Monday routine adds to main before the new design is published. Run it on that page once main has been
merged, then run scripts/propagate-chrome.py, take out any sentence that gives a price of the firm's, add the page's
card to index.html and insights.html as playbooks/article.md sets out, make the larger copy of its photograph with
scripts/make-webp.py --photo, and run the gate. Safe to run twice.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SVG = r"<svg\b[^>]*>(?:(?!</svg>).)*</svg>"


def keys():
    """the version keys and preloads every page carries, read from the front page"""
    home = open(os.path.join(ROOT, "about.html"), encoding="utf-8").read()
    return {k: re.search(re.escape(k) + r"\?v=(\d+)", home).group(1) for k in ("styles/styles.css", "styles/site.css", "scripts/site.js")}


def convert(s):
    s = s.replace('<meta name="theme-color" content="#6E1F2E">', '<meta name="theme-color" content="#1A070C">')
    # the typefaces a page asks for first, copied as they stand from a page in the present design
    fonts = r'(?:[ \t]*<link rel="preload" href="/assets/fonts/[^"]+"[^>]*>\n)+'
    present = re.search(fonts, open(os.path.join(ROOT, "about.html"), encoding="utf-8").read()).group(0)
    s = re.sub(fonts, lambda x: present, s, count=1)
    for name, version in keys().items():
        s = re.sub(re.escape(name) + r"\?v=\d+", "%s?v=%s" % (name, version), s)
    i, j = s.index("<main"), s.index("</main>")
    m = s[i:j]
    m = re.sub(r'\s*<span class="(?:icon-chip|stars)[^"]*"[^>]*>.*?</span>', "", m, flags=re.S)
    m = re.sub(r'(<(?:a|button) class="btn[^"]*"[^>]*>)(.*?)(</(?:a|button)>)',
               lambda x: x.group(1) + re.sub(r"\s+", " ", re.sub(SVG, "", x.group(2), flags=re.S)).strip() + x.group(3), m, flags=re.S)
    m = re.sub(r"(<li>)\s*" + SVG + r"\s*", r"\1", m, flags=re.S)
    m = re.sub(r'[ \t]*<hr class="sa-rule">\n', "", m)
    m = m.replace("Call (03) 9125 8355 &rarr;</a>", "Call (03) 9125 8355</a>")
    m = m.replace('<div class="container pagehero">', '<div class="container pagehero pagehero--article">', 1)
    m = re.sub(r'(<h1 class="pagehero__title") style="[^"]*"', r"\1", m)
    # the heading carries its practice area's figure
    area = re.search(r'<span class="post-cat[^"]*">([^<]+)</span>', m)
    figure = {"Commercial Law": "commercial", "Wills &amp; Estates": "estates", "Family Law": "family"}.get(area.group(1).strip() if area else "")
    if figure and "pagehero__emblem" not in m:
        m = m.replace('<div class="container pagehero pagehero--article">\n', '<div class="container pagehero pagehero--article">\n'
                      '        <img class="pagehero__emblem pagehero__emblem--small pagehero__emblem--%s" src="assets/emblems/%s.svg" alt="" width="800" height="800" decoding="async">\n' % (figure, figure), 1)
    # the area under the title, and the link at the foot, open the articles page on that area
    if figure:
        name = area.group(1).strip()
        find = name.replace("&amp;", "%26").replace(" ", "+")
        m = m.replace(area.group(0), area.group(0).replace(">" + area.group(1) + "<", '><a href="/insights?area=%s#articles">%s</a><' % (find, name)), 1)
        m = re.sub(r'<a class="card-link" href="/insights">(%s) All insights</a>' % SVG,
                   lambda x: '<a class="card-link" href="/insights?area=%s#articles">%s More on %s</a>' % (find, x.group(1), name.replace("&amp;", "and").lower()), m, flags=re.S)
    # a family law page closes by saying that the reply can be made safe
    if figure == "family":
        m = m.replace('<div class="cta__meta">Enquiries are answered within one business day.</div>', '<div class="cta__meta">Enquiries are answered within one business day, in the way you tell us is safe.</div>')
    # its photograph is offered at two sizes; make the larger with scripts/make-webp.py --photo, which its notes explain
    m = re.sub(r'(<figure class="article-figure"><picture>)<source type="image/webp" srcset="assets/photos/([^".]+)\.webp">',
               r'\1<source type="image/webp" srcset="assets/photos/\2.webp 800w, assets/photos/\2-1280.webp 1280w" sizes="(min-width: 62.5em) 46rem, 90vw">', m)
    m = m.replace('<span class="post-meta" style="color:var(--wine-200);">', '<span class="post-meta">')
    m = m.replace('<a href="/about" style="color:inherit;">', '<a href="/about">')
    s = s[:i] + m + s[j:]
    if "data-quick-exit" in s and 'class="exit"' not in s:
        s = re.sub(r'(<a class="quick-exit"[^>]*>Quick exit</a>)', r'<aside class="exit" aria-label="Quick exit">\1</aside>', s, count=1)
    return s


for name in sys.argv[1:]:
    path = os.path.join(ROOT, name)
    before = open(path, encoding="utf-8").read()
    after = convert(before)
    if after != before:
        open(path, "w", encoding="utf-8").write(after)
    print(name, "converted" if after != before else "already in the new design")
