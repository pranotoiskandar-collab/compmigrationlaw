"""Turn the Americas crawl round 2 (Peru, Guatemala, Bolivia; 2 December 2026) into Court Decisions entries (status C).

Usage: python3 build/merge-incoming/decisions_latam_round2_2026_12_02.py SITE OUT.json
Reads   data/americas/incoming/court-decisions-{pe,gt,bo}-2026-12-02.csv (built by build/americas-crawl/build_round2_2026_12_02.py)
Writes  OUT.json for patch_site_decisions.py. Same method as decisions_americas_2026_12_02.py: listing only, unchecked.
The rows were already filtered when the raw files were made (see the header of each raw file). Bolivia's search has no
per-decision link, so Bolivian rows share the search page link and are told apart by resolution number.
Rows already on the site (same citation, or same link outside Bolivia) are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/americas/incoming"
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


seen_cite, seen_url, ids = set(), set(), {d["id"] for d in existing}
for d in existing:
    seen_cite |= {norm(p) for p in d.get("cite", "").split(";") if len(norm(p)) > 4}
    seen_url |= {s["u"].rstrip("/") for s in d.get("src", [])}


def entry(**kw):
    base = dict(region="latam", forum="destination", tier="national", level="apex", sector="", issues=[], situations=[],
                stages=[], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
                tools=[], args=[], after=[], plain_id=ID_TEXT, branch="constitutional")
    base.update(kw)
    return base


CODES = {
    "migration status / expulsion": dict(issues=["residence", "expulsion"], situations=["residence"], stages=[3, 4]),
    "migrants and refugees (collective or abstract)": dict(issues=["asylum", "residence"], situations=["residence"], stages=[2, 3],
                                                           sector="asylum seekers and refugees"),
    "agrarian labour regime (farm work)": dict(issues=["contract", "wages"], situations=["employer"], stages=[3], sector="agriculture"),
    "forced labour / labour exploitation (criminal)": dict(issues=["forced", "trafficking"], situations=["forced"], stages=[3],
                                                           branch="criminal"),
    "refugee status": dict(issues=["asylum"], situations=["residence"], stages=[2], sector="asylum seekers and refugees"),
    "migration (Migration Code)": dict(issues=["residence"], situations=["residence"], stages=[2, 3]),
    "migrant workers": dict(issues=["work permission", "equality"], situations=["employer"], stages=[3]),
    "migration": dict(issues=["residence"], situations=["residence"], stages=[2, 3]),
    "farm work (seasonal harvest)": dict(issues=["wages"], situations=["wages"], stages=[3], sector="agriculture (seasonal workers)"),
}
SRC = {"PE": "Constitutional Tribunal of Peru, jurisprudence search (jurisprudencia.sedetc.gob.pe; PDF on tc.gob.pe)",
       "GT": "Constitutional Court of Guatemala, jurisprudence search (consultajur.cc.gob.gt)",
       "BO": "Plurinational Constitutional Tribunal of Bolivia, buscador (buscador.tcpbolivia.bo); search by resolution number"}
out, skipped = [], []
for cc in ("pe", "gt", "bo"):
    for r in csv.DictReader(open(INC / f"court-decisions-{cc}-2026-12-02.csv", encoding="utf-8")):
        c = r["country"]; codes = dict(CODES[r["scope"]])
        if c == "BO" and "Venezuelan" in r["topic_from_official_summary"]:
            codes.update(issues=["health", "discrimination"], situations=["health"])
        e = entry(id=f"c-{c.lower()}-{slug(r['case_no'])}"[:80], name=r["name"] if c != "PE" else f"{r['name']} ({r['case_no']})",
                  court=r["court"], cc=c, date=r["date"], cite=r["case_no"],
                  plain=f"Listing only; decision not read. {r['topic_from_official_summary']}. Scope guessed from the search: {r['scope']}.",
                  src=[{"t": SRC[c], "u": r["official_link"]}], **codes)
        u = r["official_link"].rstrip("/")
        if norm(e["cite"]) in seen_cite or e["id"] in ids or (c != "BO" and u in seen_url):
            skipped.append(e["id"]); continue
        seen_cite.add(norm(e["cite"])); ids.add(e["id"])
        if c != "BO":
            seen_url.add(u)
        out.append(e)

json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out), Counter(e["cc"] for e in out), "skipped:", skipped)
