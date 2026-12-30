"""Publish-time step: put "Get help now" first, and split the Legal Clinic menu for two kinds of reader.

oto approved this on 15 December 2026 (the "Get help" page and the menu split from the self-help tools audit).
On every page of the build copy:
- the header button "Submit a rights communication" becomes "Get help now" and opens /help/;
- the Legal Clinic menu starts with "Get help now", then "For workers and families" (free legal assistance,
  rights checklist, trafficking self-check, after you return, Ask IMR, offline app), then
  "For helpers and lawyers" (rights communication, how the Clinic works, and the sections that were
  already there: arguments that work, where to take a case, from research to practice);
- the self-help tool pages (TOOLS), every corridor page and the country pages with emergency numbers get an "In danger now?" strip above the old-photo band
  (/assets/sos-strip.js: pick a country, then call buttons; on corridor and country pages the page's own
  country is chosen first), and on phones the photo band is hidden there;
- /help/ is added to sitemap.xml and llms.txt.
Indonesian for the new menu words is in tools/publish/id-extra.json (merged into lang.js at publish).

It runs after tools/optimize_site.py in the Netlify build command, because earlier steps add links to this
menu. Safe to run more than once. The HTML in the repository is not changed.
Run locally: python3 tools/help_menu.py"""
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent / 'site'
BASE = 'https://theimr.org'
HEAD = ('<span style="display:block;padding:12px 16px 2px;font:500 11px \'Figtree\',monospace;letter-spacing:.12em;'
        'text-transform:uppercase;color:#3D5A4D">%s</span>')
WORKER = [  # (href, label): links for workers and families, in this order
    ('/legal-help/', 'Find free legal assistance'),
    ('/rights-checklist/', 'Know your rights before you go'),
    ('/legal-clinic/problems/', 'Common problems: what to do'),
    ('/legal-clinic/trafficking-check/', 'Could this be trafficking? Self-check'),
    ('/legal-clinic/after-return.html', 'Getting your rights after you return'),
    ('/legal-clinic/#ask-imr', 'Ask IMR a question'),
]
HELPER_FIRST = [('/legal-clinic/', 'Prepare a rights communication'), ('/legal-clinic/how-we-work/', 'How the Clinic works'),
                ('/field-guide/', 'Field staff handbook')]
OFFLINE = '/app/'

BLOCK = re.compile(r'(<details data-imr-nav="clinic">\s*<summary>[^<]*</summary>\s*<div class="menu"[^>]*>)(.*?)(</div>\s*</details>)', re.S)
LINK = re.compile(r'<a href="([^"]+)"[^>]*>.*?</a>|<span style="display:block[^>]*>.*?</span>', re.S)
CTA = re.compile(r'<a class="cta-clinic" href="/legal-clinic/">Submit a rights communication</a>')


def menu(inner):
    if 'href="/help/"' in inner:
        return None  # done already
    items = [(m.group(1), m.group(0)) for m in LINK.finditer(inner)]
    own = {h for h, _ in WORKER} | {h for h, _ in HELPER_FIRST} | {OFFLINE}
    found = {h: html for h, html in items if h in own}
    rest = [html for h, html in items if h not in own]
    out = ['<a href="/help/" style="font-weight:700;color:#B3261E">Get help now</a>', HEAD % 'For workers and families']
    out += [found.get(h) or '<a href="%s">%s</a>' % (h, label) for h, label in WORKER]
    if OFFLINE in found:
        out.append(found[OFFLINE])
    out.append(HEAD % 'For helpers and lawyers')
    out += [found.get(h) or '<a href="%s">%s</a>' % (h, label) for h, label in HELPER_FIRST]
    out += rest
    return '\n' + '\n'.join(out) + '\n'


PROBLEM_COUNTRIES = ['my', 'sg', 'hk', 'tw', 'jp', 'kr', 'sa', 'ae', 'qa', 'kw', 'bh', 'om', 'bn', 'jo']  # build/problems-page/countries.py
TOOLS = ['legal-help/index.html', 'rights-checklist/index.html', 'legal-clinic/index.html',
         'legal-clinic/after-return.html', 'legal-clinic/how-we-work/index.html', 'legal-clinic/trafficking-check/index.html', 'legal-clinic/problems/index.html',
         *['legal-clinic/problems/%s/index.html' % c for c in PROBLEM_COUNTRIES],
         'country-sheets/index.html']
