#!/usr/bin/env python3
"""Cut, colour and compress the footage of the film at the top of the front page.

    python3 scripts/make-film.py CLIPS            writes the six files in assets/film
    python3 scripts/make-film.py CLIPS 3.6 9.2    writes those seconds of the film as pictures in CLIPS instead, to look at first

CLIPS is a folder outside this repository for the clips themselves. One that is not there yet is fetched from Coverr, whose licence is
recorded with every clip in playbooks/photographs.md. Two things in it do not come from Coverr. dome.jpg is the photograph of the State
Library's dome in its full size, whose page is recorded there too, and principal.npz is written by scripts/cut-principal.py. It needs
ffmpeg with SVT-AV1, x265 and x264, and Python with OpenCV and NumPy.

scripts/film.js draws the words, the gold lines and the plain wine itself, and says when each thing happens. This makes only what is
filmed: the real footage in the colours of the city at night, at thirty frames a second, with nothing added and nothing made by a
computer. The seconds below are the film's own and are the same as those in film.js. When one changes there, it changes here.
"""
import os, subprocess, sys, urllib.request
from multiprocessing import Pool

import cv2
import numpy as np

FPS, ROLL, END = 30, 1.1, 41.6      # the footage begins in the dark, once the lights of the city have gone down
# name: the clip's id, its address at Coverr, the second of the clip it starts from, how many of its frames go by in one of the film's, and the film's seconds it is on the screen
CLIPS = {
    "match": ("bkijpjb20y", "coverr-lighting-a-match-4274", 4.0, 1, 1.1, 2.3),
    "fire": ("9fn96jxjjh", "coverr-sparks-from-a-bonfire-3727", 9.97, 1, 2.3, 3.5),
    "sparks": ("36xx0f3k1t", "coverr-welding-torch-3108", 8.47, 1, 3.5, 4.95),
    "flour": ("idgvhvxkih", "coverr-clapping-hands-covered-in-flour-460", 2.72, 1, 4.95, 7.2),
    "pages": ("ehceg7jkdy", "coverr-hands-turning-pages-in-a-notebook-8881", 8.47, 1, 3.5, 5.35),
    "pen": ("3qazd7n07s", "coverr-a-trader-writing-something-in-a-notebook-7909", 2.3, 1, 5.35, 7.2),
    "house": ("7xw4achadb", "coverr-taking-photos-of-a-house-under-construction-2417", 1.0, 1, 7.2, 9.6),
    "curtain": ("8pj0gwbsub", "coverr-old-man-walking-out-onto-his-balcony-6613", 1.24, 1, 9.0, 11.55),
    "lake": ("97aehsvuk4", "coverr-kids-playing-at-salote-lake-in-vilnius-2862", 5.3, 1, 11.0, 15.1),
    "lights": ("f9c1kbdrwo", "coverr-blurred-car-lights-297", 4.0, .62, 18.5, 22.4),
    "code": ("ewazwxuxd7", "coverr-coding-sequences-9906", .6, 3, 21.7, 23.0),
    "stairs": ("pc34ecpuuv", "coverr-escalator-going-up-6761", 1, 2, 21.7, 24.8),
    "roads": ("1thyt9rotw", "coverr-timelapse-of-circular-highways-9883", 1, 5, 21.7, 23.6),
    "laptop": ("55wccangus", "coverr-browsing-on-laptop-8624", 10.8, 1, 22.5, 24.7),
    "steel": ("3rsftiewl4", "coverr-steel-construction-1392", 1.2, .7, 22.7, 25.0),
    "piano": ("eqqp2yyhtp", "coverr-a-finger-moving-over-piano-keys-5583", .02, .36, 24.1, 28.95),
    "letter": ("49fmekjv7f", "coverr-woman-writing-in-her-notebook-9318", 1.2, .8, 34.6, 38.6),
    "hands": ("dlwq5e1ysf", "coverr-a-loving-couple-holding-hands-1404", 2.2, .8, 37.5, END),
}
# each clip's darkest and lightest parts and the curve between them, so that many cameras read as one evening
LIGHT = {"match": (.045, .86, .92), "fire": (.03, .90, 1.02), "sparks": (.05, .98, 1.35), "flour": (.05, 1.0, 1.45), "pages": (.01, .72, .96), "pen": (.01, .77, 1.08),
         "house": (.03, .74, .98), "curtain": (0, .84, .95), "lake": (.012, 1.02, 1.42), "dome": (.10, 1.0, 1.25), "lights": (.03, 1.0, 1.0), "code": (.03, .50, .9),
         "stairs": (.10, 1.05, 1.5), "roads": (.10, .95, 1.2), "laptop": (.02, .92, 1.15), "steel": (.12, 1.26, 1.9), "piano": (.015, .48, .80), "letter": (.02, .95, 1.1), "hands": (.05, .70, 1.38)}
