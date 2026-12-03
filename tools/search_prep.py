#!/usr/bin/env python3
"""Site search, step 1 of 2 (step 2 is `npx pagefind` in the Netlify build command).

* Adds a "Search" link to the masthead of every page (next to the Menu button on phones).
* Marks the main content of each page with data-pagefind-body, so the index holds page text and not
  the menu and footer repeated on every page. Pages left out: forms' thank-you and review pages, the
  problem-report form, noindex pages, the press subdomain, the API, and the Indonesian copies at /id/
  of the key pages (same text as the English page; tools/upgrades.py marks them imr-id-copy).
Idempotent. Usage: python3 tools/search_prep.py [SITE_DIR]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "site"
ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" '
        'stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>')
LINK = '<a class="ed-search" href="/search/">%s<span>Search</span></a>\n' % ICON
CSS = ('<style id="imr-search-css">.ed-search{display:inline-flex;align-items:center;gap:6px;margin-left:auto;padding:7px 12px;'
       'border:1px solid currentColor;border-radius:999px;color:inherit!important;text-decoration:none!important;font:600 14px/1 \'Figtree\',system-ui,sans-serif}'
       '.ed-search svg{width:16px;height:16px}@media print{.ed-search{display:none}}</style>')
SKIP_PARTS = {"api", "press", "report", "data", "embed"}
NOINDEX = re.compile(r'<meta name="robots" content="[^"]*noindex', re.I)


def main():
    links = body = 0
    for p in SITE.rglob("*.html"):
        rel = p.relative_to(SITE)
        s = o = p.read_text(encoding="utf-8")
        if 'class="ed-search"' not in s and 'ed-mast">' in s:
            m = re.search(r'<button type="button" class="ed-burger"', s) or re.search(r'<div class="ed-navrow">', s)
            if m:
                s = s[: m.start()] + LINK + s[m.start():]
                s = s.replace("</head>", CSS + "</head>", 1)
                links += 1
        skip = (rel.parts[0] in SKIP_PARTS or "thanks" in str(rel) or rel.name in ("review.html", "offline.html")
                or NOINDEX.search(s) or 'name="imr-id-copy"' in s or rel.parts[:1] == ("search",))
        if not skip and "data-pagefind-body" not in s:
            s, k = re.subn(r"<main\b", "<main data-pagefind-body", s, count=1)
            body += k
        if s != o:
            p.write_text(s, encoding="utf-8")
    print("search_prep: search link on", links, "pages; indexed pages", body)


if __name__ == "__main__":
    main()
