"""Mark Indian Acts that India Code now lists as repealed (16 Dec 2026): the immigration Acts repealed by the
Immigration and Foreigners Act, 2025, and three others found by checking every India Code item linked from the site.

Usage: python3 build/merge-incoming/india_immigration_repeal_2026_12_16.py SITE
Idempotent. Edits data/countries-of-origin/laws-policies.csv and SITE/countries-of-origin/oc-data.js (matched by url).

Sources: India Code titles of the four Acts now read "(Rep., Act 13 of 2025)"; the Immigration and Foreigners Act, 2025 (Act 13 of 2025), s. 36(1), repeals the Passport (Entry into India)
Act 1920, the Registration of Foreigners Act 1939, the Foreigners Act 1946 and the Immigration (Carriers' Liability)
Act 2000. India Code gives the Act's enforcement date as 01-09-2025. The Immigration and Foreigners Rules and Order,
2025 replace the rules and orders made under the old Acts.
Also from India Code titles: the Indian Emigration Act 1922 "(Rep., Act 31 of 1983)" (the Emigration Act, 1983); the
Building and Other Construction Workers Act 1996 "(Rep., Act 37 of 2020)" (the Occupational Safety, Health and Working
Conditions Code, 2020, s. 143, in force 21 Nov 2025); the Citizenship (Amendment) Act 1992 "(Rep., Act 30 of 2001)"
(the Repealing and Amending Act, 2001, which removes spent amending Acts; the amendments stay in the Citizenship Act).
"""
import csv, io, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
CSV = ROOT / "data/countries-of-origin/laws-policies.csv"
JS = SITE / "countries-of-origin/oc-data.js"
DATE = "2026-12-16"
IFA = "the Immigration and Foreigners Act, 2025 (s. 36(1)) from 1 Sep 2025"
REPEALED = {  # id -> note
    "in-1920-the-passport-entry-into-india-act-1920-a": f"Historical: repealed by {IFA}",
    "in-1939-the-registration-of-foreigners-act-1939": f"Historical: repealed by {IFA}",
    "in-1946-the-foreigners-act-1946-act-31-of-1946": f"Historical: repealed by {IFA}",
    "in-2000-the-immigration-carriers-liability-act-2": f"Historical: repealed by {IFA}",
    "in-1922-the-indian-emigration-act-1922-act-7-of": "Historical: repealed by the Emigration Act, 1983 (Act 31 of 1983)",
    "in-1996-the-building-and-other-construction-work": "Historical: repealed by the Occupational Safety, Health and Working Conditions Code, 2020 (s. 143) from 21 Nov 2025",
    "in-1992-the-citizenship-amendment-act-1992": "Spent amending Act: repealed by the Repealing and Amending Act, 2001 (Act 30 of 2001); its amendments remain part of the Citizenship Act, 1955",
}
AMEND = {"in-2005-immigration-carriers-liability-amendment": f"amends the Immigration (Carriers' Liability) Act 2000, which was repealed by {IFA}"}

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
    elif r["id"] in AMEND:
        note = AMEND[r["id"]]
        if not r["title"].endswith("[repealed]"):
            r["title"] += " [repealed]"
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
