"""Indonesian for "What the court decided" on every decision.

The holding (the "held" field) was English only, so the decision pages and the
detail panel of the collection showed an English paragraph in Indonesian view.
held-id.json maps each English holding, word for word, to its Indonesian. This
step, at publish time only:
- adds "held_id" to each decision in /court-decisions/cd-data.js (cd.js shows it
  in Indonesian view, in the cards, the detail panel and the compare table);
- on each decision page /court-decisions/d/<id>/, puts the Indonesian holding
  under the English one; the English is hidden in Indonesian view and the
  Indonesian is hidden in English view;
- on the country, corridor and topic pages that list decisions (li.sp-dec), adds
  the Indonesian plain-language summary (plain_id) under the English one, the
  same way.
Holdings with no entry in held-id.json stay English and are listed in the build
log, so new crawls show what still needs translating.
"""
import html as H
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import SITE  # noqa: E402

TR = json.loads((Path(__file__).parent / "held-id.json").read_text(encoding="utf-8"))
STYLE = ('<style id="imr-held-id">html[lang="id"] .imr-held-en{display:none}'
         'html:not([lang="id"]) .imr-held-id{display:none}</style>')

# 1. The collection's data file
cd = SITE / "court-decisions" / "cd-data.js"
missing = set()
n_data = 0
if cd.is_file():
    s = cd.read_text(encoding="utf-8")
    head, rest = s.split("window.CD=", 1)
    body = rest.rstrip().rstrip(";")
    data = json.loads(body)
    BY_ID = {d["id"]: d for d in data.get("decisions", [])}
    for d in data.get("decisions", []):
        h = (d.get("held") or "").strip()
        if not h:
            continue
        if h in TR:
            d["held_id"] = TR[h]
            n_data += 1
        else:
            missing.add(h)
    cd.write_text(head + "window.CD=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")

# 2. The static decision pages
HELD = re.compile(r"(<h2>What the court decided</h2>)<p>(.*?)</p>", re.S)
n_pages = 0
dd = SITE / "court-decisions" / "d"
for page in dd.glob("*/index.html") if dd.is_dir() else []:
    s = page.read_text(encoding="utf-8")
    if "imr-held-id" in s:
        continue
    m = HELD.search(s)
    if not m:
        continue
    en = H.unescape(m.group(2)).strip()
    idt = TR.get(en)
    if not idt:
        missing.add(en)
        continue
    new = (m.group(1) + '<p class="imr-held-en">' + m.group(2) + "</p>"
           + '<p lang="id" class="imr-held-id">' + H.escape(idt, quote=False) + "</p>")
    s = s[: m.start()] + new + s[m.end():]
    s = s.replace("</head>", STYLE + "</head>", 1)
    page.write_text(s, encoding="utf-8")
    n_pages += 1

# 3. Decision lists on country, corridor and topic pages
LI = re.compile(r'(<li class="sp-dec"><a href="/court-decisions/d/([^/"]+)/">.*?</span>)<p>(.*?)</p>', re.S)
n_lists = 0
if cd.is_file():
    for page in SITE.rglob("index.html"):
        s = page.read_text(encoding="utf-8")
        if 'class="sp-dec"' not in s or "imr-held-id" in s:
            continue
        hits = 0

        def add(m):
            global hits
            d = BY_ID.get(m.group(2))
            if not d or not d.get("plain_id") or H.unescape(m.group(3)).strip() != (d.get("plain") or "").strip():
                return m.group(0)
            hits += 1
            return (m.group(1) + '<p class="imr-held-en">' + m.group(3) + "</p>"
                    + '<p lang="id" class="imr-held-id">' + H.escape(d["plain_id"], quote=False) + "</p>")
        s = LI.sub(add, s)
        if hits:
            page.write_text(s.replace("</head>", STYLE + "</head>", 1), encoding="utf-8")
            n_lists += 1

print(f"  Indonesian summaries on {n_lists} country, corridor and topic pages")
print(f"  Indonesian holdings: {n_data} decisions in cd-data.js, {n_pages} decision pages; "
      f"{len(missing)} holdings still English only (add them to tools/publish/held-id.json)")
for h in sorted(missing)[:20]:
    print("    untranslated:", h[:110])
