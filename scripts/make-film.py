#!/usr/bin/env python3
"""Cut, colour and compress the footage of the film at the top of the front page.

    python3 scripts/make-film.py CLIPS            writes the six files in assets/film
    python3 scripts/make-film.py CLIPS 3.6 9.2    writes those seconds of the film as pictures in CLIPS instead, to look at first

CLIPS is a folder outside this repository for the clips themselves. One that is not there yet is fetched from Coverr, whose licence is
recorded with every clip in playbooks/photographs.md. It needs ffmpeg with SVT-AV1, x265 and x264, and Python with OpenCV and NumPy.

scripts/film.js draws the words, the gold lines and the plain wine itself, and says when each thing happens. This makes only what is
filmed: the real footage in the colours of the city at night, at thirty frames a second, with nothing added and nothing made by a
computer. A frame is one frame of its clip, except in the three shots that run at half their pace, where it is two or three of them
gathered into one. The seconds below are the film's own and are the same as those in film.js. When one changes there, it changes here.
"""
import os, subprocess, sys, urllib.request
from multiprocessing import Pool

import cv2
import numpy as np

FPS, ROLL, END = 30, 1.1, 15.1      # the footage begins in the dark, once the lights of the city have gone down
# name: the clip's id, its address at Coverr, the second of the clip it starts from, and the film's seconds it is on the screen
CLIPS = {
    "match": ("bkijpjb20y", "coverr-lighting-a-match-4274", 4.0, 1.1, 2.3),
    "fire": ("9fn96jxjjh", "coverr-sparks-from-a-bonfire-3727", 9.97, 2.3, 3.5),
    "sparks": ("36xx0f3k1t", "coverr-welding-torch-3108", 8.47, 3.5, 4.95),
    "flour": ("idgvhvxkih", "coverr-clapping-hands-covered-in-flour-460", 2.72, 4.95, 7.2),
    "pages": ("ehceg7jkdy", "coverr-hands-turning-pages-in-a-notebook-8881", 8.47, 3.5, 5.35),
    "pen": ("3qazd7n07s", "coverr-a-trader-writing-something-in-a-notebook-7909", 2.3, 5.35, 7.2),
    "house": ("7xw4achadb", "coverr-taking-photos-of-a-house-under-construction-2417", 1.0, 7.2, 9.6),
    "curtain": ("8pj0gwbsub", "coverr-old-man-walking-out-onto-his-balcony-6613", 1.24, 9.0, 11.55),
    "lake": ("97aehsvuk4", "coverr-kids-playing-at-salote-lake-in-vilnius-2862", 5.3, 11.0, END),
}
# each clip's darkest and lightest parts and the curve between them, so that nine cameras read as one evening
LIGHT = {"match": (.045, .86, .92), "fire": (.03, .90, 1.02), "sparks": (.05, .98, 1.35), "flour": (.05, 1.0, 1.45), "pages": (.01, .72, .96), "pen": (.01, .77, 1.08),
         "house": (.03, .74, .98), "curtain": (0, .84, .95), "lake": (.012, 1.02, 1.42)}
# the firm's colours from dark to light: stone and paper go to ivory, whatever is warm to gold, and whatever is blue to wine
IVORY = [(0, (30, 11, 19)), (.12, (58, 18, 30)), (.30, (112, 45, 53)), (.50, (180, 112, 92)), (.70, (233, 194, 148)), (.88, (251, 233, 200)), (1, (255, 250, 241))]
GOLD = [(0, (30, 11, 19)), (.12, (62, 18, 30)), (.30, (124, 41, 46)), (.50, (194, 100, 66)), (.70, (240, 176, 108)), (.88, (252, 222, 167)), (1, (255, 247, 226))]
WINE = [(0, (30, 11, 19)), (.18, (58, 16, 30)), (.40, (98, 25, 44)), (.62, (138, 38, 58)), (.82, (178, 76, 74)), (1, (220, 146, 114))]
SIZES = {"wide": (1920, 1080), "tall": (1080, 1920)}


def scale(stops):
    return np.stack([np.interp(np.linspace(0, 1, 1024), [s for s, _ in stops], [c[i] / 255 for _, c in stops]) for i in range(3)], -1).astype(np.float32)


IVORY, GOLD, WINE = scale(IVORY), scale(GOLD), scale(WINE)


