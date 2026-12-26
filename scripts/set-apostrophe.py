#!/usr/bin/env python3
"""Draws every straight apostrophe on the site as a proper curly one, without touching a word of any page.

The pages, their schema and the gate's word for word checks all use the keyboard's straight apostrophe. In a
heading set at 60 pixels it looks like a typing mark, so the site's own copies of its two typefaces draw the
curly apostrophe for it. The text of the page is unchanged for search engines, screen readers and copying.
Both typefaces are under the SIL Open Font Licence 1.1, which allows this. Run it again whenever a font file in
assets/fonts is replaced; a file that is already done is left alone. Needs fonttools and brotli.
"""
import glob, os
from fontTools.ttLib import TTFont

here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts")
for path in sorted(glob.glob(os.path.join(here, "*-latin-[0-9v]*.woff2"))):
    font = TTFont(path)
    curly = font.getBestCmap().get(0x2019)
    if not curly:
        raise SystemExit(f"{os.path.basename(path)} has no curly apostrophe")
    done = True
    for table in font["cmap"].tables:
        if table.isUnicode() and table.cmap.get(0x27) not in (None, curly):
            table.cmap[0x27] = curly
            done = False
    if not done:
        font.flavor = "woff2"
        font.save(path)
    print(os.path.basename(path), "already done" if done else "done", os.path.getsize(path))
