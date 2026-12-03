"""Build data/africa/incoming/court-decisions-ghalii-2026-12-03.csv from the GhaLII crawl of 3 December 2026.

Usage: python3 -I build/africa-crawl/build_ghalii_2026_12_03.py
Pranoto sent ghalii.org on 3 December 2026. 19 keyword searches of GhaLII judgments (immigration, deportation, aliens,
work permit, refugee, human trafficking, citizenship and others; about 900 hits) were screened by hand from the search
listing and its summary lines; 25 Ghanaian decisions that are about non-nationals, deportation, nationality,
trafficking or migrant workers were kept (raw-2026-12-03/ghalii_raw.tsv). Regional decisions hosted on GhaLII (African
Commission, African Court, ECOWAS Court) were left out. Judgments not yet read: status C, Unverified.
GhaLII is a legal information institute run with the Judicial Service, so the link is flagged as LII, not official.
"""
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data/africa/incoming/raw-2026-12-03/ghalii_raw.tsv"
OUT = ROOT / "data/africa/incoming/court-decisions-ghalii-2026-12-03.csv"
COLS = ["id", "name", "court", "tier", "forum", "level", "country", "region", "date", "citation", "branch", "sector", "issues",
        "situations", "stages", "outcome", "follow_up", "arguments", "status", "reasoning_tools", "question", "holding",
        "plain_en", "plain_id", "sources", "official_link", "source_tier", "site_status", "checked_on", "note"]
ADMIN = ("Minister", "Head, Ghana Immigration", "Asare v The State", "Bruce v Attorney", "Osei-Bonsu")
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
rows = []
for r in csv.DictReader(open(RAW, encoding="utf-8"), delimiter="\t"):
    court = r["court"]
    level = "apex" if "Supreme" in court else ("appeal" if "Appeal" in court else "first")
    name = r["name"]
    if any(a in name for a in ADMIN):
        branch = "administrative"
    elif re.search(r"\bRepublic\b|\bThe State\b", name):
        branch = "criminal"
    else:
        branch = "private"
    origin = re.search(r"traffick|dual citizenship|abroad", r["issue"], re.I)
    party = re.sub(r"^(The )?Republic v |^Republic v ", "", name).split(" v ")[0].split(";")[0]
    rows.append(dict.fromkeys(COLS, "") | dict(
        id=f"af-gh-{slug(party)[:40].strip('-')}-{r['date'][:4]}", name=name, court=court, tier="national",
        forum="origin" if origin else "destination", level=level, country="GH", region="africa", date=r["date"],
        citation=r["citation"], branch=branch, status="C", sources="https://ghalii.org" + r["url"],
        source_tier="LII (GhaLII, judiciary partnership; not the court's own site)", site_status="new",
        note=f"Unverified (AI-gathered from the GhaLII search listing on 2026-12-03; judgment not yet read). Issue: {r['issue']}"))
ids = [r["id"] for r in rows]
assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, COLS); w.writeheader(); w.writerows(rows)
print("wrote", len(rows), OUT.name)
