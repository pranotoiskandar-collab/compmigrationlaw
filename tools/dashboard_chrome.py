"""Publish step: give the dashboard pages (site/dashboard/) the IMR site layout.

The dashboards are served at dashboard.theimr.org, so they are written as stand-alone
pages. This step copies the site's own masthead, menu, ridge and footer from a normal
page (site/data-quality/index.html), points every menu link at https://theimr.org/,
and adds the IMR dashboard seal above the footer. It runs in the Netlify build right
after tools/help_menu.py, so it copies the masthead and footer in their finished warm
form, and the later steps (phone fixes, search, language) treat the dashboards like
every other page. Only the published copy changes.

    python3 tools/dashboard_chrome.py [SITE_DIR]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "site"
MARK = "<!-- imr-dashboard-chrome -->"
SOURCE = SITE / "data-quality" / "index.html"

# The IMR seal in Chinese, 移工權利研究所 ("Institute for Migrant Rights"), red raised
# seal-script characters in three columns, read right column first (the certificate seal,
# Taiwan style). Glyphs: public-domain Shuowen small-seal drawings (Wikimedia Commons).
SEAL = """<div class="dash-seal"><img src="https://theimr.org/dashboard/seal-zh.png" width="96" height="96" alt="IMR seal: 移工權利研究所, Institute for Migrant Rights" lang="zh-Hant"></div>"""

CSS = """<link rel="stylesheet" href="/assets/notebook.css">
<link rel="stylesheet" href="/assets/editorial.css">
<style>
.dash-page>.ed-mast,.dash-page>.imr-bentham{position:relative;z-index:5}
.dash-page h1,.dash-page h2{font-weight:400!important;font-synthesis:none}
.dash-foot{max-width:1120px;margin:0 auto;padding:24px 24px 0;font-size:15px}
.dash-seal{display:flex;justify-content:center;margin:40px 0 -30px;position:relative;z-index:2}
.dash-seal{justify-content:flex-end;max-width:1120px;margin:32px auto -40px;padding:0 48px}
.dash-seal img{transform:rotate(-4deg);mix-blend-mode:multiply;opacity:.92}
@media (max-width:600px){.dash-seal img{width:72px;height:72px}.dash-seal{padding:0 24px}}
</style>
"""


def absolute(html):
    return re.sub(r'href="/(?!/)', 'href="https://theimr.org/', html)


def pieces():
    src = SOURCE.read_text(encoding="utf-8")
    top = src[src.index('<nav class="imr-bentham"'):src.index("</header>") + len("</header>")]
    end = src[src.index('<div class="imr-ridge"'):src.index("</footer>") + len("</footer>")]
    close = re.search(r"<script>\s*document\.addEventListener\('click'.*?</script>", src, re.S)
    # The site's finished warm look (written by tools/warm_look.py into every page's head).
    # The dashboards opt out of warm_look itself, so its CSS is copied here instead.
    i = src.find('<style id="imr-warm">')
    warm = src[i:src.index("</head>", i)] if i >= 0 else ""
    return absolute(top), absolute(end), close.group(0) if close else "", warm


def dress(text, top, end, close, warm):
    text = text.replace("</head>", CSS + warm + "</head>", 1)
    text = re.sub(r"(<body[^>]*>)", r"\1" + MARK + '\n<div class="dash-page">\n' + top, text, count=1)
    # The dashboard's own footer lines stay, as a short note above the site footer.
    text = re.sub(r"<footer>(.*?)</footer>", r'<div class="dash-foot">\1</div>', text, count=1, flags=re.S)
    text = text.replace("footer .imr-report-foot", ".dash-foot .imr-report-foot")
    i = text.rindex("</body>")
    return text[:i] + SEAL + end + "\n</div>\n" + close + "\n" + text[i:]


def main():
    top, end, close, warm = pieces()
    n = 0
    for path in sorted((SITE / "dashboard").rglob("index.html")):
        text = path.read_text(encoding="utf-8")
        if MARK in text:
            continue
        path.write_text(dress(text, top, end, close, warm), encoding="utf-8")
        n += 1
    print(f"dashboard_chrome: pages={n}")


if __name__ == "__main__":
    main()
