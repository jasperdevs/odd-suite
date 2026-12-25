"""Makes the pictures of ../logo.md. Run it after a change: python pictures.py"""
import json, os, re, sys
import logo as L
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "img")
FONT = "font-family='Onest,system-ui,Segoe UI,sans-serif'"
INK, QUIET, RED, GUIDE, SNAP = "#14171a", "#59616b", "#d3271c", "#ff5a4f", L.COLORS["OddSnap"][0]
load = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
path = lambda n: L.shape_path(load(n))


def text(x, y, words, size=26, color=INK, anchor="middle", weight=500):
    return f"<text x='{x}' y='{y}' font-size='{size}' {FONT} fill='{color}' text-anchor='{anchor}' font-weight='{weight}'>{words}</text>"


def tile(x, y, size, d, fill="#fff", ground=SNAP, radius=L.TILE_RADIUS, extra=""):
    return f"<g transform='translate({x} {y}) scale({size / 1024})'><rect width='1024' height='1024' rx='{radius}' fill='{ground}'/><path fill='{fill}' fill-rule='evenodd' d='{d}'/>{extra}</g>"


def save(name, w, h, body):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}'><rect width='{w}' height='{h}' rx='16' fill='#fff'/>{body}</svg>\n")


def across(x0, x1, y, words, up=True, color=RED):
    return (f"<path d='M{x0} {y}H{x1}M{x0} {y - 12}v24M{x1} {y - 12}v24' stroke='{GUIDE}' stroke-width='4' fill='none'/>"
            + text((x0 + x1) / 2, y + (-20 if up else 44), words, 34, color, weight=600))


def down(y0, y1, x, words, left=False):
    return (f"<path d='M{x} {y0}V{y1}M{x - 12} {y0}h24M{x - 12} {y1}h24' stroke='{GUIDE}' stroke-width='4' fill='none'/>"
            + text(x + (-20 if left else 20), (y0 + y1) / 2 + 12, words, 34, RED, "end" if left else "start", 600))


def grid():
    d = path("oddsnap.json")
    lines = "".join(f"<path d='{p}' stroke='{GUIDE}' stroke-width='3' stroke-dasharray='10 9' fill='none'/>" for p in
                    ("M108 -20V1044", "M916 -20V1044", "M-20 157H1044", "M-20 867H1044", "M512 -20V1044", "M-20 512H1044"))
    body = f"<g transform='translate(210 190)'><rect width='1024' height='1024' rx='232' fill='#0b2fb8'/><path fill='#fff' fill-rule='evenodd' d='{d}'/>{lines}"
    body += across(0, 1024, -110, "tile 1024") + across(0, 108, -45, "108") + across(916, 1024, -45, "108") + across(108, 916, 1080, "shape 808", False)
    body += down(0, 157, 1070, "157") + down(157, 867, 1070, "shape 710") + down(867, 1024, 1070, "157") + down(396, 628, -50, "hole 232", True)
    body += across(348, 676, 512, "hole 328", color="#fff") + f"<circle cx='232' cy='232' r='232' fill='none' stroke='{GUIDE}' stroke-width='3'/>" 
    body += f"<path d='M232 232L68 68' stroke='{GUIDE}' stroke-width='4'/>" + text(262, 100, "corner 232", 34, "#fff", "start", 600)
    save("logo-grid.svg", 1520, 1370, body + "</g>")


