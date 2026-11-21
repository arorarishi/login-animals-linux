#!/usr/bin/env python3
"""Regenerate the README pictures:
  images/<animal>-ascii.svg  from animals/*.txt         (line-art style)
  images/<animal>.gif        from animals-filled/*.px   (filled style, animated; needs Pillow)
  images/pip-and-nemo.gif    from pip-and-nemo/wsl_greeter.py
Run from the repo root:  python3 tools/make_images.py"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from render_px import load

PX, PAD, TILE_H = 10, 2, 22          # pixel size, padding (in pixels), tile height (in pixels)
BG, EDGE = "#1b1e2a", "#2b3042"

# ---- line-art tiles -------------------------------------------------------
from xml.sax.saxutils import escape
FG, CW, LH = "#e6e8f0", 9.6, 18          # text colour, char width, line height (px)
for f in sorted(glob.glob("animals/*.txt")):
    name = os.path.basename(f)[:-4]
    lines = open(f).read().rstrip("\n").split("\n")
    W, H = (26 + 2 * PAD) * PX, TILE_H * PX          # same tile size as the filled pictures
    tw, th = max(len(l) for l in lines) * CW, len(lines) * LH
    x0, y0 = (W - tw) / 2, (H - th) / 2 + LH * 0.8
    text = "".join(f'<text x="{x0:.1f}" y="{y0 + i*LH:.1f}" xml:space="preserve">{escape(l)}</text>'
                   for i, l in enumerate(lines))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'role="img" aria-label="{name}, line art">'
           f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{BG}" stroke="{EDGE}" stroke-width="2"/>'
           f'<g fill="{FG}" font-family="Consolas, Menlo, \'DejaVu Sans Mono\', monospace" font-size="16">'
           + text + "</g></svg>\n")
    open(f"images/{name}-ascii.svg", "w").write(svg)
    print("images/%s-ascii.svg" % name)

# ---- animated GIFs (needs Pillow: pip install pillow) -----------------------
# images/<animal>.gif plays the same idle animation the terminal shows;
# images/pip-and-nemo.gif is the animated greeter in pip-and-nemo/.
try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Pillow not installed; skipping GIFs (pip install pillow)")
    sys.exit(0)
from render_px import frames, DELAY

def hexrgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))

def gif(path, seq, cols, rows, hold=1600):
    """seq: list of (palette, grid). Draws each frame centred on a rounded dark tile.
    All frames share one palette; index 0 is transparent (the tile's outer corners)."""
    W, H = cols * PX, rows * PX
    colours = [(0, 0, 0), hexrgb(BG), hexrgb(EDGE)]
    for pal, _ in seq:
        for c in pal.values():
            if tuple(c) not in colours: colours.append(tuple(c))
    index = {c: i for i, c in enumerate(colours)}
    flat = [v for c in colours for v in c] + [0] * (768 - 3 * len(colours))
    imgs = []
    for pal, g in seq:
        im = Image.new("P", (W, H), 0); im.putpalette(flat)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, W - 1, H - 1], radius=14, fill=1, outline=2, width=2)
        ox = (cols - len(g[0])) // 2; oy = (rows - len(g)) // 2
        for y, row in enumerate(g):
            for x, c in enumerate(row):
                if c != ".":
                    d.rectangle([(ox + x) * PX, (oy + y) * PX, (ox + x + 1) * PX - 1, (oy + y + 1) * PX - 1],
                                fill=index[tuple(pal[c])])
        imgs.append(im)
    durs = [int(DELAY * 1000)] * (len(imgs) - 1) + [hold]
    imgs[0].save(path, save_all=True, append_images=imgs[1:], duration=durs, loop=0,
                 disposal=1, transparency=0, optimize=False)
    print(path)

for f in sorted(glob.glob("animals-filled/*.px")):
    name = os.path.basename(f)[:-3]
    pal, grid = load(f)
    seq = list(frames(name, pal, grid))
    gif(f"images/{name}.gif", seq, 30, TILE_H + 2)

# Pip & Nemo greeter, using its own sprites and frame function
import importlib.util
spec = importlib.util.spec_from_file_location("wsl_greeter", "pip-and-nemo/wsl_greeter.py")
wg = importlib.util.module_from_spec(spec); spec.loader.exec_module(wg)
seq = [(wg.COL, ["".join(r) for r in wg.frame(f, "open")]) for f in range(18)]
seq.append((wg.COL, ["".join(r) for r in wg.frame(0, "happy", final=True)]))
gif("images/pip-and-nemo.gif", seq, wg.W + 6, wg.H + 4)
