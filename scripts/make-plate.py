#!/usr/bin/env python3
"""Prepare the principal's portrait for the engraved opening on the home page.

    pip install opencv-python-headless numpy pillow
    python3 scripts/make-plate.py                     reads assets/principal-portrait.jpg

The photograph itself is never altered. The script writes these beside it:

assets/principal-portrait-1200.webp   the same photograph at the size a desktop needs, and in .avif, a third smaller, for
assets/principal-portrait-880.avif    the browsers that read it, with the size a phone needs
assets/principal-plate.webp           what the engraver works from, three grey pictures one above the other:
                                      1  the soft relief of the photograph, which the lines bend over
                                      2  the figure without its backdrop, white where the figure is
                                      3  the weight of line, a little lighter over the lips so they never read as teeth

Run it only when the portrait changes, look at the picture it writes with --check, and set EYES in
scripts/engrave.js to the point between the eyes, as a share of the picture's width and height.
"""
import os, sys
import cv2
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets", "principal-portrait.jpg")
W, H = 384, 480                                  # one grey picture; the soft shapes need no more
FACE = (0.513, 0.370, 0.150, 0.215)              # centre and half size of the face, which is certainly figure
LIPS = (0.523, 0.505, 0.095, 0.030)              # centre and half size of the lips


def figure(rgb):
    """The outline of the person, cut by graph cut from a rough guess, then feathered to follow the hair."""
    big = cv2.resize(rgb, (768, 960), interpolation=cv2.INTER_AREA)
    h, w = big.shape[:2]
    guess = np.full((h, w), cv2.GC_PR_BGD, np.uint8)
    cv2.ellipse(guess, (int(.513 * w), int(.33 * h)), (int(.245 * w), int(.33 * h)), 0, 0, 360, int(cv2.GC_PR_FGD), -1)
    guess[int(.60 * h):, int(.08 * w):] = cv2.GC_PR_FGD
    cx, cy, rx, ry = FACE
    cv2.ellipse(guess, (int(cx * w), int(cy * h)), (int(rx * w), int(ry * h)), 0, 0, 360, int(cv2.GC_FGD), -1)
    guess[int(.80 * h):, int(.34 * w):int(.80 * w)] = cv2.GC_FGD
    # the striped collar is the same grey as the backdrop, so it is named; and the corner beside the shoulder is backdrop
    collar = np.array([[.690, .565], [.728, .548], [.742, .600], [.700, .640], [.665, .640]]) * [w, h]
    cv2.fillPoly(guess, [collar.astype(np.int32)], cv2.GC_FGD)
    corner = np.array([[0, .60], [.055, .60], [.060, .735], [.022, .800], [0, .862]]) * [w, h]
    cv2.fillPoly(guess, [corner.astype(np.int32)], cv2.GC_BGD)
    guess[:int(.02 * h), :] = cv2.GC_BGD
    guess[:int(.50 * h), :int(.16 * w)] = cv2.GC_BGD
    guess[:int(.50 * h), int(.86 * w):] = cv2.GC_BGD
    cv2.grabCut(cv2.cvtColor(big, cv2.COLOR_RGB2BGR), guess, None, np.zeros((1, 65)), np.zeros((1, 65)), 9, cv2.GC_INIT_WITH_MASK)
    hard = np.where((guess == cv2.GC_FGD) | (guess == cv2.GC_PR_FGD), 1, 0).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(hard)          # the largest piece only, without its holes
    hard = (lab == 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    edge, _ = cv2.findContours(hard, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(hard, edge, -1, 1, -1)
    hard = cv2.morphologyEx(hard, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    soft = cv2.GaussianBlur(hard.astype(np.float32), (0, 0), 2.2)
    return np.clip((soft - .30) / .55, 0, 1)


def main():
    im = Image.open(SRC).convert("RGB")
    rgb = np.asarray(im)
    grey = np.asarray(im.convert("L").resize((W, H), Image.LANCZOS), np.float32) / 255
    relief = cv2.GaussianBlur(grey, (0, 0), 8.5)
    man = cv2.resize(figure(rgb), (W, H), interpolation=cv2.INTER_AREA)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy, rx, ry = LIPS
    lips = np.exp(-(((x / W - cx) / rx) ** 2 + ((y / H - cy) / ry) ** 2) ** 1.4)
    weight = 1 - .42 * lips
    plate = np.vstack([relief, man, weight])
    Image.fromarray((np.clip(plate, 0, 1) * 255).astype(np.uint8)).save(
        os.path.join(ROOT, "assets", "principal-plate.webp"), quality=88, method=6)
    im.resize((1200, 1500), Image.LANCZOS).save(os.path.join(ROOT, "assets", "principal-portrait-1200.webp"), quality=82, method=6)
    for w, h in ((880, 1100), (1200, 1500)):
        im.resize((w, h), Image.LANCZOS).save(os.path.join(ROOT, "assets", "principal-portrait-%d.avif" % w), quality=60, speed=3)
    for f in ("principal-plate.webp", "principal-portrait-1200.webp", "principal-portrait-1200.avif", "principal-portrait-880.avif"):
        print(f, os.path.getsize(os.path.join(ROOT, "assets", f)), "bytes")
    if "--check" in sys.argv:
        out = sys.argv[sys.argv.index("--check") + 1]
        big = np.asarray(im.resize((W * 2, H * 2)), np.float32)
        m = cv2.resize(man, (W * 2, H * 2))[..., None]
        lp = cv2.resize(lips, (W * 2, H * 2))[..., None]
        cut = big * m + np.array([26, 7, 12]) * (1 - m)
        cut = cut * (1 - .4 * lp) + np.array([255, 80, 80]) * .4 * lp
        Image.fromarray(np.hstack([big, cut, np.repeat(m, 3, 2) * 255]).astype(np.uint8)).save(out)


if __name__ == "__main__":
    main()
