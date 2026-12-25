"""Makes img/names.webp and img/letters.webp for README.md. Needs playwright and Edge."""
import base64, json, os
from io import BytesIO
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "..", "design", "tokens.json"), encoding="utf-8"))
APPS = {n: c for n, c in T["apps"].items() if n not in T["resting"]}
font = base64.b64encode(open(os.path.join(HERE, "Oddface-Regular.woff2"), "rb").read()).decode()
CSS = f"""<style>@font-face{{font-family:O;src:url(data:font/woff2;base64,{font})}}
*{{box-sizing:border-box}}body{{margin:0;background:#fff;color:#fff;font:64px/1.2 O}}
.names{{display:grid;grid-template-columns:1fr 1fr}}.names p{{margin:0;padding:26px 56px}}.names p:last-child:nth-child(odd){{grid-column:1/-1}}.names p:last-child:nth-child(odd) svg{{margin:auto}}.names svg{{height:104px;width:auto;overflow:visible;display:block}}
.letters{{background:#15161a;padding:52px 72px 60px}}.letters b{{display:block;font:400 168px/1.05 O;margin-bottom:22px}}.letters div{{letter-spacing:.02em}}.letters small{{font:30px/1.5 O;color:#dfe2ea;display:block;margin-top:22px}}</style>"""
marks = "".join(f"<p style='background:{c['color']}'>" + open(os.path.join(HERE, "wordmarks", n.lower() + ".svg"), encoding="utf-8").read() + "</p>" for n, c in APPS.items())
SHEETS = dict(names=f"<div class=names>{marks}</div>", letters="<div class=letters><b>Oddface</b><div>ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 !?&amp;@#%$€£ →✓</div><small>Příliš žluťoučký kůň. Größe, garçon, señor, Łódź, Việt Nam.</small></div>")
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True); g = b.new_page(viewport=dict(width=1640, height=400))
    os.makedirs(os.path.join(HERE, "img"), exist_ok=True)
    for name, body in SHEETS.items():
        g.set_content(CSS + body); g.wait_for_timeout(200)
        Image.open(BytesIO(g.screenshot(full_page=True))).convert("RGB").save(os.path.join(HERE, "img", name + ".webp"), quality=90, method=6)
    b.close()