def ray():
    d = path("oddsnap.json")
    body = f"<clipPath id='c'><rect x='30' y='30' width='1100' height='600' rx='24'/></clipPath><g clip-path='url(#c)'><g transform='translate(-840 -330) scale(2.7)'><rect width='1024' height='1024' fill='#0b2fb8'/><path fill='#fff' fill-rule='evenodd' d='{d}'/></g></g>"
    p = lambda x, y: (x * 2.7 - 840, y * 2.7 - 330)
    def dot(x, y, r):
        a, b = p(x, y); return f"<circle cx='{a}' cy='{b}' r='{r * 2.7}' fill='none' stroke='{GUIDE}' stroke-width='4'/>"
    body += dot(537, 190, 21) + dot(630, 279, 31) + dot(372, 420, 24)
    a, b = p(473, 158); c, _ = p(551, 158)
    body += across(a, c, b, "78", color="#fff")
    a, b = p(408, 332); c, _ = p(616, 332)
    body += across(a, c, b, "207", False) + down(p(0, 169)[1], p(0, 326)[1], p(505, 0)[0], "157", True)
    x = 1170
    for i, (big, small) in enumerate((("78", "every tip is this wide,"), ("", "straight or slanted"), ("157", "short rays"), ("293", "the four long, slanted rays"), ("21", "corners that stick out"), ("31", "corners that go in"), ("24", "corners of the hole"), ("69 to 87", "the wall around the hole"))):
        body += text(x, 90 + i * 72, big, 34, RED, "start", 600) + text(x + (0 if not big else 30 + 21 * len(big)), 90 + i * 72, small, 28, INK, "start", 400)
    save("logo-ray.svg", 1680, 660, body)


def steps():
    mail = "#5f7a0a"                       # OddMail doesn't exist, so its color is not in the table
    full, shape = path("oddmail.json"), load("oddmail.json")
    body, titles = "", ("1. The thing, as the hole", "2. A wall around it, 69 to 87", "3. Eight rays with 78 wide tips", "4. Round every corner")
    holes = "".join(L.corner_path(h, 24, 24) for h in shape["holes"])
    sharp = lambda c: "M" + "L".join(f"{p[0]} {p[1]}" for p in c) + "Z"
    outline = shape["outline"] + [[1024 - c[0], c[1]] for c in reversed(shape["outline"])]
    raw = "".join(sharp(h) for h in shape["holes"])
    env = "M340 372H684V656H340Z"
    flap = f"<path d='M340 372L512 494L684 372V446L512 568L340 446Z' fill='{mail}'/>"
    drawn = [tile(0, 0, 320, env, ground=mail, extra=flap), tile(0, 0, 320, "M262 294H762V734H262Z" + raw, ground=mail), tile(0, 0, 320, sharp(outline) + raw, ground=mail), tile(0, 0, 320, full, ground=mail)]
    for i, (g, t) in enumerate(zip(drawn, titles)):
        body += f"<g transform='translate({40 + i * 370} 40)'>{g}</g>" + text(200 + i * 370, 412, t, 22)
    save("logo-steps.svg", 1510, 445, body)


def wrong():
    d = path("oddsnap.json")
    solid = d.split("Z")[0] + "Z"
    outline = load("oddsnap.json")["outline"]; outline = outline + [[1024 - c[0], c[1]] for c in reversed(outline)]
    sharp = "M" + "L".join(f"{x} {y}" for x, y in outline) + "ZM348 396H676V628H348Z"
    thin = "<path d='M512 150V330M512 694V874M108 512H300M724 512H916M170 190L350 370M854 190L674 370M170 834L350 654M854 834L674 654M330 370H694V654H330Z' stroke='#fff' stroke-width='22' fill='none' stroke-linecap='round'/>"
    can = L.corner_path([[300, 300], [724, 300], [680, 850], [344, 850]], 40, 40) + L.corner_path([[250, 180], [774, 180], [774, 250], [250, 250]], 24, 24)
    items = [
        ("right", tile(0, 0, 230, d)), ("no second color", tile(0, 0, 230, d, extra="<rect x='348' y='396' width='328' height='232' rx='24' fill='#ff5a4f'/>")),
        ("no gradient, no shadow", "<defs><linearGradient id='g' x2='0' y2='1'><stop stop-color='#5b7cf2'/><stop offset='1' stop-color='#08228a'/></linearGradient></defs>" + tile(0, 0, 230, d, ground="url(#g)")),
        ("no thin lines", tile(0, 0, 230, "", extra=thin)), ("no sharp corners", tile(0, 0, 230, sharp)), ("never without a hole", tile(0, 0, 230, solid)),
        ("never without rays", tile(0, 0, 230, can)), ("another tile corner", tile(0, 0, 230, d, radius=90)),
        ("too close to the edge", tile(0, 0, 230, "", extra=f"<path transform='translate(-102 -102) scale(1.2)' fill='#fff' fill-rule='evenodd' d='{d}'/>")),
        ("a color not in the table", tile(0, 0, 230, d, ground="#39b54a")),
    ]
    body = ""
    for i, (t, g) in enumerate(items):
        x, y = 40 + i % 5 * 280, 40 + i // 5 * 330
        good = i == 0
        mark = f"<circle cx='{x + 14}' cy='{y + 262}' r='13' fill='{'#0b2fb8' if good else RED}'/><path d='{'m-6 0 4 5 8-9' if good else 'm-5-5 10 10m0-10-10 10'}' transform='translate({x + 14} {y + 262})' stroke='#fff' stroke-width='3' fill='none'/>"
        body += f"<g transform='translate({x} {y})'>{g}</g>{mark}" + text(x + 36, y + 269, t, 20, anchor="start")
    save("logo-wrong.svg", 1430, 700, body)


