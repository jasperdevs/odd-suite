"""Makes public/assets/social.png, the picture that shows when someone shares a link: python social.py"""
import base64, json, os, re
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
read = lambda *p: open(os.path.join(ROOT, *p), encoding="utf-8").read()
onest = base64.b64encode(open(os.path.join(HERE, "..", "node_modules", "@fontsource-variable", "onest", "files", "onest-latin-wght-normal.woff2"), "rb").read()).decode()
apps = "odd-snap odd-converter odd-pdfs odd-clipboard odd-zip odd-uninstaller odd-voice odd-explorer odd-downloader odd-keys".split()
colors = json.loads(read("design", "tokens.json"))["apps"]
color = lambda n: next(c["color"] for name, c in colors.items() if name.lower() == n.replace("-", ""))
shape = lambda n: re.search(r'evenodd" d="([^"]+)"', read("logos", n + ".svg"))[1]
page = f"""<style>@font-face{{font-family:T;font-weight:100 900;src:url(data:font/woff2;base64,{onest})}}*{{box-sizing:border-box}}
body{{margin:0;width:1280px;height:640px;overflow:hidden;position:relative;background:#15161a;color:#fff;font:500 36px/1.35 T;text-align:center;letter-spacing:-.01em}}
.big{{position:absolute;width:560px;fill:#272930;transform:rotate(-14deg)}}.name{{position:relative;padding-top:112px}}.name svg{{height:176px;width:auto}}p{{position:relative;margin:14px 0 52px}}
.row{{position:relative;display:flex;justify-content:center;gap:20px}}.row svg{{width:92px;height:92px;fill:#fff}}</style>
<svg class=big style="right:-190px;top:-170px" viewBox="96 96 832 832"><path fill-rule=evenodd d="{shape('odd-suite')}"/></svg><svg class=big style="left:-200px;bottom:-190px" viewBox="96 96 832 832"><path fill-rule=evenodd d="{shape('odd-suite')}"/></svg>
<div class=name>{read("font", "wordmarks", "oddsuite.svg")}</div><p>Small free apps for Windows, Mac, and Linux</p>
<div class=row>{"".join(f'<svg viewBox="0 0 1024 1024" style="background:{color(a)};border-radius:21px;box-shadow:0 0 0 1.5px rgb(255 255 255/.25)"><path fill-rule=evenodd d="{shape(a)}"/></svg>' for a in apps)}</div>"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True); g = b.new_page(viewport=dict(width=1280, height=640))
    g.set_content(page); g.wait_for_timeout(300); g.screenshot(path=os.path.join(HERE, "..", "public", "assets", "social.png")); b.close()
