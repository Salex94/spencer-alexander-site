#!/usr/bin/env python3
"""Verify that every insight article uses its own distinct photograph.

Run from the repo root:  python3 scripts/check-article-images.py

Why this exists
---------------
Photos in assets/photos/ are named after the source photograph, with an
optional "-N" suffix for an alternate crop of the SAME photograph, e.g.
    1609220136736.jpg      <- source photograph 1609220136736
    1609220136736-2.jpg    <- different crop, still the same photograph
Those two files have different bytes but look identical to a reader, so
uniqueness must be judged on the filename stem (the source photograph),
never on a checksum. Getting that wrong once shipped two articles with
visibly the same photo.

It also looks at every photograph on the site and refuses one that is murky, with more than a quarter of it near black. Spencer asked on
1 January 2027 for "the overly dark images" to be lighter. scripts/make-webp.py gives a photograph burgundy where it was black, so one
made by it passes.

Exit status: 0 if every article has its own photograph and none is murky, 1 otherwise.
"""

import glob
import os
import re
import sys
from collections import defaultdict

LISTING_PAGES = ("insights.html", "index.html")
MURKY = 25      # the most of a photograph, in every hundred parts of it, that may be near black


def stem(filename):
    """Source photograph id: strip the directory, extension and -N crop suffix."""
    return re.sub(r"(-\d+)+$", "", os.path.splitext(os.path.basename(filename))[0])


def article_photos():
    """Map source photograph -> set of insight articles whose card uses it."""
    used = defaultdict(set)
    for page in LISTING_PAGES:
        if not os.path.exists(page):
            continue
        html = open(page, encoding="utf-8").read()
        # Each card is a block holding its photograph and then its title, which is its one link (24 Dec 2026). The
        # clean address carries no .html since 15 Aug 2026; the old form is still accepted.
        for card in re.findall(r'<article class="(?:post-card|featured)[^"]*">[\s\S]*?</article>', html):
            photo = re.search(r'src="assets/photos/([^"]+)"', card)
            link = re.search(r'href="/?(insight-[^"#?]+?)(?:\.html)?"', card)
            if photo and link:
                used[stem(photo.group(1))].add(link.group(1) + ".html")
    return used


def near_black(path):
    """How much of a photograph is so dark that it is seen as black, in every hundred parts of it."""
    from PIL import Image
    dots = Image.open(path).convert("RGB").resize((160, 100)).tobytes()
    light = [v / 255 / 12.92 if v <= 10 else ((v / 255 + .055) / 1.055) ** 2.4 for v in range(256)]
    return sum(.2126 * light[r] + .7152 * light[g] + .0722 * light[b] < .01406 for r, g, b in zip(dots[0::3], dots[1::3], dots[2::3])) / 160


def strangers():
    """The soft copies of the city whose colours are not those of its photograph, looked at in a grid of eight by eight."""
    import base64
    import io

    from PIL import Image

    def grid(source):
        return Image.open(source).convert("RGB").resize((8, 8), Image.BOX).tobytes()

    tiny = [io.BytesIO(base64.b64decode(t)) for t in re.findall(r'url\("data:image/webp;base64,([^"]+)"\)', open("styles/site.css", encoding="utf-8").read())]
    far = []
    for n, (photo, name) in enumerate((("city-2400.avif", "city-soft"), ("city-tall-1440.avif", "city-tall-soft"))):
        true = grid("assets/melbourne/" + photo)
        for what, source in ((name + ".avif", "assets/melbourne/%s.avif" % name), (name + ".webp", "assets/melbourne/%s.webp" % name), ("the tiny copy in styles/site.css", tiny[n] if len(tiny) == 2 else None)):
            if source is None or max(abs(a - b) for a, b in zip(true, grid(source))) > 12:
                far.append((what, photo))
    return far


def main():
    if not os.path.isdir("assets/photos"):
        print("error: run this from the repo root (assets/photos not found)")
        return 1

    all_photos = {stem(p) for p in glob.glob("assets/photos/*.jpg")}
    used = article_photos()
    articles = {a for arts in used.values() for a in arts}
    failures = []

    # 1. No photograph may be shared by two or more articles.
    for photo, arts in sorted(used.items()):
        if len(arts) > 1:
            failures.append(
                "photograph %s is used by %d articles: %s"
                % (photo, len(arts), ", ".join(sorted(arts)))
            )

    # 2. Every article that exists on disk should appear on the listing pages.
    on_disk = {os.path.basename(p) for p in glob.glob("insight-*.html")}
    missing = sorted(on_disk - articles)

    # A spare is ready only when every size a page asks for exists, and playbooks/photographs.md says what each one shows.
    ready = {x for x in all_photos if all(os.path.exists("assets/photos/%s%s" % (x, e)) for e in (".webp", "-520.webp", "-1280.webp", "-2176.webp", "-1200.jpg"))}
    listed = open("playbooks/photographs.md", encoding="utf-8").read().split("## How to add one")[0]
    named = set(re.findall(r"^\| ([a-z0-9-]+) \|", listed, re.M))
    spare = sorted(ready - set(used))
    if set(spare) != named:
        failures.append("playbooks/photographs.md lists %s as ready and the folder holds %s" % (sorted(named), spare))

    # 3. No photograph may be murky.
    looked = sorted(glob.glob("assets/photos/*-1200.jpg") + glob.glob("assets/melbourne/*.jpg") + glob.glob("assets/cards/*.jpg") + glob.glob("assets/*/*.webp"))
    lights = open("scripts/city.js", encoding="utf-8").read()
    looked = [p for p in looked if '"/%s"' % p not in lights]      # the maps by which the front page lights its city are not photographs
    try:
        murky = [(near_black(p), p) for p in looked]
    except ImportError:
        murky, looked = [], []
        print("NOTE: Pillow is not installed here, so how dark each photograph is was not checked.")
    failures += ["%s is murky, with %d per cent of it near black" % (p, n) for n, p in murky if n > MURKY]

    # 4. The soft copies of the city at the top of the front page, which are seen while its photograph is on its way, have its colours.
    if looked:
        from PIL import features
        if features.check("avif"):
            failures += ["%s no longer has the colours of %s: run python3 scripts/make-webp.py --soft" % pair for pair in strangers()]
        else:
            print("NOTE: the Pillow installed here cannot open AVIF, so the soft copies of the city were not set beside their photograph.")

    print("photographs in assets/photos : %d" % len(all_photos))
    print("insight articles with a card : %d" % len(articles))
    print("photographs ready to use     : %d %s" % (len(spare), spare if spare else ""))
    if missing:
        print("articles with no listing card: %s" % ", ".join(missing))

    if failures:
        print("\nFAIL:")
        for f in failures:
            print("  - %s" % f)
        print(
            "\nFix: give the newer article its own photograph from the ready list in\n"
            "playbooks/photographs.md, and move the row of one that is taken to Used.\n"
            "A murky one is made again with scripts/make-webp.py, or another is chosen."
        )
        return 1

    print("\nPASS - every article has its own photograph%s." % (", and none of %d is murky" % len(looked) if looked else ""))
    if not spare:
        print(
            "WARNING: no spare photographs remain. The next new article needs a new\n"
            "one, added in the way playbooks/photographs.md sets out."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
