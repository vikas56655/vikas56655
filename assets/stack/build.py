"""Build the Tech stack pill images (light + dark) for the profile README.

Edit STACK below, then run:  python assets/stack/build.py
Icons and brand colours come from Simple Icons (CC0), cached in icons.json.
To add an icon, copy its "hex" and "path" from https://simpleicons.org into icons.json.
"""
import json
from pathlib import Path
from PIL import ImageFont  # only used to measure text width

HERE = Path(__file__).parent
ICONS = json.loads((HERE / "icons.json").read_text())

# (file name, [(label, simple-icons slug, or None plus a dot colour)])
STACK = [
    ("languages", [("Python", "python"), ("SQL", None, "336791"), ("R", "r"), ("C++", "cplusplus"), ("C", "c"),
                   ("JavaScript", "javascript"), ("HTML5", "html5"), ("CSS3", "css"), ("PHP", "php"), ("Stan", None, "B2001D")]),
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

if __name__ == "__main__":
    for name, items in STACK:
        for mode in THEMES:
            (HERE / f"{name}-{mode}.svg").write_text(svg(items, mode))
    print("built", len(STACK) * 2, "images")
