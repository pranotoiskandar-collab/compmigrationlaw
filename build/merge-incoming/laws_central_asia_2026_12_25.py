"""Crawl of the thinnest countries, 25 December 2026: Uzbekistan, Kyrgyzstan and Mongolia laws and lower-level rules.

Usage (from the repository root): python3 build/merge-incoming/laws_central_asia_2026_12_25.py
Reads  data/migration-law/incoming/laws-central-asia-mn-2026-12-25.tsv (110 rows, screened by hand):
         UZ 56 from lex.uz (National Database of Legislation), about 26 title searches, only acts marked in force,
            amending acts left out;
         KG 41 from cbd.minjust.gov.kg (Central Database of Legal Information, Ministry of Justice), 15 title searches,
            3,181 hits, only acts marked "Действует" (in force), amending acts and individual decisions left out;
         MN 13 from legalinfo.mn, 20 title searches, only acts the portal lists as in force.
Adds   rows to data/migration-law/national-laws.csv (region "asia"): a country already in the table goes after its last
       row, a new country after the last "asia" row; never re-sorted; CRLF. Rows whose url is already present are
       skipped, so the script can be rerun. Then run build/merge-incoming/national_laws_page.py.
Titles are IMR's working English translations; no text has been read (status Unverified).
"""
import csv, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATE = "2026-12-25"
IN = ROOT / "data/migration-law/incoming/laws-central-asia-mn-2026-12-25.tsv"
OUT = ROOT / "data/migration-law/national-laws.csv"


def slug(t, n=60):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:n].strip("-")


with open(OUT, encoding="utf-8", newline="") as fh:
    rd = csv.DictReader(fh); fields = rd.fieldnames; rows = list(rd)
urls = {r["url"] for r in rows}; ids = {r["id"] for r in rows}
added = Counter()
with open(IN, encoding="utf-8", newline="") as fh:
    new = list(csv.DictReader(fh, delimiter="\t"))
for r in new:
    if r["url"] in urls:
        continue
    rid = f"{r['s'].lower()}-{r['year']}-{slug(r['title'])}"[:68].strip("-")
    while rid in ids:
        rid += "-b"
    row = {k: "" for k in fields}
    row.update({"id": rid, "s": r["s"], "region": "asia", "title": r["title"], "orig": r["orig"], "no": r["no"],
                "year": r["year"], "type": r["type"], "topic": r["topic"], "farm_domestic": r["farm_domestic"],
                "url": r["url"], "link": "text", "source_tier": r["source_tier"], "status": "Unverified",
                "note": f"Crawl of the thinnest countries, {DATE}; found on the official database, text not read. "
                        f"{r['note']} English title is our working translation.",
                "last_checked": DATE})
    same = [i for i, x in enumerate(rows) if x["s"] == r["s"]]
    last = same[-1] if same else max(i for i, x in enumerate(rows) if x["region"] == "asia")
    rows.insert(last + 1, row); ids.add(rid); urls.add(r["url"]); added[r["s"]] += 1
with open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fields, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)
print("added:", dict(added), "total rows:", len(rows))
