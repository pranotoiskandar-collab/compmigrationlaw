"""Publish the disability-and-migration crawl of 7 December 2026 (Pranoto's Chrome) as unverified Court Decisions entries (status C).

Usage: python3 build/merge-incoming/decisions_disability_2026_12_07.py SITE OUT.json
Reads  data/court-decisions/incoming/disability-2026-12-07/
         tw_judicial.tsv    Taiwan, Judicial Yuan (judgment.judicial.gov.tw): full-text searches on foreign/migrant workers with
                            失能 / 殘廢 / 勞動能力減損 / 身心障礙; kept only when the claimant side is a foreign national and the
                            text names a disability or loss of working capacity (read from each judgment), then checked by hand.
         kr_lawgokr.tsv     Korea, law.go.kr precedents: 장해/장애 with foreign workers, trainees, refugees; read by hand.
         jp_courts.tsv      Japan, courts.go.jp: 障害年金 / 障害福祉年金 with nationality, 後遺障害 with foreign workers and
                            trainees, 精神障害 with deportation; picked by case title.
         sg_elitigation.tsv Singapore, eLitigation: work injury and damages judgments for foreign workers with permanent
                            incapacity, and two domestic-worker criminal cases; screened by counting migration and disability
                            terms in each judgment, then by hand.
         bh_cassation.tsv   Bahrain, Court of Cassation principles (ahkam.sjc.bh).
Writes OUT.json for patch_site_decisions.py, and build/merge-incoming/disability_ids_2026_12_07.txt (ids for the
"disability" issue tag, read by tag_disability_2026_12_07.py).

Listing only: nobody has read these judgments in full. Rows already on the site are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys, urllib.parse
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build/east-asia-cases"))
from round2_2026_12_02 import COURT as TW_COURT  # noqa: E402

SITE = Path(sys.argv[1])
INC = ROOT / "data/court-decisions/incoming/disability-2026-12-07"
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
K = {"injury": (["injury", "disability"], ["injury"], [3]),
     "pension": (["welfare", "equality", "disability"], ["welfare", "discrimination"], [3]),
     "welfare": (["welfare", "disability"], ["welfare"], [3]),
     "asylum": (["asylum", "disability"], ["residence"], [3]),
     "expulsion": (["expulsion", "detention", "disability"], ["arrest"], [4]),
     "residence": (["residence", "family", "disability"], ["residence"], [3]),
     "abuse": (["abuse", "criminal", "disability"], ["injury"], [3]),
     "criminal": (["criminal", "disability"], ["arrest"], [3])}


def entry(kind, **kw):
    iss, sit, st = K[kind]
    base = dict(region="asia", forum="destination", tier="national", sector="", outcome="unknown", follow="unknown",
                status="C", q="", q_id="", held="", harvest=True, tools=[], args=[], after=[], plain_id=ID_TEXT,
                issues=list(iss), situations=list(sit), stages=list(st))
    base.update(kw)
    return base


out = []

# ---------- Taiwan ----------
for r in rows("tw_judicial.tsv"):
    code, year, word, num, ymd = r["judicial_id"].split(",")[:5]
    court = TW_COURT.get(code[:3], code) + ", Taiwan"
    cno = f"{year}年度{word}字第{num}號"
    admin = code[3] == "A"
    kind = "residence" if r["cause"] == "居留事件" else "injury"
    u = "https://judgment.judicial.gov.tw/FJUD/data.aspx?ty=JD&id=" + urllib.parse.quote(r["judicial_id"], safe="")
    out.append(entry(kind, id="c-l-tw-" + slug(r["judicial_id"].replace(",", "-")),
                     name=f"{court.replace(', Taiwan', '')}, {cno} ({r['topic'].split(';')[0]})", court=court, cc="TW",
                     level="appeal" if code[2] == "H" or code[:3] == "TPB" else "first",
                     date=f"{ymd[:4]}-{ymd[4:6]}-{ymd[6:8]}", cite=f"{cno} {code}",
                     branch="administrative" if admin else "private",
                     plain=f"Listing only; judgment not read in full. Found by searching for migrant workers and disability. "
                           f"Subject: {r['topic']}. The court's cause line is {r['cause']}.",
                     src=[{"t": "Judicial Yuan Law and Regulations Retrieving System (judgment.judicial.gov.tw)", "u": u}]))

# ---------- Korea ----------
KR_COURT = {"대법원": ("Supreme Court of Korea", "apex"), "서울행정법원": ("Seoul Administrative Court", "first"),
            "서울고등법원": ("Seoul High Court", "appeal"), "대구고등법원": ("Daegu High Court", "appeal"),
            "창원지방법원": ("Changwon District Court", "first"), "": ("Court of Korea (to be checked)", "first")}
for r in rows("kr_lawgokr.tsv"):
    court, level = KR_COURT[r["court"]]
    t = r["topic"]
    kind = "asylum" if "refugee" in t else ("residence" if "stay of" in t else "injury")
    cite = f"{r['cno']} {court}" if r["cno"] else f"precSeq {r['precSeq']}"
    out.append(entry(kind, id=f"c-l-kr-{r['precSeq']}", name=f"{court}, {r['cno'] or 'case no. not shown'} ({r['case_name']}, {t})",
                     court=court, cc="KR", level=level, date=r["date"], cite=cite,
                     branch="administrative" if re.search(r"[구누두]", r["cno"]) else "private",
                     plain=f"Listing only; judgment not read in full. Case name on law.go.kr: {r['case_name']}. Subject: {t}."
                           + ("" if r["date"] else " The record gives no date."),
                     src=[{"t": "National Law Information Center (law.go.kr)", "u": f"https://www.law.go.kr/LSW/precInfoP.do?precSeq={r['precSeq']}"}]))

# ---------- Japan ----------
ERA = {"昭和": 1925, "平成": 1988, "令和": 2018}
JP_CITY = {"東京": "Tokyo", "大阪": "Osaka", "名古屋": "Nagoya", "京都": "Kyoto", "前橋": "Maebashi", "広島": "Hiroshima"}


def jp_date(s):
    m = re.match(r"(昭和|平成|令和)(\d+|元)年(\d+)月(\d+)日", s)
    y = ERA[m.group(1)] + (1 if m.group(2) == "元" else int(m.group(2)))
    return f"{y}-{int(m.group(3)):02d}-{int(m.group(4)):02d}"


for r in rows("jp_courts.tsv"):
    cno, _, title = r["case"].partition(" ")
    c = r["court"]
    if c.startswith("最高裁判所"):
        court, level = "Supreme Court of Japan", "apex"
    else:
        city = next(v for k, v in JP_CITY.items() if c.startswith(k))
        court, level = (f"{city} High Court", "appeal") if "高等" in c else (f"{city} District Court", "first")
    t = r["topic"]
    kind = ("pension" if "pension" in t else "welfare" if "assistance" in t or "school aid" in t
            else "expulsion" if "deportation" in t else "injury")
    out.append(entry(kind, id=f"c-l-jp-{r['hanrei_id']}", name=f"{court}, {cno} ({title})", court=court, cc="JP", level=level,
                     date=jp_date(r["date"]), cite=cno,
                     branch="administrative" if "行" in cno else "private",
                     plain=f"Listing only; judgment not read in full. Subject: {t}. The court's case title: {title}.",
                     src=[{"t": "Courts in Japan (courts.go.jp)", "u": f"https://www.courts.go.jp/assets/hanrei/hanrei-pdf-{r['hanrei_id']}.pdf"}]))

# ---------- Singapore ----------
MON = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
for r in rows("sg_elitigation.tsv"):
    y, ct, n = r["cite"].split("_")
    cite = f"[{y}] {ct} {n}"
    d, m, yy = r["date"].split()
    court, level = {"SGCA": ("Court of Appeal of Singapore", "apex"), "SGHC": ("High Court of Singapore", "first"),
                    "SGHCR": ("High Court of Singapore", "first")}[ct]
    if "Work Injury" in r["catchwords"]:
        level = "appeal"
    crim = r["catchwords"].startswith("Criminal")
    kind = ("abuse" if "abuse" in r["catchwords"].lower() else "criminal") if crim else "injury"
    out.append(entry(kind, id=f"c-sg-{slug(cite)}", name=r["name"], court=court, cc="SG", level=level,
                     date=f"{yy}-{MON[m]:02d}-{int(d):02d}", cite=cite, branch="criminal" if crim else "private",
                     sector="domestic work" if crim else "",
                     plain=f"Listing only; judgment not read in full. Subject: {r['topic']}. Catchwords: {r['catchwords']}.",
                     src=[{"t": "Singapore Courts, judgments (elitigation.sg)", "u": f"https://www.elitigation.sg/gd/s/{r['cite']}"}]))

# ---------- Bahrain ----------
for r in rows("bh_cassation.tsv"):
    out.append(entry("injury", id=f"c-l-bh-cassation-{r['no']}-{r['year']}", region="gulf",
                     name=f"Court of Cassation of Bahrain, appeal {r['no']}/{r['year']} ({r['topic']})",
                     court="Court of Cassation of Bahrain", cc="BH", level="apex", date=r["year"],
                     cite=f"Appeal {r['no']}/{r['year']} (civil)", branch="private",
                     plain=f"Listing only; principle read, full ruling not read. Subject: {r['topic']}.",
                     src=[{"t": "Bahrain Court of Cassation rulings (ahkam.sjc.bh)", "u": "https://ahkam.sjc.bh/"}]))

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
(ROOT / "build/merge-incoming/disability_ids_2026_12_07.txt").write_text("".join(e["id"] + "\n" for e in kept), encoding="utf-8")
print("new entries:", len(kept), Counter(e["cc"] for e in kept))
print("skipped as already on the site or repeated:", dict(skipped))
