"""Signal Hunter logo, traced from the client's final file (Projecten/Signal Hunters/Logo/signal-hunter-logo-definitief.png).
Writes img/logo.svg (stacked, fills currentColor), img/logo-line.svg (one line), img/mark.svg (favicon) and
js/wordmark.js (dot grid for the footer, sampled from the same bitmap). Run: uv run --with pillow --with potracer python brand/logo.py"""
import json, pathlib
import numpy as np
import potrace
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(r"C:/Users/Gebruiker/OneDrive - Q4S/Documenten/Opdrachten/Funnelbricks/Projecten/Signal Hunters/Logo/signal-hunter-logo-definitief.png")
BLUE = "#0237b1"
LINES = [(84, 400), (470, 764)]  # pixel rows of SIGNAL and HUNTER in the source

ink = np.array(Image.open(SRC).convert("L")) > 150  # white letters


def trace(mask):
    """Potrace a boolean mask into one SVG path d-string, corners kept sharp (alphamax 0)."""
    paths = potrace.Bitmap(~mask).trace(  # potracer treats False as ink
       turdsize=20, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY, alphamax=0.0, opticurve=False)
    d = []
    for curve in paths:
        sx, sy = curve.start_point.x, curve.start_point.y
        d.append(f"M{sx:.1f} {sy:.1f}")
        for seg in curve.segments:
            if seg.is_corner:
                d.append(f"L{seg.c.x:.1f} {seg.c.y:.1f}L{seg.end_point.x:.1f} {seg.end_point.y:.1f}")
            else:
                d.append(f"C{seg.c1.x:.1f} {seg.c1.y:.1f} {seg.c2.x:.1f} {seg.c2.y:.1f} {seg.end_point.x:.1f} {seg.end_point.y:.1f}")
        d.append("Z")
    return "".join(d)


def crop(m):
    ys, xs = np.nonzero(m)
    return m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


stack = crop(ink)
SH, SW = stack.shape
STACK = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {SH}"><path fill="currentColor" fill-rule="evenodd" d="{trace(stack)}"/></svg>'

# one line: SIGNAL + gap + HUNTER
rows = [crop(ink[a:b]) for a, b in LINES]
LH = max(r.shape[0] for r in rows)
GAP = int(LH * 0.42)
LW = rows[0].shape[1] + GAP + rows[1].shape[1]
line = np.zeros((LH, LW), bool)
line[LH - rows[0].shape[0]:, :rows[0].shape[1]] = rows[0]
line[LH - rows[1].shape[0]:, rows[0].shape[1] + GAP:] = rows[1]
LINE = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LW} {LH}"><path fill="currentColor" fill-rule="evenodd" d="{trace(line)}"/></svg>'

# favicon: the S on blue
sig = crop(ink[LINES[0][0]:LINES[0][1]])
empty = np.nonzero(~sig.any(0))[0]
s_mask = crop(sig[:, :empty[0]])
sh, sw = s_mask.shape
pad = int(sh * 0.22)
side = sh + 2 * pad
ox = -(side - sw) / 2
MARK = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{ox:.0f} {-pad} {side} {side}">'
        f'<rect x="{ox:.0f}" y="{-pad}" width="{side}" height="{side}" fill="{BLUE}"/><path fill="#fff" d="{trace(s_mask)}"/></svg>')

# footer dot grids: ink coverage per cell, 2 cells padding. 'line' for wide screens, 'stack' (2 lines) for phones.
def dot_grid(mask, cols):
    h, w = mask.shape
    cell = w / (cols - 4)
    rows = int(np.ceil(h / cell)) + 4
    pad = int(2 * cell)
    canvas = np.zeros((int(rows * cell) + 2, int(cols * cell) + 2), bool)
    canvas[pad:pad + h, pad:pad + w] = mask
    cov = []
    for r in range(rows):
        for c in range(cols):
            blk = canvas[int(r * cell):int((r + 1) * cell), int(c * cell):int((c + 1) * cell)]
            cov.append(min(9, int(blk.mean() * 10)) if blk.size else 0)
    assert len(cov) == cols * rows and max(cov) == 9 and sum(v >= 4 for v in cov) > 300
    return dict(cols=cols, rows=rows, cov="".join(map(str, cov)))


GRIDS = dict(line=dot_grid(line, 160), stack=dot_grid(stack, 72))

if __name__ == "__main__":
    img = ROOT / "img"
    (img / "logo.svg").write_text(STACK, encoding="utf-8")
    (img / "logo-line.svg").write_text(LINE, encoding="utf-8")
    (img / "mark.svg").write_text(MARK, encoding="utf-8")
    (ROOT / "js" / "wordmark.js").write_text("window.WORDMARK=" + json.dumps(GRIDS) + ";", encoding="utf-8")
    vault = SRC.parent
    (vault / "signal-hunter-logo-wit.svg").write_text(STACK.replace("currentColor", "#ffffff"), encoding="utf-8")
    (vault / "signal-hunter-logo-blauw.svg").write_text(STACK.replace("currentColor", BLUE), encoding="utf-8")
    (vault / "signal-hunter-logo-1-regel.svg").write_text(LINE.replace("currentColor", BLUE), encoding="utf-8")
    (vault / "signal-hunter-icoon.svg").write_text(MARK, encoding="utf-8")
    for stale in ("logo-vergelijking.png", "signal-hunter-origineel.png", "signal-hunter-logo.svg"):
        (vault / stale).unlink(missing_ok=True)
    print("logo", SW, SH, "line", LW, LH, "grids", {k: (g["cols"], g["rows"]) for k, g in GRIDS.items()}, "stack", len(STACK) // 1024, "KB")
