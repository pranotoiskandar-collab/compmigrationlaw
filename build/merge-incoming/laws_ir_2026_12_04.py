"""Add sixteen Iranian texts listed on the National Laws and Regulations Portal (qavanin.ir), found on 4 December 2026.

Usage: python3 build/merge-incoming/laws_ir_2026_12_04.py   then   MERGE_DATE=2026-12-04 python3 build/merge-incoming/national_laws_page.py
Reads data/middle-east/incoming/laws-ir-2026-12-04.csv. Titles come from the portal's title search (Persian,
translated by us); dates are converted from the Solar Hijri calendar. The texts were not read in full, so the rows are
Unverified. Iran is a new country in the table; its rows go right after the last Iraqi row. Idempotent.
"""
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NLP = ROOT / "data/migration-law/national-laws.csv"
INC = ROOT / "data/middle-east/incoming"
DATE = "2026-12-04"
rows = list(csv.DictReader(open(NLP, encoding="utf-8")))
cols = list(rows[0].keys())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
have = {r["url"] for r in rows} | {r["id"] for r in rows}
pos = max(i for i, r in enumerate(rows) if r["s"] in ("IQ", "IR")) + 1
added = 0
for n in csv.DictReader(open(INC / "laws-ir-2026-12-04.csv", encoding="utf-8")):
    year = n["adopted"][:4]
    rid = f"ir-{year}-{slug(n['title'])}"[:60].rstrip("-")
    if n["official_link"] in have or rid in have:
        continue
    r = dict.fromkeys(cols, "")
    r.update(id=rid, s="IR", region="mideast", title=n["title"], orig=n["title_original"], no="", year=year,
             type=n["type"], topic=n["topic"], url=n["official_link"], link="text", source_tier=n["source_tier"],
             status="Unverified", note=f"Issued by: {n['issuer']}. Adopted {n['adopted_jalali']} SH ({n['adopted']}). " + n["note"],
             last_checked=DATE)
    if "farm_domestic" in r:
        r["farm_domestic"] = ""
    rows.insert(pos + added, r); added += 1
with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
