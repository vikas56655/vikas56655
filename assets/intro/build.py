"""Builds the profile intro line (intro-light.svg / intro-dark.svg): three coloured pills
with a map-pin icon. Edit ITEMS or PAL, then run: python assets/intro/build.py
After pushing, point the README links at the new commit SHA (raw URLs are cached)."""
from pathlib import Path
from PIL import ImageFont
FB=ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc",14,index=1)
H=34; GAP=8; PAD=14
PIN='''<g transform="translate({x} {y}) scale({s})"><path d="M12 22.6 5.1 9.8a7.9 7.9 0 1 1 13.8 0Z" fill="#D24656" stroke="#000" stroke-width="1.7" stroke-linejoin="round"/><circle cx="12" cy="8.3" r="3.3" fill="#fff" stroke="#000" stroke-width="1.5"/></g>'''
ITEMS=[("role","Data Scientist & ML Engineer",True),("uni","MSc Data Science at TU Dortmund University",False),("loc","Düsseldorf, Germany",False)]
# palettes: key -> mode -> (bg, border, text)
PAL={  # mode -> pill -> (background, border, text): lavender, mint, peach
 "light":{"role":("#EDE9FE","#D4CCFB","#4C1D95"),"uni":("#DCF5EC","#AEE5CF","#065F46"),"loc":("#FFEDD5","#FBD3A5","#9A3412")},
 "dark":{"role":("#2E2156","#4B3889","#DDD3FF"),"uni":("#123A2E","#1F5E49","#A7F0D2"),"loc":("#3D2410","#6A3F1C","#FFD3A8")},
}
def esc(s): return s.replace("&","&amp;")
def svg(mode):
    x=0; parts=[]
    for key,label,bold in ITEMS:
        bg,bd,tc=PAL[mode][key]
        tw=FB.getlength(label)*1.06
        icon=22 if key=="loc" else 0
        w=round(PAD+icon+tw+PAD)
        parts.append(f'<rect x="{x+.5}" y=".5" width="{w-1}" height="{H-1}" rx="{(H-1)/2}" fill="{bg}" stroke="{bd}"/>')
        if key=="loc": parts.append(PIN.format(x=x+PAD-4,y=H/2-11.5,s=.95))
        parts.append(f'<text x="{x+PAD+icon}" y="{H/2+5}" fill="{tc}" font-weight="{700 if bold else 600}">{esc(label)}</text>')
        x+=w+GAP
    w=x-GAP
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" role="img" '
            f'font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="14">'
            f'<title>Data Scientist &amp; ML Engineer · MSc Data Science at TU Dortmund University · Düsseldorf, Germany</title>'+"".join(parts)+"</svg>\n")

if __name__ == "__main__":
    here = Path(__file__).parent
    for mode in ("light", "dark"):
        (here / f"intro-{mode}.svg").write_text(svg(mode))
    print("ok")
