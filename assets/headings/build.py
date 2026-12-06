"""Builds the section heading images (<slug>-light.svg / <slug>-dark.svg) with a full yellow
marker, matching the title. Needs fontTools and Inter ExtraBold at assets/title/dl/inter-800.ttf
(not committed). Run: python assets/headings/build.py
After pushing, point the README links at the new commit SHA (raw URLs are cached)."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE=Path(__file__).parent
DL=HERE.parent/"title"/"dl"  # inter-800.ttf, not committed (see assets/title/build.py)
F=TTFont(DL/"inter-800.ttf"); UPM=F["head"].unitsPerEm; CMAP=F.getBestCmap(); GS=F.getGlyphSet(); HM=F["hmtx"]
SIZE=23; TRACK=-.02
def run(text,x,y):
    s=SIZE/UPM; d=[]
    for ch in text:
        g=CMAP[ord(ch)]; pen=SVGPathPen(GS); GS[g].draw(TransformPen(pen,(s,0,0,-s,x,y))); d.append(pen.getCommands())
        x+=HM[g][0]*s+TRACK*SIZE
    return " ".join(d),x
def heading(text,mode):
    y=SIZE*1.05; x0=4
    d,x1=run(text,x0,y)
    top,bot=y-SIZE*.42,y+SIZE*.16
    W=round(x1+8); H=round(y+SIZE*.35)
    if mode=="light": mark=f'<rect x="0" y="{top:.1f}" width="{x1+4:.1f}" height="{bot-top:.1f}" fill="#ffe066"/>'; fill="#111111"
    else: mark=f'<rect x="0" y="{top:.1f}" width="{x1+4:.1f}" height="{bot-top:.1f}" fill="#ffe066" fill-opacity=".28"/>'; fill="#ffe066"
    t=text.replace("&","&amp;")
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"><title>{t}</title>{mark}<path fill="{fill}" d="{d}"/></svg>\n'

HEADINGS = ["Featured work", "Publications", "Tech stack", "Languages I speak"]

if __name__ == "__main__":
    for name in HEADINGS:
        for mode in ("light", "dark"):
            (HERE / f"{name.replace(' ', '-').lower()}-{mode}.svg").write_text(heading(name, mode))
    print("ok")
