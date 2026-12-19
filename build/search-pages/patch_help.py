"""Update the "Free legal assistance" box on country pages (/countries/ and /id/negara/) in place.

Country pages are not rebuilt casually (a full build.py run wipes boxes that other steps add), so this
script swaps only the help box for the one helpbox.py makes now: emergency numbers first, then places
with Call and WhatsApp buttons. Corridor pages get the same box from build.py (ONLY=corridors).

Run from the repo root: python3 build/search-pages/patch_help.py"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import helpbox

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(ROOT, 'site')
PLACES, EMER = helpbox.load(SITE)
LH = helpbox.load_js(SITE, 'places.js', 'LEGAL_HELP')
NAME = {}
for code, c in LH['countries'].items():
    NAME[('en', c['en'])] = code
    NAME[('id', c['id'])] = code

# The help box runs from its heading to the end of the note that closes it.
BOX = re.compile(r'(<h2[^>]*>(?:Free legal assistance in|Bantuan hukum gratis di) ([^<]+)</h2>\n?)(.*?)'
                 r'(?:<p class="g-note">(?:Checked against the named source|Diperiksa terhadap sumber yang disebutkan)[^\n]*?</p>)', re.S)

changed = 0
for L, pattern in (('en', 'countries/*/index.html'), ('id', 'id/negara/*/index.html')):
    for path in sorted(glob.glob(os.path.join(SITE, pattern))):
        s = open(path, encoding='utf-8').read()

        def swap(m):
            code = NAME.get((L, m.group(2).strip()))
            if not code:
                print('no country code for', m.group(2), 'in', os.path.relpath(path, ROOT))
                return m.group(0)
            return m.group(1) + helpbox.help_list(code, m.group(2).strip(), PLACES, EMER, L)

        t = BOX.sub(swap, s)
        if t != s:
            open(path, 'w', encoding='utf-8').write(t)
            changed += 1
print('country pages updated:', changed)
