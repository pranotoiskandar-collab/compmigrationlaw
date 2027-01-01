"""Publish the 33 African laws of the 4 December 2026 crawl retry (PR #119; Kenya, Uganda, Zimbabwe, Botswana, Mali).

Usage: python3 build/merge-incoming/laws_africa_retry_2026_12_04.py   then run national_laws_page.py
Adds the rows marked "new" in data/africa/incoming/laws-2026-12-04.csv
to data/migration-law/national-laws.csv. Every row is "Unverified". Idempotent: rows already in the table
(same link, or same country and title) are skipped. New rows are added at the end of the Africa block; the rest of the
table keeps its order.
"""
import csv, os, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data"
DATE = os.environ.get("LAWS_DATE", "2026-12-04")  # LAWS_DATE for later batches (15 Dec: 2026-12-15)
NL_FIELDS = ["id", "s", "region", "title", "orig", "no", "year", "amended", "type", "topic", "farm_domestic",
             "url", "link", "source_tier", "status", "note", "last_checked"]
NLP = D / "migration-law/national-laws.csv"
NL = list(csv.DictReader(open(NLP, encoding="utf-8")))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
have = {r["url"] for r in NL} | {(r["s"], norm(r["title"])) for r in NL}
TYPE = {"law": "statute", "regulation": "regulation", "order": "regulation", "notice": "regulation",
        "bilateral labour agreement": "agreement", "agreement": "agreement", "guidance": "guidance",
        "policy": "policy", "bill": "draft"}
MIDEAST = {"TR", "MA", "TN", "DZ", "LY", "EG", "SY", "YE", "IQ", "JO", "PS", "LB"}


def link_kind(tier):
    t = tier.lower()
    return "un" if t.startswith("un-hosted") else ("guidance" if "guidance" in t else "text")


added = Counter()
# LAWS_IN picks the second batch of the same day (laws-2026-12-04b.csv, the "five more rounds")
import os
for f in ["africa/incoming/" + os.environ.get("LAWS_IN", "laws-2026-12-04.csv")]:
    for r in csv.DictReader(open(D / f, encoding="utf-8")):
        s, title, url = r["country"], r["title"], r["official_link"]
        if r["site_status"] != "new" or not s or url in have or (s, norm(title)) in have:
            continue
        year = (r["adopted"] or "")[:4]
        rid = f"{s.lower()}-{year or 'nd'}-{slug(title)}"[:60].rstrip("-"); n = 2
        while any(x["id"] == rid for x in NL):
            rid = f"{rid[:57]}-{n}"; n += 1
        NL.append({"id": rid, "s": s, "region": "mideast" if s in MIDEAST else "africa", "title": title,
                   "orig": r["title_original"], "no": r["number"], "year": year, "amended": r["amended"],
                   "type": TYPE.get(r["type"].lower(), "statute"), "topic": r["topic"],
                   "farm_domestic": r["covers_farm_or_domestic_work"], "url": url, "link": link_kind(r["source_tier"]),
                   "source_tier": r["source_tier"], "status": "Unverified", "note": r["note"], "last_checked": DATE})
        have.add(url); have.add((s, norm(title))); added[s] += 1

# keep the existing order; move the new rows to just after the last existing Africa row
new_ids = {r["id"] for r in NL[-sum(added.values()):]} if added else set()
old = [r for r in NL if r["id"] not in new_ids]; new = [r for r in NL if r["id"] in new_ids]
last_af = max((i for i, r in enumerate(old) if r["region"] == "africa"), default=len(old) - 1)
NL = old[:last_af + 1] + new + old[last_af + 1:]
with open(NLP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, NL_FIELDS, extrasaction="ignore", restval=""); w.writeheader(); w.writerows(NL)
print("national laws:", len(NL), "added", sum(added.values()), dict(added))
