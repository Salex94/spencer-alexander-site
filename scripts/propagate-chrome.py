#!/usr/bin/env python3
"""Copies the header, the menus, the footer and the call bar from index.html to every other page.

Change any of them on index.html, run this, and commit the lot. The practice menus are built here from the six
service blocks on each practice hub, so a service renamed on a hub is renamed in the menu on every page. A service
that has a page of its own is linked to that page, and a page that covers only part of its block has a line of its
own beneath the block's. On the home page alone the header lies over the first screen;
on every other page the copy takes the night ground of the heading beneath it.
"""
import glob, html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUBS = [("commercial-law", "Commercial Law", "All commercial law services"),
        ("wills-and-estates", "Wills &amp; Estates", "All wills and estates services"),
        ("family-law", "Family Law", "All family law services")]
# a page that covers only part of the block it stands in, with the name its own markup gives the service
PART = {"/service-debt-recovery": "Debt recovery and statutory demands"}
PAGES = [("/insights", "Insights"), ("/faq", "FAQ"), ("/about", "About"), ("/contact", "Contact")]


def read(name):
    return open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, text, before):
    if text != before:
        open(os.path.join(ROOT, name), "w", encoding="utf-8").write(text)
    return text != before


def plain(markup):
    return html.unescape(re.sub(r"<[^>]+>", "", markup)).strip()


def services(hub):
    """The hub's services as (label, address), giving each of the six blocks its id where it has none."""
    page = read(hub + ".html")
    found, blocks = [], []

    def block(m):
        label = plain(m.group(2))
        sid = "svc-" + re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
        own = re.search(r'href="/(insight-business-structures|service-[a-z0-9-]+)"', m.group(3))
        to = "/" + own.group(1) if own else ""
        blocks.append(sid)
        found.append((label, to if to and to not in PART else f"/{hub}#{sid}"))
        if to in PART:
            found.append((PART[to], to))
        return f'<div class="svc" id="{sid}">{m.group(1)}{m.group(2)}{m.group(3)}'

    done = re.sub(r'<div class="svc"(?: id="[^"]*")?>(\s*<h3[^>]*>)(.*?)(</h3>.*?</div>)', block, page, flags=re.S)
    if len(blocks) != 6:
        raise SystemExit(f"{hub}: expected six services, found {len(blocks)}")
    write(hub + ".html", done, page)
    return found


def group(hub, name, every):
    links = "".join(f'\n          <a href="{to}">{html.escape(label, quote=False)}</a>' for label, to in services(hub))
    return (f'<div class="site-nav__group"><a href="/{hub}">{name}</a>\n        <div class="site-nav__menu"><strong>{name}</strong>'
            f'{links}\n          <a class="site-nav__all" href="/{hub}">{every}</a>\n        </div></div>')


home = read("index.html")
AREA = {to: "/" + hub for hub, _, _ in HUBS for _, to in services(hub) if to.startswith("/service-")}
nav = ('<nav class="site-nav" aria-label="Primary">\n        ' + "\n        ".join(group(*h) for h in HUBS)
       + "".join(f'\n        <a href="{to}">{label}</a>' for to, label in PAGES) + "\n      </nav>")
new = re.sub(r'<nav class="site-nav" aria-label="Primary">.*?</nav>', lambda m: nav, home, count=1, flags=re.S)
write("index.html", new, home)

header = re.search(r'<header class="site-header.*?</header>', new, re.S).group(0).replace("site-header site-header--over", "site-header site-header--night", 1)
footer = re.search(r'<footer class="site-footer">.*?</footer>', new, re.S).group(0)
bar = re.search(r'<div class="mobile-bar".*?</div>', new, re.S).group(0)

changed = 0
for path in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
    name = os.path.basename(path)
    if name == "index.html":
        continue
    page = before = read(name)
    here = "/" + name[:-5]
    section = "/insights" if re.match(r"/(insight-|resource|_article)", here) else AREA.get(here, here)
    top = header
    for to in {here, section}:
        mark = ' class="is-active"' + (' aria-current="page"' if to == here else "")
        top = top.replace(f'<a href="{to}">', f'<a href="{to}"{mark}>')
    page, n = re.subn(r'(?:<div class="topbar".*?)?<header class="site-header.*?</header>', lambda m: top, page, count=1, flags=re.S)
    if not n:
        print("no header in", name)
    page = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer, page, count=1, flags=re.S)
    page = re.sub(r'<div class="mobile-bar".*?</div>', lambda m: bar, page, count=1, flags=re.S)
    changed += write(name, page, before)
print("header, menus, footer and call bar copied;", changed, "pages changed")
