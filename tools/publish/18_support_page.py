"""The "Why we need you" page (/support/): rebuild it from the data and link it from the main menu.

1. Runs build/support-page/support.py, which recounts every number on the page and writes its
   Indonesian (site/assets/lang-support.js) and the homepage band (site/support/home-band.inc,
   placed by tools/warm_look.py).
2. Volunteering is part of Support us (oto, 2026-12-05: "no need for volunteer page, make it sub or
   part of support us"): the sign-up page moved to /support/volunteer/. In the main menu of every
   page "Volunteer" becomes "Support us" (Indonesian "Dukung kami" is in id-extra.json), every other
   link to /volunteer/ points to /support/volunteer/ (old addresses redirect in _redirects), and
   lang-support.js is loaded on the homepage for the band.
3. Adds /support/ to sitemap.xml and llms.txt.
Safe to run more than once. The HTML in the repository is not changed.
"""
import re
import subprocess
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, ROOT, SITE  # noqa: E402

subprocess.run([sys.executable, str(ROOT / "build" / "support-page" / "support.py"), str(SITE)], check=True)

VOL = re.compile(r'<a href="(?:/support)?/volunteer/"([^>]*)>Volunteer</a>')
LANG = '<script src="/assets/lang.js" defer></script>'
menus = 0
for p in SITE.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    s0 = s
    nav = s.find('aria-label="Main"')
    end = s.find("</nav>", nav) if nav >= 0 else -1
    if nav >= 0 and 'href="/support/"' not in s[nav:end]:
        m = VOL.search(s, nav, end)
        if m:
            attrs = m.group(1)
            if p.parent.name not in ("support", "volunteer"):
                attrs = attrs.replace(' aria-current="page"', "")
            s = s[: m.start()] + f'<a href="/support/"{attrs}>Support us</a>' + s[m.end():]
            menus += 1
    s = s.replace('href="/volunteer/', 'href="/support/volunteer/')
    if p == SITE / "index.html" and "/assets/lang-support.js" not in s and LANG in s:
        s = s.replace(LANG, '<script src="/assets/lang-support.js" defer></script>\n' + LANG, 1)
    if s != s0:
        p.write_text(s, encoding="utf-8")
print(f"  support page: menu link added to {menus} pages")

sm = SITE / "sitemap.xml"
if sm.exists():
    xml = sm.read_text(encoding="utf-8")
    if f"<loc>{BASE}/support/</loc>" not in xml:
        sm.write_text(xml.replace("</urlset>", f"<url><loc>{BASE}/support/</loc></url>\n</urlset>"), encoding="utf-8")
llms = SITE / "llms.txt"
if llms.exists() and "theimr.org/support/" not in llms.read_text(encoding="utf-8"):
    with llms.open("a", encoding="utf-8") as f:
        f.write("\n## Work with IMR\n- [Work with us](https://theimr.org/support/): the ways to work with the Institute for Migrant Rights "
                "(volunteer or intern, research with the data, partner law schools, NGOs, unions and public bodies, funders), "
                "one short form, and why the court decisions still need readers\n")
