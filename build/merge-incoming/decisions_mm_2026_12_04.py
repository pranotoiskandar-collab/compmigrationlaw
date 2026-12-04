"""Two more Myanmar Supreme Court rulings found 4 Dec 2026 in the law reports search (rcms.usc.gov.mm) with new
search terms (abroad, immigration, refugees, passports, entry, overseas employment, trafficking). 77 new results were
screened from their headnotes; most were land, inheritance or customs cases, so only these two are kept.

Usage: python3 build/merge-incoming/decisions_mm_2026_12_04.py SITE OUT.json
"""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
existing = json.loads((SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8").split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
urls = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}
CODES = {"1575098747": dict(id="c-mm-usc-cr-480b-1992", name="Union of Myanmar v. U Shwe Win (Myanmar Citizenship Law 1982, section 21)",
                            cite="Criminal Revision No. 480(b) of 1992", branch="criminal", issues=["nationality", "criminal"], situations=["residence"], stages=[5]),
         "1577852570": dict(id="c-mm-usc-cv-50-1965", name="Inpatkamohamet v. Controller of Immigration",
                            cite="Civil Revision No. 50 of 1965", branch="private", issues=["residence"], situations=["residence"], stages=[3])}
out = []
for r in csv.DictReader(open(ROOT / "data/countries-of-origin/incoming/court-decisions-mm-2026-12-04.csv", encoding="utf-8")):
    if r["official_link"] in urls:
        continue
    c = CODES[r["official_link"].rsplit("/", 1)[1]]
    out.append(dict(id=c["id"], name=c["name"], court="Supreme Court of the Union (Myanmar)", cc="MM", region="asia", forum="origin",
                    tier="national", level="apex", date=r["date"], cite=c["cite"], sector="", issues=c["issues"], situations=c["situations"],
                    stages=c["stages"], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True, tools=[],
                    args=[], after=[], plain_id=ID_TEXT, branch=c["branch"],
                    plain=f"Listing only; report not read. {r['note'].split('. ', 1)[1]} The court's site is run by the government in power since February 2021.",
                    src=[{"t": "Supreme Court of the Union, law reports (rcms.usc.gov.mm); site of the government in power since February 2021",
                          "u": r["official_link"]}]))
json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out))
