#!/usr/bin/env python3
"""Turns an article or a checklist written in the design of November 2026 into the design of December 2026.

    python3 playbooks/redesign-2026-12/convert-article.py insight-new-article.html [more files]

For a page the Monday routine adds to main before the new design is published. Run it on that page once main has been
merged, then run scripts/propagate-chrome.py, take out any sentence that gives a price of the firm's, add the page's
card to index.html and insights.html as playbooks/article.md sets out, and run the gate. Safe to run twice.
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
    font = '  <link rel="preload" href="/assets/fonts/spectral-latin-%s.woff2" as="font" type="font/woff2" crossorigin>\n'
    s = s.replace(font % 300 + font % 400, font % 200 + font % 300)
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
