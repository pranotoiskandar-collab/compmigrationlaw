"""Round 31: add 20 more Lebanese texts (domestic worker recruitment and insurance decisions, occupations reserved for
Lebanese 1996-2008, registration of foreign guests, mandate-era identity card, residence and visa texts), found 5 December 2026.

Usage: python3 build/merge-incoming/laws_lb_2026_12_05d.py   then   MERGE_DATE=2026-12-05 python3 build/merge-incoming/national_laws_page.py
Reads data/middle-east/incoming/laws-lb-2026-12-05d.csv. Source: legiliban.ul.edu.lb, the Lebanese University's Centre
for Legal Informatics. It is a public-university database, not the Official Gazette, so source_tier says so. Titles are
our English renderings of the Arabic titles; number, date and Gazette issue are as the database shows them. The texts
were not read in full, so the rows are Unverified. New rows go right after the last Lebanese row.
Idempotent: rows whose link is already in the table are skipped.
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
TYPE = {"Law": "statute", "Decree": "regulation", "Instructions": "regulation", "Notice": "regulation",
        "Circular": "regulation", "Decision": "decision", "Legislative Decree": "statute",
        "French High Commissioner Decision": "regulation"}
have = {r["url"] for r in rows} | {r["id"] for r in rows}
pos = max(i for i, r in enumerate(rows) if r["s"] == "LB") + 1
added = 0
for n in csv.DictReader(open(INC / "laws-lb-2026-12-05d.csv", encoding="utf-8")):
    year = n["adopted"]
    rid = f"lb-{year}-{slug(n['title'])}"[:60].rstrip("-")
    if n["official_link"] in have or rid in have:
        continue
    r = dict.fromkeys(cols, "")
    r.update(id=rid, s="LB", region="mideast", title=n["title"], orig=n["title_original"], no=n["number"], year=year,
             type=TYPE.get(n["type"], "regulation"), topic=n["topic"], farm_domestic=n["covers_farm_or_domestic_work"],
             url=n["official_link"], link="text", source_tier=n["source_tier"], status="Unverified",
             note="Found in the Lebanese University legal database on 2026-12-05. " + n["note"], last_checked=DATE)
    rows.insert(pos + added, r); added += 1
    have.add(rid)

with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
