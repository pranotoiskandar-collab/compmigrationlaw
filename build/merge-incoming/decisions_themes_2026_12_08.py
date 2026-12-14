"""Publish the 8 December 2026 theme rounds (three rounds) (Pranoto's Chrome): decisions where labour migration meets agricultural
trainee schemes, crimes involving technical interns, sexual violence against migrant caregivers, distant-water fishing crews,
labour trafficking, broker fees, harbouring of workers without permits, domestic violence and deportation, interpreting, unlicensed
legal services, domestic work, passports and absconding reports (Bahrain). Unverified Court Decisions entries (status C).

Usage: python3 build/merge-incoming/decisions_themes_2026_12_08.py SITE OUT.json
Reads  data/court-decisions/incoming/themes-2026-12-08/{tw_judicial,kr_lawgokr,jp_courts,sg_elitigation,bh_cassation,ph_elibrary,il_supreme}.tsv
       (each row has a "kind" column, mapped below to issue and situation codes, and a short English topic).
Writes OUT.json for patch_site_decisions.py.

Listing only: nobody has read these judgments in full. Rows already on the site are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys, urllib.parse
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build/east-asia-cases"))
from round2_2026_12_02 import COURT as TW_COURT  # noqa: E402
TW_COURT = dict(TW_COURT, TCT="Taichung High Administrative Court (district division)", TPT="Taipei High Administrative Court (district division)")

SITE = Path(sys.argv[1])
INC = ROOT / "data/court-decisions/incoming/themes-2026-12-08"
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^0-9a-z぀-鿿가-힯]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def rows(name):
    return list(csv.DictReader(open(INC / name, encoding="utf-8"), delimiter="\t"))


seen_cite, seen_url, ids = set(), set(), {d["id"] for d in existing}
for d in existing:
    seen_cite |= {norm(d["cc"] + p) for p in d.get("cite", "").split(";") if len(norm(p)) > 4}
    seen_url |= {s["u"].rstrip("/") for s in d.get("src", [])}

# issue / situation / stage codes per kind of case
K = {"pregnancy": (["pregnancy", "criminal"], ["health"], [3]),
     "recruitment": (["recruitment"], ["fees"], [1]),
     "welfare": (["welfare", "equality"], ["welfare"], [3]),
     "pension": (["welfare", "equality"], ["welfare", "discrimination"], [3]),
     "health": (["health", "welfare"], ["health"], [3]),
     "social": (["welfare", "coverage"], ["coverage", "welfare"], [3]),
     "detention": (["detention"], ["arrest"], [4]),
     "expulsion": (["expulsion"], ["arrest"], [4]),
     "family": (["family", "residence"], ["residence"], [3]),
     "children": (["children", "family"], ["residence"], [3]),
     "stateless": (["nationality", "status"], ["residence"], [3]),
     "discrimination": (["discrimination", "equality"], ["discrimination"], [3]),
     "education": (["children", "equality", "discrimination"], ["discrimination"], [3]),
     "repatriation": (["repatriation"], [], [4]),
     "forced": (["forced"], ["forced"], [3]),
     "registration": (["registration", "criminal"], ["arrest"], [3]),
     "skills": (["work permission", "equality"], [], [1]),
     "students": (["study", "residence"], ["residence"], [2]),
     "domestic": (["wages", "contract"], ["wages"], [3]),
     "union": (["union"], ["union"], [3]),
     "injury": (["injury", "welfare"], ["injury"], [3]),
     "wages": (["wages"], ["wages"], [3]),
     "fees": (["fees", "recruitment"], ["fees"], [2]),
     "trafficking": (["trafficking", "criminal"], ["forced"], [3]),
     "housing": (["housing", "residence"], ["housing"], [3]),
     "permit": (["work permission", "contract"], ["employer"], [3]),
     # 8 December 2026 themes
     "agriculture": (["recruitment", "contract", "criminal"], ["employer"], [3]),
     "trainee-crime": (["criminal"], [], [3]),
     "legal-services": (["access", "criminal"], [], [3]),
     "interpreting": (["access", "criminal"], ["arrest"], [4]),
     "dv": (["expulsion", "family", "abuse"], ["residence"], [4]),
     "corruption": (["recruitment", "criminal"], [], [1]),
     "sexual": (["abuse", "violence", "criminal"], [], [3]),
     "fishing": (["wages", "forced", "recruitment"], ["wages"], [3]),
     "irregular": (["work permission", "punish"], ["employer"], [3]),
     "passport": (["abuse", "contract"], ["passport"], [3]),
     "absconding": (["mobility", "work permission"], ["employer"], [3]),
     "illegal-recruitment": (["recruitment", "criminal", "fees"], ["fees"], [1]),
     "ofw-dismissal": (["dismissal", "contract", "wages"], ["dismissed"], [3]),
     "seafarer-death": (["injury", "death", "welfare"], ["injury"], [3]),
     "vote": (["vote", "nationality"], [], [5]),
     "caregiver": (["wages", "contract", "work permission"], ["employer"], [3]),
     "employer-crime": (["work permission", "punish", "criminal"], ["employer"], [3])}
SECTOR = {"caregiver": "care work (live-in caregivers)", "employer-crime": "work, sector not specified", "agriculture": "agriculture (foreign trainee scheme)", "trainee-crime": "technical intern training (sector not specified)",
          "sexual": "domestic and care work", "fishing": "fishing", "domestic": "domestic work"}


def entry(kind, **kw):
    iss, sit, st = K[kind]
    base = dict(region="asia", forum="destination", tier="national", sector="", outcome="unknown", follow="unknown",
                status="C", q="", q_id="", held="", harvest=True, tools=[], args=[], after=[], plain_id=ID_TEXT,
                issues=list(iss), situations=list(sit), stages=list(st))
    base.update(kw)
    return base


out = []


# ---------- Taiwan ----------
for r in (rows("tw_judicial.tsv") if (INC / "tw_judicial.tsv").exists() else []):
    code, year, word, num, ymd = r["judicial_id"].split(",")[:5]
    court = TW_COURT.get(code[:3], code) + ", Taiwan"
    cno = f"{year}年度{word}字第{num}號"
    admin = code[3] == "A"
    kind = r["kind"]
    u = "https://judgment.judicial.gov.tw/FJUD/data.aspx?ty=JD&id=" + urllib.parse.quote(r["judicial_id"], safe="")
    out.append(entry(kind, id="c-l-tw-" + slug(r["judicial_id"].replace(",", "-")),
                     name=f"{court.replace(', Taiwan', '')}, {cno} ({r['topic'].split(';')[0]})", court=court, cc="TW",
                     level="apex" if code[:3] in ("TPS", "TPA") else ("appeal" if code[2] == "H" or code[:3] in ("TPB", "KSB", "TCB") or "上" in word else "first"),
                     date=f"{ymd[:4]}-{ymd[4:6]}-{ymd[6:8]}", cite=f"{cno} {code}",
                     branch="administrative" if admin else ("criminal" if code[3] == "M" else "private"),
                     sector=SECTOR.get(kind, ""),
                     plain=f"Listing only; judgment not read in full. Found in theme searches on migrant workers (8 Dec 2026). "
                           f"Subject: {r['topic']}. The court's cause line is {r['cause']}.",
                     src=[{"t": "Judicial Yuan Law and Regulations Retrieving System (judgment.judicial.gov.tw)", "u": u}]))

# ---------- Korea ----------
KR_COURT = {"대법원": ("Supreme Court of Korea", "apex"), "서울행정법원": ("Seoul Administrative Court", "first"),
            "서울고등법원": ("Seoul High Court", "appeal"), "대구고등법원": ("Daegu High Court", "appeal"),
            "창원지방법원": ("Changwon District Court", "first"), "청주지방법원": ("Cheongju District Court", "appeal"), "": ("Court of Korea (to be checked)", "first")}
for r in (rows("kr_lawgokr.tsv") if (INC / "kr_lawgokr.tsv").exists() else []):
    court, level = KR_COURT[r["court"]]
    t = r["topic"]
    kind = r["kind"]
    cite = f"{r['cno']} {court}" if r["cno"] else f"precSeq {r['precSeq']}"
    out.append(entry(kind, id=f"c-l-kr-{r['precSeq']}", name=f"{court}, {r['cno'] or 'case no. not shown'} ({r['case_name']}, {t})",
                     court=court, cc="KR", level=level, date=r["date"], cite=cite,
                     branch="administrative" if re.search(r"[구누두]", r["cno"]) else ("criminal" if re.search(r"[도노]|고합|고단", r["cno"]) else "private"),
                     plain=f"Listing only; judgment not read in full. Case name on law.go.kr: {r['case_name']}. Subject: {t}."
                           + ("" if r["date"] else " The record gives no date."),
                     src=[{"t": "National Law Information Center (law.go.kr)", "u": f"https://www.law.go.kr/LSW/precInfoP.do?precSeq={r['precSeq']}"}]))

# ---------- Japan ----------
ERA = {"昭和": 1925, "平成": 1988, "令和": 2018}
JP_CITY = {"東京": "Tokyo", "大阪": "Osaka", "名古屋": "Nagoya", "京都": "Kyoto", "前橋": "Maebashi", "広島": "Hiroshima",
           "福岡": "Fukuoka", "熊本": "Kumamoto", "大分": "Oita", "横浜": "Yokohama", "長野": "Nagano", "宮崎": "Miyazaki",
           "仙台": "Sendai", "札幌": "Sapporo", "神戸": "Kobe", "さいたま": "Saitama", "千葉": "Chiba", "那覇": "Naha", "津": "Tsu", "松山": "Matsuyama", "函館": "Hakodate", "高松": "Takamatsu"}


def jp_date(s):
    m = re.match(r"(昭和|平成|令和)(\d+|元)年(\d+)月(\d+)日", s)
    y = ERA[m.group(1)] + (1 if m.group(2) == "元" else int(m.group(2)))
    return f"{y}-{int(m.group(3)):02d}-{int(m.group(4)):02d}"


for r in (rows("jp_courts.tsv") if (INC / "jp_courts.tsv").exists() else []):
    cno, _, title = r["case"].partition(" ")
    c = r["court"]
    if c.startswith("最高裁判所"):
        court, level = "Supreme Court of Japan", "apex"
    else:
        city = next(v for k, v in JP_CITY.items() if c.startswith(k))
        court, level = (f"{city} High Court", "appeal") if "高等" in c else (f"{city} District Court", "first")
    t = r["topic"]
    kind = r["kind"]
    out.append(entry(kind, id=f"c-l-jp-{r['hanrei_id']}", sector=SECTOR.get(kind, ""), name=f"{court}, {cno} ({title})", court=court, cc="JP", level=level,
                     date=jp_date(r["date"]), cite=cno,
                     branch="administrative" if "行" in cno else ("criminal" if re.search(r"\((わ|う|あ)\)", cno) else "private"),
                     plain=f"Listing only; judgment not read in full. Subject: {t}. The court's case title: {title}.",
                     src=[{"t": "Courts in Japan (courts.go.jp)", "u": f"https://www.courts.go.jp/assets/hanrei/hanrei-pdf-{r['hanrei_id']}.pdf"}]))

# ---------- Singapore ----------
MON = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
for r in (rows("sg_elitigation.tsv") if (INC / "sg_elitigation.tsv").exists() else []):
    y, ct, n = r["cite"].split("_")
    cite = f"[{y}] {ct} {n}"
    d, m, yy = r["date"].split()
    court, level = {"SGCA": ("Court of Appeal of Singapore", "apex"), "SGHC": ("High Court of Singapore", "first"),
                    "SGHCR": ("High Court of Singapore", "first")}[ct]
    if "Work Injury" in r["catchwords"]:
        level = "appeal"
    crim = r["catchwords"].startswith("Criminal")
    kind = r["kind"]
    out.append(entry(kind, id=f"c-sg-{slug(cite)}", name=r["name"], court=court, cc="SG", level=level,
                     date=f"{yy}-{MON[m]:02d}-{int(d):02d}", cite=cite, branch="criminal" if crim else "private",
                     sector=SECTOR.get(kind, ""),
                     plain=f"Listing only; judgment not read in full. Subject: {r['topic']}. Catchwords: {r['catchwords']}.",
                     src=[{"t": "Singapore Courts, judgments (elitigation.sg)", "u": f"https://www.elitigation.sg/gd/s/{r['cite']}"}]))

# ---------- Bahrain ----------
BH_TYPE = {"M": "civil", "J": "criminal", "S": "sharia", "T": "commercial"}
for r in (rows("bh_cassation.tsv") if (INC / "bh_cassation.tsv").exists() else []):
    typ = BH_TYPE[r["type"]]
    out.append(entry(r["kind"], id=f"c-l-bh-cassation-{r['no']}-{r['year']}", region="gulf", sector=SECTOR.get(r["kind"], ""),
                     name=f"Court of Cassation of Bahrain, appeal {r['no']}/{r['year']} ({r['topic']})",
                     court="Court of Cassation of Bahrain", cc="BH", level="apex", date=r["year"],
                     cite=f"Court of Cassation, Appeal {r['no']}/{r['year']} ({typ})",
                     branch="criminal" if typ == "criminal" else "private",
                     plain=f"Listing only; the Court's legal principle was read, not the full ruling. Subject: {r['topic']}.",
                     src=[{"t": "Bahrain Court of Cassation rulings (ahkam.sjc.bh)", "u": "https://ahkam.sjc.bh/"}]))

# ---------- Philippines (Supreme Court E-Library) ----------
from urllib.parse import quote
for r in (rows("ph_elibrary.tsv") if (INC / "ph_elibrary.tsv").exists() else []):
    kind = r["kind"]
    pdf = r["pdf"]
    url = ("https://elibrary.judiciary.gov.ph" + quote(pdf, safe="/%,")) if "&" not in pdf else "https://elibrary.judiciary.gov.ph/"
    out.append(entry(kind, id="c-ph-" + slug(r["cite"]), name=r["name"], court="Supreme Court of the Philippines", cc="PH",
                     level="apex", forum="origin" if kind not in ("permit",) else "destination",
                     date=r["date"], cite=r["cite"], branch=r["branch"],
                     sector="seafaring" if kind == "seafarer-death" or "seafarer" in r["topic"] else SECTOR.get(kind, ""),
                     plain=f"Listing only; decision not read in full. Subject: {r['topic']}.",
                     src=[{"t": "Supreme Court E-Library (elibrary.judiciary.gov.ph), Philippine Reports PDF", "u": url}]))

# ---------- Israel (Supreme Court judgments database) ----------
for r in (rows("il_supreme.tsv") if (INC / "il_supreme.tsv").exists() else []):
    kind = r["kind"]
    out.append(entry(kind, id="c-l-il-" + slug(r["cite"]), name=r["name"], court=r["court"], cc="IL", region="mideast",
                     level="apex", date=r["date"], cite=r["cite"], branch=r["branch"], sector=SECTOR.get(kind, ""),
                     plain=f"Listing only; judgment not read in full. Subject: {r['topic']}.",
                     src=[{"t": "Supreme Court of Israel, judgments database (official, Hebrew)", "u": r["url"]}]))

# ---------- de-duplicate ----------
kept, skipped = [], Counter()
for e in out:
    u = e["src"][0]["u"].rstrip("/")
    c = norm(e["cc"] + e["cite"])
    if e["id"] in ids or (u in seen_url and e["cc"] != "BH") or c in seen_cite:
        skipped[e["cc"]] += 1
        continue
    seen_url.add(u); seen_cite.add(c); ids.add(e["id"])
    kept.append(e)

json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(kept), Counter(e["cc"] for e in kept))
print("skipped as already on the site or repeated:", dict(skipped))