def tray():
    d, body = path("oddsnap.json"), ""
    for i, (ground, color, words) in enumerate((("#1f1f1f", "#fff", "Windows, dark"), ("#e9eef6", "#000", "Windows, light"), ("#1c2f63", "#fff", "Mac: a template, the system colors it"), ("#000", "#fff", "Linux: symbolic"))):
        x = 40 + i * 360
        body += f"<rect x='{x}' y='40' width='330' height='90' rx='12' fill='{ground}' stroke='#dfe3e8'/><svg x='{x + 141}' y='64' width='48' height='42' viewBox='108 157 808 710'><path fill='{color}' fill-rule='evenodd' d='{d}'/></svg>" + text(x + 165, 164, words, 19)
    save("logo-tray.svg", 1480, 195, body)


def small():
    logo = L.Logo(os.path.join(HERE, "oddsnap.svg"))
    sheet = Image.new("RGBA", (1440, 610), "white")
    for i, s in enumerate((16, 20, 24, 32, 48)):
        plain = logo.mask(s, oversample=16); fitted = L.tile(logo, s)
        import numpy as np
        a = np.zeros((s, s, 4)); a[..., :3] = np.array(logo.ground) + plain[..., None] * (255 - np.array(logo.ground)); a[..., 3] = np.asarray(fitted)[..., 3]
        for y, im in ((20, Image.fromarray(a.round().astype("uint8"))), (320, fitted)):
            sheet.alpha_composite(im.resize((s * (270 // s),) * 2, Image.NEAREST), (20 + i * 282, y))
    sheet.convert("RGB").save(os.path.join(OUT, "logo-small.png"), optimize=True)


def family():
    """The logos of all apps that don't rest in their colors, from ../../logos."""
    body = ""
    for i, (name, (color, _)) in enumerate((n, c) for n, c in L.COLORS.items() if n not in json.load(open(os.path.join(HERE, "..", "tokens.json"), encoding="utf-8"))["resting"]):
        x, y = 40 + i % 5 * 290 + i // 5 * 145, 40 + i // 5 * 290          # 5 and 4, the second row in the middle
        shape = L.path_of(L.Logo(os.path.join(HERE, "..", "..", "logos", re.sub("(?<!^)([A-Z].*)", r"-\1", name).lower() + ".svg")))
        body += f"<g transform='translate({x + 25} {y})'>{tile(0, 0, 200, shape, ground=color)}</g>" + text(x + 125, y + 234, name, 20, weight=600) + text(x + 125, y + 258, color, 17, QUIET, weight=400)
    save("logo-family.svg", 1490, 620, body)


for make in (grid, ray, steps, wrong, tray, small, family): make()
