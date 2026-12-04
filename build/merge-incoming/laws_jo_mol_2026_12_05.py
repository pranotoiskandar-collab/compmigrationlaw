"""Round 25: add twelve Jordanian texts posted on the Ministry of Labour site (mol.gov.jo): nine bilateral labour
agreements and three sets of instructions on industrial zones and garment factories, found on 5 December 2026.

Usage: python3 build/merge-incoming/laws_jo_mol_2026_12_05.py   then   MERGE_DATE=2026-12-05 python3 build/merge-incoming/national_laws_page.py
Reads data/middle-east/incoming/laws-jo-2026-12-05.csv. Titles come from the
ministry's lists of instructions and decisions and the PDF headings (Arabic, translated by us); the texts were not read
in full, so the rows are Unverified. New rows go right after the last Jordanian row. Idempotent: rows whose link is already in the table are skipped.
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
TYPE = {"Instructions": "regulation", "Principles (ministerial)": "regulation", "Ministerial decision": "decision", "Bilateral agreement": "agreement"}
have = {r["url"] for r in rows} | {r["id"] for r in rows}
pos = max(i for i, r in enumerate(rows) if r["s"] == "JO") + 1
added = 0
for n in csv.DictReader(open(INC / "laws-jo-2026-12-05.csv", encoding="utf-8")):
    year = n["adopted"]
    rid = f"jo-{year or 'nd'}-{slug(n['title'])}"[:60].rstrip("-")
    if n["official_link"] in have or rid in have:
        continue
    r = dict.fromkeys(cols, "")
    r.update(id=rid, s="JO", region="mideast", title=n["title"], orig=n["title_original"], no=n["number"], year=year,
             type=TYPE.get(n["type"], "regulation"), topic=n["topic"], farm_domestic=n["covers_farm_or_domestic_work"],
             url=n["official_link"], link="text", source_tier=n["source_tier"], status="Unverified",
             note="Found on the Ministry of Labour site on 2026-12-05. " + n["note"], last_checked=DATE)
    rows.insert(pos + added, r); added += 1

with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
