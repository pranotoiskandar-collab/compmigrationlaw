"""Turn the Southeast Asia re-crawl (3 December 2026) into Court Decisions entries (status C, unchecked).

Usage: python3 build/merge-incoming/decisions_sea_recrawl_2026_12_03.py SITE OUT.json
Reads   data/countries-of-origin/incoming/court-decisions-vn-2026-12-03.csv (6 Viet Nam precedents, forum origin)
        data/southeast-asia/incoming/court-decisions-bn-2026-12-03.csv   (17 Brunei decisions, forum destination)
Writes  OUT.json for patch_site_decisions.py. Listing only: the decisions have not been read; the summary is the
published headnote (Brunei) or the precedent title (Viet Nam). Rows already on the site are skipped.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


seen_cite, seen_url, ids = set(), set(), {d["id"] for d in existing}
for d in existing:
    seen_cite |= {norm(d["cc"] + p) for p in d.get("cite", "").split(";") if len(norm(p)) > 4}
    seen_url |= {s["u"].rstrip("/") for s in d.get("src", [])}


def entry(**kw):
    base = dict(region="asia", forum="destination", tier="national", level="apex", sector="", issues=[], situations=[],
                stages=[], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
                tools=[], args=[], after=[], plain_id=ID_TEXT, branch="criminal")
    base.update(kw)
    return base


out, skipped = [], []

# Viet Nam: official precedents (án lệ) of the Council of Judges, Supreme People's Court
VN_EN = {"02/2016/AL": "Land paid for by a Vietnamese person settled abroad and registered in a relative's name",
         "32/2020/AL": "Land cleared by a person who later emigrated, then used by others for a long time",
         "35/2020/AL": "Farm land handed to relatives before the owner emigrated",
         "65/2023/AL": "Criminal liability for trafficking in persons (job offer through an intermediary)",
         "66/2023/AL": "How to classify the offence of trafficking in persons",
         "68/2023/AL": "Right of an heir settled abroad to inherit a house in kind"}
for r in csv.DictReader(open(ROOT / "data/countries-of-origin/incoming/court-decisions-vn-2026-12-03.csv", encoding="utf-8")):
    crim = r["category"].startswith("Hình")
    codes = (dict(branch="criminal", issues=["trafficking", "recruitment"] if "65/" in r["case_no"] else ["trafficking", "criminal"],
                  situations=["forced"], stages=[1])
             if crim else dict(branch="private", issues=["status"], situations=["residence"], stages=[5]))
    e = entry(id=f"c-vn-anle-{slug(r['case_no'])}", name=f"Precedent No. {r['case_no']}: {VN_EN[r['case_no']]}",
              court="Council of Judges, Supreme People's Court of Viet Nam (precedent)", cc="VN", forum="origin",
              date=r["date"], cite=r["case_no"],
              plain=f"Listing only; precedent not read. Vietnamese title: {r['case_name_local']}. {r['note']}",
              src=[{"t": "Supreme People's Court of Viet Nam, precedents portal (anle.toaan.gov.vn)", "u": r["official_link"]}], **codes)
    out.append(e)

# Brunei: Judiciary of Brunei Darussalam judgments page
LEVEL = {"Court of Appeal": "apex", "High Court": "appeal", "Intermediate Court": "first"}
for r in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-bn-2026-12-03.csv", encoding="utf-8")):
    note, cno = r["note"], r["case_no"]
    lvl = LEVEL[r["court_local"]]
    if r["court_local"] == "High Court" and cno.startswith("HCCT"):
        lvl = "first"
    low = note.lower()
    if "domestic helper" in low:
        codes = dict(issues=["criminal"], situations=["arrest"], sector="domestic work")
    elif "passport" in low or "stamp" in low:
        codes = dict(issues=["criminal", "residence"], situations=["passport"])
    elif "trafficking" in low or "smuggl" in low or "2004 order" in low:
        codes = dict(issues=["trafficking", "criminal"], situations=["arrest"])
    elif "bail" in low:
        codes = dict(issues=["detention", "criminal"], situations=["arrest"])
    else:
        codes = dict(issues=["residence", "criminal"], situations=["arrest"])
    name = r["case_name_local"] if r["case_name_local"] != cno else f"Public Prosecutor v [name not given] ({cno})"
    e = entry(id=f"c-bn-{slug(cno)}"[:80], name=name, court=f"{r['court_local']}, Brunei Darussalam", cc="BN", level=lvl,
              date=r["date"], cite=cno, stages=[3],
              plain=f"Listing only; judgment not read. {note}",
              src=[{"t": "Judiciary of Brunei Darussalam, judgments (judiciary.gov.bn)", "u": r["official_link"]}], **codes)
    out.append(e)

kept = []
for e in out:
    u = e["src"][0]["u"].rstrip("/")
    if norm(e["cc"] + e["cite"]) in seen_cite or e["id"] in ids or u in seen_url:
        skipped.append(e["id"]); continue
    seen_cite.add(norm(e["cc"] + e["cite"])); ids.add(e["id"]); seen_url.add(u)
    kept.append(e)

json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(kept), Counter(e["cc"] for e in kept), "skipped:", skipped)
