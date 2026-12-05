"""Build the Tech stack pill images and the Website/LinkedIn buttons (light + dark) for the profile README.

Edit STACK below, then run:  python assets/stack/build.py
Icons and brand colours come from Simple Icons (CC0), cached in icons.json.
After pushing new images, point the README image links at the new commit
(raw.githubusercontent.com/vikas56655/vikas56655/<commit>/assets/stack/...):
links to "main" can show a stale cached image for a long time.
To add an icon, copy its "hex" and "path" from https://simpleicons.org into icons.json.
"""
import json
from pathlib import Path
from PIL import ImageFont  # only used to measure text width

HERE = Path(__file__).parent
ICONS = json.loads((HERE / "icons.json").read_text())

# (file name, [(label, simple-icons slug, or None plus a dot colour)])
STACK = [
    ("languages", [("Python", "python"), ("SQL", None, "336791"), ("R", "r"), ("Java", None, "ED8B00"), ("C++", "cplusplus"),
                   ("Stan", None, "B2001D")]),
    ("data-science", [("Jupyter", "jupyter"), ("pandas", "pandas"), ("NumPy", "numpy"), ("scikit-learn", "scikitlearn"),
                      ("XGBoost", None, "189FDD"), ("lifelines (survival analysis)", None, "5B8DEF"), ("Apache Spark", "apachespark"),
                      ("CmdStanPy · ArviZ (Bayesian)", None, "B2001D")]),
    ("deep-learning", [("TensorFlow", "tensorflow"), ("Keras", "keras"), ("PyTorch", "pytorch"), ("OpenCV", "opencv"),
                       ("Ultralytics YOLOv8", "ultralytics")]),
    ("agentic-ai", [("LangChain", "langchain"), ("LangGraph", "langgraph"), ("Gradio", "gradio"), ("Hugging Face", "huggingface")]),
    ("dashboards", [("Power BI", None, "F2C811"), ("Tableau", None, "E97627"), ("Streamlit", "streamlit"), ("Plotly", "plotly"),
                    ("Matplotlib", None, "11557C"), ("Seaborn", None, "4C72B0")]),
    ("data-engineering", [("SQL Server", None, "CC2927"), ("BigQuery", "googlebigquery"), ("DuckDB", "duckdb")]),
    ("web-devops", [("Bootstrap", "bootstrap"), ("Vite", "vite"), ("Next.js", "nextdotjs"), ("FastAPI", "fastapi"),
                    ("GitHub Actions", "githubactions"), ("Docker", "docker")]),
]

THEMES = {"light": dict(bg="#ffffff", border="#d0d7de", text="#1f2328", ring="#d0d7de"),
          "dark": dict(bg="#151b23", border="#3d444d", text="#e6edf3", ring="#6e7681")}
FONT = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 13, index=1)
MAXW, H, GAP, CIRC = 780, 32, 8, 24

def lum(h):
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    r, g, b = (f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
    return .2126 * r + .7152 * g + .0722 * b

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")

def svg(items, mode):
    th = THEMES[mode]; x = y = 0; parts = []
    for it in items:
        brand = ICONS[it[1]]["hex"] if it[1] else it[2]
        w = round(4 + CIRC + 8 + FONT.getlength(it[0]) * 1.06 + 14)   # 6% slack for other system fonts
        if x and x + w > MAXW: x, y = 0, y + H + GAP
        cx, cy = x + 4 + CIRC / 2, y + H / 2
        fg = "#000000" if lum(brand) > .5 else "#ffffff"
        ring = f' stroke="{th["ring"]}"' if mode == "dark" and lum(brand) < .02 else ""
        p = [f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{H - 1}" rx="{(H - 1) / 2}" fill="{th["bg"]}" stroke="{th["border"]}"/>',
             f'<circle cx="{cx}" cy="{cy}" r="{CIRC / 2 - .5}" fill="#{brand}"{ring}/>']
        if it[1]:
            p.append(f'<path transform="translate({cx - 6.5} {cy - 6.5}) scale({13 / 24})" fill="{fg}" d="{ICONS[it[1]]["path"]}"/>')
        else:
            p.append(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{fg}"/>')
        p.append(f'<text x="{x + 4 + CIRC + 8}" y="{cy + 4.5}" fill="{th["text"]}">{esc(it[0])}</text>')
        parts.append("".join(p)); x += w + GAP
    hgt = y + H
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{MAXW}" height="{hgt}" viewBox="0 0 {MAXW} {hgt}" role="img" '
            f'font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="13" font-weight="500">'
            f'<title>{esc(", ".join(i[0] for i in items))}</title>' + "".join(parts) + "</svg>\n")

# Profile link buttons: same pill style, slightly larger. (file name, label, circle colour, white icon markup in a 24x24 box)
BUTTONS = [
    ("website", "Website", "1C2B4A",
     '<g fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9.5"/>'
     '<path d="M2.5 12h19M12 2.5c2.6 2.8 3.9 6 3.9 9.5S14.6 18.7 12 21.5M12 2.5C9.4 5.3 8.1 8.5 8.1 12s1.3 6.7 3.9 9.5"/></g>'),
    ("linkedin", "LinkedIn", "0A66C2",
     '<path fill="#fff" d="M6.6 9.6h2.6V18H6.6zM7.9 5.4a1.5 1.5 0 1 1 0 3 1.5 1.5 0 0 1 0-3zM11 9.6h2.5v1.2c.4-.7 1.3-1.4 2.7-1.4 '
     '2.8 0 3.3 1.8 3.3 4.2V18h-2.6v-3.8c0-.9 0-2.1-1.3-2.1s-1.5 1-1.5 2V18H11z"/>'),    ("huggingface", "Hugging Face", ICONS["huggingface"]["hex"],
     f'<path fill="#000" d="{ICONS["huggingface"]["path"]}"/>'),
]
BFONT = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 14, index=1)

