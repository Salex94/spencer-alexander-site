#!/usr/bin/env python3
"""Cut the principal out of the firm's own film of him, for the film at the top of the front page.

    python3 scripts/cut-principal.py CLIPS        writes principal.npz in CLIPS, for scripts/make-film.py

CLIPS is the folder outside this repository that make-film.py is given too. This reads assets/video/spencer-alexander-intro-1080.mp4,
which is kept off the site, and takes the third of a second in which he looks into the camera without speaking. It needs Python with
OpenCV and NumPy, and takes about a minute.

He is himself in it. His face, his hair, his expression and the way he moves are as they were filmed. What changes is what is around him:
the room and the title that stood beside him give way to a plain wall in the firm's wine, the green cast of the room is taken out of his
shirt and his jacket, and ten frames are laid over one another to take out the grain of a telephone's camera.
"""
import os, sys
from multiprocessing import Pool

import cv2
import numpy as np

FILM = "assets/video/spencer-alexander-intro-1080.mp4"
FIRST, MANY, MIDDLE = 71, 10, 5                 # the ten frames, and the one among them that the others are laid upon
LEFT, RIGHT = 540, 1500                         # the columns of the picture that are kept
# around him with room to spare, drawn by hand on the first of the frames
OUTLINE = np.array([(912, 430), (905, 400), (860, 330), (850, 240), (838, 180), (842, 110), (866, 72), (910, 44), (980, 34), (1060, 52), (1098, 105), (1114, 190), (1130, 235), (1144, 350), (1138, 430),
                    (1190, 470), (1345, 538), (1376, 580), (1408, 720), (1448, 900), (1490, 1079), (545, 1079), (580, 860), (592, 720), (632, 600), (690, 562), (760, 524), (880, 460)])


def disc(n):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))


def soft(img, s):
    return cv2.GaussianBlur(img, (0, 0), s)


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def filled(img, known):
    """The picture carried smoothly from the parts of it that are known across the parts that are not."""
    levels = [(img * known[..., None], known.astype(np.float32))]
    while min(levels[-1][0].shape[:2]) > 4:
        levels.append(tuple(soft(x, 1.6)[::2, ::2] for x in levels[-1]))
    out = levels[-1][0] / np.maximum(levels[-1][1], 1e-4)[..., None]
    for part, weight in levels[-2::-1]:
        share = np.clip(weight * 4, 0, 1)[..., None]
        out = cv2.resize(out, (part.shape[1], part.shape[0]), interpolation=cv2.INTER_LINEAR) * (1 - share) + part / np.maximum(weight, 1e-4)[..., None] * share
    return out


def frames():
    """The ten frames of him, and the wall to his left from the rest of the film, in which he stands further to the right."""
    film, his, later, i = cv2.VideoCapture(FILM), [], [], 0
    fps = film.get(cv2.CAP_PROP_FPS)
    while film.grab() and i / fps <= 40.8:
        if FIRST <= i < FIRST + MANY:
            his.append(film.retrieve()[1])
        if i % 7 == 0 and i / fps > 6.2:
            later.append((i, film.retrieve()[1][:, :900]))
        i += 1
    return np.array(his, np.float32), np.median(np.array([f for _, f in later[::4]], np.float32), axis=0)


def wall(his, later):
    """The room as it would be with nobody in it and no title on it, which tells him apart from what is behind him."""
    body = np.zeros(his.shape[1:3], np.uint8)
    cv2.fillPoly(body, [OUTLINE], 255)
    room = np.median(his, axis=0)
    light = room.mean(2)
    title = np.zeros_like(body)
    title[60:320, :880] = (np.abs(light - cv2.medianBlur(np.clip(light, 0, 255).astype(np.uint8), 61)) > 5)[60:320, :880]
    title = cv2.dilate(title, np.ones((9, 9), np.uint8))
    clear, also = (cv2.dilate(body, disc(37)) == 0) & (title == 0), np.zeros(body.shape, bool)
    also[440:575, :690] = also[440:548, :850] = also[:900, :560] = also[560:700, :640] = True
    also &= ~clear & (title == 0)
    known, picture = clear | also, np.where(clear[..., None], room, 0).astype(np.float32)
    picture[:, :900][also[:, :900]] = later[also[:, :900]]
    known = known.astype(np.float32)
    edge = soft(known, 1.5)[..., None] * known[..., None]
    return filled(picture, known) * (1 - edge) + picture * edge, body, title


