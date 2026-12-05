"""42 more Thai Administrative Court rulings found 5 Dec 2026 through the court's official judgment search with six
terms: nationality verification (พิสูจน์สัญชาติ), visa (ตรวจลงตรา), passport (หนังสือเดินทาง), return (ส่งกลับ),
revocation of nationality (ถอนสัญชาติ) and foreign nationals (ชาวต่างชาติ). 275 distinct results; after removing
rulings already on the site and unrelated cases (police staff discipline, contracts, land, schools), 42 were kept:
claims by foreign nationals against immigration officials or ministers over visas and permission to stay, civil
registration and nationality claims, and recruitment-agency and Department of Employment disputes. Party names left
out. Listing only: status C, judgments not read. Rows flagged "order" are Supreme Administrative Court orders on a
petition (cited by petition and order number).

Usage: python3 decisions_th_admincourt_2026_12_05.py SITE OUT.json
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
PREFIX = {"อร.": "AR.", "อบ.": "AB.", "คร.": "KR.", "อ.": "A.", "ฟ.": "F.", "บ.": "B."}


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
                        what="Dispute between a licensed recruitment agency and the Department of Employment or the Minister of Labour (agency licences and their supervision under the recruitment and job-seekers law)."),
    "employment-dept": dict(other="the Department of Employment", issues=["recruitment"], situations=["fees"], stages=[1],
                            what="Claim by a person against the Department of Employment or Ministry of Labour officials, found under the search term recruitment."),
    "nationality": dict(other="the Minister of Interior", issues=["nationality"], situations=["residence"], stages=[5],
                        what="Claim over an application for Thai nationality or naturalisation."),
    "social-security": dict(other="the Social Security Office", issues=["welfare"], situations=["welfare"], stages=[4],
                            what="Claim concerning migrant workers and the Social Security Office."),
    "nationality-police": dict(other="the Commissioner-General of the Royal Thai Police", issues=["nationality", "status"], situations=["residence"], stages=[5],
                               what="Claim against the Commissioner-General of the Royal Thai Police over nationality verification or the status of a person."),
    "police": dict(other="the Royal Thai Police", issues=["residence"], situations=["residence"], stages=[3],
                   what="Claim by a foreign national against the Royal Thai Police over a visa, passport or permission to stay."),
    "nationality-revocation": dict(other="the Minister of Interior", issues=["nationality"], situations=["residence"], stages=[5],
                                   what="Case found under the search term revocation of nationality."),
}

out, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-th-admincourt-2026-12-05.csv", encoding="utf-8")):
    c = CAT[r["category"]]
    red, black = case_no(r["red_no"]), case_no(r["black_no"])
    who = person(r, "A foreign national" if r["category"] in ("immigration", "minister", "detention", "police") else "An applicant")
    other = c["other"]
    if r["category"] == "recruitment":
        who = "Recruitment agency"
    # parties that differ from the category default (read from the listing)
    order = "order" in r["flags"]
    label = f"Order No. {red}" if order else f"Red Case No. {red}"
    cite = f"Petition No. {black}; Order No. {red}" if order else f"Black Case No. {black}; Red Case No. {red}"
    apex = r["court_code"] == "SAC"
    court = "Supreme Administrative Court of Thailand" if apex else f"{r['court']}, Thailand"
    srcs = []
    if r["official_link"]:
        srcs.append({"t": "Administrative Court of Thailand, judgment (PDF, Thai)", "u": r["official_link"]})
    srcs.append({"t": "Administrative Court of Thailand, judgment search (admincourt.go.th)", "u": r["detail_link"]})
    e = dict(id=f"c-th-ac-{r['court_code'].lower()}-{'order-' if order else ''}{slug(red)}", name=f"{who} v. {other} ({label})", court=court,
             cc="TH", region="asia", forum="destination", tier="national", level="apex" if apex else "first", date=r["date"],
             cite=cite, sector="", issues=c["issues"], situations=c["situations"],
             stages=c["stages"], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
             plain=f"Listing only; judgment not read. {c['what']} {r['note']}".strip(), plain_id=ID_TEXT,
             branch="administrative", tools=[], args=[], after=[], src=srcs)
    if e["id"] in ids or srcs[0]["u"].rstrip("/") in seen_url:
        skipped.append(e["id"]); continue
    ids.add(e["id"]); out.append(e)

json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out), Counter(e["court"] for e in out).most_common(4), "skipped:", skipped)