def at(second):                                 # the film's second as a frame of the footage
    return round((second - ROLL) * FPS)


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def graded(h, w, points):
    """A graduated filter down the picture, through these points. It deepens the light before the colour is given, so that cream goes
    through copper to wine, and never to grey, where the words and the header stand."""
    y, out = np.linspace(0, 1, h, dtype=np.float32), np.full(h, points[0][1], np.float32)
    for (a, u), (b, v) in zip(points, points[1:]):
        inside = (y >= a) & (y <= b)
        out[inside] = u + (v - u) * smooth(a, b, y[inside])
    out[y > points[-1][0]] = points[-1][1]
    return np.repeat(out[:, None], w, 1)


FILTER = {
    "wide": {"match": graded(1080, 1920, [(0, .8), (.2, 1), (.80, 1), (1, .5)]), "fire": graded(1080, 1920, [(0, .40), (.10, .50), (.34, 1), (.60, 1), (.90, .26), (1, .12)]),
             "house": graded(1080, 1920, [(0, .30), (.10, .40), (.30, 1), (.70, 1), (.90, .55), (1, .42)]),
             "sparks": graded(1080, 960, [(0, 1), (.78, 1), (1, .6)]), "flour": graded(1080, 960, [(0, .7), (.12, .78), (.3, 1), (.68, 1), (.86, .62), (1, .32)]),
             "pages": graded(1080, 960, [(0, 1), (.74, 1), (1, .42)]), "pen": graded(1080, 960, [(0, .24), (.11, .30), (.36, 1), (.74, 1), (1, .42)]),
             "curtain": graded(1080, 1920, [(0, .44), (.10, .52), (.30, 1), (.62, 1), (.85, .48), (1, .36)]), "lake": graded(1080, 1920, [(0, .56), (.33, .56), (.46, 1.28)])},
    "tall": {"match": graded(1920, 1080, [(0, 1), (.60, 1), (.80, .58), (.92, .36), (1, .3)]), "fire": graded(1920, 1080, [(0, .38), (.09, .48), (.24, 1), (.58, 1), (.80, .46), (.92, .25), (1, .2)]), "house": None,
             "sparks": graded(960, 1080, [(0, .42), (.16, .5), (.42, 1)]), "flour": graded(960, 1080, [(0, .42), (.16, .5), (.42, 1)]),
             "pages": graded(960, 1080, [(0, 1), (.68, 1), (.9, .42), (1, .32)]), "pen": graded(960, 1080, [(0, 1), (.68, 1), (.9, .42), (1, .32)]),
             "curtain": graded(1920, 1080, [(0, 1), (.68, 1), (.88, .52), (1, .36)]), "lake": graded(1920, 1080, [(0, .58), (.34, .58), (.45, 1.28)])},
}


def coloured(name, shape, img, rows=slice(None)):
    img = img.astype(np.float32) / 255
    if name == "lake":                          # everyone on the shore is a silhouette against the water, and nobody can be known by a face
        less = (.17 * smooth(.40, .50, np.linspace(0, 1, img.shape[0], dtype=np.float32)))[:, None, None]
        img = np.clip((img - less) / (1 - less), 0, 1)
    if FILTER[shape][name] is not None:
        img = img * FILTER[shape][name][rows][..., None]
    low, high, curve = LIGHT[name]
    b, g, r = img[..., 0], img[..., 1], img[..., 2]
    shade, total = np.clip((r * .40 + g * .46 + b * .14 - low) / (high - low), 0, 1) ** curve, b + g + r + .10
    warm, blue = np.clip((r - b) / total * 3.0, 0, 1)[..., None], np.clip((b - r) / total * 3.2, 0, 1)[..., None]
    i = np.minimum((shade * 1023).astype(np.int32), 1023)
    return (IVORY[i] * (1 - warm) + GOLD[i] * warm) * (1 - blue) + WINE[i] * blue


def drawn(t):                                   # how far the doors have been drawn, by the same curve as in film.js: cubic-bezier(.7, 0, .2, 1)
    low, high = 0., 1.
    for _ in range(24):
        u = (low + high) / 2
        low, high = (u, high) if 3 * u * (1 - u) ** 2 * .7 + 3 * u * u * (1 - u) * .2 + u ** 3 < t else (low, u)
    return 3 * u * u * (1 - u) + u ** 3


