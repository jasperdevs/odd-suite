"""Makes the drawn pictures of windows.md from tokens.json: python windows_pictures.py"""
from pictures import T, text, save

RED = "#d3271c"
SYS = (("windows", "Windows"), ("mac", "macOS 26"), ("linux", "Linux"))
MODE = "dark"
solid = lambda c: c[:7], lambda c: int(c[7:] or "ff", 16) / 255


def box(x, y, w, h, color, r=0, more=""):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{solid[0](color)}' fill-opacity='{solid[1](color):.3f}' {more}/>"


def word(x, y, words, size, color, weight=400, anchor="start"):
    return f"<g opacity='{solid[1](color):.3f}'>" + text(x, y, words, size, solid[0](color), weight, anchor) + "</g>"


def across(x0, x1, y, words, up=True):
    return f"<path d='M{x0} {y}H{x1}M{x0} {y - 5}v10M{x1} {y - 5}v10' stroke='#ff5a4f' stroke-width='1.5' fill='none'/>" + text((x0 + x1) / 2, y + (-9 if up else 19), words, 13, RED, 600, "middle")


def down(y0, y1, x, words, left=False):
    return f"<path d='M{x} {y0}V{y1}M{x - 5} {y0}h10M{x - 5} {y1}h10' stroke='#ff5a4f' stroke-width='1.5' fill='none'/>" + text(x + (-10 if left else 10), (y0 + y1) / 2 + 5, words, 13, RED, 600, "end" if left else "start")


def burst(x, y, size, color):
    import re
    d = re.search(r"<path[^>]*fill=\"?'?#fff[^>]*d=[\"']([^\"']+)|<path[^>]* d=[\"']([^\"']+)", open(__file__.replace("windows_pictures.py", "logo/oddmail.svg"), encoding="utf-8").read())
    return f"<path transform='translate({x} {y}) scale({size / 1024})' fill='{color}' fill-rule='evenodd' d='{d.group(1) or d.group(2)}'/>"


def switch(system, x, y, accent, ink, on=True):
    w, h, k = dict(windows=(36, 18, 10), mac=(30, 18, 14), linux=(46, 26, 20))[system]
    x -= w
    knob = x + w - h / 2 if on else x + h / 2
    return box(x, y - h / 2, w, h, accent if on else ink, h / 2, "" if on else "opacity='.25'") + f"<circle cx='{knob}' cy='{y}' r='{k / 2}' fill='{'#000' if system == 'windows' and on else '#fff'}'/>"


