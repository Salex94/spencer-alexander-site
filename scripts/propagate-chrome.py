#!/usr/bin/env python3
"""Copies the header, the menus, the footer and the call bar from index.html to every other page.

Change any of them on index.html, run this, and commit the lot. The practice menus are built here from the two lists
that open each practice hub, advice on one side and disputes on the other, so a service renamed on a hub is renamed in
the menu on every page. The firm's name stands in the middle of the header, with its work on the left and the firm
on the right. Every page opens on the night, so on every page the header lies over its opening picture.
"""
import glob, html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUBS = [("commercial-law", "Commercial Law", "All commercial law services"),
        ("wills-and-estates", "Wills &amp; Estates", "All wills and estates services"),
        ("family-law", "Family Law", "All family law services")]
# the heads of the two lists, without the area's name, which the menu already hangs from
SHORT = {"Commercial advice and transactions": "Advice and transactions", "Commercial disputes and litigation": "Disputes and litigation",
         "Estate planning and administration": "Planning and administration", "Will and estate disputes": "Disputes and litigation",
         "Family law advice and agreements": "Advice and agreements", "Family law disputes and court": "Disputes and court"}
# a page that covers only part of the block it stands in, with the name its own markup gives the service
PART = {"/service-debt-recovery": "Debt recovery and statutory demands"}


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
    """The menu under a practice area's name: its advice on one side of the middle line and its disputes on the other, the same two
    lists that open its page."""
    services(hub)
    page = read(hub + ".html")
    lists = re.search(r'<div class="both">(.*?)</section>', page, re.S)
    sides = re.findall(r"<h2>(.*?)</h2>\s*<ul>(.*?)</ul>", lists.group(1) if lists else "", re.S)
    if len(sides) != 2 or any(side.count("<li>") != 5 for _, side in sides):
        raise SystemExit(f"{hub}: expected two lists of five services")
    out = ""
    for head, side in sides:
        links = "".join('\n            <a href="%s">%s</a>' % (("/" + hub if to.startswith("#") else "") + to, label)
                        for to, label in re.findall(r'<a href="([^"]+)">(.*?)</a>', side))
        out += f'\n          <div><span>{SHORT.get(plain(head), head)}</span>{links}</div>'
    return (f'<div class="site-nav__group"><a href="/{hub}">{name}</a>\n        <div class="site-nav__menu">{out}'
            f'\n          <a class="site-nav__all" href="/{hub}">{every}</a>\n          <a class="site-nav__all" href="/fees">How our fees work</a>\n        </div></div>')


home = read("index.html")
AREA = {to: "/" + hub for hub, _, _ in HUBS for _, to in services(hub) if to.startswith("/service-")}
nav = ('<nav class="site-nav site-nav--work" aria-label="Practice areas">\n        ' + "\n        ".join(group(*h) for h in HUBS)
       + '\n      </nav>')
new, n = re.subn(r'<nav class="site-nav site-nav--work" aria-label="Practice areas">.*?</nav>', lambda m: nav, home, count=1, flags=re.S)
if n != 1:
    raise SystemExit("index.html has no practice menu to rebuild")
write("index.html", new, home)

header = re.search(r'<header class="site-header.*?</header>', new, re.S).group(0)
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
