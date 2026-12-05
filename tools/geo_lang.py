"""Starting language by location (publish step, after seo_fixes.py).

Visitors in Indonesia see the site in Indonesian on their first visit; everyone else sees English.
The visitor's own choice always wins.

How it works, with no Netlify function (so no extra compute cost):
- Each page gets a small script at the top of <head>. If the browser has no language saved yet
  ('imr-lang') and has not been checked before ('imr-geo'), it loads /assets/geo.js once.
- site/_redirects serves /assets/geo-id.js instead of geo.js to visitors whose Netlify location is
  Indonesia (Country=id). That file saves 'id' as the starting language; geo.js saves nothing but
  the 'checked' mark. So each browser makes this request once, not on every page.
- The script runs before the rest of the language code, which then reads 'imr-lang' as usual.
  Clicking EN saves 'en', which is never overwritten.
- Pages stay the same HTML for every visitor, and search engines (which crawl from the US and
  do not keep storage) see English as before. Nothing is redirected, so hreflang and indexing
  are unchanged. ?lang=en / ?lang=id in the address skip the check.
- Test a deploy preview from outside Indonesia with the cookie nf_country=ID.
"""
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
MARK = "imr-geo"
SNIPPET = (
    "<script>try{if(!localStorage.getItem('imr-lang')&&!localStorage.getItem('imr-geo')"
    "&&!/[?&]lang=/.test(location.search))"
    "document.write('<script src=\"/assets/geo.js\"><\\/script>')}catch(e){}</script>"
)
HEAD = re.compile(r"<head\b[^>]*>", re.I)


def main():
    n = 0
    for p in SITE.rglob("*.html"):
        s = p.read_text(encoding="utf-8", errors="surrogateescape")
        if MARK in s or "/assets/lang.js" not in s:
            continue
        m = HEAD.search(s)
        if not m:
            continue
        # After the /id/ copies' own first script, which saves 'id' for those pages.
        end = m.end()
        boot = re.match(r"<script>try\{if\(new URLSearchParams\(location\.search\)\.get\('lang'\)!=='en'\)"
                        r"localStorage\.setItem\('imr-lang','id'\)\}catch\(e\)\{\}</script>", s[end:])
        if boot:
            end += boot.end()
        s = s[:end] + SNIPPET + s[end:]
        p.write_text(s, encoding="utf-8", errors="surrogateescape")
        n += 1
    print("geo_lang: location check added to", n, "pages")


if __name__ == "__main__":
    main()
