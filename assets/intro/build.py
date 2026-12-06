"""Builds the profile intro line (intro-light.svg / intro-dark.svg): three coloured soft-cornered buttons
each with a flat icon (neural network, graduation cap, map pin). Edit ITEMS or PAL, then run: python assets/intro/build.py
After pushing, point the README links at the new commit SHA (raw URLs are cached)."""
from pathlib import Path
from PIL import ImageFont
FB=ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc",14,index=1)
H=34; GAP=8; PAD=14; RX=7  # corner radius: 7 = soft rectangle, 16.5 = pill
K='stroke="#000" stroke-width="1.5" stroke-linejoin="round"'
ICONS={
 "loc":'<path d="M12 22.6 5.1 9.8a7.9 7.9 0 1 1 13.8 0Z" fill="#D24656" stroke="#000" stroke-width="1.7" stroke-linejoin="round"/><circle cx="12" cy="8.3" r="3.3" fill="#fff" stroke="#000" stroke-width="1.5"/>',
 "uni":(f'<path d="M6.3 11v4.8c0 1.8 2.6 3.3 5.7 3.3s5.7-1.5 5.7-3.3V11" fill="#1F9D6B" {K}/>'
        f'<path d="M12 4.3 1.6 9.2 12 14.1l10.4-4.9Z" fill="#34C98E" {K}/>'
        '<path d="M20.6 10v5.2" stroke="#000" stroke-width="1.5" stroke-linecap="round"/>'
        f'<circle cx="20.6" cy="16.5" r="1.5" fill="#FFD21E" stroke="#000" stroke-width="1.2"/>'),
 "role_chart":(f'<rect x="3" y="12.5" width="4.6" height="8" rx="1" fill="#A78BFA" {K}/>'
        f'<rect x="9.7" y="8.5" width="4.6" height="12" rx="1" fill="#8B5CF6" {K}/>'
        f'<rect x="16.4" y="4" width="4.6" height="16.5" rx="1" fill="#6D28D9" {K}/>'
        '<path d="M1.8 21.6h20.4" stroke="#000" stroke-width="1.6" stroke-linecap="round"/>'),
 "role_net":('<g stroke="#000" stroke-width="1.2"><path d="M4.5 6.5 12 4M4.5 6.5 12 12M4.5 6.5 12 20M4.5 17.5 12 4M4.5 17.5 12 12M4.5 17.5 12 20M12 4l7.5 8M12 12h7.5M12 20l7.5-8"/></g>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="2.7" fill="{c}" stroke="#000" stroke-width="1.4"/>' for x,y,c in
                  [(4.5,6.5,"#A78BFA"),(4.5,17.5,"#A78BFA"),(12,4,"#8B5CF6"),(12,12,"#8B5CF6"),(12,20,"#8B5CF6"),(19.5,12,"#FFD21E")])),
}
ITEMS=[("role","Data Scientist & ML Engineer",True),("uni","MSc Data Science at TU Dortmund University",False),("loc","Düsseldorf, Germany",False)]
# palettes: key -> mode -> (bg, border, text)
PAL={  # mode -> pill -> (background, border, text): lavender, mint, peach
 "light":{"role":("#EDE9FE","#D4CCFB","#4C1D95"),"uni":("#DCF5EC","#AEE5CF","#065F46"),"loc":("#FFEDD5","#FBD3A5","#9A3412")},
 "dark":{"role":("#2E2156","#4B3889","#DDD3FF"),"uni":("#123A2E","#1F5E49","#A7F0D2"),"loc":("#3D2410","#6A3F1C","#FFD3A8")},
}
def esc(s): return s.replace("&","&amp;")
def svg(mode, role_icon='role_net'):
    x=0; parts=[]
    for key,label,bold in ITEMS:
        bg,bd,tc=PAL[mode][key]
        tw=FB.getlength(label)*1.06
        icon=24
        w=round(PAD+icon+tw+PAD)
        parts.append(f'<rect x="{x+.5}" y=".5" width="{w-1}" height="{H-1}" rx="{RX}" fill="{bg}" stroke="{bd}"/>')
        ic=ICONS[role_icon if key=="role" else key]
        parts.append(f'<g transform="translate({x+PAD-4} {H/2-11.4}) scale(.95)">{ic}</g>')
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
