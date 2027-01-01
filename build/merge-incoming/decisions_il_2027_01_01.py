"""Turn the Israel Supreme Court crawl of 1 January 2027 into Court Decisions entries.

Usage: python3 build/merge-incoming/decisions_il_2027_01_01.py SITE OUT.json   then patch_site_decisions.py SITE OUT.json
Reads data/middle-east/incoming/court-decisions-il-2027-01-01.csv: judgments of the Supreme Court of Israel (also
sitting as the High Court of Justice) found through the court's own database (supremedecisions.court.gov.il,
Home/SearchVerdicts, judgments only) with 28 Hebrew migration terms. 3,362 distinct cases came back; 345 had a
Population Authority or Interior Ministry party or two specific terms and at least four pages; their Hebrew texts
were fetched and the migration terms counted; 102 not yet on the site scored 5 or more; 43 kept by hand from the
party names and term counts (asylum, trafficking, naturalisation, family unification, residence and unlawful stay,
foreign workers). The judgments have not been read; names are transliterated from Hebrew.
Every new entry has status C (unverified). Rows already on the site (same case number, link or id) are skipped.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
num = lambda s: (re.search(r"(\d+(?:[-/]\d+)+)\s*$", s or "") or [None, ""])[1].replace("-", "/")
cites = {num(d.get("cite", "")) for d in existing if d.get("cc") == "IL"}
urls = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
SRC = "Supreme Court of Israel, judgments database (official, Hebrew)"
HCJ = "Supreme Court of Israel (sitting as High Court of Justice)"
new, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/middle-east/incoming/court-decisions-il-2027-01-01.csv", encoding="utf-8")):
    n = num(r["case_no"])
    did = "c-l-il-%s-%s" % (r["type"].lower(), n.replace("/", "-"))
    if n in cites or r["link"] in urls or did in ids:
        skipped.append(r["case_no"]); continue
    cites.add(n); urls.add(r["link"]); ids.add(did)
    iss = [x for x in r["issues"].split(";") if x]
    new.append(dict(region="mideast", forum="destination", tier="national", level="apex", status="C", q="", q_id="",
                    plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[], follow="unknown", cc="IL",
                    date=r["date"], court=HCJ if r["type"] == "HCJ" else "Supreme Court of Israel", id=did,
                    name=r["name"], cite=r["case_no"], branch=r["branch"],
                    sector="asylum seekers and refugees" if "asylum" in iss else "all sectors",
                    issues=iss, situations=[r["situations"]], stages=[3], outcome="unknown", held="",
                    plain=r["topic"] + ". Topic inferred from the court's search list and term counts in the Hebrew "
                          "text; the judgment has not yet been read.",
                    src=[{"t": SRC, "u": r["link"]}]))
json.dump({"new": new, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new", len(new), "skipped", skipped)
