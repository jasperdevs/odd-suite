"""Makes the pictures that show right and wrong: python examples.py. Needs playwright, Edge and Pillow."""
import base64, io, json, os, re
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
T = json.load(open(os.path.join(HERE, "tokens.json"), encoding="utf-8"))
data = lambda *p: base64.b64encode(open(os.path.join(ROOT, *p), "rb").read()).decode()
shape = lambda name: re.search(r'evenodd" d="([^"]+)"', open(os.path.join(ROOT, "logos", name + ".svg"), encoding="utf-8").read())[1]
burst = lambda name, more="": f'<svg class="burst" viewBox="96 96 832 832" {more}><path fill-rule="evenodd" d="{shape(name)}"/></svg>'

CSS = f"""@font-face{{font-family:Oddface;src:url(data:font/woff2;base64,{data("font", "Oddface-Regular.woff2")})}}
@font-face{{font-family:Onest;font-weight:100 900;src:url(data:font/woff2;base64,{data("site", "node_modules", "@fontsource-variable", "onest", "files", "onest-latin-wght-normal.woff2")})}}
*{{box-sizing:border-box;margin:0}}body{{background:#fff;color:#14171a;font:400 17px/1.5 Onest}}
#all{{display:grid;gap:28px 24px;padding:28px;width:max-content}}figure{{width:var(--w)}}figcaption{{display:flex;gap:9px;margin-top:12px;font-weight:550;line-height:1.35}}figcaption::before{{content:"";flex:none;width:12px;height:12px;margin-top:6px;border-radius:50%;background:#1d8a4b}}
.no figcaption::before{{background:#d3271c}}.on{{position:relative;overflow:hidden;border-radius:14px;height:var(--h);background:var(--solid)}}
.on>.burst{{position:absolute;width:88%;right:-26%;top:-34%;rotate:-14deg;fill:var(--light)}}
.win{{position:absolute;display:flex;overflow:hidden;box-shadow:0 18px 44px rgb(0 0 0/.38);font:400 13px/1.3 "Segoe UI Variable Text","Segoe UI",sans-serif}}
.mac{{border-radius:16px;outline:1px solid rgb(255 255 255/.13);outline-offset:-1px;color:#f5f5f5;font-family:Inter,"Segoe UI",sans-serif}}.mac .side{{border-radius:16px 0 0 16px}}.mac .page{{border-radius:0 16px 16px 0}}.windows{{border-radius:8px}}.windows .side{{border-radius:8px 0 0 8px}}.windows .page{{border-radius:0 8px 8px 0}}
.side{{width:31%;padding:14px 10px;display:grid;gap:5px;align-content:start}}.side b,.side span{{display:block;padding:6px 9px;border-radius:8px;white-space:nowrap}}.page{{flex:1;padding:16px;display:grid;gap:9px;align-content:start;min-width:0}}
.lights{{display:flex;gap:7px;padding:2px 4px 12px}}.lights i{{width:11px;height:11px;border-radius:50%}}.page h4{{font-size:15px}}.row{{height:30px;border-radius:8px;padding:6px 10px;white-space:nowrap;overflow:hidden}}
.doc{{flex:1;height:154px;border-radius:6px;background:#fff;color:#1a1a1a;padding:14px 16px;font-size:11px}}.doc strong{{display:block;font-size:15px;margin-bottom:6px}}.doc i{{display:block;height:5px;margin-top:8px;border-radius:3px;background:#dcdfe4}}
.chosen{{background:#0a7aff;color:#fff}}.buttons{{position:absolute;right:14px;top:9px;letter-spacing:9px;font-size:12px}}.pointer{{position:absolute;width:34px;filter:drop-shadow(0 2px 3px rgb(0 0 0/.4))}}
.big{{font:400 50px/1.08 Oddface}}"""


def window(system="mac", dark=True, side="grey", page="solid", place="left:13%;top:14%;width:74%;height:74%", doc=True):
    """A window with a sidebar and a page. Pictures have a grey sidebar. Glass blurs what lies behind the window, as the system does it."""
    c = T["app"][system]["dark" if dark else "light"]
    glass = {"grey": "background:#26272b", "glass": "background:rgb(38 39 42/.52);backdrop-filter:blur(26px) saturate(1.5)", "tint": "background:#942c02", "mica": "background:rgb(243 243 243/.62);backdrop-filter:blur(26px) saturate(1.5)"}
    solid = lambda k: f"background:{c[k][:7]}"
    top = '<div class="lights">' + "".join(f'<i style="background:{x}"></i>' for x in ("#ff5f57", "#febc2e", "#28c840")) + "</div>" if system == "mac" else '<div style="padding:0 9px 12px">OddConverter</div>'
    rows = "".join(f'<div class="row" style="background:{"rgb(255 255 255/.08)" if dark else "#fff"}">{t}</div>' for t in ("Beach.jpg", "Mountains.jpg", "Tickets.pdf", "Read me.txt"))
    inside = '<div class="doc"><strong>Rental agreement</strong>For the flat at 14 Harbour Street.<i style="width:92%"></i><i></i><i style="width:80%"></i><i style="width:95%"></i><i style="width:52%"></i></div>' if doc else rows
    chosen = "chosen" if system == "mac" else ""
    return (f'<div class="win {system}" style="{place};color:{"#f5f5f5" if dark else "#1a1a1a"}"><div class="side" style="{glass.get(side) or solid("sidebar" if "sidebar" in c else "page")}">{top}<b class="{chosen}" style="{"" if chosen else "background:rgb(128 128 128/.16)"}">Rental.pdf</b><span>Invoices.pdf</span><span>Tickets.pdf</span></div>'
            f'<div class="page" style="{glass.get(page) or solid("page")}"><h4>Rental.pdf</h4>{inside}</div>{"<div class=buttons>&#8211;&#9633;&#10005;</div>" if system == "windows" else ""}</div>')