def settings():
    body = ""
    W, H = 600, 420
    for i, (s, name) in enumerate(SYS):
        a, c = T["app"][s], T["app"][s][MODE]
        k, X = a["textScale"], 70 + i * 690
        r, side = a["radius"], a["sidebar"]
        accent, ink, quiet = c["accentIfNone"], c["text"], c["textSecondary"]
        g = box(0, 0, W, H, c["page"], r["surface"])
        g += f"<clipPath id='w{i}'><rect width='{W}' height='{H}' rx='{r['surface']}'/></clipPath><g clip-path='url(#w{i})'>"
        if s != "windows": g += box(0, 0, side, H, c["sidebar"])
        top = 0
        if s == "mac":
            g += "".join(f"<circle cx='{22 + n * 20}' cy='26' r='6' fill='{q}'/>" for n, q in enumerate(("#ff5f57", "#febc2e", "#28c840")))
            g += box(10, 56, side - 20, 28, c["control"], 14) + word(34, 75, "Find a setting", 12, quiet)
            g += burst(12, 92, 48, solid[0](ink)) + word(66, 113, "OddMail", 13, ink, 700) + word(66, 128, "v1.0.0", 11, quiet)
            y = 146
        else:
            top = 14 if s == "windows" else 10
            g += burst(12, top, 48, solid[0](ink)) + word(68, top + 22, "OddMail", 14 * k, ink, 600) + word(68, top + 39, "v1.0.0", 12 * k, quiet)
            g += box(12, top + 58, side - 20, 32, c["control"], r["control"]) + word(38, top + 79, "Find a setting", 14 * k, quiet)
            y = top + 102
        first = y
        for n, w in enumerate(("General", "Accounts", "Writing", None, "Archive", None, "About")):
            if w is None:
                if s != "mac": g += box(12, y + 7, side - 20, 1, c["line"])
                y += 15; continue
            h = a["menuRow"]
            if n == 0:
                g += box(10, y, side - 18, h, accent if s == "mac" else c["selected"], r["popupItem"])
                if s == "windows": g += box(10, y + h / 2 - 8, 3, 16, accent, 1.5)
            g += word(44, y + h / 2 + 5, w, 14 * k, "#ffffff" if s == "mac" and n == 0 else ink, 600 if n == 0 and s == "mac" else 400)
            g += f"<rect x='21' y='{y + h / 2 - 6}' width='12' height='12' rx='3' fill='none' stroke='{'#fff' if s == 'mac' and n == 0 else solid[0](quiet)}' stroke-width='1.4'/>"
            y += h + (4 if s == "windows" else 0 if s == "mac" else 2)
        px, pw = side + 24, W - side - 48
        if s == "windows":
            g += "".join(word(W - 23 - 46 * n, 21, q, 13, ink, 400, "middle") for n, q in enumerate(("×", "□", "−")))
            g += word(px, 76, "General", 28, ink, 600); y = 90
        elif s == "mac": g += word(px + 70, 32, "General", 15, ink, 700) + box(px, 12, 58, 28, c["control"], 14); y = 52
        else:
            g += word((side + W) / 2, 29, "General", 14 * k, ink, 700, "middle") + "".join(f"<circle cx='{W - 24 - 34 * n}' cy='23' r='12' fill='#fff' fill-opacity='.1'/>" for n in range(3)); y = 46
        yy = y
        for title, rows in (("Startup", (("Launch on startup", "Start OddMail when Windows starts." if s == "windows" else "Open OddMail when you log in.", "on"),
                                         ("Tray icon left click" if s != "mac" else "Menu bar icon left click", "What a click on the icon does.", "New letter"))),
                            ("Sound", (("Sound for new mail", "Plays only while OddMail is hidden.", "off"),))):
            y += 28
            g += word(px + (10 if s == "mac" else 0), y, title, 14 * k, ink, 600 if s != "linux" else 700); y += 10
            h = 64 if s == "windows" else 37 if s == "mac" else 50
            if s != "windows": g += box(px, y, pw, h * len(rows), c["card"], r["card"])
            for n, (t, q, v) in enumerate(rows):
                tx = px + (16 if s == "windows" else 12)
                if s == "windows":
                    h = 68
                    g += box(px, y, pw, h, c["card"], r["card"]) + f"<circle cx='{px + 26}' cy='{y + h / 2}' r='9' fill='none' stroke='{solid[0](ink)}' stroke-width='1.4'/>"
                    tx = px + 52
                elif n: g += box(px + (10 if s == "mac" else 0), y, pw - (20 if s == "mac" else 0), 1, c["line"])
                g += word(tx, y + h / 2 - (2 if s == "mac" else 3), t, 14 * k, ink) + word(tx, y + h / 2 + (12 if s == "mac" else 14), q, 12 * k, quiet)
                if v in ("on", "off"): g += switch(s, px + pw - 14, y + h / 2, accent, solid[0](ink), v == "on")
                else:
                    if s == "windows": g += box(px + pw - 116, y + 18, 104, 32, c["control"], 4)
                    g += word(px + pw - 14, y + h / 2 + 5, v + (" ⌄" if s != "mac" else " ⌃"), 14 * k, ink, 400, "end")
                y += h + (4 if s == "windows" else 0)
        g += "</g>"
        g += {"windows": across(0, side, H + 14, "220", False) + down(0, 32, W + 12, "32") + down(first, first + 36, -12, "36", True) + down(128, 196, W + 12, "68") + across(side, side + 24, H + 14, "24", False),
              "mac": across(0, side, H + 14, "232", False) + down(0, 52, W + 12, "52") + down(first, first + 32, -12, "32", True) + down(90, 127, W + 12, "37"),
              "linux": across(0, side, H + 14, "220", False) + down(0, 46, W + 12, "46") + down(first, first + 38, -12, "38", True) + down(84, 134, W + 12, "50")}[s]
        body += f"<g transform='translate({X} 64)'>" + text(0, -20, name, 20, "#14171a", 600) + g + "</g>"
    save("windows-settings.svg", 2090, 530, body)


