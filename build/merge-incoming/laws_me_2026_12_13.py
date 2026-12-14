"""Middle East crawl of 13 December 2026: national laws, lower-level rules and government policy documents
for Palestine (new country), Egypt, Türkiye and Iran, into the national laws table, as unverified.

Usage: python3 build/merge-incoming/laws_me_2026_12_13.py   then   MERGE_DATE=2026-12-13 python3 build/merge-incoming/national_laws_page.py
Reads data/middle-east/incoming/laws-{ps,eg,tr,ir}-2026-12-13*.csv. The PS, EG and TR files use the usual incoming
columns; the IR file uses the qavanin.ir columns (issuer, adopted_jalali). New rows go right after the last row of the
same country; a new country goes after the last Middle East row. The texts were not read in full, so every row is
Unverified. Idempotent: links and ids already in the table are skipped.
"""
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NLP = ROOT / "data/migration-law/national-laws.csv"
INC = ROOT / "data/middle-east/incoming"
DATE = "2026-12-13"
TYPE = {"Law": "statute", "Decree": "regulation", "Decision": "decision", "Policy": "policy", "Agreement": "agreement",
        "regulation": "regulation", "decision": "decision", "statute": "statute"}
rows = list(csv.DictReader(open(NLP, encoding="utf-8")))
cols = list(rows[0].keys())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
have = {r["url"] for r in rows} | {r["id"] for r in rows}
added = 0


def insert(rec):
    global added
    same = [i for i, r in enumerate(rows) if r["s"] == rec["s"]]
    pos = (max(same) if same else max(i for i, r in enumerate(rows) if r["region"] == "mideast")) + 1
    rows.insert(pos, rec)
    have.update((rec["id"], rec["url"]))
    added += 1


for f in sorted(INC.glob("laws-*-2026-12-13*.csv")):
    for n in csv.DictReader(open(f, encoding="utf-8")):
        s, year = n["country"], n["adopted"][:4]
        rid = f"{s.lower()}-{year or 'nd'}-{slug(n['title'])}"[:60].rstrip("-")
        if n["official_link"] in have or rid in have:
            continue
        r = dict.fromkeys(cols, "")
        if "issuer" in n:  # qavanin.ir columns
            r.update(id=rid, s=s, region="mideast", title=n["title"], orig=n["title_original"], year=year,
                     type=TYPE.get(n["type"], n["type"]), topic=n["topic"], url=n["official_link"], link="text",
                     source_tier=n["source_tier"], status="Unverified",
                     note=f"Issued by: {n['issuer']}. Adopted {n['adopted_jalali']} SH. " + n["note"], last_checked=DATE)
        else:
            ty = TYPE.get(n["type"], "regulation")
            r.update(id=rid, s=s, region="mideast", title=n["title"], orig=n["title_original"], no=n["number"], year=year,
                     amended=n.get("amended", ""), type=ty, topic=n["topic"],
                     farm_domestic=n.get("covers_farm_or_domestic_work", ""), url=n["official_link"],
                     link="guidance" if ty == "policy" else "text", source_tier=n["source_tier"], status="Unverified",
                     note=(f"Regional instrument ({n['regional_body']}). " if n.get("regional_body") else "") + n["note"],
                     last_checked=DATE)
        insert(r)

with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)  # the table uses CRLF line ends
print("added", added, "now", len(rows))
