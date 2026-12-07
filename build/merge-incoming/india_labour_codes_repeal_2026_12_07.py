"""Mark the Indian central labour Acts repealed by the labour codes from 21 November 2025 (7 Dec 2026).

Usage: python3 build/merge-incoming/india_labour_codes_repeal_2026_12_07.py SITE
Idempotent. Edits data/countries-of-origin/laws-policies.csv and SITE/countries-of-origin/oc-data.js (matched by url).

Sources checked (official):
- India Code, OSH Code 2020 s. 143 (Repeal and savings): repeals the Plantations Labour Act 1951 (s. 143(1)(b)) and the
  Inter-State Migrant Workmen Act 1979 (s. 143(1)(j)); s. 143(3) keeps rules, notifications and orders made under the
  repealed Acts in force, to the extent not contrary to the Code, until the Central Government repeals them.
  India Code gives the OSH Code's enforcement date as 21-11-2025.
- India Code, Code on Social Security 2020 s. 164: repeals the Unorganised Workers' Social Security Act 2008 (item 9).
- Ministry of Labour and Employment, gazette notifications page (labour.gov.in/documents/gazettes-notifications):
  "Implementation of Social Security Code 2020" and "Implementation of Occupational Safety, Health and Working
  Conditions Code, 2020", both dated 21.11.2025.
"""
import csv, io, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
CSV = ROOT / "data/countries-of-origin/laws-policies.csv"
JS = SITE / "countries-of-origin/oc-data.js"
DATE = "2026-12-07"
OSH = "the Occupational Safety, Health and Working Conditions Code, 2020"
REPEALED = {  # id -> note
    "in-1951-the-plantations-labour-act-1951": f"Historical: repealed by {OSH} (s. 143(1)(b)) from 21 Nov 2025",
    "in-1979-the-inter-state-migrant-workmen-regulati": f"Historical: repealed by {OSH} (s. 143(1)(j)) from 21 Nov 2025",
    "in-2008-unorganised-workers-social-security-act": "Historical: repealed by the Code on Social Security, 2020 (s. 164) from 21 Nov 2025",
}
SAVED = f"parent Act repealed by {OSH} from 21 Nov 2025; s. 143(3) keeps these rules in force to the extent not contrary to the Code until the Central Government repeals them"
AMEND = f"amends the Plantations Labour Act 1951, which {OSH} repealed from 21 Nov 2025 (s. 143(1)(b))"

raw = open(CSV, encoding="utf-8", newline="").read()  # the file mixes CRLF and LF: replace changed lines only
rows = list(csv.DictReader(io.StringIO(raw)))
orig = {r["id"]: dict(r) for r in rows}
fields = list(rows[0].keys())
changes = {}  # url -> (title, topic)
for r in rows:
    if r["s"] != "IN":
        continue
    note = None
    if r["id"] in REPEALED:
        note = REPEALED[r["id"]]
        if not r["title"].endswith("[repealed]"):
            r["title"] += " [repealed]"
    elif r["type"] == "regulation" and re.search(r"Inter-State Migrant Work|Plantations? Labour", r["title"]):
        note = SAVED
    elif r["id"] == "in-2017-the-plantations-labour-assam-amendment-a":
        note = AMEND
    if note and note not in r["topic"]:
        r["topic"] = (note + "; " + r["topic"]) if r["id"] in REPEALED else (r["topic"].rstrip() + "; " + note)
        r["last_checked"] = DATE
    if note:
        changes[r["url"]] = (r["title"], r["topic"])
def line(r):
    b = io.StringIO(); csv.DictWriter(b, fieldnames=fields, lineterminator="").writerow(r); return b.getvalue()
for r in rows:
    if r != orig[r["id"]]:
        raw = raw.replace(line(orig[r["id"]]), line(r), 1)
open(CSV, "w", encoding="utf-8", newline="").write(raw)

js = JS.read_text(encoding="utf-8")
n = 0
L = js.split("\n")
for i, ln in enumerate(L):
    m = re.search(r'url:"([^"]+)"', ln)
    if ln.lstrip().startswith('{s:"IN"') and m and m.group(1) in changes:
        t, tp = changes[m.group(1)]
        ln2 = re.sub(r'title:"(?:[^"\\]|\\.)*"', lambda _: 'title:' + json.dumps(t, ensure_ascii=False), ln, count=1)
        ln2 = re.sub(r'topic:"(?:[^"\\]|\\.)*"', lambda _: 'topic:' + json.dumps(tp, ensure_ascii=False), ln2, count=1)
        if ln2 != ln:
            L[i] = ln2; n += 1
JS.write_text("\n".join(L), encoding="utf-8")
print("rows marked:", len(changes), "oc-data.js lines changed:", n)