def dialog(s, title, words, answers, x, y):
    a, c = T["app"][s], T["app"][s][MODE]
    g = box(0, 0, 448, 156, c["surface"], a["radius"]["surface"]) + word(24, 40, title, 20 * a["textScale"], c["text"], 600) + word(24, 70, words, 14 * a["textScale"], c["text"])
    bx = 448 - 24 - 104 * len(answers) + 8
    for t, kind in answers:
        fill = dict(danger=c["danger"], accent=c["accentIfNone"], plain=c["control"])[kind]
        ink = c["text"] if kind == "plain" else "#000000" if s == "windows" else "#ffffff"
        g += box(bx, 104, 96, 32, fill, a["radius"]["control"]) + word(bx + 48, 125, t, 14 * a["textScale"], ink, 400 if s == "windows" else 600, "middle")
        bx += 104
    return f"<g transform='translate({x} {y})'>{g}</g>"


def label(x, y, words, good):
    return f"<circle cx='{x + 9}' cy='{y - 6}' r='9' fill='{'#0b2fb8' if good else RED}'/><path d='{f'M{x + 4.5} {y - 6}l3.2 3.4 6-6.6' if good else f'M{x + 5.5} {y - 9.5}l7 7m0 -7l-7 7'}' stroke='#fff' stroke-width='2' fill='none' stroke-linecap='round'/>" + text(x + 28, y, words, 16, "#14171a", 600)


def answers():
    q = ("Delete the letter?", "It goes to the Recycle Bin.")
    b = dialog("windows", *q, (("Delete", "danger"), ("Cancel", "plain")), 30, 56) + label(30, 38, "Windows: what it does comes first", True)
    b += dialog("mac", q[0], "It goes to the Trash.", (("Cancel", "plain"), ("Delete", "danger")), 508, 56) + label(508, 38, "Mac and Linux: what it does comes last", True)
    b += dialog("windows", "Are you sure?", "Do you really want to proceed with this action?", (("Yes", "accent"), ("No", "plain")), 986, 56) + label(986, 38, "Doesn't say what will happen", False)
    b += across(30, 478, 232, "448", False) + across(30 + 448 - 24 - 200, 30 + 448 - 24 - 104, 206, "") + text(30 + 448 - 24 - 152, 226, "96 × 32", 13, RED, 600, "middle")
    save("windows-answers.svg", 1464, 268, b)


def toasts():
    c = T["app"]["windows"][MODE]

    def toast(x, y, title, words, good, note, action=None, extra="", w=300, h=None):
        h = h or (112 if action else 68)
        g = box(0, 0, w, h, c["surface"], 8) + word(16, 29, title, 14, c["text"], 600) + word(16, 50, words, 14, c["textSecondary"]) + word(w - 26, 30, "×", 16, c["text"], 400, "middle") + extra
        if action: g += box(16, 66, 104, 32, c["control"], 4) + word(68, 87, action, 14, c["text"], 400, "middle")
        return label(x, 38, note, good) + f"<g transform='translate({x} 56)'>{g}</g>"
    b = toast(30, 0, "Letter sent", "To Jane Doe", True, "Says what happened")
    b += toast(370, 0, "Letter not sent", "It stays in Drafts.", True, "What is safe, what to do", "Try again")
    bad = "<rect width='300' height='68' rx='8' fill='none' stroke='#3fb950' stroke-width='2'/><rect width='5' height='68' fill='#3fb950'/>"
    b += toast(710, 0, "Success! 🎉", "Your letter was sent successfully!", False, "Green, a border, a cheer", extra=bad)
    b += toast(1050, 0, "Error 0x80072EE7", "Operation failed.", False, "Nobody can do anything with it")
    b += across(30, 330, 142, "196 to 360 wide", False)
    save("windows-toasts.svg", 1380, 190, b)


