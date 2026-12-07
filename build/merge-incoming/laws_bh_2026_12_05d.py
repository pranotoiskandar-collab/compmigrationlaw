"""Bahrain laws from lloc.gov.bh (5 December 2026, GCC rounds G11-G25) into the Gulf laws table, as unverified.

Usage: python3 build/merge-incoming/laws_bh_2026_12_05b.py
Adds the rows of data/gcc/incoming/laws-bh-2026-12-05d.csv (21 texts found in GCC rounds G11-G25 by keyword searches on lloc.gov.bh: medical examination of
arrivals, wage protection, equal pay, working hours, social insurance, the 1976 Labour Law, GCC nationals, family,
golden and platinum residence, entry visas)
to data/gcc/domestic-laws.csv and GCC.laws in site/gcc/gcc-data.js after the last Bahrain row, with checked = "no".
Idempotent.
"""

import csv, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CSV, JS = ROOT / "data/gcc/domestic-laws.csv", ROOT / "site/gcc/gcc-data.js"
DATE = "2026-12-05"
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
rows = list(csv.DictReader(open(CSV, encoding="utf-8"))); fields = list(rows[0].keys())
src = JS.read_text(encoding="utf-8"); m = re.search(r"GCC\.laws = (\[.*?\]);\n", src, re.S); js = json.loads(m.group(1))
have = {r["url"] for r in rows}
add_csv, add_js = [], []
for r in csv.DictReader(open(ROOT / "data/gcc/incoming/laws-bh-2026-12-05d.csv", encoding="utf-8")):
    if r["site_status"] == "link upgrade":
        for coll in (rows, js):
            for x in coll:
                if x["s"] == "BH" and x["no"] == r["number"] and x["year"] == r["adopted"][:4]:
                    x["url"], x["link"] = r["official_link"], "text"
                    if "last_checked" in x: x["last_checked"] = DATE
        continue
    if r["official_link"] in have: continue
    year = r["adopted"][:4]
    rec = {"id": f"bh-{year}-{slug(r['title'])}"[:60].rstrip("-") + ("-b" if r["number"] == "Decision 23/2021" else ""), "s": "BH", "title": r["title"], "orig": r["title_original"],
           "no": r["number"], "year": year, "amended": "", "type": r["type"], "topic": r["topic"],
           "groups": "Unverified (AI-gathered from an official portal: lloc.gov.bh). " + r["note"],
           "url": r["official_link"], "link": "text", "checked": "no", "last_checked": DATE}
    add_csv.append(rec); add_js.append({k: rec[k] for k in js[0].keys()})
def ins(coll, add):
    i = max(k for k, x in enumerate(coll) if x["s"] == "BH"); return coll[:i + 1] + add + coll[i + 1:]
rows, js = ins(rows, add_csv), ins(js, add_js)
with open(CSV, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fields, extrasaction="ignore", lineterminator="\n"); w.writeheader(); w.writerows(rows)
JS.write_text(src[:m.start(1)] + json.dumps(js, ensure_ascii=False) + src[m.end(1):], encoding="utf-8")
print("gulf laws:", len(rows), "added", len(add_csv))