STRIP_CSS = ('<style id="imr-sos-css">.imr-sos-strip{background:#FFF6F4;border-bottom:2px solid #B3261E;padding:8px 16px;'
             "font:15px/1.4 'Figtree',system-ui,sans-serif;color:#5A1712;display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}"
             '.imr-sos-strip b{color:#8C1D18}.imr-sos-strip select{min-height:40px;font-size:15px;border:1px solid #8C1D18;border-radius:6px;background:#fff;max-width:100%}'
             '.imr-sos-strip .b{display:flex;flex-wrap:wrap;gap:6px}.imr-sos-strip a{display:inline-flex;align-items:center;min-height:40px;padding:0 12px;'
             'border-radius:6px;background:#fff;border:1px solid #B3261E;color:#8C1D18;font-weight:600;text-decoration:none}'
             '.imr-sos-strip a.r{background:#B3261E;color:#fff}'
             '@media (max-width:700px){figure.imr-slides{display:none!important}}</style>')
STRIP = '<div class="imr-sos-strip" role="region" aria-label="In danger now?" data-noi18n><b>In danger now?</b> <a href="/help/">Get help now →</a></div>'


def add_strip(s):
    if 'class="imr-sos-strip"' in s:
        return s
    i = s.find('<figure class="imr-band imr-slides"')
    if i < 0:
        i = s.find('</header>')
        if i < 0:
            return s
        i += len('</header>')
    s = s[:i] + STRIP + s[i:]
    s = s.replace('</head>', STRIP_CSS + '</head>', 1)
    return s.replace('</body>', '<script src="/assets/sos-strip.js" defer></script>\n</body>', 1)


n_strip = 0
PAGES = [SITE / rel for rel in TOOLS] + sorted(SITE.glob('corridors/*/index.html')) + sorted(SITE.glob('id/koridor/*/index.html')) \
    + [p for p in sorted(SITE.glob('countries/*/index.html')) + sorted(SITE.glob('id/negara/*/index.html')) if 'class="sp-sos"' in p.read_text(encoding='utf-8')]
for p in PAGES:
    if p.exists():
        s = p.read_text(encoding='utf-8')
        t = add_strip(s)
        if t != s:
            p.write_text(t, encoding='utf-8')
            n_strip += 1
print(f'  help menu: "In danger now?" strip on {n_strip} tool, corridor and country pages')

n_menu = n_cta = 0
for p in SITE.rglob('*.html'):
    s = p.read_text(encoding='utf-8')
    t = s
    m = BLOCK.search(t)
    if m:
        new = menu(m.group(2))
        if new is not None:
            t = t[:m.start(2)] + new + t[m.end(2):]
            n_menu += 1
    t, k = CTA.subn('<a class="cta-clinic" href="/help/">Get help now</a>', t)
    n_cta += k
    if t != s:
        p.write_text(t, encoding='utf-8')
print(f'  help menu: Legal Clinic menu split on {n_menu} pages, header button on {n_cta} pages')

sm = SITE / 'sitemap.xml'
if sm.exists():
    xml = sm.read_text(encoding='utf-8')
    for path in ('/help/', '/legal-clinic/problems/', *['/legal-clinic/problems/%s/' % c for c in PROBLEM_COUNTRIES]):
        if f'<loc>{BASE}{path}</loc>' not in xml:
            xml = xml.replace('</urlset>', f'<url><loc>{BASE}{path}</loc></url>\n</urlset>')
    sm.write_text(xml, encoding='utf-8')
llms = SITE / 'llms.txt'
if llms.exists() and 'theimr.org/help/' not in llms.read_text(encoding='utf-8'):
    with llms.open('a', encoding='utf-8') as f:
        f.write('\n## Get help now\n- [Get help now](https://theimr.org/help/): emergency numbers for the country you are in '
                '(checked on official pages), the Indonesian government office for migrant workers (KP2MI), and help for '
                'each stage of working abroad, from before you go to after you return\n')
if llms.exists() and 'theimr.org/legal-clinic/problems/' not in llms.read_text(encoding='utf-8'):
    with llms.open('a', encoding='utf-8') as f:
        f.write('- [Common problems: what to do](https://theimr.org/legal-clinic/problems/): 1001 common problems with plain steps, from recruitment to return, by type of work, and with a page for each of 14 destination countries showing the rule there, starting with workers whose '
                'passport is held by an employer or agency (with the rule in each main destination country), unpaid wages, '
                'wanting to go home, contract changes, fees and debt, injury, losing legal status, arrest, abuse, a family member '
                'who cannot be reached, and agency fraud\n')