OLIVE = "#5f7a0a"     # OddMail doesn't exist, so its color is not in tokens.json
ROW = dict(windows=68, mac=52, linux=60)


def tile(x, y, size): return f"<rect x='{x}' y='{y}' width='{size}' height='{size}' rx='{size * 0.2266:.1f}' fill='{OLIVE}'/>" + burst(x, y, size, "#fff")


def frame(s, w, h, small=False):
    """A window with its title bar. A small one can only be closed."""
    a, c = T["app"][s], T["app"][s][MODE]
    g, ink = box(0, 0, w, h, c["page"], a["radius"]["surface"]), c["text"]
    if s == "windows": g += "".join(word(w - 23 - 46 * n, 21, q, 13, ink, 400, "middle") for n, q in enumerate("×" if small else "×□−"))
    elif s == "mac": g += "".join(f"<circle cx='{22 + n * 20}' cy='{26 if not small else 16}' r='6' fill='{q if n == 0 or not small else '#4a4a4c'}'/>" for n, q in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    return g


def button(s, x, y, words, main=False, w=96):
    a, c = T["app"][s], T["app"][s][MODE]
    ink = c["text"] if not main else "#000000" if s == "windows" else "#ffffff"
    return box(x, y, w, 32, c["accentIfNone"] if main else c["control"], a["radius"]["control"]) + word(x + w / 2, y + 21, words, 14 * a["textScale"], ink, 400 if s == "windows" else 600, "middle")


def rows(s, x, y, w, all):
    a, c = T["app"][s], T["app"][s][MODE]
    k, h, gap, g = a["textScale"], ROW[s], 4 if s == "windows" else 0, ""
    if not gap: g += box(x, y, w, h * len(all), c["card"], a["radius"]["card"])
    for n, (title, words, control) in enumerate(all):
        top = y + n * (h + gap); mid = top + h / 2
        if gap: g += box(x, top, w, h, c["card"], a["radius"]["card"])
        elif n: g += box(x + 12, top, w - 24, 1, c["line"])
        g += word(x + 16, mid - 3, title, 14 * k, c["text"]) + word(x + 16, mid + 15, words, 12 * k, c["textSecondary"])
        if control == "on": g += switch(s, x + w - 16, mid, c["accentIfNone"], solid[0](c["text"])) + (word(x + w - 62, mid + 5, "On", 14, c["text"], 400, "end") if s == "windows" else "")
        elif control: g += button(s, x + w - 16 - 96, mid - 16, control)
    return g


def dots(x, y, n, at): return "".join(f"<circle cx='{x + 4 + 16 * i}' cy='{y}' r='4' fill='#fff' fill-opacity='{1 if i == at else 0.35}'/>" for i in range(n))


FILES = ("Open letters with OddMail", "When you double-click one.", "Choose")
SIGN_IN = ("Start when you sign in", "So that no letter is missed.", "on")


def welcome(s, asked, pages=1):
    a, c = T["app"][s], T["app"][s][MODE]
    k, top = a["textScale"], dict(windows=28, mac=44, linux=52)[s]
    g = frame(s, 520, 560, True) + tile(32, top, 56) + word(32, top + 98, "Welcome to OddMail", 28 * k, c["text"], 600)
    g += word(32, top + 128, "Write a letter, press Send, and see when it was read.", 14 * k, c["textSecondary"]) + rows(s, 32, top + 154, 456, asked)
    return g + (dots(32, 520, pages, 0) if pages > 1 else "") + button(s, 392, 504, "Next" if pages > 1 else "Start", True)


def trying(s):
    a, c = T["app"][s], T["app"][s][MODE]
    g = frame(s, 520, 560, True) + word(32, 58, "Try it", 28, c["text"], 600) + word(32, 88, "Press the shortcut, write a line, and press Enter.", 14, c["textSecondary"])
    g += rows(s, 32, 114, 456, (("Shortcut", "Click the box to press other keys.", "Alt + M"),)) + box(32, 202, 456, 132, c["card"], 4) + word(48, 230, "To: yourself", 12, c["textSecondary"]) + word(48, 256, "See you at eight.", 14, c["text"]) + box(152, 243, 1.5, 18, c["text"])
    g += word(32, 362, "OddMail waits next to the clock.", 12, c["textSecondary"])
    return g + dots(32, 520, 2, 1) + button(s, 288, 504, "Back") + button(s, 392, 504, "Start", True)


def bad_start():
    c = T["app"]["windows"][MODE]
    main = frame("windows", 420, 300) + word(24, 60, "Letters", 28, c["text"], 600)
    g = f"<g transform='translate(130 0)' opacity='.75'>{main}</g><g transform='translate(0 70)'>" + frame("windows", 430, 420, True) + burst(24, 20, 60, "#fff") + word(28, 116, "Welcome to OddMail", 26, c["text"], 600)
    g += rows("windows", 28, 134, 374, (("Look for updates", "Once a day.", "on"), ("Your name", "On your letters.", "Nobody"), ("Dark pages", "Easier on the eyes.", "Off")))
    return g + dots(28, 390, 4, 0) + button("windows", 102, 374, "Skip setup") + button("windows", 206, 374, "Later") + button("windows", 310, 374, "Next", True, 92) + "</g>"


def start():
    at = lambda x, y, g: f"<g transform='translate({x} {y})'>{g}</g>"
    b = label(60, 38, "One page. The same places in every app", True) + at(60, 60, welcome("windows", (FILES, SIGN_IN)) + across(0, 520, 574, "520", False) + down(0, 560, 532, "560") + down(28, 84, -12, "56", True))
    b += label(700, 38, "The same on a Mac", True) + at(700, 60, welcome("mac", (FILES, SIGN_IN)))
    b += label(60, 708, "With a shortcut there is a second page, where you use it", True) + at(60, 730, trying("windows") + across(392, 488, 552, "96", False))
    b += label(700, 708, "Two windows, no tile, four pages, questions nobody has", False) + at(700, 730, bad_start())
    save("windows-start.svg", 1290, 1330, b)


def side(s, h, items, chosen=0, search="Find a letter", version="v1.0.0"):
    """The sidebar from top to bottom. None is a line."""
    a, c = T["app"][s], T["app"][s][MODE]
    k, w, ink, quiet, r, marks = a["textScale"], a["sidebar"], c["text"], c["textSecondary"], a["radius"], {}
    g = box(0, 0, w, h, c["sidebar"], r["surface"]) + box(w - 20, 0, 20, h, c["sidebar"]) if s != "windows" else ""
    y = 62 if s == "mac" else 14 if s == "windows" else 10
    field = lambda y: box(12, y, w - 24, 28 if s == "mac" else 32, c["control"], 14 if s == "mac" else r["control"]) + word(38, y + (19 if s == "mac" else 21), search, 14 * k, quiet) + f"<circle cx='25' cy='{y + (13 if s == 'mac' else 15)}' r='4.5' fill='none' stroke='{solid[0](quiet)}' stroke-width='1.4'/>"
    if s == "mac" and search: g += field(56); y = 94
    g += burst(12, y, 48, solid[0](ink)) + word(68, y + 22, "OddMail", 14 * k, ink, 600) + word(68, y + 39, version, 12 * k, quiet); y += 58
    if s != "mac" and search: g += field(y); y += 44
    marks["first"] = y
    for n, words in enumerate(items):
        if words is None: g += box(12, y + 7, w - 24, 1, c["line"]); y += 15; continue
        height, on, mac = a["menuRow"], n == chosen, s == "mac"
        if on: g += box(10, y, w - 20, height, c["accentIfNone"] if mac else c["selected"], r["popupItem"]) + (box(10, y + height / 2 - 8, 3, 16, c["accentIfNone"], 1.5) if s == "windows" else "")
        g += word(44, y + height / 2 + 5, words, 14 * k, "#ffffff" if mac and on else ink) + f"<rect x='21' y='{y + height / 2 - 6}' width='12' height='12' rx='3' fill='none' stroke='{'#fff' if mac and on else solid[0](quiet)}' stroke-width='1.4'/>"
        y += height + (4 if s == "windows" else 0 if mac else 2)
    return g


GOOD = ("Letters", "Drafts", "Archive", None, "Settings", "About")


def main_window(s, w, h, inside, **more):
    a, c = T["app"][s], T["app"][s][MODE]
    bar = frame(s, w, h)
    return box(0, 0, w, h, c["page"], a["radius"]["surface"]) + (bar + side(s, h, **more) if s == "windows" else bar + side(s, h, **more) + frame(s, 0, 0)) + inside


def sidebar():
    at = lambda x, y, g: f"<g transform='translate({x} {y})'>{g}</g>"
    c, W, H = T["app"]["windows"][MODE], 600, 380
    def letters(x, k=1, title=76):
        g = word(x, title, "Letters", 28 * k, c["text"], 600) + word(x, title + 32, "12 letters", 12, c["textSecondary"]) + button("windows", W - 24 - 110, title + 12, "Newest ⌄", w=110)
        for n, (who, what) in enumerate((("Jane Doe", "See you at eight"), ("Tom R.", "The samples arrived"), ("Maria Keller", "Invoice 2041"))):
            g += box(x, title + 56 + n * 60, W - 24 - x, 56, c["card"], 4) + word(x + 16, title + 80 + n * 60, who, 14, c["text"]) + word(x + 16, title + 98 + n * 60, what, 12, c["textSecondary"])
        return g
    b = label(60, 38, "Windows, and Linux in the same order", True) + at(60, 60, main_window("windows", W, H, letters(244), items=GOOD) + across(0, 220, H + 14, "220", False) + down(72, 104, -12, "32", True) + down(116, 152, W + 12, "36"))
    b += label(780, 38, "On a Mac the search comes first", True) + at(780, 60, main_window("mac", W, H, letters(256, 0.55, 40), items=GOOD) + across(0, 232, H + 14, "232", False))
    b += label(60, 528, "No search, and Settings is spread over the sidebar", False) + at(60, 550, main_window("windows", W, 340, letters(244), items=("Letters", None, "General", "Files", "Sending", None, "About"), search=None))
    b += label(780, 528, "The search is on the page, the version has no v", False) + at(780, 550, main_window("windows", W, 340, letters(244) + box(320, 88, 120, 32, c["control"], 4) + word(334, 109, "Find", 14, c["textSecondary"]), items=("Letters", "Drafts", "Settings", "Archive", "About"), search=None, version="1.0.0"))
    save("windows-sidebar.svg", 1450, 930, b)


def empty():
    at = lambda x, g: f"<g transform='translate({x} 60)'>{g}</g>"
    c, W, H = T["app"]["windows"][MODE], 440, 330
    def page(title, words, do=None, y=130):
        g = frame("windows", W, H) + word(W / 2, y, title, 20, c["text"], 600, "middle") + word(W / 2, y + 28, words, 14, c["textSecondary"], 400, "middle")
        return g + (button("windows", W / 2 - 60, y + 46, do, True, 120) if do else "")
    b = label(30, 38, "A list: what comes, and how", True) + at(30, page("No letters yet", "Press Write, and what you send is here."))
    b += label(500, 38, "A window that starts with a file", True) + at(500, page("Drop letters here", "Or a whole folder of them.", "Choose files"))
    bad = box(24, 50, W - 48, 180, c["card"], 8, "stroke='#fff' stroke-opacity='.4' stroke-dasharray='7 6'") + box(24, 246, W - 48, 60, c["card"], 4) + word(40, 281, "Write from the right-click menu too", 14, c["text"]) + button("windows", W - 136, 260, "Turn on")
    bad += f"<path d='M{W / 2 - 20} 78h40v26h-40zl20 16 20-16' fill='none' stroke='#fff' stroke-width='2.5'/>"
    b += label(970, 38, "A box, a picture, a joke, and an offer", False) + at(970, frame("windows", W, H) + bad + word(W / 2, 142, "It's lonely in here!", 20, c["text"], 600, "middle") + word(W / 2, 170, "Get started by adding your first letter.", 14, c["textSecondary"], 400, "middle"))
    save("windows-empty.svg", 1440, 420, b)


for make in (settings, answers, toasts, start, sidebar, empty): make()
