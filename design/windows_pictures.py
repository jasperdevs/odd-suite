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


for make in (settings, answers, toasts): make()
