#!/usr/bin/env python3
"""Regenerate images/<animal>.svg (used in README.md) from animals-filled/*.px.
Run from the repo root:  python3 tools/make_images.py"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from render_px import load

PX, PAD, TILE_H = 10, 2, 22          # pixel size, padding (in pixels), tile height (in pixels)
BG, EDGE = "#1b1e2a", "#2b3042"

for f in sorted(glob.glob("animals-filled/*.px")):
    name = os.path.basename(f)[:-3]
    pal, grid = load(f)
    w, h = len(grid[0]), len(grid)
    W = max(w, 26) + 2 * PAD; H = max(h, TILE_H - 2 * PAD) + 2 * PAD
    ox = (W - w) // 2; oy = (H - h) // 2
    rects = []
    for y, row in enumerate(grid):
        x = 0
        while x < w:                       # merge horizontal runs of one colour
            c = row[x]; run = 1
            while x + run < w and row[x + run] == c: run += 1
            if c != ".":
                r, g, b = pal[c]
                rects.append(f'<rect x="{(ox+x)*PX}" y="{(oy+y)*PX}" width="{run*PX}" height="{PX}" fill="rgb({r},{g},{b})"/>')
            x += run
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*PX}" height="{H*PX}" viewBox="0 0 {W*PX} {H*PX}" '
           f'shape-rendering="crispEdges" role="img" aria-label="{name}">'
           f'<rect x="1" y="1" width="{W*PX-2}" height="{H*PX-2}" rx="14" fill="{BG}" stroke="{EDGE}" stroke-width="2"/>'
           + "".join(rects) + "</svg>\n")
    open(f"images/{name}.svg", "w").write(svg)
    print("images/%s.svg" % name)
