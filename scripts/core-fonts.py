#!/usr/bin/env python3
"""Cuts each of the site's typeface files down to the characters its pages use, so a page is set sooner.

A visitor on a slow line waits for the typefaces more than for anything else. For each weight this writes a core file,
NAME-core.woff2, holding plain letters, figures and punctuation, and styles/styles.css gives the browser that file for
those characters and the full file for every other. The full file is fetched only when a page needs an accent, a
fraction or another sign. The weight that sets nothing but the firm's name in the header is cut down to its letters.
Run it again whenever a full file in assets/fonts is replaced, after scripts/set-apostrophe.py. Needs fonttools and
brotli (added 24 Dec 2026).
"""
import os
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts")
# the same list stands in styles/styles.css, as the unicode-range of each core file
CORE = list(range(0x20, 0x7F)) + [0xA0, 0xA9, 0xB7, 0x2018, 0x2019, 0x201A, 0x201C, 0x201D, 0x2026, 0x2212]
JOBS = [("spectral-latin-200", CORE), ("spectral-latin-300", CORE), ("spectral-latin-400", CORE), ("spectral-latin-400i", CORE), ("spectral-latin-600", CORE),
        ("librefranklin-latin-var", CORE), ("spectral-latin-500", [ord(c) for c in "SPENCER ALEXANDER"])]

for name, wanted in JOBS:
    options = subset.Options()
    options.layout_features = ["*"]
    options.flavor = "woff2"
    options.notdef_outline = True
    font = subset.load_font(os.path.join(HERE, name + ".woff2"), options)
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=wanted)
    cutter.subset(font)
    out = os.path.join(HERE, name + ("-core.woff2" if wanted is CORE else "-name.woff2"))
    subset.save_font(font, out, options)
    missing = [hex(c) for c in set(wanted) if c not in TTFont(out).getBestCmap()]
    print("%-32s %6d bytes, from %6d%s" % (os.path.basename(out), os.path.getsize(out), os.path.getsize(os.path.join(HERE, name + ".woff2")), "  without " + " ".join(missing) if missing else ""))
