"""Makes the pictures of color.md and type.md from tokens.json: python pictures.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "tokens.json"), encoding="utf-8"))
FONT = "font-family='Onest,system-ui,Segoe UI,sans-serif'"


def text(x, y, words, size=16, color="#14171a", weight=500, anchor="start"):
    return f"<text x='{x}' y='{y}' font-size='{size}' {FONT} fill='{color}' font-weight='{weight}' text-anchor='{anchor}'>{words}</text>"


def save(name, w, h, body, ground="#fff"):
    with open(os.path.join(HERE, "img", name), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}'><rect width='{w}' height='{h}' rx='16' fill='{ground}'/>{body}</svg>\n")


def brand():
    body = ""
    uses = dict(blue="logo, buttons, links", white="logo, text on blue", blueDark="hover, around the frame", blueLight="big shapes on blue", bluePale="a flash, small marks", blueSoft="links in the dark", blueFaint="pale fills",
                ink="text", detail="one small detail, rarely")
    for i, (k, v) in enumerate(T["brand"].items()):
        x = 30 + i * 158
        body += f"<rect x='{x}' y='30' width='142' height='110' rx='12' fill='{v}' stroke='#dfe3e8'/>" + text(x, 168, v, 17, weight=600) + text(x, 190, k, 14, "#59616b") + text(x, 210, uses[k], 11.5, "#59616b", 400)
    save("color-brand.svg", 1470, 235, body)


def site():
    body = ""
    for i, mode in enumerate(("light", "dark")):
        c, x = T["site"][mode], i * 700
        body += f"<g transform='translate({x} 0)'><rect width='700' height='470' fill='{c['paper']}'/>" + text(36, 60, "Paper, with ink on it", 28, c["ink"], 600) + text(36, 92, "Quiet is for everything that explains.", 16, c["quiet"], 400)
        body += f"<rect x='36' y='116' width='150' height='48' rx='10' fill='{c['blue']}'/>" + text(111, 146, "Download", 16, c["onBlue"], 600, "middle")
        body += f"<rect x='200' y='116' width='120' height='48' rx='10' fill='{c['paper']}' stroke='{c['line']}'/>" + text(260, 146, "GitHub", 16, c["ink"], 600, "middle") + text(350, 146, "A link", 16, c["blue"], 500)
        body += f"<rect y='196' width='700' height='130' fill='{c['band']}'/>" + text(36, 236, "Band: every other section", 20, c["ink"], 600) + f"<rect x='36' y='256' width='210' height='44' rx='8' fill='{c['raisedOnBand']}'/>" + text(52, 284, "raised, on a band", 15, c["blue"], 550)
        body += f"<rect x='270' y='256' width='210' height='44' rx='8' fill='{c['ink']}'/>" + text(286, 284, "chosen", 15, c["paper"], 550)
        for j, k in enumerate(("paper", "raised", "band", "ink", "quiet", "line", "blue", "blueOver")):
            body += f"<rect x='{36 + j * 80}' y='350' width='66' height='44' rx='8' fill='{c[k]}' stroke='{c['line']}'/>" + text(36 + j * 80, 416, k, 12, c["ink"], 550) + text(36 + j * 80, 434, c[k], 11, c["quiet"], 400)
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