def button(label, colour, icon, mode):
    th = THEMES[mode]; h, c = 36, 28
    w = round(4 + c + 10 + BFONT.getlength(label) * 1.06 + 16)
    cx, cy, s = 4 + c / 2, h / 2, 15
    ring = f' stroke="{th["ring"]}"' if mode == "dark" and lum(colour) < .03 else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="14" font-weight="600">'
            f'<title>{esc(label)}</title>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{(h - 1) / 2}" fill="{th["bg"]}" stroke="{th["border"]}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{c / 2 - .5}" fill="#{colour}"{ring}/>'
            f'<g transform="translate({cx - s / 2} {cy - s / 2}) scale({s / 24})">{icon}</g>'
            f'<text x="{4 + c + 10}" y="{cy + 5}" fill="{th["text"]}">{esc(label)}</text></svg>\n')

# Spoken languages: code circle, name and a 6-step level meter (CEFR A1..C2; native = full).
SPOKEN = [("EN", "English", 6), ("DE", "German", 3), ("HI", "Hindi", 6), ("BN", "Bengali", 6)]
SPOKEN_ALT = "English (C2, fluent), German (B1, intermediate), Hindi (native), Bengali (native)"

def spoken(mode):
    th = THEMES[mode]; off = "#d0d7de" if mode == "light" else "#3d444d"; x = 0; parts = []
    ring = f' stroke="{th["ring"]}"' if mode == "dark" else ""
    for code, name, level in SPOKEN:
        nw = FONT.getlength(name) * 1.06; w = round(4 + CIRC + 8 + nw + 10 + 6 * 7 + 12)
        p = [f'<rect x="{x + .5}" y=".5" width="{w - 1}" height="{H - 1}" rx="{(H - 1) / 2}" fill="{th["bg"]}" stroke="{th["border"]}"/>',
             f'<circle cx="{x + 4 + CIRC / 2}" cy="{H / 2}" r="{CIRC / 2 - .5}" fill="#1C2B4A"{ring}/>',
             f'<text x="{x + 4 + CIRC / 2}" y="{H / 2 + 3.5}" text-anchor="middle" fill="#fff" font-size="9.5" font-weight="700">{code}</text>',
             f'<text x="{x + 4 + CIRC + 8}" y="{H / 2 + 4.5}" fill="{th["text"]}">{esc(name)}</text>']
        dx = x + 4 + CIRC + 8 + nw + 10
        p += [f'<rect x="{dx + i * 7:.1f}" y="{H / 2 - 4}" width="5" height="8" rx="1.5" fill="{"#ffe066" if i < level else off}"/>' for i in range(6)]
        parts.append("".join(p)); x += w + GAP
    w = x - GAP
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" role="img" '
            f'font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="13" font-weight="500">'
            f'<title>{esc(SPOKEN_ALT)}</title>' + "".join(parts) + "</svg>\n")

if __name__ == "__main__":
    for name, items in STACK:
        for mode in THEMES:
            (HERE / f"{name}-{mode}.svg").write_text(svg(items, mode))
    for name, label, colour, icon in BUTTONS:
        for mode in THEMES:
            (HERE / f"{name}-{mode}.svg").write_text(button(label, colour, icon, mode))
    for mode in THEMES:
        (HERE / f"spoken-languages-{mode}.svg").write_text(spoken(mode))
    print("built", (len(STACK) + len(BUTTONS)) * 2, "images")
