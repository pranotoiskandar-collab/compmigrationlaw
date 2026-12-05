"""Country, corridor and topic pages in Indonesian view.

build/search-pages/build.py writes each of these pages twice: in English
(/countries/, /corridors/, /topics/) and in Indonesian (/id/negara/,
/id/koridor/, /id/topik/), linked by hreflang. But a visitor who had chosen
Bahasa Indonesia and opened an English address stayed on the English page,
where the switch could translate only the menu. This step, at publish time:
- English page: if the chosen language is Indonesian (saved choice or ?lang=id),
  or the visitor presses ID, go to its Indonesian page;
- Indonesian page: saves the choice, and pressing EN goes back to the English
  page (data-en-href, as on the /id/ copies of key pages);
- Indonesian page: translates what was left in English there: law titles
  (Indonesian title with the English in brackets), types, subjects, worker
  groups and "added ..., unverified" notes, from /assets/titles-id.js and
  search-pages-id.json. Court names, case names, organisations and source
  citations stay English. The build log lists text still in English.
"""
import html as H
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import SITE  # noqa: E402

M = json.loads((Path(__file__).parent / "search-pages-id.json").read_text(encoding="utf-8"))
tjs = (SITE / "assets" / "titles-id.js").read_text(encoding="utf-8")
T = json.loads("{" + tjs.split("var T = {", 1)[1].split("\n};", 1)[0] + "}")
TR = dict(T)
TR.update(M)
ADD = re.compile(r"^(.*?) \(added (\d{4})-(\d\d)-(\d\d), unverified\)\.?$")
MON = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
EN_DIRS = ("countries", "corridors", "topics")
ID_DIRS = (("id", "negara"), ("id", "koridor"), ("id", "topik"))
ALT = re.compile(r'<link rel="alternate" hreflang="(en|id)" href="https://theimr\.org([^"]+)">')


def to_id(key):
    m = ADD.match(key)
    base = m.group(1) if m else key
    t = TR.get(base)
    if t is None:
        return None
    if m:
        t += " (ditambahkan %d %s %s, belum diverifikasi)" % (int(m.group(4)), MON[int(m.group(3)) - 1], m.group(2))
    return t


def redirect_script(alt):
    a = json.dumps(alt)
    return ("<script>(function(){var A=%s;function go(){location.replace(A+location.hash)}"
            "try{var q=new URLSearchParams(location.search).get('lang');if(q==='id')localStorage.setItem('imr-lang','id');"
            "var l=q||localStorage.getItem('imr-lang');if(l==='id'){go();return}}catch(e){}"
            "document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-sl=\"id\"]');"
            "if(b){e.preventDefault();e.stopPropagation();try{localStorage.setItem('imr-lang','id')}catch(x){}go()}},true)})();</script>") % a


BOOT = ("<script>try{if(new URLSearchParams(location.search).get('lang')!=='en')"
        "localStorage.setItem('imr-lang','id')}catch(e){}</script>")
CELL = re.compile(r"(<(td|li|p|b)(?: [^>]*)?>)([^<]+)(?=<)")
EN_HINT = re.compile(r"\b(the|and|of|on|for|with|from|workers|act|law|regulations?|decree|order|statute|policy|draft)\b", re.I)

n_en = n_id = n_cells = 0
left = {}
for page in SITE.rglob("index.html"):
    parts = page.relative_to(SITE).parts
    s = page.read_text(encoding="utf-8")
    alts = dict((k, v) for k, v in ALT.findall(s))
    if parts[0] in EN_DIRS and "id" in alts and alts["id"] != alts.get("en") and "imr-sp-redirect" not in s:
        s = re.sub(r"(<head\b[^>]*>)", lambda m: m.group(1) + '<meta name="imr-sp-redirect" content="1">' + redirect_script(alts["id"]), s, count=1)
        page.write_text(s, encoding="utf-8")
        n_en += 1
    elif tuple(parts[:2]) in ID_DIRS and "imr-sp-id" not in s:
        s = re.sub(r"(<head\b[^>]*>)", lambda m: m.group(1) + '<meta name="imr-sp-id" content="1">' + BOOT, s, count=1)
        if "en" in alts and "data-en-href" not in s:
            s = s.replace("<body", '<body data-en-href="%s"' % alts["en"], 1)
        mm = re.search(r"<main\b.*?</main>", s, re.S)
        if mm:
            main = mm.group(0)

            def cell(m):
                global n_cells
                key = H.unescape(m.group(3)).strip()
                if not key:
                    return m.group(0)
                t = to_id(key)
                if t is None or t == key:
                    if EN_HINT.search(key) and not key.startswith("Kutip"):
                        left[key] = left.get(key, 0) + 1
                    return m.group(0)
                n_cells += 1
                start = m.start()
                title = m.group(2) == "li" or (m.group(2) == "td" and main[max(0, start - 4):start] == "<tr>")
                out = "%s (%s)" % (t, key) if title and not ADD.match(key) else t
                return m.group(1) + H.escape(out, quote=False)
            main = CELL.sub(cell, main)
            s = s[: mm.start()] + main + s[mm.end():]
        page.write_text(s, encoding="utf-8")
        n_id += 1

print(f"  Search pages: {n_en} English pages go to their Indonesian page in Indonesian view; "
      f"{n_id} Indonesian pages, {n_cells} cells translated; {len(left)} texts still English (add to search-pages-id.json)")
for k, n in sorted(left.items(), key=lambda x: -x[1])[:15]:
    print("    untranslated:", n, k[:100])
