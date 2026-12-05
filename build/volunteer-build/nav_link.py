"""Make sure the main menu of every page has "Support us" (/support/), which now holds volunteering.

Since 2026-12-05 volunteering is part of Support us (/support/volunteer/). The publish step
tools/publish/18_support_page.py does this on every publish; this script does the same for a copy
of the site by hand:

    python3 build/volunteer-build/nav_link.py site
"""
import pathlib, re, sys

site = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site")
vol = re.compile(r'<a href="(?:/support)?/volunteer/"([^>]*)>Volunteer</a>')
people = re.compile(r'(<a href="[^"]*people\.html"([^>]*)>People</a>)')
changed = 0
for p in site.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    nav = s.find('aria-label="Main"')
    if nav < 0:
        continue
    end = s.find("</nav>", nav)
    if 'href="/support/"' in s[nav:end]:
        continue
    m = vol.search(s, nav, end)
    if m:
        s = s[: m.start()] + f'<a href="/support/"{m.group(1)}>Support us</a>' + s[m.end():]
    else:
        m = people.search(s, nav, end)
        if not m:
            continue
        s = s[: m.end()] + f'\n<a href="/support/"{m.group(2)}>Support us</a>' + s[m.end():]
    p.write_text(s, encoding="utf-8")
    changed += 1
print(f"Support us menu link added to {changed} pages")
