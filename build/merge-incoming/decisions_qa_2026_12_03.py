"""Turn the Qatar Court of Cassation rows of 3 December 2026 into Court Decisions entries.

Usage: python3 build/merge-incoming/decisions_qa_2026_12_03.py SITE OUT.json   then patch_site_decisions.py SITE OUT.json
Reads data/gcc/incoming/court-decisions-qa-2026-12-03.csv (18 rulings picked from the Supreme Judiciary Council's
encyclopedia of Qatari rulings and principles, searched by the law in dispute: residence/sponsorship laws 3/1984,
4/2009, 21/2015, Labour Law 14/2004, trafficking law 15/2011, worker housing law 15/2010) and
link-upgrades-qa-2026-12-03.csv (official links for 4 Qatari rulings already on the site).
Every new entry has status C (unverified). The holding paraphrases the court's own published principle; the full
judgment has not been read. Neutral wording (Gulf). Safe to rerun: rows already on the site are skipped.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/gcc/incoming"
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
bycite = {norm(d.get("cite", "")): d["id"] for d in existing}
urls = {s["u"] for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
SRC_T = "Supreme Judiciary Council of Qatar, encyclopedia of rulings and principles (official, Arabic)"
new, links, skipped = [], {}, []
for r in csv.DictReader(open(INC / "court-decisions-qa-2026-12-03.csv", encoding="utf-8")):
    if norm(r["case_no"]) in bycite or r["official_link"] in urls:
        skipped.append(r["case_no"]); continue
    no = r["case_no"].rsplit(" ", 1)[-1]
    did = "c-l-qa-cassation-" + no.replace("/", "-")
    if did in ids:
        skipped.append(r["case_no"]); continue
    new.append(dict(region="gulf", forum="destination", tier="national", level="apex", status="C", q="", q_id="",
                    plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[], follow="unknown", outcome="unknown",
                    sector="", id=did, name=r["name"], court=r["court"], cc="QA", date=r["date"], cite=r["case_no"],
                    branch=r["branch"], issues=r["issues"].split(";"), situations=r["situations"].split(";"),
                    stages=[int(x) for x in r["stages"].split(";")], held=r["holding_from_official_principles"],
                    plain=r["name"] + ". Summary drawn from the court's published principle; the full judgment has not yet been read.",
                    src=[{"t": SRC_T, "u": r["official_link"]}]))
    ids.add(did)
for r in csv.DictReader(open(INC / "link-upgrades-qa-2026-12-03.csv", encoding="utf-8")):
    did = bycite.get(norm(r["citation_on_site"]))
    if did and r["official_link"] not in urls:
        links[did] = [{"t": SRC_T, "u": r["official_link"]}]
json.dump({"new": new, "links": links, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new", len(new), "links", len(links), "skipped", skipped)
