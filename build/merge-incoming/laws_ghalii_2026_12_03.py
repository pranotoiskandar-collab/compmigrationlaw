"""Add three Ghanaian laws found on GhaLII on 3 December 2026 to data/migration-law/national-laws.csv.

Usage: python3 build/merge-incoming/laws_ghalii_2026_12_03.py   then   MERGE_DATE=2026-12-03 python3 build/merge-incoming/national_laws_page.py
Found by listing GhaLII's legislation pages and filtering titles. Texts not yet read, so the rows are Unverified.
GhaLII is a legal information institute run with the Judicial Service (flagged LII, like the other Ghana rows).
Idempotent: rows whose id is already in the table are skipped. New rows go after the last Ghana row.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NLP = ROOT / "data/migration-law/national-laws.csv"
rows = list(csv.DictReader(open(NLP, encoding="utf-8")))
cols = list(rows[0].keys())
TIER = "LII (GhaLII, judiciary partnership)"
G = "https://ghalii.org/akn/gh/act/"
NEW = [
    dict(id="gh-2000-citizenship-act-2000", title="Citizenship Act, 2000", no="Act 591", year="2000", type="statute",
         topic="mobility", url=G + "2000/591/eng@2001-01-05",
         note="Listed on GhaLII on 2026-12-03 (GhaLII titles it 'Citizenship Act, 2001'; version dated 2001-01-05); text not yet checked. Dual citizenship and citizenship of Ghanaians abroad."),
    dict(id="gh-2016-immigration-service-act-2016", title="Immigration Service Act, 2016", no="Act 908", year="2016", type="statute",
         topic="mobility", url=G + "2016/908/eng@2016-03-08",
         note="Listed on GhaLII on 2026-12-03; text not yet checked. Sets up the Ghana Immigration Service and its powers."),
    dict(id="gh-2020-labour-domestic-workers-regulations-2020", title="Labour (Domestic Workers) Regulations, 2020", no="LI 2408",
         year="2020", type="regulation", topic="labor", farm_domestic="domestic", url=G + "li/2020/2408/eng@2020-06-12",
         note="Listed on GhaLII on 2026-12-03; text not yet checked. Regulations under the Labour Act 2003 for domestic workers."),
]
have = {r["id"] for r in rows}
pos = max(i for i, r in enumerate(rows) if r["s"] == "GH") + 1
added = 0
for n in NEW:
    if n["id"] in have:
        continue
    r = dict.fromkeys(cols, "")
    r.update(n, s="GH", region="africa", link="text", source_tier=TIER, status="Unverified", last_checked="2026-12-03")
    rows.insert(pos + added, r); added += 1
with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
