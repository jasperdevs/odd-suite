"""Builds Oddface from letters.py: python build.py (needs fonttools[woff,pathops] and numpy).

The version is in VERSION. Everything lands in ../ as TTF, OTF and WOFF2.
"""
import math, os, random, re, sys, unicodedata, zlib
import numpy as np
import pathops
from fontTools.agl import UV2AGL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.qu2cuPen import Qu2CuPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.ttProgram import Program
from letters import G, MARKS, NAME, moved

VERSION = "1.000"
FAMILY = "Oddface"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
UPM, K = 1000, 1000 / 450            # one unit of the drawing is 2.22 units of the font
CAP, X, ASC, DESC = 700, 480, 707, -211
SIDE = 10                            # space at each side of a letter, as in OddSnap's name: 20 between two
ROUND, ROUND_HOLE = 9, 6             # how much of a corner is cut off for its curve

LATIN = ("ÀÁÂÃÄÅĀĂĄĆĈĊČĎĒĔĖĘĚĜĞĠĢĤĨĪĬĮİĴĶĹĻĽŃŅŇÑÇÈÉÊËÌÍÎÏÒÓÔÕÖŌŎŐŔŖŘŚŜŞŠȘŢŤȚÙÚÛÜŨŪŬŮŰŲŴŶŸÝŹŻŽẀẂẄỲ")
VIETNAMESE = "ẠẢẤẦẨẪẬẮẰẲẴẶẸẺẼẾỀỂỄỆỈỊỌỎỐỒỔỖỘỚỜỞỠỢỤỦỨỪỬỮỰỴỶỸƠƯ"
MARK_NAMES = {0x300: "grave", 0x301: "acute", 0x302: "circumflex", 0x303: "tilde", 0x304: "macron", 0x306: "breve", 0x307: "dotaccent", 0x308: "dieresis",
              0x309: "hook", 0x30A: "ring", 0x30B: "hungarumlaut", 0x30C: "caron", 0x31B: "horn", 0x323: "dotbelow", 0x326: "commabelow", 0x327: "cedilla", 0x328: "ogonek"}
BELOW = {"cedilla", "ogonek", "commabelow", "dotbelow"}
SPECIAL = {"ß": "germandbls", "æ": "ae", "œ": "oe", "Æ": "AE", "Œ": "OE", "ð": "eth", "þ": "thorn", "Þ": "Thorn", "ı": "dotlessi", "ȷ": "dotlessj",
           "−": "minus", "→": "arrowright", "←": "arrowleft", "↑": "arrowup", "↓": "arrowdown", "✓": "check", "•": "bullet", "∞": "infinity", "≠": "notequal",
           "≤": "lessequal", "≥": "greaterequal", "€": "Euro", "™": "trademark"}


def name_of(char):
    return SPECIAL.get(char) or UV2AGL.get(ord(char)) or f"uni{ord(char):04X}"


# ------------------------------------------------------------------ shapes

def area(points):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1])) / 2


def inside(p, shape):
    hit = False
    for (x0, y0), (x1, y1) in zip(shape, shape[1:] + shape[:1]):
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < (x1 - x0) * (p[1] - y0) / (y1 - y0) + x0: hit = not hit
    return hit


def draw(shapes, path, key, dx=0, dy=0, uneven=1.0, k=K, cut=1.0):
    """Adds shapes to path: a little uneven, always the same way for the same letter, and with round corners."""
    dice = random.Random(zlib.crc32(key.encode()))
    for i, shape in enumerate(shapes):
        hole = any(inside(shape[0], other) for j, other in enumerate(shapes) if j != i) and not (key == "registered" and i == 2) and not (key == "copyright" and i == 2)
        much = (1.2 if hole else 2.0) * uneven
        points = [(x + dice.uniform(-much, much), y + dice.uniform(-much, much) * (0.6 if abs(y) < 4 else 1)) for x, y in shape]
        if (area(points) > 0) != hole: points.reverse()
        r = (ROUND_HOLE if hole else ROUND) * cut
        pen, at = path.getPen(), lambda x, y: ((x + dx) * k, (y + dy) * k)
        n = len(points)
        for j, (x, y) in enumerate(points):
            (x0, y0), (x1, y1) = points[j - 1], points[(j + 1) % n]
            la, lb = math.hypot(x - x0, y - y0), math.hypot(x1 - x, y1 - y)
            a, b = min(r, la * 0.42), min(r, lb * 0.42)
            start, end = at(x - (x - x0) / la * a, y - (y - y0) / la * a), at(x + (x1 - x) / lb * b, y + (y1 - y) / lb * b)
            (pen.lineTo if j else pen.moveTo)(start)
            pen.qCurveTo(at(x, y), end)
        pen.closePath()


