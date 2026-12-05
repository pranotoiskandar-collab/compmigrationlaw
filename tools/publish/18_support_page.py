"""The "Why we need you" page (/support/): rebuild it from the data and link it from the main menu.

1. Runs build/support-page/support.py, which recounts every number on the page and writes its
   Indonesian (site/assets/lang-support.js) and the homepage band (site/support/home-band.inc,
   placed by tools/warm_look.py).
2. Adds "Support us" after "Volunteer" in the main menu of every page (Indonesian "Dukung kami"
   is in id-extra.json), and loads lang-support.js on the homepage for the band.
3. Adds /support/ to sitemap.xml and llms.txt.
Safe to run more than once. The HTML in the repository is not changed.
"""
import re
import subprocess
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, ROOT, SITE  # noqa: E402

subprocess.run([sys.executable, str(ROOT / "build" / "support-page" / "support.py"), str(SITE)], check=True)

VOL = re.compile(r'(<a href="/volunteer/"([^>]*)>Volunteer</a>)')
LANG = '<script src="/assets/lang.js" defer></script>'
menus = 0
for p in SITE.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    nav = s.find('aria-label="Main"')
    if nav < 0:
        continue
    end = s.find("</nav>", nav)
    if 'href="/support/"' in s[nav:end]:
        continue
    m = VOL.search(s, nav, end)
    if not m:
        continue
    s = s[: m.end()] + f'\n<a href="/support/"{m.group(2)}>Support us</a>' + s[m.end():]
    if p == SITE / "index.html" and "/assets/lang-support.js" not in s and LANG in s:
        s = s.replace(LANG, '<script src="/assets/lang-support.js" defer></script>\n' + LANG, 1)
    p.write_text(s, encoding="utf-8")
    menus += 1
print(f"  support page: menu link added to {menus} pages")

sm = SITE / "sitemap.xml"
if sm.exists():
    xml = sm.read_text(encoding="utf-8")
    if f"<loc>{BASE}/support/</loc>" not in xml:
        sm.write_text(xml.replace("</urlset>", f"<url><loc>{BASE}/support/</loc></url>\n</urlset>"), encoding="utf-8")
llms = SITE / "llms.txt"
if llms.exists() and "theimr.org/support/" not in llms.read_text(encoding="utf-8"):
    with llms.open("a", encoding="utf-8") as f:
        f.write("\n## Support IMR\n- [Why we need you](https://theimr.org/support/): how far the court decisions have been read, "
                "trends in migration case law, and how volunteers, partner law schools and funders can help\n")
