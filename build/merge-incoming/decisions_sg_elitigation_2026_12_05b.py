"""35 more Singapore judgments found 5 Dec 2026 through the eLitigation judgment search (elitigation.sg) with the
phrases "illegal immigrant", "harbouring", "overstayer", "Immigration Act", "domestic helper", "foreign maid",
"employment agency", "kickback", "Employment of Foreign Manpower Act" and "work pass" (all years, Supreme Court and State
Courts). 460 hits not yet on the site (or screened out in the first pass) were screened by title and catchwords; kept are

  imm   - prosecutions for employing or harbouring immigration offenders, 1996-2005;
  immx  - other Immigration Act prosecutions (entry, overstaying, control of admission), 2000-2026;
  adm   - judicial review and habeas corpus against immigration decisions (1985, 1988);
  cit   - a citizenship appeal (1987);
  dw    - domestic worker abuse sentencing appeals, and two cases of domestic workers charged with killing an employer;
  emp   - claims by foreign workers against employers.

Listing only: status C, judgments not read. The plain text gives eLitigation's own catchwords.

Usage: python3 build/merge-incoming/decisions_sg_elitigation_2026_12_05b.py SITE OUT.json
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

COURT = {"High Court": "High Court of Singapore", "High Court (Registrar)": "High Court of Singapore",
         "Court of Appeal": "Court of Appeal of Singapore", "District Court": "District Court of Singapore",
         "Magistrate's Court": "Magistrate's Court of Singapore"}
WHAT = {"imm": "Prosecution under the Immigration Act for employing or harbouring immigration offenders.",
        "cit": "Judicial review concerning Singapore citizenship.",
        "emp": "Claim by a foreign worker against an employer (injury, death, pay or working hours) or a procedural ruling in such a claim.",
        "dw": "Case concerning a migrant domestic worker.",
        "immx": "Prosecution under the Immigration Act.",
        "adm": "Court challenge to an immigration decision.",
        "wica": "Case under the Work Injury Compensation Act involving a foreign worker."}
BASE = {"imm": dict(branch="criminal", level="appeal", issues=["criminal", "work permission"], situations=["arrest"], stages=[3]),
        "cit": dict(branch="administrative", level="first", issues=["nationality"], situations=["residence"], stages=[5]),
        "emp": dict(branch="private", level="first", issues=["injury"], situations=["injury"], stages=[3]),
        "dw": dict(branch="criminal", level="appeal", issues=["abuse", "criminal"], situations=["injury"], stages=[3], sector="domestic work"),
        "immx": dict(branch="criminal", level="appeal", issues=["criminal", "residence"], situations=["arrest"], stages=[3]),
        "adm": dict(branch="administrative", level="first", issues=["residence", "detention"], situations=["arrest"], stages=[5]),
        "wica": dict(branch="private", level="appeal", issues=["injury"], situations=["injury"], stages=[3])}
HARBOUR = {"[2004] SGHC 42", "[2000] SGHC 57", "[2005] SGHC 47", "[1996] SGHC 27"}
OVER = {"[1987] SGHC 27": dict(issues=["nationality", "residence"]),
        "[2022] SGCA 30": dict(issues=["criminal"], situations=["arrest"]),
        "[2017] SGCA 8": dict(issues=["criminal"], situations=["arrest"]),
        "[2016] SGHC 152": dict(level="first", issues=["criminal"], situations=["arrest"]),
        "[2026] SGCA 35": dict(issues=["abuse", "criminal"]),
        "[2003] SGHC 128": dict(sector="construction"),
        "[2013] SGHC 280": dict(issues=["wages"], situations=["wages"])}


def entry(**kw):
    base = dict(region="asia", forum="destination", tier="national", level="first", sector="", issues=[], situations=[],
                stages=[3], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
                tools=[], args=[], after=[], plain_id=ID_TEXT, branch="criminal")
    base.update(kw)
    return base


kept, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-sg-2026-12-05b.csv", encoding="utf-8")):
    c = r["case_no"]
    codes = dict(BASE[r["category"]])
    if c in HARBOUR:
        codes["issues"] = ["criminal", "residence"]
    if " SGCA " in c:
        codes["level"] = "apex"
    if r["court_local"] in ("District Court", "Magistrate's Court", "High Court (Registrar)"):
        codes["level"] = "first"
    codes.update(OVER.get(c, {}))
    e = entry(id=f"c-sg-{slug(c)}", name=r["case_name_local"], court=COURT[r["court_local"]], cc="SG", date=r["date"], cite=c,
              plain=f"Listing only; judgment not read. {WHAT[r['category']]} {r['note']}".strip(),
              src=[{"t": "Singapore Courts, judgments (elitigation.sg)", "u": r["official_link"]}], **codes)
    u = e["src"][0]["u"].rstrip("/")
    key = norm("SG" + c)
    if key in seen_cite or e["id"] in ids or u in seen_url:
        skipped.append(e["id"]); continue
    seen_cite.add(key); ids.add(e["id"]); seen_url.add(u)
    kept.append(e)

json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(kept), Counter(e["court"] for e in kept), "skipped:", skipped)