CAST = {"hands": (.84, 1, 1.13)}                # the blue of a grey day is taken out of one clip first, so that skin is warm
# the firm's colours from dark to light: stone and paper go to ivory, whatever is warm to gold, and whatever is blue to wine
IVORY = [(0, (30, 11, 19)), (.12, (58, 18, 30)), (.30, (112, 45, 53)), (.50, (180, 112, 92)), (.70, (233, 194, 148)), (.88, (251, 233, 200)), (1, (255, 250, 241))]
GOLD = [(0, (30, 11, 19)), (.12, (62, 18, 30)), (.30, (124, 41, 46)), (.50, (194, 100, 66)), (.70, (240, 176, 108)), (.88, (252, 222, 167)), (1, (255, 247, 226))]
WINE = [(0, (30, 11, 19)), (.18, (58, 16, 30)), (.40, (98, 25, 44)), (.62, (138, 38, 58)), (.82, (178, 76, 74)), (1, (220, 146, 114))]
SIZES = {"wide": (1920, 1080), "tall": (1080, 1920)}
DOOR, NIGHT = np.array([85, 22, 41], np.float32) / 255, np.array([38, 16, 26], np.float32) / 255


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


def pool(h, w, x, y, rx, ry, light, dark):
    """A pool of light around one point of the picture, for the thing in it that matters."""
    d = np.hypot((np.arange(w, dtype=np.float32)[None] - x * w) / (rx * w), (np.arange(h, dtype=np.float32)[:, None] - y * h) / (ry * h))
    return dark + (light - dark) * (1 - smooth(0, 1, d))


FILTER = {
    "wide": {"match": graded(1080, 1920, [(0, .8), (.2, 1), (.80, 1), (1, .5)]), "fire": graded(1080, 1920, [(0, .40), (.10, .50), (.34, 1), (.60, 1), (.90, .26), (1, .12)]),
             "house": graded(1080, 1920, [(0, .30), (.10, .40), (.30, 1), (.70, 1), (.90, .55), (1, .42)]),
             "sparks": graded(1080, 960, [(0, 1), (.78, 1), (1, .6)]), "flour": graded(1080, 960, [(0, .7), (.12, .78), (.3, 1), (.68, 1), (.86, .62), (1, .32)]),
             "pages": graded(1080, 960, [(0, 1), (.74, 1), (1, .42)]), "pen": graded(1080, 960, [(0, .24), (.11, .30), (.36, 1), (.74, 1), (1, .42)]),
             "curtain": graded(1080, 1920, [(0, .44), (.10, .52), (.30, 1), (.62, 1), (.85, .48), (1, .36)]), "lake": graded(1080, 1920, [(0, .56), (.33, .56), (.46, 1.28)]),
             "lights": graded(1080, 1920, [(0, .42), (.33, .46), (.48, 1), (.8, 1), (1, .5)]),
             "piano": graded(1080, 1920, [(0, .42), (.36, .42), (.55, 1), (.8, 1), (1, .5)]),
             "letter": graded(1080, 960, [(0, .4), (.12, .5), (.34, 1), (.74, 1), (1, .4)]), "hands": pool(1080, 960, .52, .56, .62, .56, 1.22, .34)},
    "tall": {"match": graded(1920, 1080, [(0, 1), (.60, 1), (.80, .58), (.92, .36), (1, .3)]), "fire": graded(1920, 1080, [(0, .38), (.09, .48), (.24, 1), (.58, 1), (.80, .46), (.92, .25), (1, .2)]),
             "sparks": graded(960, 1080, [(0, .42), (.16, .5), (.42, 1)]), "flour": graded(960, 1080, [(0, .42), (.16, .5), (.42, 1)]),
             "pages": graded(960, 1080, [(0, 1), (.68, 1), (.9, .42), (1, .32)]), "pen": graded(960, 1080, [(0, 1), (.68, 1), (.9, .42), (1, .32)]),
             "curtain": graded(1920, 1080, [(0, 1), (.68, 1), (.88, .52), (1, .36)]), "lake": graded(1920, 1080, [(0, .58), (.34, .58), (.45, 1.28)]),
             "lights": graded(1920, 1080, [(0, .4), (.34, .46), (.46, 1), (.8, 1), (1, .5)]),
             "piano": graded(1920, 1080, [(0, .42), (.38, .42), (.52, 1), (.8, 1), (1, .5)]),
             "letter": graded(960, 1080, [(0, .4), (.14, .5), (.4, 1)]), "hands": pool(960, 1080, .50, .50, .62, .62, 1.22, .34)},
}


