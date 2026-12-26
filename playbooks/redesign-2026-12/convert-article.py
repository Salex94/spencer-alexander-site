#!/usr/bin/env python3
"""Turns an article or a checklist written in the design of November 2026 into the design of December 2026.

    python3 playbooks/redesign-2026-12/convert-article.py insight-new-article.html [more files]

For a page the Monday routine adds to main before the new design is published. Run it on that page once main has been
merged, then run scripts/propagate-chrome.py, take out any sentence that gives a price of the firm's, read the one
sentence under Enquiries at its foot and make it speak to that page's reader, add the page's card to index.html and
insights.html as playbooks/article.md sets out, make the larger copy of its photograph with scripts/make-webp.py --photo,
and run the gate. Safe to run twice.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SVG = r"<svg\b[^>]*>(?:(?!</svg>).)*</svg>"


def keys():
    """the version keys and preloads every page carries, read from the front page"""
    home = open(os.path.join(ROOT, "about.html"), encoding="utf-8").read()
    return {k: re.search(re.escape(k) + r"\?v=(\d+)", home).group(1) for k in ("styles/styles.css", "styles/site.css", "scripts/site.js")}


def convert(s):
    s = s.replace('<meta name="theme-color" content="#6E1F2E">', '<meta name="theme-color" content="#1B0A10">')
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
        find = name.replace("&amp;", "and").replace(" ", "-").lower()
        m = m.replace(area.group(0), area.group(0).replace(">" + area.group(1) + "<", '><a href="/insights#%s">%s</a><' % (find, name)), 1)
        m = re.sub(r'<a class="card-link" href="/insights">(%s) All insights</a>' % SVG,
                   lambda x: '<a class="card-link" href="/insights#%s">%s More on %s</a>' % (find, x.group(1), name.replace("&amp;", "and").lower()), m, flags=re.S)
    # its photograph is offered at two sizes; make the larger with scripts/make-webp.py --photo, which its notes explain
    m = re.sub(r'(<figure class="article-figure"><picture>)<source type="image/webp" srcset="assets/photos/([^".]+)\.webp">',
               r'\1<source type="image/webp" srcset="assets/photos/\2.webp 800w, assets/photos/\2-1280.webp 1280w" sizes="(min-width: 62.5em) 46rem, 90vw">', m)
    m = m.replace('<span class="post-meta" style="color:var(--wine-200);">', '<span class="post-meta">')
    m = m.replace('<a href="/about" style="color:inherit;">', '<a href="/about">')
    s = s[:i] + m + s[j:]
    if "data-quick-exit" in s and 'class="exit"' not in s:
        s = re.sub(r'(<a class="quick-exit"[^>]*>Quick exit</a>)', r'<aside class="exit" aria-label="Quick exit">\1</aside>', s, count=1)
    return dawn(s)


def dawn(s):
    """gives a page of the first December design the shape every article now has, taken from _article-template.html: the
    heading over its practice area's scene, the dated line above the answer, no side cards, and the close in the morning"""
    if '<section class="masthead' in s:
        return s
    template = open(os.path.join(ROOT, "_article-template.html"), encoding="utf-8").read()
    i, j = s.index("<main"), s.index("</main>")
    m = s[i:j]
    scene = re.search(r'src="assets/emblems/([a-z]+)\.svg"', m)
    if not scene:
        raise SystemExit("the page names no practice area, so its scene is not known")
    scene = scene.group(1)
    slug = {"commercial": "commercial-law", "estates": "wills-and-estates", "family": "family-law"}[scene]
    words = slug.replace("-", " ")
    morning = "city" if scene == "commercial" else scene
    m = re.sub(r'\n\s*<img class="pagehero__emblem[^>]*>', "", m)
    top = re.search(r'    <section class="masthead masthead--low">\n(?P<pic>.*?</picture></div>\n)', template, re.S).group(0).replace("{{FIGURE}}", scene)
    m = m.replace('    <section class="field-dark">\n', top, 1)
    m = re.sub(r'\n\s*<aside class="rail article-rail".*?</aside>', "", m, count=1, flags=re.S)
    # the last call prompt says what the close now says
    prompts = list(re.finditer(r'\n\s*<div class="article-callout">.*?</div>', m, re.S))
    if len(prompts) > 1:
        m = m[:prompts[-1].start()] + m[prompts[-1].end():]
    line = re.search(r'\n\s*<div class="article-meta">.*?\n\s*</div>', m, re.S)
    m = m.replace(line.group(0), "", 1)
    m = re.sub(r'(\n\s*<article class="article">)', lambda x: x.group(1) + line.group(0), m, count=1)
    m = re.sub(r'<div class="article-foot">.*?</div>', lambda x: '<div class="article-foot">\n            <a class="more" href="/%s">Our work in %s</a>\n'
               '            <a class="more" href="/insights#%s">More articles on %s</a>\n          </div>' % (slug, words, slug, words), m, count=1, flags=re.S)
    m = re.sub(r"assets/principal-portrait-240\.(webp|jpg)", r"assets/principal-small.\1", m)
    m = re.sub(r'(src="assets/principal-small\.jpg"[^>]*?) width="\d+" height="\d+"', r'\1 width="240" height="300"', m)
    m = re.sub(r'<p class="article-sources" style="[^"]*">', '<p class="article-sources">', m)
    m = re.sub(r'<p style="margin-top:28px;font-size:var\(--text-sm\);color:var\(--text-subtle\);">', '<p class="page-close">', m)
    end = re.search(r'    <section class="close" aria-labelledby="close-h">.*?</section>', template, re.S).group(0)
    end = end.replace("{{MORNING}}-morning", morning + "-morning").replace(
        "{{CLOSE}}", "An article can only be general. Tell us what has happened, and we will tell you plainly whether and how we can help.")
    if "data-quick-exit" in s:
        end = end.replace("Send an enquiry</a></p>\n", 'Send an enquiry</a></p>\n        <p class="close__safe">If it is not safe for us to email you or leave a '
                          'message, the enquiry form lets you say so, and we reply only in the way you tell us is safe.</p>\n', 1)
    m, n = re.subn(r'    <section class="(?:field-wine )?cta">.*?</section>', lambda x: end, m, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("the page has no closing band to replace")
    # the count in the markup is the gate's own count of the body, which is shorter without its last call prompt
    said = re.search(r'<div class="article__body">(.*?)<p class="article-sources"', m, re.S)
    if said:
        count = len(re.sub(r"<[^>]+>", " ", said.group(1)).split())
        s = s[:i] + m + s[j:]
        return re.sub(r'("wordCount":\s*)\d+', lambda x: x.group(1) + str(count), s, count=1)
    return s[:i] + m + s[j:]


for name in sys.argv[1:]:
    path = os.path.join(ROOT, name)
    before = open(path, encoding="utf-8").read()
    after = convert(before)
    if after != before:
        open(path, "w", encoding="utf-8").write(after)
    # the side card and the closing band go with their words, and what is left of the withdrawn lines is put right by hand
    left = re.findall(r"[^.<>]*(?:first call is free|free first call|one business day|(?:speak|talk) (?:with|to) a lawyer)[^.<>]*\.", after)
    for line in left[:6]:
        print("  still says:", re.sub(r"\s+", " ", line).strip()[:160])
    print(name, "converted" if after != before else "already in the new design")
