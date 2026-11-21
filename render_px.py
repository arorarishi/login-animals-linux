#!/usr/bin/env python3
"""Render a .px pixel-art file (palette + letter grid) with 24-bit half blocks,
the same technique as wsl_greeter's Pip & Nemo, with a short idle animation.

Usage: render_px.py FILE [indent]
Animates when stdout is a terminal; set GREET_NO_ANIM=1 to draw only the still frame."""
import os, sys, time

FRAMES, DELAY = 24, 0.09        # animation length and seconds per frame

# Per-animal idle animation.
#   alt:    rows replaced on the "B" pose (tail flick, flippers, gills, ...)
#   swim:   bob up and down by one pixel
#   bubbles: (x, start_y) positions of rising bubbles, drawn only on empty cells
# Every animal also blinks: eye pixels ('E') briefly take the colour around them.
ANIM = {
    "cat": {"alt": {10: ".OOOWWWWWWOOO...o.", 11: ".OOWWWWWWWWOO...o.",
                    12: ".OOWWWWWWWWOO..oo.", 13: ".OOOWWWWWWOOO.oo.."}},
    "dog": {"alt": {7: ".b.BTTTTTTB.b.", 8: "....BTTTTB...."}},
    "cow": {"alt": {3: ".WEWW.WWWWWWWWWWWWWW....", 5: "PPPWWWWKKKKWWWWKKKWWWK..",
                    6: "PPPPWWWWKKWWWWWWWWWWW.K."}},
    "owl": {"alt": {0: "..............", 1: ".bbBBBBBBBBbb."}},
    "penguin": {"alt": {6: "KKKWWWWWWWWKKK", 7: ".KKWWWWWWWWKK.",
                        8: "..KWWWWWWWWK..", 9: "..KWWWWWWWWK.."}},
    "bunny": {"alt": {0: "...WW..WW...", 8: ".WWWWWNNWWW."}},
    "bear": {"alt": {8: "BBBBBBBBBBBB", 9: "bBBTTTTTTBBb"}},
    "turtle": {"alt": {9: "..ss...ss....ss..ss...."}},
    "whale": {"alt": {0: "...........", 1: "....w.B.w..", 2: "...B.BBB.B.",
                      6: ".uUUUUUUUUUUUu........", 7: "uUUUEUUUUUUUUUu.....uu",
                      8: "uUUUUUUUUUUUUUUu..uUUu"},
              "swim": True, "bubbles": [(18, 3), (21, 10), (14, 14)]},
    "axolotl": {"alt": {0: ".GG................GG.", 1: "..gG..PPPPPPPPPP..Gg..",
                        3: ".GGgPPPPPPPPPPPPPPgGG.", 4: "G..gPEEPPPPPPPPEEPg..G",
                        6: ".Gg.PKKPPPMMPPPKKP.gG."},
                "bubbles": [(20, 2), (1, 9)]},
    "nautilus": {"alt": {10: "THTHH..........", 11: ".T.T.T........."},
                 "swim": True, "bubbles": [(12, 1), (14, 8)]},
}
BUBBLE = (170, 215, 255)


def load(path):
    pal, grid, in_grid = {}, [], False
    for line in open(path, encoding="utf-8").read().splitlines():
        if not in_grid:
            if not line.strip():
                in_grid = bool(pal); continue
            k, v = line.split("=", 1)
            pal[k.strip()] = tuple(int(x) for x in v.split(","))
        else:
            grid.append(line.rstrip())
    w = max(len(r) for r in grid)
    grid = [r.ljust(w, ".") for r in grid]
    if len(grid) % 2:
        grid.append("." * w)
    return pal, grid


def _lid(grid, x, y):
    """Colour to cover an eye pixel with when blinking: the first non-eye pixel above it."""
    for yy in range(y - 1, -1, -1):
        c = grid[yy][x]
        if c != "E":
            return c if c != "." else grid[y][x - 1] if x else "."
    return "."


def frames(name, pal, grid, n=FRAMES):
    """Yield (palette, grid) for each animation frame. The grid gets two spare rows
    so bobbing never changes its height; the last frame is the resting pose."""
    spec = ANIM.get(name, {})
    w = len(grid[0])
    pal = dict(pal); pal.setdefault("~", BUBBLE)
    for f in range(n):
        g = list(grid)
        if f < n - 1 and (f // 3) % 2:
            for r, s in spec.get("alt", {}).items():
                if r < len(g):
                    g[r] = s.ljust(w, ".")[:w]
        if f < n - 1 and f in (9, 10, 19):                      # blink
            g = ["".join(_lid(g, x, y) if c == "E" else c for x, c in enumerate(row))
                 for y, row in enumerate(g)]
        bob = 1 if spec.get("swim") and f < n - 1 and (f // 4) % 2 else 0
        g = ["." * w] * (1 + bob) + g + ["." * w] * (1 - bob)
        if f < n - 1:
            g = [list(r) for r in g]
            for x, y0 in spec.get("bubbles", []):
                y = (y0 - f) % len(g)
                if x < w and g[y][x] == ".":
                    g[y][x] = "~"
            g = ["".join(r) for r in g]
        yield pal, g


def render(pal, grid, indent=2):
    fg = lambda c: "\x1b[38;2;%d;%d;%dm" % pal[c]
    bg = lambda c: "\x1b[48;2;%d;%d;%dm" % pal[c]
    out = []
    for top, bot in zip(grid[0::2], grid[1::2]):
        s = []
        for t, b in zip(top, bot):
            if t != "." and b != ".": s.append(fg(t) + bg(b) + "▀\x1b[0m")
            elif t != ".":            s.append(fg(t) + "▀\x1b[0m")
            elif b != ".":            s.append(fg(b) + "▄\x1b[0m")
            else:                     s.append(" ")
        out.append(" " * indent + "".join(s))
    return out


def show(path, indent=2):
    name = os.path.splitext(os.path.basename(path))[0]
    pal, grid = load(path)
    seq = list(frames(name, pal, grid))
    if not (sys.stdout.isatty() and not os.environ.get("GREET_NO_ANIM")):
        print("\n".join(render(*seq[-1], indent))); return
    h = len(seq[0][1]) // 2
    sys.stdout.write("\x1b[?25l")
    try:
        for i, (p, g) in enumerate(seq):
            sys.stdout.write(("" if i == 0 else "\x1b[%dA" % h) +
                             "".join("\r" + l + "\x1b[K\n" for l in render(p, g, indent)))
            sys.stdout.flush()
            if i < len(seq) - 1:
                time.sleep(DELAY)
    except KeyboardInterrupt:
        sys.stdout.write("\x1b[%dA" % h + "".join("\r" + l + "\x1b[K\n" for l in render(*seq[-1], indent)))
    finally:
        sys.stdout.write("\x1b[?25h"); sys.stdout.flush()


if __name__ == "__main__":
    show(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2)
