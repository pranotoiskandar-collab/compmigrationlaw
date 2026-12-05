"""Lower-level regulations round 2, 5 December 2026: Egyptian Ministry of Labour decisions on work permits for
foreigners (labour.gov.eg) and Iraqi Ministry of Labour instruments (molsa.gov.iq listing), plus an official link for
Egypt's Labour Law 14/2025.

Usage: python3 build/merge-incoming/laws_eg_iq_2026_12_05.py   then   MERGE_DATE=2026-12-05 python3 build/merge-incoming/national_laws_page.py
Reads data/middle-east/incoming/laws-eg-iq-2026-12-05.csv. Rows are Unverified. Each new row goes right after the last
row of its country. Idempotent.
"""
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NLP = ROOT / "data/migration-law/national-laws.csv"
INC = ROOT / "data/middle-east/incoming/laws-eg-iq-2026-12-05.csv"
DATE = "2026-12-05"
EG_LABOUR = "https://www.labour.gov.eg/media/0iedik3q/القانون-رقم-14-لسنة-2025-بإصدار-قانون-العمل.pdf"
rows = list(csv.DictReader(open(NLP, encoding="utf-8")))
cols = list(rows[0].keys())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
for r in rows:  # official link for Egypt's Labour Law 14/2025 (was FAOLEX)
    if r["s"] == "EG" and r["url"] == "http://faolex.fao.org/docs/pdf/egy238132.pdf":
        r.update(url=EG_LABOUR, link="text", source_tier="official (Ministry of Labour website, labour.gov.eg; Arabic)",
                 last_checked=DATE)
have = {r["url"] for r in rows} | {r["id"] for r in rows}
added = 0
for n in csv.DictReader(open(INC, encoding="utf-8")):
    rid = f"{n['country'].lower()}-{n['year']}-{slug(n['title'])}"[:60].rstrip("-")
    if rid in have or (n["link"] == "text" and n["official_link"] in have):
        continue
    r = dict.fromkeys(cols, "")
    r.update(id=rid, s=n["country"], region="mideast", title=n["title"], orig=n["title_original"], year=n["year"],
             type=n["type"], topic=n["topic"], url=n["official_link"], link=n["link"], source_tier=n["source_tier"],
             status="Unverified", note=f"Issued by: {n['issuer']}. " + n["note"], last_checked=DATE)
    pos = max(i for i, x in enumerate(rows) if x["s"] == n["country"]) + 1
    rows.insert(pos, r); have.add(rid); added += 1
with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
