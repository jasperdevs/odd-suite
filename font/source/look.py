"""Shows the font: python look.py [picture folder]. Needs playwright and Edge. For looking only, nothing depends on it."""
import base64, os, sys
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
font = base64.b64encode(open(os.path.join(HERE, "..", "Oddface-Regular.woff2"), "rb").read()).decode()
CSS = f"<style>@font-face{{font-family:O;src:url(data:font/woff2;base64,{font})}}body{{margin:24px;font-family:O;font-size:64px;line-height:1.25;color:#14171a;background:#fff}}small{{font-size:18px;display:block}}</style>"
SHEETS = {
    "all": "ABCDEFGHIJKLM<br>NOPQRSTUVWXYZ<br>abcdefghijklm<br>nopqrstuvwxyz<br>0123456789 $€£¥¢<br>.,:;!?¡¿…·•'\"‘’“”‚„«»‹›<br>-–—_()[]{}/\\|¦@&amp;#%*†‡§¶<br>+−×÷=≠±&lt;&gt;≤≥~^°ªº¹²³½¼¾©®™<br>←↑→↓∞✓ßæœÆŒðÐþÞøØłŁđĐħĦ",
    "accents": "ÀÁÂÃÄÅĀĂĄĆĈĊČÇĎ ĒĔĖĘĚÈÉÊË<br>ĜĞĠĢĤĨĪĬĮİÌÍÎÏĴĶĹĻĽ<br>ŃŅŇÑŌŎŐÒÓÔÕÖŔŖŘŚŜŞŠȘŢŤȚ<br>ŨŪŬŮŰŲÙÚÛÜŴŶŸÝŹŻŽ<br>àáâãäåāăąćĉċčçďēĕėęěèéêë<br>ĝğġģĥĩīĭįìíîïıĵķĺļľńņňñ<br>ōŏőòóôõöŕŗřśŝşšșţťț<br>ũūŭůűųùúûüŵŷÿýźżž<br>ẠẢẤẦẨẪẬẮẰẶẸẾỀỂỄỆỊỌỐỒỔỖỘỚỢỤỨỪỰỲỴỶỸ<br>ạảấầẩẫậắằặẹếềểễệịọốồổỗộớợụứừựỳỵỷỹ",
    "words": "OddConverter OddPDFs OddKeys<br>OddClipboard OddUninstaller<br>OddVoice OddExplorer OddSuite<br>OddDownloader OddSnap<br>Take your first screenshot<br>Tylko Avatar WAVE LTV Type Yo To. AVOWAL<br>The quick brown fox jumps over 13 lazy dogs<br>Přátelé žluťoučký kůň Größe garçon señor Việt<br>26,846 downloads, 19 MB, 0.1 s, 35 MB, 100%",
    "small": "".join(f"<div style='font-size:{s}px'>{s} px: Your new favorite free apps, all in one place. OddSuite 0123456789</div>" for s in (48, 32, 24, 18, 14, 12)),
}
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True); g = b.new_page(viewport=dict(width=1500, height=500))
    for name, body in SHEETS.items():
        g.set_content(CSS + body); g.wait_for_timeout(200); g.screenshot(path=os.path.join(OUT, f"font-{name}.png"), full_page=True)
    b.close()