def cut(job):
    """His own colours in one frame, and how much of each point of it is him, hair by hair."""
    img, empty, body, title = job
    apart = soft(np.abs(img - empty).max(2), .7)
    him = ((apart > 15) & (cv2.dilate(body, disc(41)) > 0) & ~((title > 0) & (body == 0))).astype(np.uint8)
    him = cv2.morphologyEx(him, cv2.MORPH_CLOSE, disc(9))
    him[1070:, 600:1480] = 1
    _, label, stats, _ = cv2.connectedComponentsWithStats(him)
    around = np.pad((label != 1 + np.argmax(stats[1:, 4])).astype(np.uint8), 1, constant_values=1)
    cv2.floodFill(around, np.zeros((around.shape[0] + 2, around.shape[1] + 2), np.uint8), (0, 0), 2)
    him = cv2.morphologyEx((around[1:-1, 1:-1] != 2).astype(np.uint8), cv2.MORPH_OPEN, disc(5))
    inner = cv2.erode(him, disc(11))
    own = filled(img * inner[..., None], inner.astype(np.float32))       # his colour carried out to his edges
    a, b, c = img.mean(2), empty.mean(2), own.mean(2)
    hair = np.clip((np.clip((b - a) / np.maximum(b - np.minimum(c, 46) * .8, 20), 0, 1) - .10) / .78, 0, 1) * soft(cv2.dilate(him, disc(13)).astype(np.float32), 2)
    dark = 1 / (1 + np.exp((soft(c, 4) - 82) / 7))
    share = np.clip(np.where(inner > 0, 1, dark * hair + (1 - dark) * soft(cv2.erode(him, disc(5)).astype(np.float32), 1.3)), 0, 1)
    y, x = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    share[cv2.dilate(((a > 95) & (title > 0) & (x < 866) & (y < 200)).astype(np.uint8), disc(5)) > 0] = 0       # the last of the title
    rim = np.clip((1 - share) * 2.2, 0, 1)[..., None]
    colour = (img - (1 - share[..., None]) * empty) / np.maximum(share[..., None], .3) * (1 - rim) + own * rim
    return np.clip(colour, 0, 255)[:, LEFT:RIGHT], share[:, LEFT:RIGHT].astype(np.float32)


def together(colours, shares):
    """One clean picture from the ten, and how everything in it moves from the first of them to the last."""
    grey = [cv2.cvtColor(np.clip(c * a[..., None] + 90 * (1 - a[..., None]), 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY) for c, a in zip(colours, shares)]
    follow = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    follow.setFinestScale(1)
    h, w = grey[0].shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    colour, share, total, flows = 0, 0, 0, []
    for i in range(MANY):
        flow = soft(follow.calc(grey[MIDDLE], grey[i], None) if i != MIDDLE else np.zeros((h, w, 2), np.float32), 9)
        flows.append(cv2.resize(flow, (w // 8, h // 8), interpolation=cv2.INTER_AREA))
        k = 1 / (1 + abs(i - MIDDLE) * .35)
        moved = [cv2.remap(p, x + flow[..., 0], y + flow[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for p in (colours[i], shares[i])]
        colour, share, total = colour + moved[0] * k, share + moved[1] * k, total + k
    return colour / total, share / total, np.array(flows, np.float32)


def lit(colour, share):
    """The light of an evening in place of the light of the room. His skin keeps its own colour, and only his clothes lose the green."""
    c, y = np.clip(colour[..., ::-1] / 255, None, None).astype(np.float32), np.array([.30, .55, .15], np.float32)
    rows, columns = np.mgrid[0:c.shape[0], 0:c.shape[1]]
    share[560:640, :136] = 0                    # a corner of the sideboard
    light = c @ y
    front = soft(((columns > 350) & (columns < 720) & (rows > 415)).astype(np.float32), 3)
    green = soft(smooth(.015, .09, c[..., 1] - c[..., 0] + .25 * np.clip(c[..., 2] - c[..., 0], 0, 1)), 1.1) * front * (light > .10)
    grey = smooth(0, .05, c[..., 2] - c[..., 0] * .98) * front * (1 - green) * (light > .28)
    cloth = soft(light, 5) + (light - soft(light, 5)) * .55               # the stripe of the shirt, a little quieter, so that it does not shimmer
    c = c * (1 - green[..., None]) + np.stack([cloth * 1.34 + .06, cloth * 1.27 + .05, cloth * 1.17 + .035], -1) * green[..., None]
    c = c * (1 - grey[..., None]) + np.stack([light * 1.12, light * 1.05, light * .97], -1) * grey[..., None]
    c = np.clip(c, 0, 1) ** 1.02 * 1.10 - .012
    c = np.clip((c + .10 * (c - .5) * (1 - np.abs(c - .5))) * np.array([1.03, .985, .93], np.float32), 0, 1)
    jacket, light = 1 - smooth(.10, .24, c.max(-1)), c @ y
    return c * (1 - jacket[..., None]) + np.stack([light * 1.16 + .022, light * .90 + .006, light * .98 + .012], -1) * jacket[..., None], share


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    his, later = frames()
    empty, body, title = wall(his, later)
    with Pool() as pool:
        parts = pool.map(cut, [(img, empty, body, title) for img in his])
    colour, share, flow = together([p[0] for p in parts], [p[1] for p in parts])
    colour, share = lit(colour, share)
    path = os.path.join(sys.argv[1], "principal.npz")
    np.savez(path, col=colour.astype(np.float32), a=share.astype(np.float32), flow=flow)
    print("wrote", path)
