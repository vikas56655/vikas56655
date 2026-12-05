"""Builds the profile title (title-light.svg / title-dark.svg) with the website's yellow marker.

Text is converted to outlines so it looks the same everywhere. Needs fontTools and, in dl/
(not committed): inter-800.ttf (Inter ExtraBold, SIL OFL, e.g. from fontsource) and
globe_twemoji.svg (Twemoji 1f30d, CC BY 4.0). Run: python build.py
After rebuilding, point the README links at the new commit SHA (raw URLs are cached)."""
import re, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
FONT = TTFont(HERE / "dl" / "inter-800.ttf")
UPM = FONT["head"].unitsPerEm
CMAP = FONT.getBestCmap(); GS = FONT.getGlyphSet(); HMTX = FONT["hmtx"]
GLOBE = (HERE / "dl" / "globe_twemoji.svg").read_text()
GLOBE_INNER = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", GLOBE.strip())

SIZE, TRACK = 44, -0.03          # px, letter-spacing in em (website: -.035em)
LINE = SIZE * 1.18

def run(text, x, y):
    """Outline paths for text starting at (x, baseline y). Returns (svg path d, end x)."""
    s = SIZE / UPM; d = []
    for ch in text:
        g = CMAP.get(ord(ch))
        if g is None: raise ValueError(ch)
        pen = SVGPathPen(GS)
        GS[g].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
        d.append(pen.getCommands())
        x += HMTX[g][0] * s + TRACK * SIZE
    return " ".join(d), x

def build(mode, layout="two"):
    global SIZE, LINE
    SIZE = 44 if layout == "two" else 29; LINE = SIZE * 1.18
    text = "#1f2328" if mode == "light" else "#e6edf3"
    yellow = "#ffe066"
    W = 780
    if layout == "two":
        lines = [[("Hello ", None), ("GLOBE", None), (", I’m ", None), ("Vikas", "mark"), (".", None)],
                 [("I turn data into ", None), ("decisions", "mark"), (".", None)]]
    else:
        lines = [[("Hello ", None), ("GLOBE", None), (", I’m Vikas. I turn data into ", None), ("decisions", "mark"), (".", None)]]
    parts, y = [], SIZE * 1.0
    for line in lines:
        x = 2
        for chunk, kind in line:
            if chunk == "GLOBE":
                gsz = SIZE * .86
                parts.append(f'<svg x="{x + 2:.1f}" y="{y - gsz * .86:.1f}" width="{gsz:.1f}" height="{gsz:.1f}" viewBox="0 0 36 36">{GLOBE_INNER}</svg>')
                x += gsz + 1
                continue
            d, x2 = run(chunk, x, y)
            if kind == "mark":
                # website: linear-gradient(transparent 52%, accent 52% 92%, transparent 92%) on the line box
                top, bot = y - SIZE * .40, y + SIZE * .14
                if mode == "light":
                    parts.append(f'<rect x="{x - 4:.1f}" y="{top:.1f}" width="{x2 - x + 6:.1f}" height="{bot - top:.1f}" fill="{yellow}"/>')
                    parts.append(f'<path fill="#111111" d="{d}"/>')
                else:
                    parts.append(f'<rect x="{x - 4:.1f}" y="{top:.1f}" width="{x2 - x + 6:.1f}" height="{bot - top:.1f}" fill="{yellow}" fill-opacity=".28"/>')
                    parts.append(f'<path fill="{yellow}" d="{d}"/>')
            else:
                parts.append(f'<path fill="{text}" d="{d}"/>')
            x = x2
        y += LINE
    H = round(y - LINE + SIZE * .3)
    title = "Hello world, I'm Vikas. I turn data into decisions."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">'
            f'<title>{title}</title>' + "".join(parts) + "</svg>\n")

if __name__ == "__main__":
    for mode in ("light", "dark"):
        (HERE / f"title-{mode}.svg").write_text(build(mode, "two"))
    print("ok")
