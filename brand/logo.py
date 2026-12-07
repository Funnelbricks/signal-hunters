"""Signal Hunter logo, rebuilt as a monoline vector from the client's reference (Projecten/Signal Hunters/Logo/signal-hunter-origineel.png).
Each glyph is a stroke path on a cap-height-100 grid; round caps/joins like the original. Run: python brand/logo.py"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLUE = "#0237b1"  # sampled from the reference background
STROKE = 10
C = 15  # chamfer
G = {  # glyph: (width, path)
    "S": (72, f"M72 0H{C}L0 {C}V36L{C} 51H58L72 65V86L58 100H0"),
    "I": (64, "M0 0H64M32 0V100M0 100H64"),
    "G": (62, f"M62 0H{C}L0 {C}V85L{C} 100H47L62 85V52H32"),
    "N": (58, "M0 100V0L58 100V0"),
    "A": (64, "M0 100V16L16 0H48L64 16V100M0 50H64"),
    "L": (58, "M0 0V100H58"),
    "H": (62, "M0 0V100M62 0V100M0 55H62"),
    "U": (60, "M0 0V84L16 100H44L60 84V0"),
    "T": (62, "M0 0H62M31 0V100"),
    "E": (64, "M64 0H0V100H64M0 44H48"),
    "R": (64, "M0 100V0H48L64 16V40L48 56H0M24 56L64 100"),
}
LINE_W = 510  # both lines are justified to the same width, as in the reference
LEAD = 126  # baseline-to-baseline


def line(word, y, width=LINE_W):
    ws = [G[ch][0] for ch in word]
    gap = (width - sum(ws)) / (len(word) - 1)
    x, out = 0.0, []
    for ch, w in zip(word, ws):
        out.append(f'<path transform="translate({x:.1f} {y})" d="{G[ch][1]}"/>')
        x += w + gap
    return "".join(out)


def svg(body, w, h, extra=""):
    p = STROKE / 2 + 1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-p} {-p} {w + 2 * p} {h + 2 * p}"{extra}>'
            f'<g fill="none" stroke="currentColor" stroke-width="{STROKE}" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')


STACK = svg(line("SIGNAL", 0) + line("HUNTER", LEAD), LINE_W, LEAD + 100)
ONELINE = svg(line("SIGNAL", 0, 384 + 5 * 24) + f'<g transform="translate({384 + 5 * 24 + 56} 0)">{line("HUNTER", 0, 372 + 5 * 24)}</g>', 384 + 5 * 24 + 56 + 372 + 5 * 24, 100)
ICON = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><rect width="256" height="256" fill="{BLUE}"/>'
        f'<g transform="translate(58 78) scale(1)" fill="none" stroke="#fff" stroke-width="{STROKE * 1.5}" stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="{G["S"][1]}"/><path transform="translate(80 0)" d="{G["H"][1]}"/></g></svg>')

if __name__ == "__main__":
    img = ROOT / "img"
    (img / "logo.svg").write_text(STACK, encoding="utf-8")
    (img / "logo-line.svg").write_text(ONELINE, encoding="utf-8")
    (img / "mark.svg").write_text(ICON, encoding="utf-8")
    vault = pathlib.Path(r"C:/Users/Gebruiker/OneDrive - Q4S/Documenten/Opdrachten/Funnelbricks/Projecten/Signal Hunters/Logo")
    if vault.exists():
        (vault / "signal-hunter-logo.svg").write_text(STACK.replace("currentColor", "#ffffff").replace("<g ", f'<rect x="-50" y="-50" width="700" height="400" fill="{BLUE}"/><g ', 1), encoding="utf-8")
        (vault / "signal-hunter-logo-blauw.svg").write_text(STACK.replace("currentColor", BLUE), encoding="utf-8")
        (vault / "signal-hunter-logo-wit.svg").write_text(STACK.replace("currentColor", "#ffffff"), encoding="utf-8")
        (vault / "signal-hunter-icoon.svg").write_text(ICON, encoding="utf-8")
    print("logo written")
