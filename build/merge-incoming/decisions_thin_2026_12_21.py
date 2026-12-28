"""Court Decisions entries from the crawl of thinly covered countries on 21 December 2026 (status C, unchecked).

Usage: python3 build/merge-incoming/decisions_thin_2026_12_21.py SITE OUT.json
Reads   data/southeast-asia/incoming/court-decisions-my-2026-12-21.csv (86 Malaysian e-Judgment rows, screened by hand
        from 586 hits of 30 search terms: 82 citizenship of children born in or to Malaysia, among them children of
        foreign mothers and abandoned children; the Malaysian Bar's challenge to the repatriation of Rohingya refugees;
        a domestic-helper recruitment contract; 2 Passports Act cases)
        data/countries-of-origin/incoming/court-decisions-id-mk-2026-12-21.csv (1 Indonesian Constitutional Court decision)
Writes  OUT.json for patch_site_decisions.py. Listing only: no judgment has been read. Private persons are not named:
        entries are named by subject and case number. Rows already on the site (case number or link) are skipped.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
norm = lambda s: re.sub(r"[^0-9a-z]", "", s.lower())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
seen_cite, seen_url, ids = set(), set(), {d["id"] for d in existing}
for d in existing:
    seen_cite |= {norm(d["cc"] + p) for p in d.get("cite", "").split(";") if len(norm(p)) > 4}
    seen_url |= {s["u"].rstrip("/") for s in d.get("src", [])}


def entry(**kw):
    base = dict(region="asia", forum="destination", tier="national", level="first", sector="", issues=[], situations=[],
                stages=[3], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
                tools=[], args=[], after=[], plain_id=ID_TEXT, branch="criminal")
    base.update(kw)
    return base


LEVEL = {"Mahkamah Persekutuan": ("apex", "Federal Court of Malaysia"), "Mahkamah Rayuan": ("appeal", "Court of Appeal of Malaysia"),
         "Mahkamah Tinggi": ("first", "High Court of Malaya / Sabah and Sarawak"), "Mahkamah Sesyen": ("first", "Sessions Court, Malaysia"),
         "Mahkamah Majistret": ("first", "Magistrates' Court, Malaysia")}
CODES = {
    "citizenship": dict(name="Citizenship by operation of law", branch="constitutional", issues=["nationality"],
                        situations=["residence"], stages=[5]),
    "refugee": dict(name="Malaysian Bar v Director General of Immigration and others (repatriation of Rohingya refugees)",
                    branch="administrative", issues=["asylum", "repatriation"], situations=["arrest", "residence"], stages=[5],
                    sector="asylum seekers and refugees"),
    "agency": dict(name="Employers v domestic helper recruitment agency", branch="private", issues=["recruitment"],
                   situations=["fees"], stages=[1], sector="domestic work"),
    "passport": dict(name="Public Prosecutor v accused (Passports Act 1966, s 12(1)(f))", branch="criminal",
                     issues=["criminal", "residence"], situations=["passport"], stages=[3]),
}

out = []
for x in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-my-2026-12-21.csv", encoding="utf-8")):
    c = dict(CODES[x["category"]])
    lvl, court = LEVEL[x["court_local"]]
    if x["court_local"] == "Mahkamah Tinggi" and re.search(r"appeal|rayuan", x["note"], re.I) and x["category"] == "passport":
        lvl = "appeal"
    name = c.pop("name")
    if x["category"] in ("citizenship", "agency", "passport"):
        name = f"{name} ({x['case_no']})"
    summ = x["note"].split("Summary (shortened, IMR):", 1)[-1].strip()
    out.append(entry(id=f"c-my-{slug(x['case_no'])}"[:80], name=name, court=court, cc="MY", level=lvl, date=x["date"],
                     cite=x["case_no"], plain=f"Listing only; judgment not read. Summary published on the e-Judgment portal "
                     f"(shortened by IMR): {summ}.",
                     src=[{"t": "Judiciary of Malaysia, e-Judgment portal (grounds of judgment)", "u": x["official_link"]}], **c))

for r in csv.DictReader(open(ROOT / "data/countries-of-origin/incoming/court-decisions-id-mk-2026-12-21.csv", encoding="utf-8")):
    out.append(entry(id=f"c-id-mk-{slug(r['case_no'])}", name=f"Putusan Nomor {r['case_no']}: {r['case_name_local']}",
                     court="Constitutional Court of Indonesia", cc="ID", level="apex", date=r["date"],
                     cite=f"Putusan Nomor {r['case_no']}", branch="constitutional", forum="origin",
                     issues=["access"], situations=["residence"], stages=[3],
                     plain=f"Listing only; decision not read. {r['note']}",
                     src=[{"t": "Constitutional Court of Indonesia, decisions (mkri.id)", "u": r["official_link"]}]))

kept, skipped = [], []
for e in out:
    u = e["src"][0]["u"].rstrip("/")
    keys = [norm(e["cc"] + c) for c in e["cite"].split(";") if len(norm(c)) > 4]
    if any(k in seen_cite for k in keys) or e["id"] in ids or u in seen_url:
        skipped.append(e["id"]); continue
    seen_cite.update(keys); ids.add(e["id"]); seen_url.add(u)
    kept.append(e)
json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(kept), Counter(e["cc"] for e in kept), "skipped:", skipped)
