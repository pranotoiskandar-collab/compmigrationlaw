"""Turn the Indonesian Supreme Court (Mahkamah Agung) cases of 10 December 2026 into Court Decisions entries.

Usage: python3 build/merge-incoming/decisions_id_ma_2026_12_10.py SITE OUT.json
       then MERGE_DATE=2026-12-10 python3 build/merge-incoming/patch_site_decisions.py SITE OUT.json
Reads data/countries-of-origin/incoming/court-decisions-id-ma-2026-12-10.csv: cases found in the Supreme Court's
official case registry (Info Perkara, kepaniteraan.mahkamahagung.go.id/perkara/) by searching party names
(imigrasi, migran, penempatan, TKI, BNP2TKI, etc.). The registry gives parties, classification, lower-court numbers,
date and the operative result (amar); the judgment itself has not been read (the decision directory
putusan3.mahkamahagung.go.id blocks our browser). Every entry has status C (unverified). Private persons are not
named. Safe to rerun: rows already on the site are skipped.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
cites = {norm(d.get("cite", "")) for d in existing if d.get("cc") == "ID"}
urls = {s["u"] for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
new, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/countries-of-origin/incoming/court-decisions-id-ma-2026-12-10.csv", encoding="utf-8")):
    did = "c-id-ma-" + re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", r["case_no"].lower())).strip("-")
    cite = "Putusan Nomor " + r["case_no"]
    if norm(cite) in cites or did in ids or r["registry_link"] in urls:
        skipped.append(r["case_no"]); continue
    lower = f" Lower courts: {r['lower_court']} {r['lower_case_nos']}." if r["lower_case_nos"] else ""
    plain = (f"Listing only; judgment not read. Supreme Court registry: {r['applicant']} v. {r['respondent']}"
             f"{' (' + r['classification'] + ')' if r['classification'] else ''}; result: {r['registry_outcome']}.{lower} {r['note']}")
    srcs = [{"t": "Supreme Court of Indonesia, case registry (Info Perkara, kepaniteraan.mahkamahagung.go.id)", "u": r["registry_link"]}]
    if r["decision_link"]:
        srcs.append({"t": "Supreme Court of Indonesia, decision directory (putusan3.mahkamahagung.go.id)", "u": r["decision_link"]})
    new.append(dict(region="asia", forum=r["forum"], tier="national", level="apex", status="C", q="", q_id="",
                    plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[], follow="unknown", outcome="unknown",
                    sector="", id=did, name=r["name"], court="Supreme Court of Indonesia", cc="ID", date=r["date"],
                    cite=cite, branch=r["branch"], issues=[x for x in r["issues"].split(";") if x],
                    situations=[x for x in r["situations"].split(";") if x],
                    stages=[int(x) for x in r["stages"].split(";") if x],
                    held=f"Registry result (amar): {r['registry_outcome']}.", plain=plain, src=srcs))
    ids.add(did); cites.add(norm(cite))
json.dump({"new": new, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new", len(new), "skipped", skipped)
