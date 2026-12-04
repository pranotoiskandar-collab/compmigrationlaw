"""One Thai Constitutional Court ruling found 5 Dec 2026 by searching the Royal Thai Government Gazette
(ratchakitcha.soc.go.th) for "ค้ามนุษย์" (trafficking): Ruling No. 7/2567 (2024) on section 45, paragraph 4, of the
Trafficking Cases Procedure Act, referred by the Supreme Court. Listing only: status C, ruling not read.

Usage: python3 build/merge-incoming/decisions_th_cc_2026_12_05.py SITE OUT.json
"""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
existing = json.loads((SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8").split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
urls = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}

out = []
for r in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-th-cc-2026-12-05.csv", encoding="utf-8")):
    eid = "c-th-cc-7-2567"
    if r["official_link"] in urls or eid in ids:
        continue
    out.append(dict(id=eid, name=r["case_name_local"], court="Constitutional Court of Thailand", cc="TH", region="asia",
                    forum="destination", tier="national", level="apex", date=r["date"], cite=r["case_no"], sector="",
                    issues=["trafficking", "criminal", "equality"], situations=["forced"], stages=[3], outcome="unknown",
                    follow="unknown", status="C", q="", q_id="", held="", harvest=True, tools=[], args=[], after=[],
                    plain_id=ID_TEXT, branch="constitutional", plain=f"Listing only; ruling not read. {r['note']}",
                    src=[{"t": "Royal Thai Government Gazette (ratchakitcha.soc.go.th)", "u": r["official_link"]}]))
json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out))