def coloured(name, shape, img, rows=slice(None), more=None):
    img = img.astype(np.float32) / 255
    if name == "lake":                          # everyone on the shore is a silhouette against the water, and nobody can be known by a face
        less = (.17 * smooth(.40, .50, np.linspace(0, 1, img.shape[0], dtype=np.float32)))[:, None, None]
        img = np.clip((img - less) / (1 - less), 0, 1)
    if more is not None:
        img = np.clip(img * more[..., None], 0, 1)
    elif FILTER[shape].get(name) is not None:
        img = img * FILTER[shape][name][rows][..., None]
    if name in CAST:
        img = img * np.array(CAST[name], np.float32)
    low, high, curve = LIGHT[name]
    b, g, r = img[..., 0], img[..., 1], img[..., 2]
    shade, total = np.clip((r * .40 + g * .46 + b * .14 - low) / (high - low), 0, 1) ** curve, b + g + r + .10
    warm, blue = np.clip((r - b) / total * 3.0, 0, 1)[..., None], np.clip((b - r) / total * 3.2, 0, 1)[..., None]
    i = np.minimum((shade * 1023).astype(np.int32), 1023)
    return (IVORY[i] * (1 - warm) + GOLD[i] * warm) * (1 - blue) + WINE[i] * blue


def eased(t, x1, y1, x2, y2):                   # the same curves as in film.js, named there as cubic-bezier
    low, high = 0., 1.
    for _ in range(24):
        u = (low + high) / 2
        low, high = (u, high) if 3 * u * (1 - u) ** 2 * x1 + 3 * u * u * (1 - u) * x2 + u ** 3 < t else (low, u)
    return 3 * u * (1 - u) ** 2 * y1 + 3 * u * u * (1 - u) * y2 + u ** 3


def swing(t):
    return eased(min(max(t, 0), 1), .7, 0, .2, 1)


def taken(img, x, y, size, w, h, turn=0, where=(.5, .5), edge=cv2.BORDER_REPLICATE):
    """The part of the picture that fills w by h at this size, with the point x, y standing at this share of the way across and down."""
    if turn:
        m = cv2.getRotationMatrix2D((float(x), float(y)), turn, float(size))
        m[0, 2] += w * where[0] - x; m[1, 2] += h * where[1] - y
        return cv2.warpAffine(img, m, (w, h), flags=cv2.INTER_LANCZOS4 if size > 1.02 else cv2.INTER_CUBIC, borderMode=edge)
    left, top = np.clip(x - w * where[0] / size, 0, max(img.shape[1] - w / size, 0)), np.clip(y - h * where[1] / size, 0, max(img.shape[0] - h / size, 0))
    return cv2.warpAffine(img, np.array([[size, 0, -left * size], [0, size, -top * size]], np.float32), (w, h),
                          flags=cv2.INTER_LANCZOS4 if size > 1.02 else cv2.INTER_CUBIC, borderMode=edge)


