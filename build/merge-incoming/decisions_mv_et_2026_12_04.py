"""Publish foreign workers' claims before the Employment Tribunal of the Maldives as unverified entries (status C).

Usage: python3 build/merge-incoming/decisions_mv_et_2026_12_04.py SITE OUT.json   (then patch_site_decisions.py)
Reads data/countries-of-origin/incoming/court-decisions-mv-et-2026-12-04.csv (158 rows), or the file named in MV_ET_IN
(court-decisions-mv-et-2026-12-04b.csv: 20 more claims from a second name screen).

The Tribunal's list (employmenttribunal.gov.mv/ninmun, 1,788 decisions, Dhivehi) was screened by the claimant's name:
names were transliterated from Thaana and kept when they are clearly not Maldivian (South Asian, Filipino, European
names), or when the list states a foreign nationality. Workers' names are not repeated here; the entry names the
nationality when the list gives it and the kind of employer. Judgments not read: coding is a first guess (wage or
employment claim, destination forum, first instance) for the checkers.
"""
import csv, json, os, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
norm = lambda s: re.sub(r"[^0-9a-z]", "", s.lower())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
seen = {norm(d["cc"] + p) for d in existing for p in d.get("cite", "").split(";") if len(norm(p)) > 4}
urls = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}

out, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/countries-of-origin/incoming" / os.environ.get("MV_ET_IN", "court-decisions-mv-et-2026-12-04.csv"), encoding="utf-8")):
    cno, url = r["case_no"], r["official_link"]
    m = re.search(r"nationality as ([A-Za-z ]+)\.", r["note"])
    who = f"Worker from {m.group(1)}" if m else "Foreign worker"
    resp = r["category"].split(" against ")[1]
    public = resp == "a public body"
    name = f"{who} v. {resp.replace('a ', '', 1)} (Employment Tribunal case {cno})"
    plain = (f"Listing only; judgment (in Dhivehi) not read. Employment claim by a foreign worker against {resp}, "
             f"found by screening claimant names in the Tribunal's decisions list. {r['note']}")
    e = dict(id=f"c-mv-employment-tribunal-{slug(cno)}", name=name, court="Employment Tribunal of the Maldives", cc="MV",
             date=r["date"], cite=cno, region="asia", tier="national", sector="", outcome="unknown", follow="unknown",
             status="C", q="", q_id="", held="", harvest=True, tools=[], args=[], after=[], plain=plain, plain_id=ID_TEXT,
             src=[{"t": "Employment Tribunal of the Maldives, decisions list (employmenttribunal.gov.mv)", "u": url}],
             issues=["wages"], situations=["wages"], stages=[3], forum="destination",
             branch="administrative" if public else "private", level="first")
    key = norm("MV" + cno)
    if key in seen or url.rstrip("/") in urls:
        skipped.append(cno); continue
    base, n = e["id"], 2
    while e["id"] in ids:
        e["id"] = f"{base}-{n}"; n += 1
    seen.add(key); urls.add(url.rstrip("/")); ids.add(e["id"]); out.append(e)

json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out), "skipped as already on site:", len(skipped), skipped[:10],
      Counter(e["branch"] for e in out))
