#!/usr/bin/env python3
"""Make the picture files the pages ask for.

    python3 scripts/make-webp.py --photo DOWNLOAD.jpg melbourne-NAME [--from LEFT,TOP,RIGHT] [--light .33]
        prepares the photograph of a new article. It cuts the download to the site's shape, eight wide by five high, gives it
        the colours of the city at night on the front page, and writes six files in assets/photos: NAME.jpg and NAME.webp at
        800 pixels, NAME-1280.webp for the dense screens most laptops and phones now have, NAME-2176.webp for the newest
        article, whose photograph is the width of a page at the head of the articles page, NAME-520.webp for the small
        photographs on the listing pages, and NAME-1200.jpg at 1200 by 630, the picture the article names for a shared link and
        in its markup. --from says which part of the download to use, as parts of the whole, and without it the middle is
        taken. --light says how light the whole picture is, and .33 suits nearly all of them. The rules for choosing a
        photograph and recording its licence are in playbooks/photographs.md.

    python3 scripts/make-webp.py --soft
        makes the soft copies of the city at the top of the front page from its photographs, which is done whenever those
        photographs change. They are what a visitor sees while the photograph is still on its way, so they have its colours
        exactly. It writes city-soft and city-tall-soft in assets/melbourne, and the two tiny ones inside styles/site.css.

    python3 scripts/make-webp.py
        writes the WebP copy of any other picture a page shows that has none. Every picture in a page sits in a <picture>
        whose first source is a WebP or an AVIF, and check-publish.py fails a page without it.
"""
import base64, glob, io, os, re, sys

from PIL import Image, ImageFilter

# One treatment for every photograph on the site, so that they read as one city on one night (31 Dec 2026). Each scale runs from the
# picture's darkest part to its lightest: stone and paper go from burgundy to ivory, whatever is warm to copper and gold, and
# whatever is blue, such as a clear sky, to wine. Nothing goes to black, because Spencer asked on 1 January 2027 for the darkest photographs to
# be lighter, and scripts/check-article-images.py refuses one that is murky.
STONE = [(0, (56, 18, 30)), (.12, (80, 27, 42)), (.30, (124, 59, 62)), (.50, (190, 129, 100)), (.70, (240, 208, 158)), (.88, (253, 241, 212)), (1, (255, 253, 247))]
WARM = [(0, (56, 18, 30)), (.12, (84, 28, 40)), (.30, (142, 61, 52)), (.50, (212, 125, 72)), (.70, (247, 194, 118)), (.88, (254, 233, 181)), (1, (255, 251, 235))]
SKY = [(0, (56, 18, 31)), (.18, (78, 24, 42)), (.40, (108, 31, 52)), (.62, (141, 39, 63)), (.82, (179, 77, 77)), (1, (226, 154, 121))]


def within(x):
    return min(max(x, 0.0), 1.0)


def colour(v, scale):
    (a, p), (b, q) = next(pair for pair in zip(scale, scale[1:]) if v <= pair[1][0])
    return [x + (y - x) * (v - a) / (b - a) for x, y in zip(p, q)]


def levels(img, light):
    """Where the picture's darkest and lightest parts lie, and the curve and the ceiling that give each picture the same evening light."""
    dots = img.resize((240, 150)).convert('RGB').tobytes()
    shades = sorted(.40 * r + .46 * g + .14 * b for r, g, b in zip(dots[0::3], dots[1::3], dots[2::3]))
    low, high = min(shades[int(len(shades) * .006)] / 255, .12), max(shades[int(len(shades) * .994)] / 255, .70)
    parts = [within((s / 255 - low) / (high - low)) for s in shades]
    least, most = .70, 3.0
    for _ in range(22):
        curve = (least + most) / 2
        if sum(p ** curve for p in parts) / len(parts) > light:
            least = curve
        else:
            most = curve
    mean = sum(p ** curve for p in parts) / len(parts)
    return low, high, curve, max(.80, min(1.0, (light * 1.12 / mean) ** .55))      # a room of white walls is lit by lamps and not by day


def tone(img, light=.33):
    low, high, curve, ceiling = levels(img, light)

    def one(r, g, b):
        shade, total = within((.40 * r + .46 * g + .14 * b - low) / (high - low)) ** curve * ceiling, r + g + b + .08
        warm, blue = within((r - b) / total * 3.0), within((b - r) / total * 3.2)
        return tuple(((s * (1 - warm) + w * warm) * (1 - blue) + k * blue) / 255
                     for s, w, k in zip(colour(shade, STONE), colour(shade, WARM), colour(shade * .92, SKY)))
    return img.filter(ImageFilter.Color3DLUT.generate(33, one))


def photo(args):
    part, light = None, .33
    while len(args) > 2:
        if args[2] == "--from":
            part = [float(x) for x in args[3].split(",")]
        elif args[2] == "--light":
            light = float(args[3])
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
    img = tone(img.crop((round(left * W), round(y), round(left * W + w), round(y + h))), light)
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


def soft():
    """The same city out of focus, once for a wide window and once for an upright one, and its colours alone in the stylesheet beneath that."""
    css, tiny = open("styles/site.css", encoding="utf-8").read(), []
    for photo, name, width, dots in (("city-2400.avif", "city-soft", 960, (64, 46)), ("city-tall-1440.avif", "city-tall-soft", 640, (40, 84))):
        img = Image.open("assets/melbourne/" + photo).convert("RGB")
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
        img.save("assets/melbourne/%s.avif" % name, quality=50, speed=4)
        img.save("assets/melbourne/%s.webp" % name, "WEBP", quality=70, method=6)
        small = io.BytesIO()
        img.resize(dots, Image.LANCZOS).save(small, "WEBP", quality=50, method=6)
        tiny.append(base64.b64encode(small.getvalue()).decode())
    parts = re.split(r'(?<=url\("data:image/webp;base64,)[^"]+(?="\))', css)
    if len(parts) != 3:
        raise SystemExit("styles/site.css holds %d tiny pictures of the city and not two, so it was left as it is" % (len(parts) - 1))
    open("styles/site.css", "w", encoding="utf-8").write(parts[0] + tiny[0] + parts[1] + tiny[1] + parts[2])
    print("wrote city-soft and city-tall-soft, and the two tiny ones in styles/site.css")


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
    elif sys.argv[1:] == ["--soft"]:
        soft()
    elif len(sys.argv) == 1:
        missing()
    else:
        raise SystemExit(__doc__)