def between(a, b, u):
    """A frame between two frames of a clip, found from how far everything has moved from the one to the other. A slowed clip then glides."""
    half = [cv2.cvtColor(cv2.resize(p, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for p in (a, b)]
    flow = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(half[0], half[1], None)
    flow = cv2.resize(cv2.GaussianBlur(flow, (0, 0), 2), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_LINEAR) * 2
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    one = cv2.remap(a, x - flow[..., 0] * u, y - flow[..., 1] * u, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    two = cv2.remap(b, x + flow[..., 0] * (1 - u), y + flow[..., 1] * (1 - u), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return np.clip(one * (1 - u) + two * u, 0, 255).astype(np.uint8)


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


def shown(name, f):
    """The clip's own frame at this frame of the film, and how far through its time on the screen it is."""
    pace, a, b = CLIPS[name][3], at(CLIPS[name][4]), at(CLIPS[name][5])
    p = (f - a) / max(b - a - 1, 1)
    if name in SLOW:
        return slowly(name, f - a), p
    if pace >= 1:
        return FILM[name][min(f - a, len(FILM[name]) - 1)], p
    s = (f - a) * pace
    k, u = int(s), s - int(s)
    return (FILM[name][k] if u < .02 else between(FILM[name][k], FILM[name][k + 1], u)), p


# where each shot of the quick passage is looked at: its middle and its size, in an upright third of a wide screen and in a level third of an upright one
CELL = {"code": ((430, 620, 1.22), (640, 660, 1.0)), "laptop": ((800, 520, 1.0), (860, 520, .8)), "stairs": ((950, 470, 1.0), (950, 520, .78)), "roads": ((960, 520, 1.0), (960, 400, .8)),
        "steel": ((1000, 540, 1.0), (1000, 520, .8)), "lights": None, "piano": None}
# each third in its turn: when a shot arrives, which it is, and from which side
TURNS = [[(21.7, "code", 1), (22.55, "laptop", -1), (24.1, "piano", 1)], [(21.94, "stairs", -1), (22.82, "steel", 1), (24.36, "piano", -1)], [(21.82, "roads", 1), (23.2, "stairs", -1), (24.22, "piano", 1)]]


def whole(name, shape, f):
    """The shots that fill the screen."""
    w, h = SIZES[shape]
    a, p = shown(name, f)
    if name == "lights":                        # the lamps of a road at night, out of focus and then sharp
        return coloured(name, shape, taken(a, 640 + 40 * p, 620, 1.5 - .1 * p, w, h) if shape == "wide" else taken(a, 640, 640, 1.86 - .08 * p, w, h, where=(.5, .62)))
    if name == "piano":
        return coloured(name, shape, taken(a, 900, 560, 1.02 + .05 * p, w, h) if shape == "wide" else taken(a, 900, 560, 1.80 + .06 * p, w, h))


def reel(shape, f):
    """The quick passage. Each third of the screen changes in its own time, one shot pushing out the last, and then the three stop on one picture."""
    w, h = SIZES[shape]
    out = np.empty((h, w, 3), np.float32)
    for third, turns in enumerate(TURNS):
        box = (slice(None), slice(640 * third, 640 * third + 640)) if shape == "wide" else (slice(640 * third, 640 * third + 640), slice(None))
        cw, ch = (640, h) if shape == "wide" else (w, 640)

        def picture(name):
            if CELL[name] is None:
                return whole(name, shape, f)[box]
            x, y, s = CELL[name][shape == "tall"]
            a, p = shown(name, f)
            down = {"wide": [(0, .40), (.10, .46), (.30, 1)], "tall": [(0, .40), (.26, .52), (.52, 1)]}[shape] if name == "laptop" else [(0, 1), (1, 1)]     # its sky is behind the menu
            return coloured(name, shape, taken(a, x, y, s * (1 + .05 * p), cw, ch), more=graded(ch, cw, down))
        now = [i for i, t in enumerate(turns) if f >= at(t[0])]
        name, before = (turns[now[-1]][1], turns[now[-1] - 1][1] if now[-1] else "lights") if now else ("lights", None)
        new = picture(name)
        if now:
            begins, _, side = turns[now[-1]]
            lasts = .62 if name == "piano" else .34
            if f < at(begins + lasts):          # pushed, as a blur of ten moments of its movement
                old, whole_, long = picture(before), 0, ch if shape == "wide" else cw
                for k in range(10):
                    t = ((f + k / 10 - .5) / FPS + ROLL - begins) / lasts
                    gone = round(eased(min(max(t, 0), 1), .3, .0, .1, 1) * long)
                    pair = [new, old] if side > 0 else [old, new]
                    strip = np.concatenate(pair, 0 if shape == "wide" else 1)
                    start = long - gone if side > 0 else gone
                    whole_ = whole_ + (strip[start:start + long] if shape == "wide" else strip[:, start:start + long]) / 10
                new = whole_
        out[box] = new
    return out


def dome(shape, t):
    """The dome of the State Library, whose ribs all lead to one bright eye. The view rises towards it and at last goes through it."""
    w, h = SIZES[shape]
    p, q = min(max((t - 15.1) / 3.8, 0), 1), max(t - 17.55, 0) / 1.35
    near = 1 + .12 * p + 11 * q ** 3.2
    y = {"wide": .385, "tall": .27}[shape] + .10 * min(q, 1) ** 1.5
    size = {"wide": .83, "tall": 1.06}[shape] * near
    img = taken(DOME, 2840, 506, size, w, h, turn=-2 + 3 * p + 14 * q ** 2.2, where=(.5, y), edge=cv2.BORDER_REFLECT_101)
    r = {"wide": .29, "tall": .44}[shape] * near
    lit = pool(h, w, .5, y, r * 1.15, r * 1.15 * w / h, 1.05 - .25 * min(q, 1), .42)
    return coloured("dome", shape, img, more=lit)


def frame(shape, f):
    """One frame. A wide screen has its pictures side by side, and an upright one has them one above another."""
    w, h = SIZES[shape]
    out, t = np.empty((h, w, 3), np.float32), f / FPS + ROLL
    out[:] = DOOR                               # the plain wine of the doors

    if f < at(3.5):                             # one flame, and then the whole screen alight
        name = "match" if f < at(2.3) else "fire"
        a, p = shown(name, f)
        if name == "match":                     # it flares up out of the dark in its first quarter of a second
            a, p = np.clip(a.astype(np.float32) * min(1, .06 + .94 * (f + 1) / 7), 0, 255), 1 - (1 - p) ** 2
        x, y, s = {"match": ((1012, 575, 1.16 + .10 * p), (1010, 640, 1.85 + .12 * p)), "fire": ((1230, 290, 2 + .08 * p), (1190, 300, 2.7 + .1 * p))}[name][shape == "tall"]
        out[:] = coloured(name, shape, taken(a, x, y, s, w, h))
    elif f < at(7.2):                           # two pictures of people at work, either side of the words
        first, second = "sparks" if f < at(4.95) else "flour", "pages" if f < at(5.35) else "pen"
        (a, p), (b, q) = shown(first, f), shown(second, f)
        if shape == "wide":
            where = {"sparks": (1479, 540, 1 + .03 * p), "flour": (1050, 540, 1 + .04 * p), "pages": (1060, 560, 1 + .03 * q), "pen": (840, 540, 1 + .04 * q)}
            out[:, :960] = coloured(first, shape, taken(a, *where[first], 960, 1080))
            out[:, 960:] = coloured(second, shape, taken(b, *where[second], 960, 1080))
        else:
            where = {"sparks": (1340, 600, 1 + .03 * p), "flour": (900, 520, 1 + .04 * p), "pages": (1080, 520, 1 + .03 * q), "pen": (1000, 480, 1 + .04 * q)}
            out[:960] = coloured(first, shape, taken(a, *where[first], 1080, 960))
            out[960:] = coloured(second, shape, taken(b, *where[second], 1080, 960))
    elif f < at(15.1):                          # a house half built, then in the same place a lifetime later someone at the window, and then the lake
        for name, begins, ends in (("house", 0, 0), ("curtain", 9.0, 9.6), ("lake", 11.0, 11.5)):
            if not at(CLIPS[name][4]) <= f < at(CLIPS[name][5]):
                continue
            (a, p), here, box = shown(name, f), 1 if name == "house" else smooth(at(begins), at(ends), np.float32(f)), slice(None)
            if name == "lake" and shape == "wide":
                there = taken(a, 1024, 540, 1 + .035 * p, 1920, 1080)
            elif name == "lake":
                u = min(p * 1.05, 1)
                there = taken(a, 2049 * (.44 + .17 * u * u * (3 - 2 * u)), 540, 1920 / 1080 * (1 + .02 * p), 1080, 1920)
            elif shape == "wide":
                there = taken(a, *{"house": (958, 560, 1.12 + .05 * p), "curtain": (1002, 545, 1.06 + .06 * p)}[name], 1920, 1080)
            else:                               # on an upright screen it stands in the middle third, and comes closer as the doors above and below it part
                k = swing((f + 1.5 - at(9.95)) / (at(10.95) - at(9.95)))
                box = slice(round(600 * (1 - k)), 1920 - round(600 * (1 - k)))
                there = taken(a, *{"house": (958, 560, .78 + .03 * p), "curtain": (985 + 15 * k, 545, .69 + 1.11 * k + .03 * p)}[name], 1080, box.stop - box.start)
            out[box] = out[box] * (1 - here) + coloured(name, shape, there, box) * here
    elif f < at(18.95):                         # the old, and through its eye the new. The faster the view moves, the more moments of it one frame gathers
        many = 1 if t < 17.6 else 3 if t < 18 else 7
        out[:] = sum(dome(shape, t + (k + .5) / many / FPS - .5 / FPS) for k in range(many)) / many
        if f >= at(18.5):
            k = smooth(at(18.5), at(18.95), np.float32(f))
            out[:] = out * (1 - k) + whole("lights", shape, f) * k
    elif f < at(21.7):
        out[:] = whole("lights", shape, f)
    elif f < at(25.1):
        out[:] = reel(shape, f)
    elif f < at(28.95):
        out[:] = whole("piano", shape, f)
    elif f < at(34.6):                          # the principal, in the middle third, or in the upper two of an upright screen
        p = (t - 28.95) / 5.65
        if shape == "wide":
            out[:, 640:1280] = principal(p, 640, 1080, 320, 462 - 8 * p, 1.06 + .08 * p)
        else:
            out[:1280] = principal(p, 1080, 1280, 540, 640 - 10 * p, 1.56 + .11 * p)
    else:                                       # one who tells and one who listens, each in a half
        for name, second in (("letter", 0), ("hands", 1)):
            if not at(CLIPS[name][4]) <= f < at(CLIPS[name][5]):
                continue
            a, p = shown(name, f)
            if shape == "wide":
                out[:, 960 * second:960 * second + 960] = coloured(name, shape, taken(a, *{"letter": (800, 560, 1.02 + .06 * p), "hands": (930, 640, 1.16 + .10 * p)}[name], 960, 1080))
            else:
                out[960 * second:960 * second + 960] = coloured(name, shape, taken(a, *{"letter": (860, 560, 1.0 + .06 * p), "hands": (930, 640, 1.12 + .08 * p)}[name], 1080, 960))
    grain = np.random.default_rng(f).random((h, w, 1), np.float32)      # a dither, so that no smooth shadow shows in steps
    return (np.clip(out, 0, 1) * 255 + grain * .98 + .01).astype(np.uint8)


def principal(p, w, h, cx, cy, size):
    """The principal, from the firm's own film of him. scripts/cut-principal.py made one clean picture of ten frames of it, and holds how he
    moves from the first of them to the last, so that a third of a second can be looked at for five."""
    him, light, flow, (fx, fy) = HIM["col"], HIM["a"], HIM["flow"], (455, 265)
    i = min(max(p, 0), 1) * (len(flow) - 1)
    k = min(int(i), len(flow) - 2)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    move = cv2.resize(flow[k] * (1 - i + k) + flow[k + 1] * (i - k), (him.shape[1], him.shape[0]), interpolation=cv2.INTER_CUBIC)
    sx, sy = (x - cx) / size + fx, (y - cy) / size + fy
    move = cv2.remap(move, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = np.clip(cv2.remap(light, sx - move[..., 0], sy - move[..., 1], cv2.INTER_LINEAR, borderValue=0), 0, 1)[..., None]
    c = np.clip(cv2.remap(him, sx - move[..., 0], sy - move[..., 1], cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE), 0, 1)
    d = np.hypot((x - cx) / (.56 * max(w, h)), (y - cy + .02 * h) / (.60 * max(w, h)))
    wall = np.array([64, 17, 32], np.float32) / 255 + np.array([62, 27, 30], np.float32) / 255 * (1 - smooth(0, 1, d))[..., None]
    c = 1 - (1 - c) * (1 - cv2.GaussianBlur(wall * (1 - a), (0, 0), 9 * size) * .55)      # the light of the wall behind him reaches round his edges
    foot = smooth(.58, 1, np.arange(h, dtype=np.float32) / h)[:, None, None] * .94
    return (wall * (1 - a) + c * a) * (1 - foot) + NIGHT * foot


def clip(folder, name):
    """The frames of one clip that the film shows."""
    code, address, start, pace, first, last = CLIPS[name]
    path = os.path.join(folder, code + ".mp4")
    if not os.path.exists(path):
        urllib.request.urlretrieve("https://cdn.coverr.co/videos/%s/1080p.mp4" % address, path)
    film, frames, i = cv2.VideoCapture(path), [], 0
    begin, many = round(start * film.get(cv2.CAP_PROP_FPS)), at(last) - at(first) if pace >= 1 else int((at(last) - at(first)) * pace) + 2
    while len(frames) < many:
        if not film.grab():
            if pace < 1 and many - len(frames) < 3:
                frames.append(frames[-1]); continue
            raise SystemExit("%s ends before the film has finished with it" % path)
        if i >= begin and (i - begin) % max(int(pace), 1) == 0:
            img = film.retrieve()[1]
            if img.shape[0] < 1080:
                img = cv2.resize(img, (round(img.shape[1] * 1080 / img.shape[0]), 1080), interpolation=cv2.INTER_LANCZOS4)
            frames.append(img)
        i += 1
    return unread(frames) if name == "letter" else frames


# the words in the notebook of "letter", on its page laid flat: from, to, top, foot, and the middle of the small letters
WORDS = [(40, 210, 42, 134, 104), (250, 296, 64, 124, 94), (334, 532, 28, 108, 84), (562, 620, 38, 100, 76), (634, 712, 42, 114, 69), (738, 876, 8, 84, 62), (74, 192, 130, 204, 180),
         (226, 362, 136, 200, 172), (380, 434, 124, 192, 166), (100, 142, 206, 282, 242), (160, 252, 224, 310, 249), (312, 450, 198, 272, 238), (150, 262, 280, 356, 324)]


def unread(frames):
    """The notebook in "letter" has lines of a published poem in it. Each word is taken off the page and put back the other way up in the
    same place, so that a real hand is still writing on a written page, and nothing on it can be read."""
    soft = lambda a, x, y=0: cv2.GaussianBlur(a, (0, 0), sigmaX=x, sigmaY=y)
    ring = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    lay = lambda img, m: cv2.warpAffine(img, m, (990, 402), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    middle, (x, y), first = len(frames) // 2, (640, 560), np.array([[.16537, .28943, 772.84], [-.28943, .16537, 788.06]])      # where the page lies in the middle frame, three points of it to a pixel
    grey = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
    look, places = grey[middle][y:y + 400, x:x + 250], {middle: first}      # the written part of the page and its spiral, which the hand never covers
    for step in (1, -1):                        # the page is followed from the middle of the shot to either end
        m, gone = np.array([[1, 0, x], [0, 1, y]], np.float32), 0
        for n in range(middle + step, len(frames) if step > 0 else -1, step):
            was, m = m, (m + gone).astype(np.float32)
            for loose in (9, 3):
                m = cv2.findTransformECC(look, grey[n], m, cv2.MOTION_AFFINE, (3, 100, 1e-7), None, loose)[1]
            gone, places[n] = m - was, np.column_stack([m[:, :2] @ first[:, :2], m[:, :2] @ (first[:, 2] - [x, y]) + m[:, 2]])
    pages = [lay(f, places[n]).astype(np.float32) + 1 for n, f in enumerate(frames)]
    papers = [cv2.resize(cv2.morphologyEx(cv2.resize(soft(p, 1.2), (330, 134), interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, ring(15)), (990, 402)) for p in pages]     # with the ink closed over
    still, out = np.median(np.stack(papers[::5]), 0), []
    for n, (page, paper) in enumerate(zip(pages, papers)):
        light = soft(page.mean(2), 1.2)
        ink = cv2.dilate(np.clip((1 - light / soft(paper.mean(2), 3) - .07) / .08, 0, 1), ring(17))
        hand = (np.abs(soft(paper, 3) / still - 1).max(2) > .13).astype(np.float32)
        clear = 1 - soft(cv2.dilate(cv2.morphologyEx(hand, cv2.MORPH_OPEN, ring(9)), ring(15)), 4)      # nothing of the hand or the pen is touched
        bare = 1 - ink * clear + .001           # what is written over is found again along the ruled lines
        glow = soft(page * bare[..., None], 30) / soft(bare, 30)[..., None]
        blank = glow * soft(page / glow * bare[..., None], 70, 1.4) / soft(bare, 70, 1.4)[..., None]
        mark, here, new = np.minimum(page / blank, 1), np.zeros_like(light), np.ones_like(page)
        for a, b, c, d, y in WORDS:
            edge, top = np.zeros((d - c, b - a), np.float32), 2 * y - d
            edge[4:-4, 4:-4], here[c - 4:d + 4, a - 4:b + 4] = 1, 1
            word, low = (1 + (mark[c:d, a:b] - 1) * soft(edge, 2)[..., None])[::-1, ::-1], max(top, 0)
            new[low:top + d - c, a:b] *= word[low - top:]
        change = soft(((page + (blank - page) * soft(here * ink, 1.5)[..., None]) * new - page) * clear[..., None], 1)
        out.append(np.clip(frames[n] + cv2.warpAffine(change, places[n], frames[n].shape[1::-1]) + .5, 0, 255).astype(np.uint8))
    return out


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
    global FILM, DOME, HIM
    wanted = [n for n, c in CLIPS.items() if not seconds or any(c[4] - .1 <= float(s) < c[5] + .1 for s in seconds)]
    FILM = {name: clip(folder, name) for name in wanted}
    DOME = cv2.imread(os.path.join(folder, "dome.jpg"))
    HIM = dict(np.load(os.path.join(folder, "principal.npz")))
    if seconds:
        jobs = [(shape, min(at(float(s)), at(END) - 1)) for shape in SIZES for s in seconds]
        with Pool() as pool:
            for (shape, f), s, img in zip(jobs, list(seconds) * 2, pool.imap(one, jobs)):
                path = os.path.join(folder, "%s-%s.png" % (shape, s))
                cv2.imwrite(path, img[..., ::-1])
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
