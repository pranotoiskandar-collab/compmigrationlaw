"""Three more Brunei decisions found 5 Dec 2026 on the Judiciary of Brunei Darussalam judgments page (judiciary.gov.bn)
through its WordPress search with 20 further terms (Immigration Act, illegal immigrant, foreign worker, work pass,
harbouring, smuggling, labour, passport, deportation and others): two Court of Appeal rulings under the Trafficking and
Smuggling Persons Order 2004 and an Intermediate Court workplace-injury claim that awards repatriation costs.
Alcohol smuggling, bail and media releases were dropped.

Usage: python3 build/merge-incoming/decisions_bn_2026_12_05.py SITE OUT.json
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
existing = json.loads((SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8").split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
urls = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}
LEVEL = {"Court of Appeal": "apex", "High Court": "appeal", "Intermediate Court": "first"}


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


out = []
for r in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-bn-2026-12-05.csv", encoding="utf-8")):
    if r["official_link"].rstrip("/") in urls:
        continue
    cno, low = r["case_no"], r["note"].lower()
    lvl = "first" if cno.startswith(("HCCT", "ICCT", "ICCS")) else LEVEL[r["court_local"]]
    sector = ""
    if "domestic helper" in low:
        codes = dict(issues=["wages", "criminal"], situations=["arrest"]); sector = "domestic work"
    elif "maid" in low:
        codes = dict(issues=["abuse", "criminal"], situations=["arrest"]); sector = "domestic work"
    elif "trafficking" in low and "recruited" in low:
        codes = dict(issues=["trafficking", "recruitment"], situations=["forced"])
    elif "workplace accident" in low:
        codes = dict(issues=["injury"], situations=["injury"]); sector = "construction"
    elif "traffick" in low or "smuggl" in low:
        codes = dict(issues=["trafficking", "criminal"], situations=["arrest"])
    else:
        codes = dict(issues=["residence", "criminal"], situations=["arrest"])
    eid = f"c-bn-{slug(cno.split(';')[0])}"
    assert eid not in ids, eid
    out.append(dict(id=eid, name=r["case_name_local"], court=f"{r['court_local']}, Brunei Darussalam", cc="BN", region="asia",
                    forum="destination", tier="national", level=lvl, date=r["date"], cite=cno, sector=sector, stages=[3],
                    outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True, tools=[], args=[],
                    after=[], plain_id=ID_TEXT, branch="private" if r["category"] == "civil" else "criminal", plain=f"Listing only; judgment not read. {r['note']}",
                    src=[{"t": "Judiciary of Brunei Darussalam, judgments (judiciary.gov.bn)", "u": r["official_link"]}], **codes))
json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out))