def ground(app, inside, burst_too=True, more=""):
    c = T["apps"][app]
    return f'<div class="on" style="--solid:{c["solid"]};--light:{c["light"]};{more}">{burst("odd-" + app[3:].lower()) if burst_too else ""}{inside}</div>'


POINTER = '<svg class="pointer" style="left:62%;top:56%" viewBox="0 0 24 32"><path d="M2 2v24l6-5 4 9 5-2-4-9h8z" fill="#000" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>'
WALL = "background:linear-gradient(125deg,#2b6fd6,#7a4bd0 45%,#e0588a 75%,#ffb057)"


def figure(what, words, right=False): return f'<figure class="{"" if right else "no"}">{what}<figcaption>{words}</figcaption></figure>'


def pictures():
    cut = window(place="left:-12%;top:24%;width:96%;height:96%")
    return [figure(ground("OddConverter", window() + POINTER), "Right: on a Mac, dark, a plain grey sidebar, a light document, its own color, one big logo, the black pointer.", True),
            figure(ground("OddSnap", window() + POINTER), "OddSnap's blue behind OddConverter."),
            figure(ground("OddConverter", window("windows", False, side="solid") + POINTER), "A light window from Windows."),
            figure(ground("OddConverter", window(side="glass") + POINTER), "A sidebar in the color of the app."),
            figure(ground("OddConverter", cut + '<div class="big" style="position:absolute;left:6%;top:5%;color:#fff;font-size:30px">Convert anything!</div>'), "Words on the picture, a window that is cut off."),
            figure(ground("OddConverter", window() + POINTER, False, WALL), "A wallpaper as the ground.")]


def glass():
    wall = lambda inside: ground("OddConverter", inside, False, WALL)
    return [figure(wall(window(side="glass", doc=False)), "Right on a Mac: the sidebar is glass and shows the wallpaper, the list beside it is solid.", True),
            figure(wall(window("windows", True, side="solid", doc=False)), "Right on Windows, and on Linux: everything is solid.", True),
            figure(wall(window(side="glass", page="glass", doc=False)), "The list is on glass too. Over a bright photo nobody can read it."),
            figure(wall(window(side="tint", doc=False)), "A sidebar filled with the color of the app. Never, on no system."),
            figure(wall(window("windows", False, side="mica", page="mica", doc=False)), "Mica or a blur on Windows, because it is there."),
            figure(wall(window(side="glass", doc=False).replace('class="row" style="', 'class="row" style="backdrop-filter:blur(8px);border:1px solid rgb(255 255 255/.5);')), "Glass that you drew, as cards on the page.")]


def headings():
    def part(h, n, title):
        return f'<div style="border-radius:14px;background:#fbf1ee;padding:30px 32px;height:var(--h)"><div style="{h};font-size:38px;line-height:1.14">What\'s so odd about it?</div><p style="margin:12px 0 26px;color:#59616b">It opens every file and never asks who you are.</p><div style="display:flex;gap:44px"><div><div style="{n};font-size:56px;line-height:1.1;color:#c2141b">3</div>systems</div><div><div style="{title};font-size:22px;line-height:1.3;margin-top:8px">Stays on your computer</div><p style="color:#59616b">No account, no cloud.</p></div></div></div>'
    odd, onest = "font-family:Oddface;font-weight:400;letter-spacing:0", "font-family:Onest;font-weight:600;letter-spacing:-.022em"
    fat = "font-family:Oddface;font-weight:700;letter-spacing:-.03em"
    return [figure(part(odd, odd, odd), "Right: heading, number, and title in Oddface, 400, no letter spacing. The text is Onest.", True),
            figure(part(onest, onest, onest), "Headings in Onest, as they were until December 24, 2026."),
            figure(part(fat, fat, onest), "Bold and pressed together. And the title of the fact was forgotten.")]


if __name__ == "__main__":
    with sync_playwright() as p:
        page = p.chromium.launch(channel="msedge", headless=True).new_page(viewport=dict(width=1700, height=1200))
        for name, all, (w, h) in (("pictures-right-wrong", pictures(), (510, 340)), ("windows-glass", glass(), (510, 340)), ("type-headings", headings(), (510, 262))):
            page.set_content(f'<style>{CSS}:root{{--w:{w}px;--h:{h}px}}</style><div id="all" style="grid-template-columns:repeat(3,auto)">{"".join(all)}</div>')
            page.evaluate("Promise.all(['Oddface', 'Onest'].map(f => document.fonts.load('20px ' + f)))"); page.wait_for_timeout(200)
            Image.open(io.BytesIO(page.locator("#all").screenshot())).convert("RGB").save(os.path.join(HERE, "img", name + ".webp"), quality=86, method=6)
