"""48 older Singapore judgments found 5 Dec 2026 through the eLitigation judgment search (elitigation.sg) with the
phrases "work permit", "foreign worker", "foreign domestic worker", "Employment of Foreign Manpower" and "Work Injury"
(all years, Supreme Court and State Courts). 266 hits not yet on the site were screened by title and catchwords; kept are

  imm   - prosecutions for employing or harbouring immigration offenders (Immigration Act), 1991-2014;
  cit   - a citizenship judicial review (1987);
  emp   - personal injury, death, wage and hours claims by foreign workers, and procedural rulings in them;
  dw    - a domestic worker abuse sentencing appeal and the Parti Liyani application;
  wica  - Work Injury Compensation Act appeals, judicial review and prosecutions of workers for false claims.

Listing only: status C, judgments not read. The plain text gives eLitigation's own catchwords.

Usage: python3 build/merge-incoming/decisions_sg_elitigation_2026_12_05.py SITE OUT.json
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
        "wica": "Case under the Work Injury Compensation Act involving a foreign worker."}
BASE = {"imm": dict(branch="criminal", level="appeal", issues=["criminal", "work permission"], situations=["arrest"], stages=[3]),
        "cit": dict(branch="administrative", level="first", issues=["nationality"], situations=["residence"], stages=[5]),
        "emp": dict(branch="private", level="first", issues=["injury"], situations=["injury"], stages=[3]),
        "dw": dict(branch="criminal", level="appeal", issues=["abuse", "criminal"], situations=["injury"], stages=[3], sector="domestic work"),
        "wica": dict(branch="private", level="appeal", issues=["injury"], situations=["injury"], stages=[3])}
HARBOUR = {"[2001] SGHC 73", "[2000] SGHC 133", "[2000] SGHC 116", "[1999] SGHC 208", "[1997] SGHC 231", "[1991] SGHC 106"}
OVER = {"[2018] SGHC 128": dict(issues=["hours", "dismissal", "wages"], situations=["dismissed", "wages"], sector="construction"),
        "[2008] SGHC 45": dict(issues=["injury", "death"]),
        "[1996] SGHC 251": dict(issues=["injury", "death"]),
        "[2009] SGHC 131": dict(issues=["injury", "access"]),
        "[2014] SGCA 3": dict(issues=["injury", "access"]),
        "[2021] SGCA 23": dict(issues=["injury", "access"]),
        "[2020] SGHC 227": dict(branch="administrative", level="first", issues=["access", "criminal"], situations=["arrest"]),
        "[2026] SGDC 283": dict(branch="criminal", level="first", issues=["injury", "criminal"], situations=["injury", "arrest"]),
        "[2025] SGHC 238": dict(branch="criminal", issues=["injury", "criminal"], situations=["injury", "arrest"]),
        "[2017] SGHC 252": dict(branch="criminal", issues=["injury", "criminal"], situations=["injury", "arrest"]),
        "[2016] SGCA 27": dict(branch="administrative"),
        "[2022] SGHC 178": dict(sector="seafarers"),
        "[2026] SGDC 123": dict(sector="construction"), "[2025] SGHC 124": dict(sector="construction"),
        "[2015] SGHC 242": dict(sector="construction"), "[2001] SGHC 325": dict(sector="construction"),
        "[2014] SGHC 177": dict(sector="construction"), "[2026] SGMC 3": dict(sector="construction")}


def entry(**kw):
    base = dict(region="asia", forum="destination", tier="national", level="first", sector="", issues=[], situations=[],
                stages=[3], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
                tools=[], args=[], after=[], plain_id=ID_TEXT, branch="criminal")
    base.update(kw)
    return base


kept, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-sg-2026-12-05.csv", encoding="utf-8")):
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
