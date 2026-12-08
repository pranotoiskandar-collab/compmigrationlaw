"""Tag Court Decisions entries that concern disability and migration with the issue "disability".

Usage: python3 build/merge-incoming/tag_disability_2026_12_07.py
Edits data/court-decisions/decisions.csv, data/court-decisions/decisions.json and site/court-decisions/cd-data.js in place.
A decision is tagged when its name, question, holding or summary names disability, permanent incapacity, a disability
benefit or grade, or a person with a disability (EN, ZH, JA, KO, AR, TR, ID, MS, TH terms below), or when its id is in
build/merge-incoming/disability_ids_2026_12_07.txt (the disability-migration crawl of 7 December 2026).
Safe to rerun. Leaves last_checked alone.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RX = re.compile(r"disabilit|disabled|disabling|incapacit|handicap|impairment|wheelchair|\bblind|\bdeaf|mental(ly)? (ill|disab|disorder|retard)|intellectual disab|psychosocial"
                r"|身心障|障害|障礙|障碍|残疾|殘疾|傷殘|伤残|失能|殘廢|장애|장해|"
                r"إعاق|معاق|عجز|ذوي الاحتياجات|"
                r"engelli|maluliyet|"
                r"disabilitas|penyandang cacat|kecacatan|hilang upaya|ilat kekal|"
                r"คนพิการ|ทุพพลภาพ", re.I)
EXTRA = set()
f = ROOT / "build/merge-incoming/disability_ids_2026_12_07.txt"
if f.exists():
    EXTRA = {l.strip() for l in f.read_text().splitlines() if l.strip()}


GENERIC = "(disability, death or wages)"  # catch-all wording on unread Philippine listings: not a sign of disability


def hit(text, did):
    return did in EXTRA or bool(RX.search(text.replace(GENERIC, "")))


# CSV
p = ROOT / "data/court-decisions/decisions.csv"
rows = list(csv.DictReader(open(p, encoding="utf-8", newline="")))
cols = list(rows[0].keys())
tagged = set()
for r in rows:
    if hit(" ".join(r[k] for k in ("name", "question", "holding", "plain_en")), r["id"]):
        iss = [i for i in r["issues"].split(";") if i]
        if "disability" not in iss:
            r["issues"] = ";".join(iss + ["disability"])
        tagged.add(r["id"])
with open(p, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader(); w.writerows(rows)


def fix(dec):
    n = 0
    for d in dec:
        if d["id"] in tagged and "disability" not in d["issues"]:
            d["issues"].append("disability"); n += 1
    return n


# JSON + cd-data.js (same structure, separate files)
jp = ROOT / "data/court-decisions/decisions.json"
raw = jp.read_text(encoding="utf-8")
j = json.loads(raw)
fix(j["decisions"])
jp.write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8")
sp = ROOT / "site/court-decisions/cd-data.js"
src = sp.read_text(encoding="utf-8")
pre, body = src.split("window.CD=", 1)
data = json.loads(body.rstrip().rstrip(";"))
fix(data["decisions"])
sp.write_text(pre + "window.CD=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
from collections import Counter
print("tagged:", len(tagged), Counter(r["country"] for r in rows if r["id"] in tagged).most_common())
