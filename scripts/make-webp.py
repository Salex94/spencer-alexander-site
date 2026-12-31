#!/usr/bin/env python3
"""Make the picture files the pages ask for.

    python3 scripts/make-webp.py --photo DOWNLOAD.jpg melbourne-NAME [--from LEFT,TOP,RIGHT] [--keep .16]
        prepares the photograph of a new article. It cuts the download to the site's shape, eight wide by five high, brings
        its blacks to the night of the site and its whites to the ivory of the page, and writes six files in assets/photos:
        NAME.jpg and NAME.webp at 800 pixels, NAME-1280.webp for the dense screens most laptops and phones now have,
        NAME-2176.webp for the newest article, whose photograph is the width of a page at the head of the articles page,
        NAME-520.webp for the small photographs on the listing pages, and NAME-1200.jpg at 1200 by 630, the picture the
        article names for a shared link and in its markup. --from says which part of the download to use, as parts of the
        whole, and without it the middle is taken. --keep says how much of its own colour the photograph keeps, .16 for a
        building and .26 for a room. The rules for choosing a photograph and recording its licence are in
        playbooks/photographs.md.

    python3 scripts/make-webp.py
        writes the WebP copy of any other picture a page shows that has none. Every picture in a page sits in a <picture>
        whose first source is a WebP or an AVIF, and check-publish.py fails a page without it.
"""
import glob, os, re, sys

from PIL import Image, ImageOps

STOPS = [(0, (27, 10, 16)), (46, (51, 25, 31)), (107, (110, 86, 80)), (178, (185, 168, 152)), (230, (237, 229, 217)), (255, (246, 241, 232))]


def tone(img, keep):
    """The site's one treatment: the picture in greys, its range opened a little, run from the night to the ivory of the page."""
    lut = [[next(round(p[c] + (q[c] - p[c]) * (v - a) / (b - a)) for (a, p), (b, q) in zip(STOPS, STOPS[1:]) if v <= b) for v in range(256)]
           for c in range(3)]
    grey = ImageOps.grayscale(img)
    grey = Image.blend(grey, ImageOps.autocontrast(grey, cutoff=(.6, .6)), .7)
    return Image.blend(Image.merge("RGB", [grey.point(t) for t in lut]), img, keep)


def photo(args):
    part, keep = None, .16
    while len(args) > 2:
        if args[2] == "--from":
            part = [float(x) for x in args[3].split(",")]
        elif args[2] == "--keep":
            keep = float(args[3])
        else:
            raise SystemExit(__doc__)
        del args[2:4]
    source, name = args
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        raise SystemExit("the name is lower case letters, digits and hyphens, such as melbourne-arcade")
    img = Image.open(source).convert("RGB")
    W, H = img.size
    if part:
        left, top, right = part
    else:
        w = min(W, H * 1.6)
        left, top, right = (W - w) / 2 / W, (H - w / 1.6) / 2 / H, (W + w) / 2 / W
    w = (right - left) * W
    h = w / 1.6
    if h > H:
        w, h = H * 1.6, H
    y = min(top * H, H - h)
    if w < 2176:
        raise SystemExit("that part of the photograph is %d pixels wide, and the site needs 2176; take a larger copy or a wider part" % w)
    img = tone(img.crop((round(left * W), round(y), round(left * W + w), round(y + h))), keep)
    stem = "assets/photos/" + name
    img.resize((2176, 1360), Image.LANCZOS).save(stem + "-2176.webp", "WEBP", quality=54, method=6)
    img = img.resize((1280, 800), Image.LANCZOS)
    small = img.resize((800, 500), Image.LANCZOS)
    small.save(stem + ".jpg", quality=80, optimize=True, progressive=True)
    small.save(stem + ".webp", "WEBP", quality=74, method=6)
    img.save(stem + "-1280.webp", "WEBP", quality=60, method=6)
    img.resize((520, 325), Image.LANCZOS).save(stem + "-520.webp", "WEBP", quality=74, method=6)
    img.crop((0, 64, 1280, 736)).resize((1200, 630), Image.LANCZOS).save(stem + "-1200.jpg", quality=80, optimize=True, progressive=True)
    print("wrote", ", ".join(stem + e for e in (".jpg", ".webp", "-1280.webp", "-2176.webp", "-520.webp", "-1200.jpg")))
    print("look at %s.jpg before it is used, then record it in playbooks/photographs.md" % stem)


def missing():
    refs, made = set(), 0
    for f in glob.glob("*.html"):
        s = open(f, encoding="utf-8").read()
        refs.update(re.findall(r'<img[^>]*\ssrc="(assets/[^"]+\.(?:jpg|jpeg|png))"', s))
        for ss in re.findall(r'<img[^>]*\ssrcset="([^"]+)"', s):
            refs.update(re.findall(r'(assets/[^\s",]+\.(?:jpg|jpeg|png))', ss))
    for src in sorted(refs):
        dst = src.rsplit(".", 1)[0] + ".webp"
        if src.startswith("assets/melbourne/") or not os.path.exists(src) or os.path.exists(dst):
            continue
        Image.open(src).convert("RGB").save(dst, "WEBP", quality=78, method=6)
        made += 1
        print("%s  %d to %d bytes" % (dst, os.path.getsize(src), os.path.getsize(dst)))
    print("webp files written:", made)


if __name__ == "__main__":
    given = [os.path.abspath(a) if i == 0 else a for i, a in enumerate(sys.argv[2:])]
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    if sys.argv[1:2] == ["--photo"] and len(given) >= 2:
        photo(given)
    elif len(sys.argv) == 1:
        missing()
    else:
        raise SystemExit(__doc__)