def original(letter, path):
    """A letter of OddSnap's name, exactly as it is there."""
    left = min(float(v) for d in NAME[letter] for v in re.findall(r"[MLQ ]([-\d.]+) [-\d.]+", " " + d))
    pen = path.getPen()
    for d in NAME[letter]:
        for op, args in re.findall(r"([MLQZ])([^MLQZ]*)", d):
            v = [float(t) for t in args.split()]
            p = [((x - left) * K, -y * K) for x, y in zip(v[::2], v[1::2])]
            if op == "M": pen.moveTo(p[0])
            if op == "L": pen.lineTo(p[0])
            if op == "Q": pen.qCurveTo(*p)
            if op == "Z": pen.closePath()


def bounds(path):
    return path.bounds if len(list(path.segments)) else (0, 0, 0, 0)


def shifted(path, dx=0, dy=0, sx=1, sy=1):
    return path.transform(sx, 0, 0, sy, dx, dy)


def lines(path, steps=6):
    """The outline as closed lines, for measuring."""
    out, line = [], []
    for op, args in path.segments:
        if op == "moveTo": line = [args[0]]
        elif op == "lineTo": line.append(args[0])
        elif op == "qCurveTo":
            p = [line[-1], *args]
            quads = [(p[0], p[1], p[2])] if len(p) == 3 else []
            if not quads:
                last = p[0]
                for i in range(1, len(p) - 1):
                    end = p[-1] if i == len(p) - 2 else ((p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2)
                    quads.append((last, p[i], end)); last = end
            for a, b, c in quads:
                for i in range(1, steps + 1):
                    t = i / steps
                    line.append(tuple((1 - t) ** 2 * a[j] + 2 * t * (1 - t) * b[j] + t * t * c[j] for j in (0, 1)))
        elif op in ("closePath", "endPath"):
            if line: out.append(line)
            line = []
    return out


# ------------------------------------------------------------------ all letters

def burst():
    """OddSnap's logo without its hole, for the asterisk."""
    right = [(551, 169), (616, 326), (868, 150), (923, 207), (751, 436), (905, 473), (905, 551), (751, 588), (923, 817), (868, 874), (616, 698), (551, 855)]
    all_of_it = right + [(1024 - x, y) for x, y in reversed(right)]
    return [[((x - 101) * 0.21, 316 - (y - 150) * 0.21) for x, y in all_of_it]]


def make_letters():
    paths, chars = {}, {}

    def add(char, path, name=None):
        name = name or name_of(char)
        path.simplify(fix_winding=True, keep_starting_points=False)
        x0 = bounds(path)[0]
        # The tail of j hangs under the letter before it, so that its stem stands as close as any other.
        paths[name] = shifted(path, (SIDE - (44 if name in ("j", "dotlessj") else 0)) * K - x0)
        if char: chars[ord(char)] = name

    G["asterisk"] = burst()
    names = {**{c: name_of(c) for c in map(chr, range(33, 127))}, **{c: name_of(c) for c in "ßæœÆŒðþÞıȷ¡¿¢£€¥§¶†‡•·…‘’‚“”„‹›«»–—©®™°×÷−±≠≤≥∞→←↑↓✓¦"}}
    for char, name in names.items():
        path = pathops.Path()
        if name in NAME: original(name, path)
        elif name in G: draw(G[name], path, name, cut=0.55 if name in ("copyright", "registered", "trademark", "percent", "at", "asterisk", "numbersign") else 1)
        else: sys.exit(f"{char} {name} is not drawn")
        add(char, path)

    # A few that are made of others.
    def small(source, char, name, raise_by, size=0.62):
        path = pathops.Path(); draw(G[source], path, name, 0, raise_by, 0.7, K, 1)
        path = shifted(path, 0, 0, size, size)
        heavy = pathops.Path(); heavy.addPath(path)
        heavy.stroke(9 * K, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
        heavy.convertConicsToQuads()
        add(char, pathops.op(path, heavy, pathops.PathOp.UNION), name)
    for char, source in (("¹", "one"), ("²", "two"), ("³", "three")): small(source, char, name_of(char), 180)
    for char, source in (("ª", "o"), ("º", "o")):
        path = pathops.Path()
        if char == "º": draw(G["o"], path, "ordmasculine", 0, 200, 0.6)
        else:
            original("a", path); path = shifted(path, 0, 200 * K)
        add(char, shifted(path, 0, 0, 0.72, 0.72), name_of(char))
    for char, top, bottom in (("½", "one", "two"), ("¼", "one", "four"), ("¾", "three", "four")):
        path = pathops.Path()
        draw([[(x * 0.56, y * 0.56 + 138) for x, y in s] for s in G[top]], path, char + "t", cut=0.6, uneven=0.5)
        w = max(x for s in G[top] for x, _ in s) * 0.56
        draw([[(w - 34, 0), (w + 14, 0), (w + 96, 314), (w + 48, 314)]], path, char, uneven=0.5)
        draw([[(x * 0.56 + w + 72, y * 0.56) for x, y in s] for s in G[bottom]], path, char + "b", cut=0.6, uneven=0.5)
        add(char, path, name_of(char))

    # Letters with a stroke through them.
    def struck(char, base, bar):
        path = pathops.Path()
        if base in NAME: original(base, path)
        else: draw(G[base], path, base)
        draw([bar], path, char); add(char, path)
    struck("Đ", "D", [(-34, 194), (120, 196), (119, 126), (-32, 124)]); struck("Ð", "D", [(-34, 194), (120, 196), (119, 126), (-32, 124)])
    struck("đ", "d", [(98, 294), (246, 292), (244, 240), (99, 242)]); struck("ħ", "h", [(-34, 294), (116, 292), (115, 240), (-32, 242)])
    struck("Ħ", "H", [(-26, 268), (258, 270), (257, 222), (-25, 220)])
    struck("ł", "l", [(-36, 146), (110, 212), (112, 142), (-34, 76)]); struck("Ł", "L", [(-36, 126), (124, 206), (126, 134), (-34, 54)])
    struck("ø", "o", [(196, 246), (236, 212), (18, -34), (-24, 2)]); struck("Ø", "O", [(222, 348), (266, 312), (26, -36), (-18, 0)])

    # Horns, and everything with accents.
    def horned(base, char):
        path = pathops.Path(); draw(G[base], path, base)
        right = max(x for s in G[base] for x, _ in s); top = max(y for s in G[base] for _, y in s)
        draw(HORN, path, char, right, top)
        add(char, path)
    for base, char in (("o", "ơ"), ("u", "ư"), ("O", "Ơ"), ("U", "Ư")): horned(base, char)
    accented = [c for c in LATIN + VIETNAMESE if c not in "ƠƯ"]
    accented += [c.lower() for c in accented if len(c.lower()) == 1 and c.lower() not in "ơư"]
    for char in accented: compose(char, paths, chars, add)

    # What is easier to read with another accent.
    for char, base in (("ď", "d"), ("ť", "t"), ("ľ", "l"), ("Ľ", "L")):
        path = pathops.Path(); paths[base].draw(path.getPen()); x1 = bounds(path)[2] / K
        draw(MARKS["commaright"], path, char, x1 + (44 if base != "L" else -30), -10 if base != "t" else 10); add(char, path)
    # The accents alone: standing for themselves, and to be put on any letter (their width is 0 then).
    for code, m in {0x60: "grave", 0xB4: "acute", 0xA8: "dieresis", 0xAF: "macron", 0xB8: "cedilla", 0x2C6: "circumflex", 0x2C7: "caron", 0x2D8: "breve", 0x2D9: "dotaccent",
                    0x2DA: "ring", 0x2DB: "ogonek", 0x2DC: "tilde", 0x2DD: "hungarumlaut"}.items():
        if code in chars: continue
        path = pathops.Path(); draw(MARKS[m], path, m, 0, 0, 0.6); add(chr(code), path)
    for code, m in MARK_NAMES.items():
        path = pathops.Path(); draw(HORN if m == "horn" else MARKS[m], path, m, 0, 0, 0.6); path.simplify(fix_winding=True, keep_starting_points=False)
        paths[f"{m}comb"] = path; chars[code] = f"{m}comb"
    return paths, chars


def anchors(paths, chars):
    """Where the loose accents sit on each letter, for what has no letter of its own."""
    out = ["markClass horncomb <anchor 0 0> @HORN;"]
    tops = [m for m in MARK_NAMES.values() if m not in BELOW and m != "horn"]
    out += [f"markClass {m}comb <anchor 0 {round((216 + 30) * K)}> @TOP;" for m in tops] + [f"markClass {m}comb <anchor 0 0> @BOTTOM;" for m in sorted(BELOW)]
    out += ["feature ccmp {", "  sub i' @TOP by dotlessi;", "  sub j' @TOP by dotlessj;", "} ccmp;", "feature mark {"]
    for code, n in sorted(chars.items()):
        if not chr(code).isalpha() or n.endswith("comb") or n in ("i", "j") or not n[0].isalpha() or unicodedata.category(chr(code)) == "Lm": continue
        x0, _, x1, y1 = bounds(paths[n])
        out.append(f"  pos base {n} <anchor {round(middle(paths, n, True))} {round(y1 + 30 * K)}> mark @TOP <anchor {round(middle(paths, n, False))} 0> mark @BOTTOM <anchor {round(x1)} {round(y1)}> mark @HORN;")
    out += ["} mark;", "feature mkmk {"] + [f"  pos mark {m}comb <anchor 0 {round((246 + STACK) * K)}> mark @TOP;" for m in tops] + ["} mkmk;"]
    return "\n".join(dict.fromkeys(out))


HORN = [[(-60, -2), (-2, 34), (48, 30), (44, -34), (-12, -74), (-70, -70)]]


def middle(paths, base, top):
    """Where an accent goes: over the middle of what is at the top (or bottom) of the letter."""
    ys = [y for l in lines(paths[base]) for _, y in l]
    edge = max(ys) if top else min(y for y in ys if y > -40)
    xs = [x for l in lines(paths[base]) for x, y in l if abs(y - edge) < 70]
    x0, _, x1, _ = bounds(paths[base])
    if base in ("d", "h", "b", "k"): return (x0 + x1) / 2
    return (min(xs) + max(xs)) / 2 if base in ("t", "l", "L", "r", "j", "J", "dotlessj", "F") else (x0 + x1) / 2


def compose(char, paths, chars, add):
    parts = unicodedata.normalize("NFD", char)
    base, marks = parts[0], [MARK_NAMES[ord(m)] for m in parts[1:]]
    if "horn" in marks:
        marks.remove("horn"); base = {"o": "ơ", "u": "ư", "O": "Ơ", "U": "Ư"}[base]
    if char in "ďťľĽ": return
    if char in "ģ": marks = ["commaabove"]
    elif base in "gklnrGKLNRtTsS" and "cedilla" in marks and char not in "şŞ": marks = ["commabelow"]
    if base == "i" and not set(marks) & BELOW: base = "ı"
    if base == "j": base = "ȷ"
    name = chars[ord(base)]
    path = pathops.Path(); paths[name].draw(path.getPen())
    x0, y0, x1, y1 = bounds(path)
    # Capitals have flatter accents that sit a little lower, so that lines do not get far apart.
    top = y1 / K
    if base in "ơưƠƯ": top -= 34
    lift, wide = top - 216 - (4 if base.isupper() else 0), 0
    above = [m for m in marks if m not in BELOW]
    for m in marks:
        if m in BELOW:
            x = middle(paths, name, False) / K
            if m == "ogonek": x = x1 / K - (62 if base in "AEI" else 88)
            down = y0 / K - 4 if m == "dotbelow" and base in "yY" and y0 < -100 else 0      # under the tail of y
            draw(MARKS[m], path, char + m, x, down + (8 if m == "ogonek" else 0), 0.6)
        elif m == "commaabove":
            draw(turn_mark(MARKS["commabelow"]), path, char + m, middle(paths, name, True) / K, lift, 0.6)
        else:
            x = middle(paths, name, True) / K
            i = above.index(m)
            if len(above) == 2 and i == 1:      # Vietnamese: the second accent beside or over the first
                draw(scaled_mark(m, 0.82), path, char + m, x + (4 if m == "acute" else -4 if m == "grave" else 0), lift + STACK, 0.5)
            else: draw(MARKS[m], path, char + m, x, lift, 0.6)
    # A wide accent on a narrow letter may stick out, but not so far that it hits the next one.
    path.simplify(fix_winding=True, keep_starting_points=False)
    bx0, _, bx1, _ = bounds(path)
    out = name_of(char)
    paths[out] = path; chars[ord(char)] = out
    left, right = min(bx0 - x0, 0), max(bx1 - x1, 0)
    if left < -SIDE * K or right > SIDE * K:
        paths[out] = shifted(path, max(0, -left - SIDE * K))
        EXTRA[out] = max(0, -left - SIDE * K) + max(0, right - SIDE * K)
    BASE[out] = name


BASE, EXTRA = {}, {}
STACK = 94                               # how much higher the second of two accents is


def turn_mark(mark):
    return [[(-x, 330 - (y + 112)) for x, y in s] for s in mark]


def scaled_mark(name, k):
    return [[(x * k, 246 + (y - 246) * k) for x, y in s] for s in MARKS[name]]


# ------------------------------------------------------------------ space

ROWS = np.arange(-200, 720, 10)


def profile(path):
    """For rows of the letter, how far its left and right ends are."""
    left, right = np.full(len(ROWS), np.inf), np.full(len(ROWS), -np.inf)
    for l in lines(path, 3):
        for (x0, y0), (x1, y1) in zip(l, l[1:] + l[:1]):
            lo, hi = min(y0, y1), max(y0, y1)
            for i in np.nonzero((ROWS >= lo) & (ROWS <= hi))[0]:
                x = x0 if hi - lo < 1e-6 else x0 + (x1 - x0) * (ROWS[i] - y0) / (y1 - y0)
                for v in (x, x0, x1) if hi - lo < 10 else (x,): left[i], right[i] = min(left[i], v), max(right[i], v)
    return left, right


def kerning(paths, advance, wanted):
    """Closes the holes that open letters such as T, L and v make, and moves two letters apart that would touch."""
    ends = {n: profile(paths[n]) for n in wanted}
    depth, pairs = 46 * K, {}
    for a in wanted:
        right = advance[a] - ends[a][1]
        for b in wanted:
            left = ends[b][0]
            gap = right + left
            both = np.isfinite(gap)
            either = np.isfinite(right) | np.isfinite(left)
            if not both.any(): continue
            # Neighbours in height count too, so that corners do not touch.
            near = min(np.min(right[i] + left[max(0, i - 2):i + 3]) for i in range(len(ROWS)) if np.isfinite(right[i]))
            if near < 8 * K:                # two tails, as in gj
                pairs[a, b] = int(round((17 * K - near) / 2) * 2)
                continue
            # The room between them, not counting anything deeper than depth.
            room = np.where(np.isfinite(gap), np.minimum(gap, depth), depth)
            zone = either & (ROWS >= 0) & (ROWS <= (CAP if a[0].isupper() or b[0].isupper() else X))
            if zone.sum() < 6: continue
            loose = room[zone].mean() - 27 * K
            if loose <= 0: continue
            move = min(loose * 1.5, near - 17 * K, 60 * K)
            if move > 3 * K: pairs[a, b] = -int(round(move / 2) * 2)
    return pairs


def feature(paths, advance):
    letters = [n for n in paths if n not in BASE and n not in FIXED and not n.endswith("comb")]
    pairs = kerning(paths, advance, [n for n in letters if len(n) == 1 or n in KERNED])
    group = lambda n: [n] + [m for m, b in BASE.items() if b == n or BASE.get(b) == n]
    # Classes may not overlap in one lookup, so every pair is written out.
    flat = {}
    for (a, b), v in pairs.items():
        for l in group(a):
            if l in EXTRA: continue
            for r in group(b):
                if r in EXTRA or (a in "TVWYFP" and r != b and v < -40): continue
                flat[l, r] = v
    # A mark under a letter can meet the tail of j, as in ąj.
    tail = profile(paths["j"])[0]
    for n in BASE:
        if n.endswith("comb") or n not in advance: continue
        right = advance[n] - profile(paths[n])[1]
        near = min((np.min(right[i] + tail[max(0, i - 2):i + 3]) for i in range(len(ROWS)) if np.isfinite(right[i])), default=np.inf)
        for r in group("j"):
            if near + flat.get((n, r), 0) < 8 * K: flat[n, r] = int(round((17 * K - near) / 2) * 2)
    # A wide accent over i or l would run into a T that has moved over it, so those have no pairs.
    out = ["languagesystem DFLT dflt;", "languagesystem latn dflt;", "feature kern {", *(f"  pos {l} {r} {v};" for (l, r), v in sorted(flat.items())), "} kern;"]
    return "\n".join(out), flat


FIXED = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}
KERNED = {"period", "comma", "hyphen", "endash", "emdash", "quoteright", "quoteleft", "quotedblright", "quotedblleft", "quotesingle", "quotedbl", "slash", "parenleft", "parenright",
          "ampersand", "bracketleft", "braceleft", "underscore", "quotesinglbase", "quotedblbase", "germandbls", "question", "exclam", "colon", "semicolon", "oslash", "Oslash", "lslash", "Lslash", "Dcroat", "dcroat", "thorn", "Thorn", "ae", "AE", "oe", "OE", "ohorn", "uhorn", "at"}


# ------------------------------------------------------------------ files

def build():
    paths, chars = make_letters()
    advance = {n: round(bounds(p)[2] + SIDE * K) for n, p in paths.items()}
    for n, base in BASE.items():           # an accent does not change the width of a letter
        while base in BASE: base = BASE[base]
        advance[n] = round(advance.get(BASE[n], advance[base]) + EXTRA.get(n, 0))
    advance.update({n: 0 for n in paths if n.endswith("comb")})
    widest = max(round(bounds(paths[n])[2] - bounds(paths[n])[0]) for n in FIXED)
    for n in FIXED:                        # numbers stand in columns
        w = bounds(paths[n])[2] - bounds(paths[n])[0]
        advance[n] = round(widest + 2 * SIDE * K); paths[n] = shifted(paths[n], (advance[n] - w) / 2 - bounds(paths[n])[0])
    empty = pathops.Path()
    paths[".notdef"] = pathops.Path(); draw([[(0, 312), (170, 315), (173, 0), (3, 2)], [(40, 272), (130, 273), (131, 42), (41, 41)]], paths[".notdef"], "notdef")
    paths[".notdef"] = shifted(paths[".notdef"], SIDE * K); advance[".notdef"] = round(bounds(paths[".notdef"])[2] + SIDE * K)
    for name, width, codes in (("space", 210, (0x20, 0xA0)), ("thinspace", 90, (0x2009, 0x202F)), ("zerowidth", 0, (0x200B,))):
        paths[name], advance[name] = empty, width
        for c in codes: chars[c] = name
    chars[0x2011] = "hyphen"; chars[0xAD] = "hyphen"; chars[0x1E9E] = "germandbls"; chars[0x2715] = "multiply"
    order = [".notdef", "space"] + sorted(n for n in paths if n not in (".notdef", "space"))
    fea, pairs = feature(paths, advance); fea += "\n" + anchors(paths, chars)

    def common(fb):
        fb.setupCharacterMap(chars)
        fb.setupHorizontalHeader(ascent=960, descent=-270, lineGap=0)
        names = dict(familyName=FAMILY, styleName="Regular", uniqueFontIdentifier=f"{VERSION};ODD;{FAMILY}-Regular", fullName=f"{FAMILY} Regular", psName=f"{FAMILY}-Regular", version=f"Version {VERSION}",
                     copyright="Copyright 2026 The Oddface Project Authors (https://github.com/jasperdevs/odd-suite)", manufacturer="OddSuite", designer="OddSuite",
                     description="The letters of the OddSnap name as a font, for names, big headings and numbers.", vendorURL="https://jasperdevs.github.io/odd-suite/",
                     licenseDescription="This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org", licenseInfoURL="https://openfontlicense.org")
        fb.setupNameTable(names, mac=False)
        ys = [bounds(paths[n]) for n in order if n not in ("space", "thinspace", "zerowidth")]
        top, bottom = math.ceil(max(b[3] for b in ys)), math.floor(min(b[1] for b in ys))
        fb.setupOS2(version=4, sTypoAscender=960, sTypoDescender=-270, sTypoLineGap=0, usWinAscent=max(960, top), usWinDescent=max(270, -bottom), sxHeight=X, sCapHeight=CAP,
                    usWeightClass=400, usWidthClass=5, fsType=0, fsSelection=0x40 | 0x80, achVendID="ODD ", xAvgCharWidth=round(np.mean([a for a in advance.values() if a])),
                    ySubscriptXSize=650, ySubscriptYSize=600, ySubscriptYOffset=75, ySuperscriptXSize=650, ySuperscriptYSize=600, ySuperscriptYOffset=350, yStrikeoutSize=160, yStrikeoutPosition=180)
        fb.setupPost(underlinePosition=-120, underlineThickness=100)
        fb.updateHead(fontRevision=float(VERSION), created=3870000000, modified=3870000000)
        addOpenTypeFeaturesFromString(fb.font, fea)
        fb.font["OS/2"].recalcUnicodeRanges(fb.font); fb.font["OS/2"].recalcCodePageRanges(fb.font)
        gasp = newTable("gasp"); gasp.version, gasp.gaspRange = 1, {0xFFFF: 0x0F}; fb.font["gasp"] = gasp

    ttf = FontBuilder(UPM, isTTF=True); ttf.setupGlyphOrder(order)
    glyphs = {}
    for n in order:
        pen = TTGlyphPen(None); paths[n].draw(ReverseContourPen(pen)); glyphs[n] = pen.glyph()
    ttf.setupGlyf(glyphs); ttf.setupHorizontalMetrics({n: (advance[n], getattr(ttf.font["glyf"][n], "xMin", 0)) for n in order}); common(ttf)
    ttf.setupMaxp()
    prep = newTable("prep")
    prep.program = Program(); prep.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"]); ttf.font["prep"] = prep
    ttf.save(os.path.join(OUT, f"{FAMILY}-Regular.ttf"))
    ttf.font.flavor = "woff2"; ttf.font.save(os.path.join(OUT, f"{FAMILY}-Regular.woff2")); ttf.font.flavor = None

    otf = FontBuilder(UPM, isTTF=False); otf.setupGlyphOrder(order)
    strings = {}
    for n in order:
        pen = T2CharStringPen(advance[n], None); paths[n].draw(Qu2CuPen(pen, 0.5, all_cubic=True)); strings[n] = pen.getCharString()
    otf.setupCFF(f"{FAMILY}-Regular", {"FullName": f"{FAMILY} Regular", "FamilyName": FAMILY, "Weight": "Regular", "version": VERSION}, strings, {})
    otf.setupHorizontalMetrics({n: (advance[n], round(bounds(paths[n])[0])) for n in order}); common(otf)
    otf.save(os.path.join(OUT, f"{FAMILY}-Regular.otf"))
    print(len(order), "letters,", len(chars), "characters,", len(pairs), "pairs;", *(f"{e} {os.path.getsize(os.path.join(OUT, f'{FAMILY}-Regular.{e}')) // 1024} KB" for e in ("ttf", "otf", "woff2")))


if __name__ == "__main__":
    build()
