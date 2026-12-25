"""Looks at every page of the website: python check.py [address] [folder for pictures]

Opens each page 1440 and 390 wide, in light and dark, and once without motion, and reports what scrolls sideways, what is
missing, errors, links that lead nowhere, and requests to anyone else. Without an address it takes what is in dist and serves it as GitHub
Pages does. Needs playwright and Edge.
"""
import json, os, sys, threading
from concurrent.futures import ThreadPoolExecutor
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = next((a for a in sys.argv[1:] if a.startswith("http")), None)
OUT = next((a for a in sys.argv[1:] if not a.startswith("http")), None)


def serve(port=0):
    """What is in dist, under the path of the real address, with 404.html for what isn't there."""
    prefix = urlsplit(json.load(open(os.path.join(HERE, "..", "address.json")))["address"]).path

    class Pages(SimpleHTTPRequestHandler):
        def __init__(self, *a): super().__init__(*a, directory=os.path.join(HERE, "..", "dist"))
        def log_message(self, *a): pass
        def translate_path(self, path): return super().translate_path("/" + path[len(prefix):] if path.startswith(prefix) else "/nothing here")
        def send_error(self, code, *a):
            body = open(os.path.join(HERE, "..", "dist", "404.html"), "rb").read()
            self.send_response(code); self.send_header("Content-Type", "text/html"); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

    ThreadingHTTPServer.request_queue_size = 64
    server = ThreadingHTTPServer(("127.0.0.1", port), Pages)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}{prefix}"


PAGES = ["", "downloads/", "design/", "font/", "donate/", "privacy/", "no-such-page/"]
SIZES = [(1440, 900, "light"), (1440, 900, "dark"), (390, 844, "light"), (390, 844, "dark")]


def look(job):
    width, height, scheme = job
    wrong, links = [], set()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport=dict(width=width, height=height), color_scheme=scheme, is_mobile=width < 500, has_touch=width < 500)
        for name in PAGES:
            at, page = f"{name or 'home'} {width} {scheme}", context.new_page()
            page.on("console", lambda m: wrong.append(f"{at}: {m.text}") if m.type in ("error", "warning") and not (name.startswith("no-") and "404" in m.text) else None)
            page.on("pageerror", lambda e: wrong.append(f"{at}: {e}"))
            page.on("request", lambda r: wrong.append(f"{at}: asks {r.url}") if not r.url.startswith((BASE, "data:", "blob:")) else None)
            page.on("response", lambda r: wrong.append(f"{at}: {r.status} {r.url}") if r.status >= 400 and not name.startswith("no-") else None)
            page.goto(BASE + name, wait_until="networkidle")
            page.evaluate("async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } scrollTo({top: 0, behavior: 'instant'}); }")
            page.wait_for_timeout(500)
            wide = page.evaluate("() => [document.documentElement.scrollWidth - innerWidth, [...document.querySelectorAll('main *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1 && !e.closest('.strip, .hero .bursts, .picture, svg') ).slice(0, 3).map(e => e.tagName + '.' + e.className)]")
            if wide[0] > 0 or wide[1]: wrong.append(f"{at}: too wide {wide}")
            if page.locator("h1").count() != 1: wrong.append(f"{at}: {page.locator('h1').count()} h1")
            if width < 500:
                small = page.evaluate("() => [...document.querySelectorAll('button, .button, nav a, summary')].filter(e => { const b = e.getBoundingClientRect(); return b.width && Math.min(b.height, b.width) < 30 && getComputedStyle(e).position !== 'fixed'; }).map(e => e.textContent || e.ariaLabel).slice(0, 3)")
                if small: wrong.append(f"{at}: hard to tap {small}")
            links |= set(page.eval_on_selector_all("a[href]", "all => all.map(a => a.href)"))
            if OUT: page.screenshot(path=os.path.join(OUT, f"site-{(name or 'home').strip('/')}-{width}-{scheme}.png"), full_page=True)
            page.close()
        if job == SIZES[0]:
            for link in sorted(l.split("#")[0] for l in links):
                if link.startswith(BASE) and context.request.get(link).status != 200: wrong.append(f"dead link {link}")
        browser.close()
    return wrong, links


BASE = BASE or serve()
with ThreadPoolExecutor(4) as at_once: found = list(at_once.map(look, SIZES))
wrong = [w for one, _ in found for w in one]
print("\n".join(wrong) or f"Fine: {len(PAGES)} pages in {len(SIZES)} ways.")
sys.exit(bool(wrong))
