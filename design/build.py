"""Makes tokens.css, tokens.xaml and the colors in logo/logo.py and check_site.py from tokens.json: python build.py (or --check, which only says whether they are up to date)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "tokens.json"), encoding="utf-8"))
SHOWN = {n: c for n, c in T["apps"].items() if n not in T["resting"]}     # an app that rests keeps its color, but no site or window gets it
NOTE = "Made from tokens.json by build.py. Do not change it here."
dash = lambda name: re.sub(r"([A-Z]|\d+)", lambda m: ("-" if m.group(1).isalpha() else "") + m.group(1).lower(), name)
first = lambda name: name[0].upper() + name[1:]


def app_css(c):
    """The color of one app: its shades, and what is made from them, first for light, then for dark."""
    shades = {("brand-color" if k == "color" else f"brand-{dash(k)}"): v for k, v in c.items() if k not in ("band", "raised", "raisedOnBand")}
    light = {"main": c["solid"], "main-over": c["over"], "on-main": "#ffffff", "name": c["solid"], "band": c["band"], "raised": c["raised"], "raised-on-band": c["raisedOnBand"], "behind": f"color-mix(in srgb, {c['solid']} 7.5%, transparent)"}
    dark = {"main": c["soft"], "main-over": c["faint"], "on-main": c["onSoft"], "name": "#ffffff", "behind": f"color-mix(in srgb, {c['pale']} 12%, transparent)"}
    return shades | light, dark


def css():
    s, line = T["site"], lambda d, gap: [f"{gap}{k if k.startswith('--') else '--' + k}: {v};" for k, v in d.items()]
    apps = {n: app_css(c) for n, c in SHOWN.items()}
    out = [f"/* {NOTE}", "", '   Say which app the site is for: <html data-app="OddDownloader">. Without it you get OddSnap. It works on a part of a page too. */', ":root {", "  color-scheme: light dark;"]
    out += [f"  --brand-{dash(k)}: {v};" for k, v in T["brand"].items()] + [f"  --{dash(k)}: {v};" for k, v in s["light"].items()]
    for group in ("font", "weight", "size", "space", "radius", "motion"):
        for k, v in s[group].items():
            out.append(f"  --{group}{'' if k == 'default' else '-' + dash(k)}: {v};")
    out += ["}", ""]
    for i, (n, (light, _)) in enumerate(apps.items()): out += [f'{":root, " if not i else ""}[data-app="{n}"] {{'] + line(light, "  ") + ["}", ""]
    out += ["@media (prefers-color-scheme: dark) {", "  :root {"] + [f"    --{dash(k)}: {v};" for k, v in s["dark"].items() if k not in ("band", "raised", "raisedOnBand")] + ["  }"]
    for i, (n, (_, dark)) in enumerate(apps.items()): out += [f'  {":root, " if not i else ""}[data-app="{n}"] {{'] + line(dark, "    ") + ["  }"]
    out += ["  :root, [data-app] {"] + [f"    --{dash(k)}: {s['dark'][k]};" for k in ("band", "raised", "raisedOnBand")] + ["  }", "}", ""]
    # The site you copy from OddSnap calls them blue. These names keep its rules working in every color.
    old = {"blue": "main", "blue-over": "main-over", "on-blue": "on-main", "brand": "name", "faint": "behind", "brand-blue": "brand-solid", **{f"brand-blue-{k}": f"brand-{k}" for k in ("dark", "light", "pale", "soft", "faint")}}
    out += ["/* The names in OddSnap's index.css. */", ":root, [data-app] {"] + [f"  --{k}: var(--{v});" for k, v in old.items()] + ["}", ":root {", "  --gap: var(--space-gap);", "  --slow: var(--motion-slow);", "  --spring: var(--motion-spring);", "}", ""]
    return "\n".join(out)


def contrast(a, b):
    light = [sum(w * (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for w, c in zip((0.2126, 0.7152, 0.0722), (int(x[i:i + 2], 16) / 255 for i in (1, 3, 5)))) for x in (a, b)]
    return (max(light) + 0.05) / (min(light) + 0.05)


def unreadable():
    """Every pair of text and ground that a website uses. Each needs 4.5."""
    out, dark = [], T["site"]["dark"]
    for n, c in T["apps"].items():
        for text, ground, what in (("#ffffff", c["solid"], "white on solid"), ("#ffffff", c["over"], "white on over"), ("#ffffff", c["light"], "white on light"), (c["solid"], c["band"], "solid on band"),
                                   (c["soft"], dark["paper"], "soft on dark paper"), (c["soft"], dark["raisedOnBand"], "soft on a dark raised part"), (c["onSoft"], c["soft"], "onSoft on soft"), (c["onSoft"], c["faint"], "onSoft on faint"),
                                   (T["site"]["light"]["quiet"], c["band"], "quiet on band")):
            if contrast(text, ground) < 4.495: out.append(f"{n}: {what} has {contrast(text, ground):.2f}, needs 4.5")
        if contrast("#ffffff", c["color"]) < 3: out.append(f"{n}: the white logo can hardly be seen on {c['color']}")
    return out


def color(text):
    return "#" + (text[7:9] + text[1:7] if len(text) == 9 else text[1:]).upper()     # XAML has the transparency first


def xaml():
    a = T["app"]
    out = [f"<!-- {NOTE} -->", '<ResourceDictionary xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"',
           '                    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml" xmlns:sys="clr-namespace:System;assembly=mscorlib">']
    out += [f'    <Color x:Key="OddBrand{first(k)}Color">{color(v)}</Color>' for k, v in T["brand"].items()]
    out += [f'    <SolidColorBrush x:Key="OddBrand{first(k)}Brush" Color="{color(v)}" />' for k, v in T["brand"].items()]
    # The colors of the apps are for a tile that is drawn in a window, as in the first start. They are not the accent.
    out += [f'    <Color x:Key="{n}{first(k)}">{color(c[k])}</Color>' for n, c in SHOWN.items() for k in ("color", "solid", "soft")]
    for group, name in (("text", "TextSize"), ("icon", "IconSize"), ("size", "Size")):
        out += [f'    <sys:Double x:Key="Odd{name}{first(k)}">{v}</sys:Double>' for k, v in a[group].items()]
    for system in ("windows", "mac", "linux"):
        out += [f'    <CornerRadius x:Key="Odd{first(system)}Radius{first(k)}">{v}</CornerRadius>' for k, v in a[system]["radius"].items()]
        out += [f'    <sys:Double x:Key="Odd{first(system)}{first(k)}">{v}</sys:Double>' for k, v in a[system].items() if isinstance(v, (int, float))]
        for mode in ("light", "dark"):
            out += [f'    <SolidColorBrush x:Key="Odd{first(system)}{first(mode)}{first(k)}Brush" Color="{color(v)}" />' for k, v in a[system][mode].items()]
    return "\n".join(out + ["</ResourceDictionary>", ""])


def main():
    stale = []
    for name, text in (("tokens.css", css()), ("tokens.xaml", xaml())):
        path = os.path.join(HERE, name)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if old != text: stale.append(name)
        if "--check" not in sys.argv:
            with open(path, "w", encoding="utf-8", newline="\n") as f: f.write(text)
    # These two are copied into other repositories alone, so they have the colors in them.
    for name, top, row in (("logo/logo.py", "COLORS", lambda n, c: f'    "{n}": ("{c["color"]}", "{c["light"]}"),\n'),
                           ("check_site.py", "GROUNDS", lambda n, c: f'    "{n}": {json.dumps(list(dict.fromkeys(c[k] for k in ("solid", "color", "dark", "light"))))},\n')):
        path = os.path.join(HERE, *name.split("/"))
        old = open(path, encoding="utf-8").read()
        table = top + " = {\n" + "".join(row(n, c) for n, c in T["apps"].items()) + "}\n"
        new = re.sub(top + r" = \{\n.*?^\}\n", lambda m: table, old, flags=re.S | re.M)
        if new != old:
            stale.append(name)
            if "--check" not in sys.argv:
                with open(path, "w", encoding="utf-8", newline="\n") as f: f.write(new)
    if unreadable(): sys.exit("\n".join(unreadable()))
    if "--check" in sys.argv and stale: sys.exit(f"Run design/build.py: {', '.join(stale)} is not what tokens.json says.")
    print("tokens.css, tokens.xaml and the colors in logo.py and check_site.py are up to date, and all text can be read")


main()
