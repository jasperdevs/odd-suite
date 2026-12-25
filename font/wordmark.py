"""Writes an app's name in Oddface with its logo as the O.

    pip install fonttools uharfbuzz numpy pillow
    python font/wordmark.py OddZip oddzip-logo.svg oddzip-name.svg [--color "#ffffff"]
    python font/wordmark.py --all        all of them, from ../logos into wordmarks/

The logo is an SVG that design/logo/logo.py can read: white on the blue tile. Without --color the name takes the color
of the text around it, if the SVG stands in the page itself. The logo is a group of its own with the class "burst", so
that a website can move it.
"""
import os, re, sys
import uharfbuzz as hb
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "design", "logo"))
import logo as L

FONT = os.path.join(HERE, "Oddface-Regular.ttf")
HEIGHT = 822                  # height of the logo in units of the font, in OddSnap's name; capitals are 700
WIDEST = 980                  # a wide logo is not wider than this
MIDDLE = 337                  # its middle above the baseline
GAP = 37                      # least space between a ray and the letter after it
TOP, BOTTOM, SIDE = -760, 226, 12   # every name has the same height, so that the letters are as large in all of them
NAMES = {"OddSnap": "odd-snap", "OddConverter": "odd-converter", "OddPDFs": "odd-pdfs", "OddClipboard": "odd-clipboard", "OddZip": "odd-zip", "OddUninstaller": "odd-uninstaller",
         "OddVoice": "odd-voice", "OddExplorer": "odd-explorer", "OddDownloader": "odd-downloader", "OddKeys": "odd-keys", "OddSuite": "odd-suite"}


def letters(words):
    """The path of the words (y down, baseline 0), its lines, and its box."""
    font = TTFont(FONT); glyphs = font.getGlyphSet(); order = font.getGlyphOrder()
    face = hb.Font(hb.Face(open(FONT, "rb").read())); buffer = hb.Buffer(); buffer.add_str(words); buffer.guess_segment_properties(); hb.shape(face, buffer)
    pen, x = SVGPathPen(glyphs, ntos=lambda v: f"{round(v, 1):g}"), 0
    for info, at in zip(buffer.glyph_infos, buffer.glyph_positions):
        glyphs[order[info.codepoint]].draw(TransformPen(pen, (1, 0, 0, -1, x + at.x_offset, 0))); x += at.x_advance
    return pen.getCommands()


def edge(lines, side):
    """How far right (or left) the lines reach at every height, in steps of 10."""
    best = {}
    for line in lines:
        for (x0, y0), (x1, y1) in zip(line, line[1:] + line[:1]):
            for row in range(int(min(y0, y1) // 10), int(max(y0, y1) // 10) + 1):
                y = min(max(row * 10, min(y0, y1)), max(y0, y1))
                x = x0 if y1 == y0 else x0 + (x1 - x0) * (y - y0) / (y1 - y0)
                best[row] = x if row not in best else side(best[row], x)
    return best


def wordmark(name, logo_file, color="currentColor"):
    if not name.startswith("Odd"): sys.exit(f"{name} doesn't start with Odd")
    shape = L.Logo(logo_file)
    xs, ys = [x for l in shape.lines for x, _ in l], [y for l in shape.lines for _, y in l]
    scale = min(HEIGHT / (max(ys) - min(ys)), WIDEST / (max(xs) - min(xs)))
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    burst = [[((x - mx) * scale, (y - my) * scale - MIDDLE) for x, y in l] for l in shape.lines]
    rest = letters(name[1:])
    lines = L.flatten(rest)
    right, left = edge(burst, max), edge(lines, min)
    # A ray may come close to a letter, but never closer than GAP, also not to what is a little above or below it.
    dx = max(right[r] - left[q] for r in right for q in range(r - 2, r + 3) if q in left) + GAP
    body = [(x + dx, y) for l in lines for x, y in l] + [p for l in burst for p in l]
    x0, x1 = min(p[0] for p in body) - SIDE, max(p[0] for p in body) + SIDE
    box = f"{x0:.0f} {TOP} {x1 - x0:.0f} {BOTTOM - TOP}"
    path = "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in l) + "Z" for l in burst)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" fill="{color}" role="img" aria-label="{name}"><title>{name}</title>'
            f'<path class="burst" fill-rule="evenodd" d="{path}"/><path transform="translate({dx:.1f} 0)" d="{rest}"/></svg>\n')


def write(name, logo_file, out, color="currentColor"):
    with open(out, "w", encoding="utf-8", newline="\n") as f: f.write(wordmark(name, logo_file, color))
    print(out)


if __name__ == "__main__":
    args = sys.argv[1:]
    color = args.pop(args.index("--color") + 1) if "--color" in args else "currentColor"
    args = [a for a in args if a != "--color"]
    if args == ["--all"]:
        os.makedirs(os.path.join(HERE, "wordmarks"), exist_ok=True)
        for name, repo in NAMES.items():
            write(name, os.path.join(HERE, "..", "logos", f"{repo}.svg"), os.path.join(HERE, "wordmarks", f"{name.lower()}.svg"), color)
    elif len(args) == 3: write(*args, color)
    else: sys.exit(__doc__)