def taken(img, x, y, size, w, h):               # the part of the clip around x and y that fills w by h at this size
    left, top = np.clip(x - w / size / 2, 0, img.shape[1] - w / size), np.clip(y - h / size / 2, 0, img.shape[0] - h / size)
    return cv2.warpAffine(img, np.array([[size, 0, -left * size], [0, size, -top * size]], np.float32), (w, h),
                          flags=cv2.INTER_LANCZOS4 if size > 1.02 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


SLOW = {"fire": (1.2, 1.12), "sparks": (0, 1.06), "pages": (0, 1)}     # how soft each is kept, and how much brighter


def slowly(name, i):
    """Flying sparks and turning pages flicker. These clips run at half their pace, and each frame gathers the light of two and a half of
    theirs, as a shutter left open would, so that nothing in the film flashes fast enough to harm anyone."""
    soft, brighter = SLOW[name]
    middle, light = 2 + i / 2, 0
    for k in range(int(middle - .75), int(middle + 1.75) + 1):
        share = min(middle + 1.25, k + .5) - max(middle - 1.25, k - .5)
        if share > 0:
            img = FILM[name][k].astype(np.float32)
            light = light + ((cv2.GaussianBlur(img, (0, 0), soft) if soft else img) / 255) ** 2.2 * share / 2.5
    return np.clip(light ** (1 / 2.2) * brighter * 255, 0, 255)


def frame(shape, f):
    """One frame. A wide screen has its pictures side by side, and an upright one has them one above another."""
    w, h = SIZES[shape]
    out = np.empty((h, w, 3), np.float32)
    out[:] = np.array([85, 22, 41], np.float32) / 255      # the plain wine of the doors

    def part(name):                             # which frame of the clip, and how far through its time on the screen
        a, b = at(CLIPS[name][3]), at(CLIPS[name][4])
        return slowly(name, f - a) if name in SLOW else FILM[name][f - a], (f - a) / max(b - a - 1, 1)

    if f < at(3.5):                             # one flame, and then the whole screen alight
        name = "match" if f < at(2.3) else "fire"
        a, p = part(name)
        if name == "match":                     # it flares up out of the dark in its first quarter of a second
            a, p = np.clip(a.astype(np.float32) * min(1, .06 + .94 * (f + 1) / 7), 0, 255), 1 - (1 - p) ** 2
        x, y, s = {"match": ((1012, 575, 1.16 + .10 * p), (1010, 640, 1.85 + .12 * p)), "fire": ((1230, 290, 2 + .08 * p), (1190, 300, 2.7 + .1 * p))}[name][shape == "tall"]
        out[:] = coloured(name, shape, taken(a, x, y, s, w, h))
    elif f < at(7.2):                           # two pictures of people at work, either side of the words
        first, second = "sparks" if f < at(4.95) else "flour", "pages" if f < at(5.35) else "pen"
        (a, p), (b, q) = part(first), part(second)
        if shape == "wide":
            where = {"sparks": (1479, 540, 1 + .03 * p), "flour": (1050, 540, 1 + .04 * p), "pages": (1060, 560, 1 + .03 * q), "pen": (840, 540, 1 + .04 * q)}
            x, y, s = where[first]
            out[:, :960] = coloured(first, shape, taken(a, x, y, s, 960, 1080))
            x, y, s = where[second]
            out[:, 960:] = coloured(second, shape, taken(b, x, y, s, 960, 1080))
        else:
            where = {"sparks": (1340, 600, 1 + .03 * p), "flour": (900, 520, 1 + .04 * p), "pages": (1080, 520, 1 + .03 * q), "pen": (1000, 480, 1 + .04 * q)}
            x, y, s = where[first]
            out[:960] = coloured(first, shape, taken(a, x, y, s, 1080, 960))
            x, y, s = where[second]
            out[960:] = coloured(second, shape, taken(b, x, y, s, 1080, 960))
    else:                                       # a house half built, then in the same place a lifetime later someone at the window, and then the lake
        for name, begins, ends in (("house", 0, 0), ("curtain", 9.0, 9.6), ("lake", 11.0, 11.5)):
            if not at(CLIPS[name][3]) <= f < at(CLIPS[name][4]):
                continue
            (a, p), shown, box = part(name), 1 if name == "house" else smooth(at(begins), at(ends), np.float32(f)), slice(None)
            if name == "lake" and shape == "wide":
                there = taken(a, 1024, 540, 1 + .035 * p, 1920, 1080)
            elif name == "lake":
                t = min(p * 1.05, 1)
                there = taken(a, 2049 * (.44 + .17 * t * t * (3 - 2 * t)), 540, 1920 / 1080 * (1 + .02 * p), 1080, 1920)
            elif shape == "wide":
                there = taken(a, *{"house": (958, 560, 1.12 + .05 * p), "curtain": (1002, 545, 1.06 + .06 * p)}[name], 1920, 1080)
            else:                               # on an upright screen it stands in the middle third, and comes closer as the doors above and below it part
                k = drawn((f + 1.5 - at(9.95)) / (at(10.95) - at(9.95)))
                box = slice(round(600 * (1 - k)), 1920 - round(600 * (1 - k)))
                there = taken(a, *{"house": (958, 560, .78 + .03 * p), "curtain": (985 + 15 * k, 545, .69 + 1.11 * k + .03 * p)}[name], 1080, box.stop - box.start)
            out[box] = out[box] * (1 - shown) + coloured(name, shape, there, box) * shown
    grain = np.random.default_rng(f).random((h, w, 1), np.float32)      # a dither, so that no smooth shadow shows in steps
    return (np.clip(out, 0, 1) * 255 + grain * .98 + .01).astype(np.uint8)


def clip(folder, name):
    """The frames of one clip that the film shows."""
    code, address, start, first, last = CLIPS[name]
    path = os.path.join(folder, code + ".mp4")
    if not os.path.exists(path):
        urllib.request.urlretrieve("https://cdn.coverr.co/videos/%s/1080p.mp4" % address, path)
    film, frames, i = cv2.VideoCapture(path), [], 0
    begin = round(start * film.get(cv2.CAP_PROP_FPS))
    while len(frames) < at(last) - at(first):
        there, img = film.read()
        if not there:
            raise SystemExit("%s ends before the film has finished with it" % path)
        if i >= begin:
            if img.shape[0] < 1080:
                img = cv2.resize(img, (round(img.shape[1] * 1080 / img.shape[0]), 1080), interpolation=cv2.INTER_LANCZOS4)
            frames.append(img)
        i += 1
    return frames


def one(job):
    return frame(*job)


COLOUR = "-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv".split()
# Each browser takes the first of these it can play. The two newer kinds hold ten bits a colour, so the dark skies stay smooth
KINDS = {
    "av1": lambda shape: "-c:v libsvtav1 -preset 5 -g 90 -svtav1-params tune=0:enable-qm=1:qm-min=0 -pix_fmt yuv420p10le -crf".split() + [{"wide": "34", "tall": "36"}[shape]],
    "hevc": lambda shape: "-c:v libx265 -preset slow -tag:v hvc1 -pix_fmt yuv420p10le -x265-params log-level=error:keyint=90:aq-mode=3:colorprim=bt709:transfer=bt709:colormatrix=bt709:range=limited -crf".split() + [{"wide": "25", "tall": "26"}[shape]],
    "h264": lambda shape: "-c:v libx264 -preset slower -profile:v high -level 4.0 -maxrate 14M -bufsize 20M -x264-params keyint=90:aq-mode=3 -pix_fmt yuv420p -crf 26".split(),
}
SMALLER = {("tall", "av1"): "810:1440", ("tall", "hevc"): "810:1440", ("tall", "h264"): "720:1280"}


def main(folder, seconds):
    os.makedirs(folder, exist_ok=True)
    global FILM
    FILM = {name: clip(folder, name) for name in CLIPS}
    if seconds:
        for shape in SIZES:
            for s in seconds:
                path = os.path.join(folder, "%s-%s.png" % (shape, s))
                cv2.imwrite(path, frame(shape, min(at(float(s)), at(END) - 1))[..., ::-1])
                print(path)
        return
    os.makedirs("assets/film", exist_ok=True)
    for shape, (w, h) in SIZES.items():
        whole = os.path.join(folder, shape + ".mkv")
        made = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (w, h), "-r", str(FPS), "-i", "-",
                                 "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv444p", "-c:v", "libx264", "-preset", "ultrafast", "-qp", "0"] + COLOUR + [whole], stdin=subprocess.PIPE)
        with Pool() as pool:
            for img in pool.imap(one, [(shape, f) for f in range(at(END))], chunksize=2):
                made.stdin.write(img.tobytes())
        made.stdin.close()
        if made.wait():
            raise SystemExit("ffmpeg could not write " + whole)
        for kind, how in KINDS.items():
            path = "assets/film/film-%s-%s.mp4" % (shape, kind)
            size = ["-vf", "scale=%s:flags=lanczos" % SMALLER[shape, kind]] if (shape, kind) in SMALLER else []
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", whole, "-an"] + size + how(shape) + COLOUR + ["-movflags", "+faststart", path], check=True, stderr=subprocess.DEVNULL if kind == "av1" else None)
            print("%s %.1f MB" % (path, os.path.getsize(path) / 1e6))
    print("raise the ?v= number beside the footage's address in scripts/film.js")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2:])
