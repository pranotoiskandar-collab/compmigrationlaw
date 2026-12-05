"""69 more Thai Administrative Court rulings found 4 Dec 2026 (third evening round) through the court's official
judgment search with seven further terms: stateless persons (คนไร้รัฐ), migrant workers (แรงงานข้ามชาติ), identity card
for persons without registration status (บัตรประจำตัวบุคคลที่ไม่มีสถานะ), personal status (สถานะบุคคล), minorities
(ชนกลุ่มน้อย), work permit (ใบอนุญาตทำงาน) and foreigners (คนต่างด้าว). 212 results, 121 not yet on the site; screened by
hand from the listing (parties and type of dispute): contracts, land, personnel and other non-migration disputes and
repeated listings dropped; 6 already on the site by PDF. Party names left out. Listing only: status C, judgments not read.

Usage: python3 decisions_th_admincourt_2026_12_04c.py SITE OUT.json
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
ids = {d["id"] for d in existing}
seen_url = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}

THAI_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
PREFIX = {"อ.": "A.", "อร.": "AR.", "อบ.": "AB.", "ฟ.": "F.", "บ.": "B."}


def case_no(s):
    s = s.translate(THAI_DIGITS)
    for th, en in PREFIX.items():
        s = s.replace(th, en)
    return s.strip()


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def person(r, default):
    en = re.sub(r"^(MR|MRS|MISS|MS)\.?\s*", "", r["party_en"], flags=re.I).strip()
    if en:
        name = " ".join(w.capitalize() if (w.isupper() or w.islower()) else w for w in en.split())
        return name + (" and others" if "several-plaintiffs" in r["flags"] else "")
    if "child" in r["flags"]:
        return "A child (through a parent)"
    if "no-surname" in r["flags"]:
        return "A person recorded without a surname"
    if "several-plaintiffs" in r["flags"]:
        return default.replace("An applicant", "Applicants").replace("A foreign national", "Foreign nationals")
    return default


CAT = {
    "registration": dict(other="civil registration officials", issues=["nationality", "status"], situations=["residence"], stages=[5],
                         what="Claim against civil registration officials over the registration or status of a person without Thai nationality or civil status."),
    "immigration": dict(other="immigration officials", issues=["residence"], situations=["residence"], stages=[3],
                        what="Claim by a foreign national against immigration officials (for example over permission to stay, revocation or entry)."),
    "minister": dict(other="government ministers", issues=["residence"], situations=["residence"], stages=[3],
                     what="Claim by a foreign national against the Prime Minister or the Minister of Interior over an administrative decision."),
    "detention": dict(other="the Department of Corrections", issues=["detention"], situations=["arrest"], stages=[3],
                      what="Damages claim by a foreign national against the Department of Corrections, found under the search term immigration."),
    "work": dict(other="employment officials", issues=["work permission"], situations=["employer"], stages=[3],
                 what="Claim against the Department of Employment or its officials concerning work by foreign nationals."),
    "recruitment": dict(other="the Department of Employment", issues=["recruitment"], situations=["fees"], stages=[1],
                        what="Claim by a licensed agency that brings foreign workers to Thailand against the Department of Employment."),
    "social-security": dict(other="the Social Security Office", issues=["welfare"], situations=["welfare"], stages=[4],
                            what="Claim by migrant workers recorded without surnames against the Social Security Office."),
    "nationality-revocation": dict(other="the Minister of Interior", issues=["nationality"], situations=["residence"], stages=[5],
                                   what="Case found under the search term revocation of nationality."),
}

out, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-th-admincourt-2026-12-04c.csv", encoding="utf-8")):
    c = CAT[r["category"]]
    red, black = case_no(r["red_no"]), case_no(r["black_no"])
    who = person(r, "A foreign national" if r["category"] in ("immigration", "minister", "detention") else "An applicant")
    other = c["other"]
    if r["category"] == "recruitment":
        who = "Overseas worker recruitment agency"
    if r["court_code"] == "SAC" and r["category"] == "nationality-revocation" and r["red_no"].endswith("459/2557"):
        other = "Bangkok Metropolitan Administration and others"
    apex = r["court_code"] == "SAC"
    court = "Supreme Administrative Court of Thailand" if apex else f"{r['court']}, Thailand"
    srcs = []
    if r["official_link"]:
        srcs.append({"t": "Administrative Court of Thailand, judgment (PDF, Thai)", "u": r["official_link"]})
    srcs.append({"t": "Administrative Court of Thailand, judgment search (admincourt.go.th)", "u": r["detail_link"]})
    e = dict(id=f"c-th-ac-{r['court_code'].lower()}-{slug(red)}", name=f"{who} v. {other} (Red Case No. {red})", court=court,
             cc="TH", region="asia", forum="destination", tier="national", level="apex" if apex else "first", date=r["date"],
             cite=f"Black Case No. {black}; Red Case No. {red}", sector="", issues=c["issues"], situations=c["situations"],
             stages=c["stages"], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
             plain=f"Listing only; judgment not read. {c['what']} {r['note']}".strip(), plain_id=ID_TEXT,
             branch="administrative", tools=[], args=[], after=[], src=srcs)
    if e["id"] in ids or srcs[0]["u"].rstrip("/") in seen_url:
        skipped.append(e["id"]); continue
    ids.add(e["id"]); out.append(e)

json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out), Counter(e["court"] for e in out).most_common(4), "skipped:", skipped)
