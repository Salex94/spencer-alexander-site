#!/usr/bin/env python3
"""Cut the engraved figures the site is drawn with, as small SVG files in assets/emblems.

    python3 scripts/make-emblems.py            writes every figure
    python3 scripts/make-emblems.py family     writes one

commercial  an engine turned rosette, the figure on share certificates and banknotes, for Commercial Law
estates     the rings of a tree, one year inside the next, for Wills & Estates
family      two strands, brass and rose, that part and run together again, for Family Law
lines       the ruled ground behind the dark page headings

Each figure is drawn by a rule and never by hand, so a change of weight, colour or density is a change of a number
here and a run of this script. A line is laid down as cubic curves through exact points with exact directions, which
keeps the files small and the curves true at any size. Every line is a solid colour: the pages set how strong a
figure is with opacity.
"""
import math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "emblems")
BRASS, ROSE = "#DDBE98", "#D49AA4"
FINE, DEEP = ' stroke-width=".7" vector-effect="non-scaling-stroke"', ' stroke-width="1.25" vector-effect="non-scaling-stroke"'
TAU = 2 * math.pi


def num(v):
    s = "%.1f" % v
    s = s[:-2] if s.endswith(".0") else s
    return "0" if s == "-0" else s


def path(f, a, b, n, closed=False):
    """The curve f(t) for t from a to b, as n cubic pieces in relative coordinates."""
    h, e = (b - a) / n, 1e-4
    d = lambda t: tuple((p - q) / (2 * e) for p, q in zip(f(t + e), f(t - e)))
    pts, out = [f(a + i * h) for i in range(n + 1)], []
    if closed:
        pts[-1] = pts[0]
    x, y = (float(num(v)) for v in pts[0])
    out.append("M%s %s" % (num(x), num(y)))
    for i in range(n):
        p0, p1, d0, d1 = pts[i], pts[i + 1], d(a + i * h), d(a + (i + 1) * h)
        c = (p0[0] + d0[0] * h / 3, p0[1] + d0[1] * h / 3, p1[0] - d1[0] * h / 3, p1[1] - d1[1] * h / 3, p1[0], p1[1])
        rel = [num(v - (x if k % 2 == 0 else y)) for k, v in enumerate(c)]
        out.append(("c" if i == 0 else " ") + " ".join(rel).replace(" -", "-"))
        x, y = x + float(rel[4]), y + float(rel[5])
    return "".join(out) + ("z" if closed else "")


def polar(r, turn=0.0):
    return lambda t: (r(t) * math.cos(t + turn), r(t) * math.sin(t + turn))


def svg(body, box="-500 -500 1000 1000", extra=""):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" fill="none" stroke-linecap="round" stroke-linejoin="round"%s>%s</svg>\n'
            % (box, extra, body))


def turned(parts):
    return "".join('<use href="#a"%s/>' % ("" if i == 0 else ' transform="rotate(%s)"' % num(i * 360 / parts)) for i in range(parts))


def commercial():
    """Sixteen equal parts. One part is drawn and the other fifteen are the same part turned, as on a lathe."""
    parts, step = 16, TAU / 16
    thin, bold = [], []

    def crown(mid, amp, count, into):
        for k in range(count + 1):
            g = math.cos(k / count * math.pi)
            lean = math.pi / 2 * (1 - g * g)
            r = lambda t, g=g, lean=lean: mid + amp * g * math.cos(parts * t + lean)
            into.append(path(polar(r), 0, step, 5))

    crown(120, 84, 18, thin)
    crown(312, 142, 30, thin)
    for k in range(6):                       # the woven edge
        r = lambda t, k=k: 474 + 13 * math.sin(80 * t + k / 6 * TAU)
        thin.append(path(polar(r), 0, step, 20))
    for rad in (20, 208, 459, 489):          # four true circles hold the turned work together
        bold.append(path(polar(lambda t, rad=rad: rad), 0, step, 1))
    return svg('<defs><g id="a" stroke="%s"><path d="%s"%s/><path d="%s"%s/></g></defs>'
               % (BRASS, "".join(thin), FINE, "".join(bold), DEEP) + turned(parts))


def estates():
    """Fifty two rings. A year is wide or narrow as the last one left it, and every ninth is cut deeper."""
    thin, bold, r0, count = [], [], 0.0, 52
    for k in range(1, count + 1):
        r0 += 8.8 * (1 + 0.5 * math.sin(k * 0.9) * math.sin(k * 0.31 + 1))
        g = min(1, k / 16)

        def at(t, r0=r0, k=k, g=g):
            q = r0 * (1 + g * (0.050 * math.sin(2 * t + 0.6 + k * 0.019) + 0.034 * math.sin(3 * t + 1.1 + k * 0.027)
                               + 0.013 * math.sin(7 * t + k * 0.05)))
            return (q * math.cos(t) - 46 * (1 - r0 / 470) - 14, q * math.sin(t) * 0.975 + 26 * (1 - r0 / 470) + 4)
        (bold if k % 9 == 5 else thin).append(path(at, 0, TAU, 22, closed=True))
    return svg('<g stroke="%s"><path d="%s"%s/><path d="%s"%s/></g>' % (BRASS, "".join(thin), FINE, "".join(bold), DEEP))


def family():
    """Two strands, brass and rose, that part and run together again six times around a ring. One sixth is drawn."""
    turns, count = 6, 26
    body = ""
    for side, ink in ((1, BRASS), (-1, ROSE)):
        lines = []
        for k in range(count):
            u = k / (count - 1) * 2 - 1

            def r(t, u=u, side=side):
                return 368 + side * 88 * math.cos(turns * t) + u * 62 * (0.15 + 0.85 * math.cos(turns * t + side * math.pi / 2))
            lines.append(path(polar(r), 0, TAU / turns, 8))
        body += '<path stroke="%s" d="%s"%s/>' % (ink, "".join(lines), FINE)
    return svg('<defs><g id="a">%s</g></defs>' % body + turned(turns))


def lines():
    """Ruled hairlines, alive but level, wide enough to cross any screen."""
    out = []
    for k in range(58):
        def at(t, k=k):
            return (t * 1600, 8 + k * 14 + 9 * math.sin(t * 5.2 + k * 0.045) + 3.2 * math.sin(t * 13 + k * 0.11))
        out.append(path(at, 0, 1, 12))
    return svg('<path stroke="%s" d="%s"%s/>' % (BRASS, "".join(out), FINE), "0 0 1600 820", ' preserveAspectRatio="xMidYMid slice"')


FIGURES = {"commercial": commercial, "estates": estates, "family": family, "lines": lines}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name in sys.argv[1:] or FIGURES:
        text = FIGURES[name]()
        with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as fh:
            fh.write(text)
        print("%-11s %6d bytes" % (name, len(text)))
