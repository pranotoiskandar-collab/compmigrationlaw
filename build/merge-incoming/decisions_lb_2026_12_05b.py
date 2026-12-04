"""Turn the third batch of Lebanon rulings (screened 4 December 2026, added 5 December) into Court Decisions entries.

Usage: python3 build/merge-incoming/decisions_lb_2026_12_05.py SITE OUT.json   then patch_site_decisions.py SITE OUT.json
Reads data/middle-east/incoming/court-decisions-lb-2026-12-05b.csv: rulings of the Labour Arbitration Councils, the
State Shura Council, the Court of Cassation and the criminal and civil courts, found on legiliban.ul.edu.lb (Lebanese
University, Centre for Research and Studies in Legal Informatics). That is a public-university database, not a
court's own site, so the source is labelled as such. Every entry has status C (unverified). The holding paraphrases
the published principle; the full judgment has not been read. Safe to rerun: rows already on the site are skipped.
The id carries the legiliban record number, because several rulings print no decision number.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
urls = {s["u"] for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
SRC = "Lebanese University, Centre for Legal Informatics (public university database, not a court site; Arabic)"
AB = [("Labour Arbitration", "lac"), ("Shura", "shura"), ("Cassation of Lebanon (Criminal", "crcass"), ("Cassation", "cass"), ("Criminal Court of Appeal", "crimapp"),
      ("Civil Court of Appeal", "civapp"), ("Criminal Court", "crim")]
new, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/middle-east/incoming/court-decisions-lb-2026-12-05b.csv", encoding="utf-8")):
    if r["official_link"] in urls:
        skipped.append(r["case_no"]); continue
    ab = next(a for k, a in AB if k in r["court"])
    rec = re.search(r"ID=(\d+)", r["official_link"]).group(1)
    did = "c-l-lb-%s-%s-%s" % (ab, r["date"][:4], rec)
    if did in ids:
        skipped.append(r["case_no"]); continue
    new.append(dict(region="mideast", forum="destination", tier="national", level=r["level"], status="C", q="", q_id="",
                    plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[], follow="unknown",
                    outcome=r.get("outcome") or "unknown", sector=r.get("sector", ""), id=did, name=r["name"],
                    court=r["court"], cc="LB", date=r["date"], cite=r["case_no"], branch=r["branch"],
                    issues=[x for x in r["issues"].split(";") if x],
                    situations=[x for x in r["situations"].split(";") if x],
                    stages=[int(x) for x in r["stages"].split(";") if x], held=r["holding_from_official_principles"],
                    plain=r["name"] + ". Summary drawn from the published principle; the full judgment has not yet been read.",
                    src=[{"t": SRC, "u": r["official_link"]}]))
    ids.add(did); urls.add(r["official_link"])
json.dump({"new": new, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new", len(new), "skipped", skipped)
