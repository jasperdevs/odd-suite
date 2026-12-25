"""Asks GitHub how far every app is, and writes data/family.json, logos/, and the table in README.md.

    python scripts/update.py          (needs numpy and pillow; GITHUB_TOKEN if it runs often)

data/apps.json says which apps there are. Everything else comes from GitHub:
  released   there is a release that is not a draft or a test version, with files to download
  works      the repository has source code
  coming     anything else
  An app with "wait" in apps.json is never released, even if there are files: the owner says when it is good enough.
  An app under "resting" in design/tokens.json is left out, whatever GitHub says.
  web        the app has "open" in apps.json, the address where it runs in the browser, and that answers
Measured speeds come from docs-internal/SPEED.md of the app, see "Speed" in design/website.md.
A website is linked only if it answers. If GitHub doesn't answer, nothing is changed.
"""
import json, os, re, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "design", "logo"))
import logo as L

OWNER = "jasperdevs"
SITE = "https://jasperdevs.github.io/odd-suite/"
STATES = {"released": "Released", "works": "In the works", "coming": "Coming", "web": "In your browser"}


def get(url, api=True):
    """The answer, or None if it doesn't exist. Any other trouble stops the script."""
    head = {"User-Agent": "odd-suite"}
    if api and os.environ.get("GITHUB_TOKEN"): head["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=30) as r: return r.read()
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise


def api(path):
    answer = get(f"https://api.github.com/repos/{OWNER}/{path}")
    return answer and json.loads(answer)


def system_of(file):
    """Which system and chip a file is for, from its name, as OddSnap names them. None for anything else."""
    n = file.lower()
    if n.endswith((".sha256", ".txt", ".json", ".sig", ".asc", ".zsync", ".blockmap", ".xml")): return None
    system = "windows" if n.endswith((".exe", ".msi", ".msix")) or "win" in n.replace("darwin", "") else "mac" if n.endswith((".dmg", ".pkg")) or re.search("mac|osx|darwin", n) else "linux" if n.endswith((".appimage", ".deb", ".rpm", ".flatpak")) or "linux" in n else None
    if not system: return None
    return system, "arm64" if re.search("arm64|aarch64|silicon", n) else "x64"


def files_of(release):
    """One file per system and chip: the installer before the portable one."""
    best = {}
    rank = lambda n: (0 if "setup" in n or n.endswith((".dmg", ".appimage")) else 1 if n.endswith((".msi", ".deb", ".pkg")) else 2 if n.endswith((".exe", ".rpm")) else 3, "portable" in n)
    for a in release["assets"]:
        key = system_of(a["name"])
        if key and (key not in best or rank(a["name"].lower()) < rank(best[key]["name"].lower())): best[key] = a
    return [{"system": s, "chip": c, "url": a["browser_download_url"], "mb": round(a["size"] / 1e6, 1)} for (s, c), a in sorted(best.items())]


def answers(url):
    try: return get(url, api=False) is not None
    except Exception: return False


def milliseconds(text):
    """"8 ms", "1.2 s", or "3 min"."""
    m = re.fullmatch(r"([\d.,]*\d)\s*(ms|s|min)", text.strip())
    return m and float(m[1].replace(",", "")) * {"ms": 1, "s": 1000, "min": 60000}[m[2]]


def speeds(app, page):
    """The measurements an app shows: tables between <!-- speed --> and <!-- /speed -->, each with a line of how."""
    link, out = f"https://github.com/{OWNER}/{app['repo']}/blob/HEAD/docs-internal/SPEED.md", []
    for part in re.findall(r"<!-- speed -->(.*?)<!-- /speed -->", page, re.S):
        rows = [[c.strip(" *`") for c in line.strip().strip("|").split("|")] for line in part.splitlines() if line.strip().startswith("|")]
        how = " ".join(line.strip() for line in part.splitlines() if line.strip() and not line.strip().startswith("|"))
        runs = [dict(name=r[0], ms=milliseconds(r[1])) for r in rows[2:] if len(r) > 1]
        # Without what, how, and a time for each there is nothing to believe, so it is left out.
        if len(rows) < 3 or not how or not runs or any(not r["ms"] for r in runs) or not runs[0]["name"].startswith(app["name"]):
            print(f"  {app['name']}: a table in SPEED.md is not as design/website.md says"); continue
        out.append(dict(what=rows[0][0], runs=runs, how=re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", how), source=link))
    return out


def update_logo(app):
    """Takes the newest logo that passes the check, on a clean tile."""
    if "logo" not in app: return             # OddSnap's is the one the others are measured by, see design/logo
    out, color = os.path.join(ROOT, "logos", app["repo"] + ".svg"), L.color_of(app["name"])
    svg = get(f"https://raw.githubusercontent.com/{OWNER}/{app['repo']}/HEAD/{app['logo']}", api=False)
    if not svg: return print(f"  {app['name']}: no logo at {app['logo']}")
    temp = out.replace(".svg", ".new.svg")
    open(temp, "wb").write(svg)
    try:
        logo = L.Logo(temp)
        if not logo.lines and svg.count(b"<path") == 1:          # only the shape, without a tile: put it on one
            open(temp, "wb").write(re.sub(rb'fill="(#\w+|currentColor)"', b"", svg).replace(b"<path", b'<path fill="#fff"'))
            logo = L.Logo(temp)
        points = [p for l in logo.lines for p in l]
        if points:                                               # too close to the edge, or drawn without a tile: make it fit
            x0, x1, y0, y1 = (f(p[i] for p in points) for i in (0, 1) for f in (min, max))
            if min(x0, y0, L.TILE - x1, L.TILE - y1) < 92 or logo.ground is None:
                k = min(816 / (x1 - x0), 816 / (y1 - y0))
                logo.lines = [[((x - (x0 + x1) / 2) * k + 512, (y - (y0 + y1) / 2) * k + 512) for x, y in l] for l in logo.lines]
        d = L.path_of(logo)
        if not d: return print(f"  {app['name']}: no white shape in its logo")
        open(temp, "w").write(L.logo_svg(d, color))         # always on the tile of the family, in the app's own color
        fine = L.check(temp, color, say=lambda *a: None)
        if not fine: print(f"  {app['name']}: its logo breaks a rule, see logo.py check")
        if fine or not os.path.exists(out): open(out, "w", encoding="utf-8", newline="\n").write(L.logo_svg(d, color))
    finally: os.remove(temp)


def look_at(app):
    repo = api(app["repo"])
    out = dict(name=app["name"], repo=app["repo"], about=app["about"], state="coming", source=repo and repo["html_url"], site=None, open=None, version=None, date=None, files=[], speed=[], stars=repo["stargazers_count"] if repo else 0)
    if not repo: return out
    release = api(app["repo"] + "/releases/latest")          # GitHub leaves out drafts and test versions here
    files = files_of(release) if release and not app.get("wait") else []
    if release and app.get("wait"): print(f"  {app['name']}: has a release, but apps.json says that it waits")
    if files: out.update(state="released", version=release["tag_name"].lstrip("v"), date=release["published_at"][:10], files=files)
    elif app.get("open") and answers(app["open"]): out.update(state="web", open=app["open"])
    elif api(app["repo"] + "/contents/src"): out["state"] = "works"
    page = get(f"https://raw.githubusercontent.com/{OWNER}/{app['repo']}/HEAD/docs-internal/SPEED.md", api=False)
    if page: out["speed"] = speeds(app, page.decode("utf-8"))
    site = app.get("site") or repo.get("homepage")
    if site and answers(site): out["site"] = site
    update_logo(app)
    return out


def shown(ms):
    return f"{ms:.3g} ms" if ms < 1000 else f"{ms / 1000:.3g} s" if ms < 60000 else f"{ms / 60000:.3g} min"


def table(apps):
    rows = ["| | App | | State | |", "|---|---|---|---|---|"]
    names = dict(windows="Windows", mac="Mac", linux="Linux")
    for a in apps:
        links = [f"[Website]({a['site']})"] if a["site"] else []
        if a["source"]: links.append(f"[Source]({a['source']})")
        state = STATES[a["state"]]
        if a["state"] == "released":
            have = [names[s] for s in names if any(f["system"] == s for f in a["files"])]
            state = f"[Download {a['version']}]({a['source']}/releases/latest)<br>{', '.join(have)}"
        if a["state"] == "web": state = f"[Open]({a['open']})<br>{state}"
        fast = "".join(f"<br>{s['what']}: {', '.join(r['name'] + ' ' + shown(r['ms']) for r in s['runs'])}. [Measured]({s['source']})" for s in a["speed"][:1])
        rows.append(f"| <img src=\"logos/{a['repo']}.svg\" width=\"48\" alt=\"\"> | **{a['name']}** | {a['about']}{fast} | {state} | {' · '.join(links)} |")
    return "\n".join(rows)


def main():
    read = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding="utf-8"))
    resting = read("design", "tokens.json")["resting"]          # see design/resting: nothing public shows these
    with ThreadPoolExecutor(10) as at_once: apps = list(at_once.map(look_at, [a for a in read("data", "apps.json") if a["name"] not in resting]))
    with open(os.path.join(ROOT, "data", "family.json"), "w", encoding="utf-8", newline="\n") as f: json.dump(apps, f, indent=2, ensure_ascii=False); f.write("\n")
    file = os.path.join(ROOT, "README.md"); text = open(file, encoding="utf-8").read()
    new, found = re.subn(r"(<!-- apps -->\n).*?(<!-- /apps -->)", lambda m: m[1] + table(apps) + "\n" + m[2], text, flags=re.S)
    if not found: sys.exit("README.md has lost its <!-- apps --> marks, so the table has no place")
    if new != text: open(file, "w", encoding="utf-8", newline="\n").write(new)
    for a in apps: print(f"{a['name']}: {a['state']}{' ' + a['version'] if a['version'] else ''}, {len(a['files'])} files, site {a['site']}")


if __name__ == "__main__": main()
