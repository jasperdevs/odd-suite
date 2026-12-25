"""Makes the pictures of color.md and type.md from tokens.json: python pictures.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "tokens.json"), encoding="utf-8"))
APPS = {n: c for n, c in T["apps"].items() if n not in T["resting"]}
FONT = "font-family='Onest,system-ui,Segoe UI,sans-serif'"


def text(x, y, words, size=16, color="#14171a", weight=500, anchor="start"):
    return f"<text x='{x}' y='{y}' font-size='{size}' {FONT} fill='{color}' font-weight='{weight}' text-anchor='{anchor}'>{words}</text>"


def heading(x, y, words, size, color):
    """In Oddface, as a path, because a picture on GitHub can't load a font."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.ttLib import TTFont
    font = TTFont(os.path.join(HERE, "..", "font", "Oddface-Regular.ttf")); glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    out, at, k = "", 0, size / font["head"].unitsPerEm
    for c in words:
        pen = SVGPathPen(glyphs, lambda n: f"{n:.0f}"); glyphs[cmap[ord(c)]].draw(pen)
        out += f"<path transform='translate({x + at * k:.2f} {y}) scale({k:.5f} {-k:.5f})' d='{pen.getCommands()}'/>" if pen.getCommands() else ""
        at += glyphs[cmap[ord(c)]].width
    return f"<g fill='{color}'>{out}</g>"


def save(name, w, h, body, ground="#fff"):
    with open(os.path.join(HERE, "img", name), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}'><rect width='{w}' height='{h}' rx='16' fill='{ground}'/>{body}</svg>\n")


def brand():
    keys = dict(color="the logo's tile", solid="large parts, buttons", over="pointed at", light="shapes on solid", pale="small marks", soft="links in the dark", faint="pale fills", band="every other section")
    body = "".join(text(196 + i * 156, 34, k, 16, weight=600) + text(196 + i * 156, 54, use, 12.5, "#59616b", 400) for i, (k, use) in enumerate(keys.items()))
    for j, (name, c) in enumerate(APPS.items()):
        y = 72 + j * 62
        body += text(30, y + 34, name, 17, weight=600)
        for i, k in enumerate(keys):
            dark = sum(int(c[k][n:n + 2], 16) * w for n, w in ((1, 0.3), (3, 0.59), (5, 0.11))) < 150
            body += f"<rect x='{190 + i * 156}' y='{y}' width='152' height='56' rx='8' fill='{c[k]}'/>" + text(202 + i * 156, y + 34, c[k], 14, "#fff" if dark else "#14171a", 500)
    save("color-brand.svg", 1470, 90 + 62 * len(APPS), body)


def site():
    body = ""
    for i, mode in enumerate(("light", "dark")):
        app = T["apps"]["OddSnap"]
        made = dict(blue=app["solid"], blueOver=app["over"], onBlue="#ffffff", **{k: app[k] for k in ("band", "raised", "raisedOnBand")}) if mode == "light" else dict(blue=app["soft"], blueOver=app["faint"], onBlue=app["onSoft"])
        c, x = made | T["site"][mode], i * 700
        body += f"<g transform='translate({x} 0)'><rect width='700' height='470' fill='{c['paper']}'/>" + heading(36, 60, "Paper, with ink on it", 28, c["ink"]) + text(36, 92, "Quiet is for everything that explains.", 16, c["quiet"], 400)
        body += f"<rect x='36' y='116' width='150' height='48' rx='10' fill='{c['blue']}'/>" + text(111, 146, "Download", 16, c["onBlue"], 600, "middle")
        body += f"<rect x='200' y='116' width='120' height='48' rx='10' fill='{c['paper']}' stroke='{c['line']}'/>" + text(260, 146, "GitHub", 16, c["ink"], 600, "middle") + text(350, 146, "A link", 16, c["blue"], 500)
        body += f"<rect y='196' width='700' height='130' fill='{c['band']}'/>" + heading(36, 236, "Band: every other section", 20, c["ink"]) + f"<rect x='36' y='256' width='210' height='44' rx='8' fill='{c['raisedOnBand']}'/>" + text(52, 284, "raised, on a band", 15, c["blue"], 550)
        body += f"<rect x='270' y='256' width='210' height='44' rx='8' fill='{c['ink']}'/>" + text(286, 284, "chosen", 15, c["paper"], 550)
        for j, (k, name) in enumerate(dict(paper="paper", raised="raised", band="band", ink="ink", quiet="quiet", line="line", blue="main", blueOver="main-over").items()):
            body += f"<rect x='{36 + j * 80}' y='350' width='66' height='44' rx='8' fill='{c[k]}' stroke='{c['line']}'/>" + text(36 + j * 80, 416, name, 12, c["ink"], 550) + text(36 + j * 80, 434, c[k], 11, c["quiet"], 400)
        body += "</g>"
    save("color-site.svg", 1400, 470, f"<clipPath id='r'><rect width='1400' height='470' rx='16'/></clipPath><g clip-path='url(#r)'>{body}</g>")


def app():
    body, y = "", 0
    for i, (system, name) in enumerate((("windows", "Windows"), ("mac", "macOS"), ("linux", "Linux"))):
        for j, mode in enumerate(("light", "dark")):
            c, x = T["app"][system][mode], 20 + i * 460 + j * 222
            ink, quiet = ("#1a1a1a", "#606060") if mode == "light" else ("#f5f5f5", "#a2a2a2")
            r = T["app"][system]["radius"]
            body += f"<rect x='{x}' y='20' width='210' height='230' rx='{r['surface']}' fill='{c['page']}' stroke='#8a939e' stroke-opacity='.35'/>" + text(x + 16, 48, f"{name}, {mode}", 13, ink, 600)
            for n, (k, label) in enumerate((("page", "page"), ("surface", "toast, bar"), ("popup", "menu, tooltip"))):
                body += f"<rect x='{x + 16}' y='{66 + n * 58}' width='178' height='46' rx='{r['control']}' fill='{c[k]}' stroke='#8a939e' stroke-opacity='.35'/>" + text(x + 28, 86 + n * 58, label, 13, ink) + text(x + 28, 103 + n * 58, c[k], 11, quiet, 400)
    save("color-app.svg", 1390, 270, body)


if __name__ == "__main__":
    for make in (brand, site, app): make()
