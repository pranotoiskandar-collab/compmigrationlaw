"""Lower-level regulations round 2, 5 December 2026: two Jordanian Ministry of Labour procedural guides
(mol.gov.jo) on specialised-skills work permits and on licensing offices that recruit non-Jordanian domestic workers.

Usage: python3 build/merge-incoming/laws_jo_2026_12_05b.py   then   MERGE_DATE=2026-12-05 python3 build/merge-incoming/national_laws_page.py
Reads data/middle-east/incoming/laws-jo-2026-12-05b.csv. Rows are Unverified (texts not read in full). New rows go
right after the last Jordanian row. Idempotent.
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
pos = max(i for i, r in enumerate(rows) if r["s"] == "JO") + 1
added = 0
for n in csv.DictReader(open(INC / "laws-jo-2026-12-05b.csv", encoding="utf-8")):
    year = n["adopted"][:4]
    rid = f"jo-{year}-{slug(n['title'])}"[:60].rstrip("-")
    if n["official_link"] in have or rid in have:
        continue
    r = dict.fromkeys(cols, "")
    r.update(id=rid, s="JO", region="mideast", title=n["title"], orig=n["title_original"], no="", year=year,
             type=n["type"], topic=n["topic"], url=n["official_link"], link=("guidance" if n["type"] == "guidance" else "text"), source_tier=n["source_tier"],
             status="Unverified", note=n["note"],
             last_checked=DATE)
    if "farm_domestic" in r:
        r["farm_domestic"] = ""
    rows.insert(pos + added, r); added += 1
with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
