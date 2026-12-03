"""Add three Ethiopian texts found on the Ministry of Labour and Skills site (mols.gov.et) on 3 December 2026.

Usage: python3 build/merge-incoming/laws_et_mols_2026_12_03.py   then   MERGE_DATE=2026-12-03 python3 build/merge-incoming/national_laws_page.py
The ministry site would not load from the cloud; Pranoto opened it in his Chrome and the crawl ran there. Titles come
from the ministry's page titles and PDF file names (Amharic, translated by us); the PDFs themselves were not read, so
the rows are Unverified. Dates: the Ethiopian calendar year 2017 runs from September 2024 to September 2025.
Idempotent: rows whose id is already in the table are skipped. New rows go right after the Ethiopian Labour Proclamation.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NLP = ROOT / "data/migration-law/national-laws.csv"
rows = list(csv.DictReader(open(NLP, encoding="utf-8")))
cols = list(rows[0].keys())
TIER = "official (Ministry of Labour and Skills website, mols.gov.et)"
NEW = [
    dict(id="et-2025-overseas-employment-proclamation-1389", title="Overseas Employment Proclamation",
         orig="የውጭ ሀገር ሥራ ስምሪት አዋጅ", no="Proclamation No. 1389/2017 (Ethiopian calendar)", year="2025", type="statute",
         topic="labor; recruitment", url="https://mols.gov.et/wp-content/uploads/2025/09/የውጭ_ሀገር_ሥራ_ስምሪት_አዋጅ_ቁጥር_13892017_.pdf",
         note="Found on mols.gov.et on 2026-12-03 (page 'The new Overseas Employment Proclamation', PDF uploaded September 2025); "
              "text in Amharic, not yet read. Year 2017 E.C. = 2024/25. Probably replaces Overseas Employment Proclamation "
              "923/2016 and its amendment 1246/2021, which are not posted; to be checked against the text."),
    dict(id="et-2024-directive-work-permits-foreign-nationals", title="Directive on issuing work permits to foreign nationals",
         orig="ለውጭ አገር ዜጎች የሥራ ፈቃድ የሚሰጥበትን መመሪያ", no="", year="", type="regulation",
         topic="labor; work permits", url="https://mols.gov.et/wp-content/uploads/2024/01/ለውጭ_አገር_ዜጎች_የሥራ_ፈቃድ_የሚሰጥበትን_.pdf",
         note="Found on mols.gov.et on 2026-12-03 (PDF uploaded January 2024); text in Amharic, not yet read, so number and "
              "date are still to be filled in. Ministry directive under the Labour Proclamation 1156/2019."),
    dict(id="et-2024-directive-private-employment-agencies-local", title="Directive on the conditions for private employment agencies providing local employment services",
         orig="የግል ሥራና ሠራተኛ አገናኝ ኤጀንሲዎች በሀገር ውስጥ የሥራ ስምሪት አገልግሎት ስለሚሰጡበት ሁኔታ ለመወሰን የወጣ መመሪያ", no="", year="",
         type="regulation", topic="labor; recruitment",
         url="https://mols.gov.et/wp-content/uploads/2024/03/የግል_ሥራና_ሠራተኛ_አገናኝ_ኤጀንሲዎች_በሀገር_ውስጥ_የሥራ_ስምሪት_አገልግሎት_ስለሚሰጡበት_ሁኔታ_ለመወሰን.pdf",
         note="Found on mols.gov.et on 2026-12-03 (PDF uploaded March 2024); text in Amharic, not yet read. Covers placement "
              "inside Ethiopia, not overseas recruitment; kept because the same agencies recruit for work abroad."),
]
have = {r["id"] for r in rows}
pos = next(i for i, r in enumerate(rows) if r["id"] == "et-2019-labour-proclamation") + 1
added = 0
for n in NEW:
    if n["id"] in have:
        continue
    r = dict.fromkeys(cols, "")
    r.update(n, s="ET", region="africa", link="text", source_tier=TIER, status="Unverified", last_checked="2026-12-03")
    rows.insert(pos + added, r); added += 1
for r in rows:
    if r["id"] == "et-2019-labour-proclamation":
        r["note"] = r["note"].replace("Overseas Employment Proclamation 923/2016 and 1246/2021 are not posted on the ministry site.",
                                      "Overseas Employment Proclamation 923/2016 and 1246/2021 are not posted on the ministry site; the newer Proclamation 1389/2017 (E.C.) is.")
with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
