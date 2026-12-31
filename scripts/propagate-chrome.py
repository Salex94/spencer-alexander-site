#!/usr/bin/env python3
"""Copies the parts every page shares from index.html to every other page.

They are the shared lines of the head, from the security policy to the stylesheets, the header with its menus, the footer, the
call bar and the version of the site's script. Change any of them on index.html, run this, and commit the lot. The menus are
written out on index.html, so a service page that is added or renamed is added or renamed there.
"""
import glob, os, re

from parts import EXIT, ROOT, chrome, marked, read, shared_head, write

HEADER, FOOTER, BAR = chrome()
SCRIPT = re.search(r"scripts/site\.js\?v=\d+", read("index.html")).group(0)


def swap(page, pattern, new, name):
    page, n = re.subn(pattern, lambda m: new, page, flags=re.S)
    if n != 1:
        raise SystemExit("%s: expected one place for %s, found %d" % (name, pattern[:40], n))
    return page


changed = 0
for path in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
    name = os.path.basename(path)
    before = read(name)
    if name == "index.html" or '<header class="site-header' not in before:
        continue
    root = name == "404.html"          # served in place of any address that is not there, so its own files are named from the root
    up = (lambda t: re.sub(r'(href|src|srcset)="(assets|styles|scripts)/', r'\1="/\2/', t)) if root else (lambda t: t)
    page = swap(before, r"  <!-- shared -->.*?<!-- /shared -->\n", up(shared_head()), name)
    page = swap(page, r'<header class="site-header.*?</header>', up(marked(HEADER, "/" + name[:-5])), name)
    page = swap(page, r'<footer class="site-footer">.*?</footer>', up(FOOTER), name)
    page = swap(page, r'<div class="mobile-bar".*?</div>', BAR, name)
    page = swap(page, r"scripts/site\.js\?v=\d+", SCRIPT, name)
    if 'class="exit"' in page:
        page = swap(page, r'  <aside class="exit".*?</aside>\n', EXIT, name)
    changed += write(name, page, before)
print("shared parts copied to %d page(s)" % changed)
