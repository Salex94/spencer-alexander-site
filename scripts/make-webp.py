#!/usr/bin/env python3
"""Encode a WebP sibling for every photograph the pages show inline (added 9 Sep 2026).

Every in-page <img src="assets/....jpg"> sits inside a <picture> whose first
<source type="image/webp"> points at the same stem with a .webp extension, so
browsers that can take WebP fetch about half the bytes and every other
browser takes the JPEG. Run this after adding a photograph; it only writes
files that are missing or older than their JPEG. check-publish.py's
"every in-page photograph has a WebP sibling" check fails until they exist.
Quality 78, method 6: measured indistinguishable from the JPEG crops on the
principal's portrait at 2x.

A new article photograph is downloaded once, at 2176 by 1360, looked at, and then
    python3 scripts/make-webp.py --photo DOWNLOAD.jpg ID
writes its six files: assets/photos/ID.jpg at 800 by 500, which older browsers
use, its WebP sibling, ID-1280.webp for the dense screens most laptops and phones
now have, ID-2176.webp for the newest article, whose photograph is the width of a
page at the head of the articles page, ID-520.webp for the small photographs on
the home page and the articles page, and ID-1200.jpg at 1200 by 630, the picture
the article names for a shared link and in its markup (added 24 Dec 2026).
"""
import glob, os, re, sys
from PIL import Image

if len(sys.argv) == 4 and sys.argv[1] == "--photo":
    picture, stem = Image.open(sys.argv[2]).convert("RGB"), "assets/photos/" + sys.argv[3]
    if picture.size != (2176, 1360):
        raise SystemExit("the photograph is %d by %d; download it at 2176 by 1360, and choose another where the original is smaller" % picture.size)
    picture.save(stem + "-2176.webp", "WEBP", quality=56, method=6)
    picture = picture.resize((1280, 800), Image.LANCZOS)
    small = picture.resize((800, 500), Image.LANCZOS)
    small.save(stem + ".jpg", quality=82, optimize=True)
    small.save(stem + ".webp", "WEBP", quality=78, method=6)
    picture.save(stem + "-1280.webp", "WEBP", quality=62, method=6)
    picture.resize((520, 325), Image.LANCZOS).save(stem + "-520.webp", "WEBP", quality=76, method=6)
    picture.crop((0, 64, 1280, 736)).resize((1200, 630), Image.LANCZOS).save(stem + "-1200.jpg", quality=80, optimize=True, progressive=True)
    print("wrote", ", ".join(stem + e for e in (".jpg", ".webp", "-1280.webp", "-2176.webp", "-520.webp", "-1200.jpg")))
    raise SystemExit

refs = set()
for f in glob.glob("*.html"):
    s = open(f, encoding="utf-8").read()
    refs.update(re.findall(r'<img[^>]*\ssrc="(assets/[^"]+\.(?:jpg|jpeg|png))"', s))
    refs.update(re.findall(r'<source[^>]*\ssrcset="(assets/[^"]+\.(?:jpg|jpeg|png))"', s))
    # every JPEG width variant in an <img> srcset gets its WebP twin too (28 Sep 2026)
    for ss in re.findall(r'<img[^>]*\ssrcset="([^"]+)"', s):
        refs.update(re.findall(r'(assets/[^\s",]+\.(?:jpg|jpeg|png))', ss))
made = 0
for src in sorted(refs):
    if not os.path.exists(src) or src.startswith("assets/video/"):
        continue
    dst = src.rsplit(".", 1)[0] + ".webp"
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        continue
    Image.open(src).convert("RGB").save(dst, "WEBP", quality=78, method=6)
    made += 1
    print("%s  %d -> %d bytes" % (dst, os.path.getsize(src), os.path.getsize(dst)))
for big in sorted(glob.glob("assets/photos/*-1280.webp")):
    small = big[:-10] + "-520.webp"
    if not os.path.exists(small):
        Image.open(big).convert("RGB").resize((520, 325), Image.LANCZOS).save(small, "WEBP", quality=76, method=6)
        made += 1
print("webp files written:", made)
