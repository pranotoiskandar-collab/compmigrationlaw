"""Turn the Qatar and Bahrain Court of Cassation rows of 4 December 2026 into Court Decisions entries.

Usage: python3 build/merge-incoming/decisions_gulf_2026_12_04.py SITE OUT.json   then patch_site_decisions.py SITE OUT.json
Reads data/gcc/incoming/court-decisions-qa-2026-12-04.csv (Qatar Court of Cassation rulings found through the text
search of the Supreme Judiciary Council's encyclopedia) and court-decisions-bh-cassation-2026-12-04.csv (Bahrain
Court of Cassation rulings from the Supreme Judicial Council's official collection of principles, ahkam.sjc.bh).
Every new entry has status C (unverified). The holding paraphrases the court's own published principle; the full
judgment has not been read. Neutral, flat wording (Gulf). Safe to rerun: rows already on the site are skipped.
Qatar appeal numbers repeat across chambers, so a second new ruling with the same number gets a chamber suffix.
A number already on the site is skipped (four such rows on 4 Dec 2026 were further principles of rulings already listed).
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/gcc/incoming"
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
bycite = {norm(d.get("cite", "")) + "|" + norm(d.get("court", "")) for d in existing}
urls = {s["u"] for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}
site_ids = set(ids)
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
SRC = {"QA": "Supreme Judiciary Council of Qatar, encyclopedia of rulings and principles (official, Arabic)",
       "BH": "Supreme Judicial Council of Bahrain, Court of Cassation rulings (official, Arabic)"}
CH = {"criminal": "crim", "civil": "civ", "commercial": "com", "labour": "lab", "administrative": "adm", "family": "fam"}
new, skipped = [], []


def chamber(court):
    m = re.search(r"\((\w+)", court)
    return CH.get(m.group(1).lower(), m.group(1).lower()[:4]) if m else "x"


def add(r, did):
    if norm(r["case_no"]) + "|" + norm(r["court"]) in bycite or r["official_link"] in urls:
        skipped.append(r["case_no"]); return
    if did in site_ids:  # same appeal number already on the site: usually the same ruling filed under another chamber
        skipped.append(r["case_no"]); return
    if did in ids:
        did += "-" + chamber(r["court"])
    if did in ids:
        skipped.append(r["case_no"]); return
    new.append(dict(region="gulf", forum="destination", tier="national", level="apex", status="C", q="", q_id="",
                    plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[], follow="unknown",
                    outcome=r.get("outcome") or "unknown", sector="", id=did, name=r["name"], court=r["court"],
                    cc=r["country"], date=r["date"], cite=r["case_no"], branch=r["branch"],
                    issues=[x for x in r["issues"].split(";") if x],
                    situations=[x for x in r["situations"].split(";") if x],
                    stages=[int(x) for x in r["stages"].split(";") if x], held=r["holding_from_official_principles"],
                    plain=r["name"] + ". Summary drawn from the court's published principle; the full judgment has not yet been read.",
                    src=[{"t": SRC[r["country"]], "u": r["official_link"]}]))
    ids.add(did)
    urls.add(r["official_link"])


for r in csv.DictReader(open(INC / "court-decisions-qa-2026-12-04.csv", encoding="utf-8")):
    add(r, "c-l-qa-cassation-" + r["case_no"].rsplit(" ", 1)[-1].replace("/", "-"))
for r in csv.DictReader(open(INC / "court-decisions-bh-cassation-2026-12-04.csv", encoding="utf-8")):
    nos = re.findall(r"\d+/\d{4}", r["case_no"])
    no, yr = nos[0].split("/")
    add(r, "c-l-bh-cass-%s-%s-%s" % (chamber(r["court"]), no, yr))
json.dump({"new": new, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new", len(new), "skipped", skipped)
