#!/usr/bin/env python3
"""Render a .px pixel-art file (palette + letter grid) with 24-bit half blocks,
the same technique as wsl_greeter's Pip & Nemo.  Usage: render_px.py FILE [indent]"""
import sys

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
    return "\n".join(out)

if __name__ == "__main__":
    pal, grid = load(sys.argv[1])
    print(render(pal, grid, int(sys.argv[2]) if len(sys.argv) > 2 else 2))
