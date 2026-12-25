"""Makes tokens.css and tokens.xaml from tokens.json: python build.py (or --check, which only says whether they are up to date)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "tokens.json"), encoding="utf-8"))
NOTE = "Made from tokens.json by build.py. Do not change it here."
dash = lambda name: re.sub(r"([A-Z]|\d+)", lambda m: ("-" if m.group(1).isalpha() else "") + m.group(1).lower(), name)
first = lambda name: name[0].upper() + name[1:]


def css():
    s, out = T["site"], [f"/* {NOTE} */", ":root {", "  color-scheme: light dark;"]
    out += [f"  --brand-{dash(k)}: {v};" for k, v in T["brand"].items()]
    out += [f"  --{dash(k)}: {v};" for k, v in s["light"].items()]
    for group in ("font", "weight", "size", "space", "radius", "motion"):
        for k, v in s[group].items():
            out.append(f"  --{group}{'' if k == 'default' else '-' + dash(k)}: {v};")
    out += ["}", "", "@media (prefers-color-scheme: dark) {", "  :root {"] + [f"    --{dash(k)}: {v};" for k, v in s["dark"].items()] + ["  }", "}", ""]
    # OddSnap's own style sheet has shorter names. With these, its rules work with this file unchanged.
    out += ["/* The names in OddSnap's index.css. */", ":root {", "  --gap: var(--space-gap);", "  --slow: var(--motion-slow);", "  --spring: var(--motion-spring);", "}", ""]
    return "\n".join(out)


def color(text):
    return "#" + (text[7:9] + text[1:7] if len(text) == 9 else text[1:]).upper()     # XAML has the transparency first


def xaml():
    a = T["app"]
    out = [f"<!-- {NOTE} -->", '<ResourceDictionary xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"',
           '                    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml" xmlns:sys="clr-namespace:System;assembly=mscorlib">']
    out += [f'    <Color x:Key="OddBrand{first(k)}Color">{color(v)}</Color>' for k, v in T["brand"].items()]
    out += [f'    <SolidColorBrush x:Key="OddBrand{first(k)}Brush" Color="{color(v)}" />' for k, v in T["brand"].items()]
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
    if "--check" in sys.argv and stale: sys.exit(f"Run design/build.py: {', '.join(stale)} is not what tokens.json says.")
    print("tokens.css and tokens.xaml are up to date")


main()
