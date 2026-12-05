"""Lower-level regulations round, 5 December 2026: four Turkish regulations from the Presidency Legislation
Information System (mevzuat.gov.tr) on trafficking victims, removal centres, the Turquoise Card and foreign health
professionals.

Usage: python3 build/merge-incoming/laws_tr_2026_12_05.py   then   MERGE_DATE=2026-12-05 python3 build/merge-incoming/national_laws_page.py
Reads data/middle-east/incoming/laws-tr-2026-12-05.csv. Rows are Unverified (texts not read in full). New rows go
right after the last Turkish row. Idempotent.
"""
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NLP = ROOT / "data/migration-law/national-laws.csv"
INC = ROOT / "data/middle-east/incoming"
DATE = "2026-12-05"
rows = list(csv.DictReader(open(NLP, encoding="utf-8")))
cols = list(rows[0].keys())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
have = {r["url"] for r in rows} | {r["id"] for r in rows}
pos = max(i for i, r in enumerate(rows) if r["s"] == "TR") + 1
added = 0
for n in csv.DictReader(open(INC / "laws-tr-2026-12-05.csv", encoding="utf-8")):
    year = n["adopted"][:4]
    rid = f"tr-{year}-{slug(n['title'])}"[:60].rstrip("-")
    if n["official_link"] in have or rid in have:
        continue
    r = dict.fromkeys(cols, "")
    r.update(id=rid, s="TR", region="mideast", title=n["title"], orig=n["title_original"], no="", year=year,
             type=n["type"], topic=n["topic"], url=n["official_link"], link="text", source_tier=n["source_tier"],
             status="Unverified", note=n["note"],
             last_checked=DATE)
    if "farm_domestic" in r:
        r["farm_domestic"] = ""
    rows.insert(pos + added, r); added += 1
with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
