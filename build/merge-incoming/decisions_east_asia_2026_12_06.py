"""Publish the East Asia crawl of 6 December 2026 (five rounds, Pranoto's Chrome) as unverified Court Decisions entries (status C).

Usage: python3 build/merge-incoming/decisions_east_asia_2026_12_06.py SITE OUT.json
Reads   data/east-asia/incoming/raw/tw_students_2026-12-06.tsv  (Taiwan, Judicial Yuan: rulings on foreign students who
                                                                  work: 產學合作專班, 僑外生, 外國留學生 work permits; 125 rows,
                                                                  each judgment text scored for student and work terms)
        data/east-asia/incoming/raw/jp_courts_2026-12-06.tsv     (Japan, courts.go.jp: immigration rulings missed by the
                                                                  4 December title filter; 46 rows)
        data/east-asia/incoming/raw/mo_court_2026-12-06.txt      (Macau, court.gov.mo latest judgments June-October 2026;
                                                                  court~date~case_no~type~subjects~terms~pdf_id; 15 rows)
Writes  OUT.json for patch_site_decisions.py.

Listing only: nobody has read these judgments. Rows already on the site are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys, urllib.parse
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build/east-asia-cases"))
from round2_2026_12_02 import COURT as TW_COURT, BRANCH as TW_BRANCH, LEVEL as TW_LEVEL  # noqa: E402

SITE = Path(sys.argv[1])
INC = ROOT / "data/east-asia/incoming"
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]

ERA = {"昭和": ("Showa", 1925), "平成": ("Heisei", 1988), "令和": ("Reiwa", 2018)}


def norm(s):
    return re.sub(r"[^0-9a-z぀-鿿가-힯]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def jp_key(cite):
    """Era + year + case number, so that 昭和50(行ツ)120 and 'Showa 50 (Gyo-Tsu) No. 120' match."""
    m = re.search(r"(昭和|平成|令和|Showa|Heisei|Reiwa)\s*(\d+|元)\D+?(\d+)", cite)
    if not m:
        return None
    era = {"昭和": "showa", "平成": "heisei", "令和": "reiwa"}.get(m.group(1), m.group(1).lower())
    return f"{era}{1 if m.group(2) == '元' else int(m.group(2))}-{int(m.group(3))}"


def kr_key(cite):
    m = re.match(r"\s*(\d{2,4})\s*[A-Za-z가-힯\-]+\s*(\d+)", cite)
    return f"{m.group(1)}-{m.group(2)}" if m else None


seen_cite, seen_url, ids, jp_keys, kr_keys = set(), set(), {d["id"] for d in existing}, set(), set()
for d in existing:
    for p in d.get("cite", "").split(";"):
        if len(norm(p)) > 4:
            seen_cite.add(norm(d["cc"] + p))
        if d["cc"] == "JP" and jp_key(p):
            jp_keys.add(jp_key(p))
        if d["cc"] == "KR" and kr_key(p):
            kr_keys.add(kr_key(p))
    seen_url |= {s["u"].rstrip("/") for s in d.get("src", [])}


def entry(**kw):
    base = dict(region="asia", forum="destination", tier="national", sector="", outcome="unknown", follow="unknown",
                status="C", q="", q_id="", held="", harvest=True, tools=[], args=[], after=[], plain_id=ID_TEXT)
    base.update(kw)
    return base


def codes(rules, text, default=(["status"], ["residence"], [3])):
    iss, sit, st = [], [], []
    for rx, (i, s, g) in rules:
        if re.search(rx, text):
            iss += i; sit += s; st += g
    if not iss:
        iss, sit, st = (list(x) for x in default)
    return dict(issues=list(dict.fromkeys(iss)), situations=list(dict.fromkeys(sit)), stages=sorted(set(st)))


out = []

# ---------- Japan ----------
JP_RULES = [
    (r"難民", (["asylum"], ["residence"], [3])),
    (r"退去強制|退去命令|強制退去|退去処分", (["expulsion"], ["residence"], [5])),
    (r"在留|永住|上陸|再入国|在留資格認定", (["residence"], ["residence"], [3])),
    (r"仮放免|収容|執行停止|仮の差|仮の義務", (["detention"], ["arrest"], [4])),
    (r"国籍|帰化", (["nationality"], ["residence"], [3])),
    (r"旅券", (["exit"], ["passport"], [1])),
    (r"外国人登録", (["status"], ["residence"], [3])),
    (r"職業安定法", (["recruitment", "criminal"], ["fees"], [1])),
    (r"売春", (["trafficking", "criminal"], ["forced"], [3])),
    (r"外国人労働者|損害賠償|慰謝料", (["injury"], ["injury"], [3])),
    (r"生活保護", (["welfare"], ["welfare"], [3])),
    (r"自由権規約", (["detention"], ["arrest"], [4])),
]
JP_CITY = {"東京": "Tokyo", "大阪": "Osaka", "名古屋": "Nagoya", "札幌": "Sapporo", "横浜": "Yokohama", "広島": "Hiroshima",
           "福岡": "Fukuoka", "仙台": "Sendai", "神戸": "Kobe", "甲府": "Kofu", "京都": "Kyoto", "千葉": "Chiba"}


def jp_date(s):
    m = re.match(r"(昭和|平成|令和)(\d+|元)年(\d+)月(\d+)日", s)
    era, base = ERA[m.group(1)]
    y = base + (1 if m.group(2) == "元" else int(m.group(2)))
    return f"{y}-{int(m.group(3)):02d}-{int(m.group(4)):02d}"


for r in csv.DictReader(open(INC / "raw/jp_courts_2026-12-06.tsv", encoding="utf-8"), delimiter="\t"):
    cno, _, title = r["case"].partition(" ")
    date_s, _, court_l = r["date_court"].partition(" ")
    if court_l.startswith("最高裁判所"):
        court, level = "Supreme Court of Japan", "apex"
    else:
        city = next((v for k, v in JP_CITY.items() if court_l.startswith(k)), court_l.split("地方")[0].split("高等")[0])
        court, level = (f"{city} High Court", "appeal") if "高等裁判所" in court_l else (f"{city} District Court", "first")
    branch = "administrative" if "行" in cno else ("criminal" if re.search(r"\((う|わ|あ)\)|合\(わ\)", cno) else "private")
    u = f"https://www.courts.go.jp/assets/hanrei/hanrei-pdf-{r['hanrei_id']}.pdf"
    e = entry(id=f"c-l-jp-{r['hanrei_id']}", name=f"{court}, {cno} ({title})", court=court, cc="JP", level=level,
              date=jp_date(date_s), cite=cno, branch=branch,
              plain=f"Listing only; judgment not read. The court's own case title: {title}.",
              src=[{"t": "Courts in Japan (courts.go.jp)", "u": u}], **codes(JP_RULES, title))
    e["_key"] = jp_key(cno)
    out.append(e)

# ---------- Taiwan: foreign students who work ----------
TW_S = {"Y": ("Employment Service Act: foreign student work (就業服務法)", ["work permission"], ["residence"], [3]),
        "F": ("forged documents: foreign student status or work permit (偽造文書)", ["work permission", "criminal"], ["residence"], [3]),
        "L": ("labour or placement-fee claim by or about foreign students (勞動/代辦費)", ["wages"], ["wages"], [3]),
        "D": ("immigration detention of a former foreign student (收容)", ["detention"], ["arrest"], [4]),
        "A": ("education administration: foreign student programme (教育事務)", ["status"], ["residence"], [2]),
        "G": ("corruption or fraud in a foreign student programme (貪污/詐欺)", ["recruitment", "criminal"], ["fees"], [1]),
        "T": ("human trafficking: foreign students (人口販運)", ["trafficking", "criminal"], ["forced"], [3]),
        "M": ("Cross-Strait Act: Mainland student (兩岸關係條例)", ["residence"], ["residence"], [3]),
        "C": ("criminal case involving foreign students in work programmes", ["criminal"], ["arrest"], [3])}
for r in csv.DictReader(open(INC / "raw/tw_students_2026-12-06.tsv", encoding="utf-8"), delimiter="\t"):
    parts = r["judicial_id"].split(",")
    code, year, word, num, ymd = parts[:5]
    topic, iss, sit, st = TW_S[r["code"]]
    court = TW_COURT.get(code[:3], code) + ", Taiwan"
    cno = f"{year}年度{word}字第{num}號"
    u = "https://judgment.judicial.gov.tw/FJUD/data.aspx?ty=JD&id=" + urllib.parse.quote(r["judicial_id"], safe="")
    e = entry(id="c-l-tw-" + slug(r["judicial_id"].replace(",", "-")), name=f"{court.replace(', Taiwan', '')}, {cno} ({topic.split(' (')[0]})",
              court=court, cc="TW", level=TW_LEVEL.get(code[:3], "first"), date=f"{ymd[:4]}-{ymd[4:6]}-{ymd[6:8]}",
              cite=f"{cno} {code}", branch=TW_BRANCH.get(code[3], "administrative").split(" ")[0].replace("civil", "private"),
              plain=f"Listing only; judgment not read. Found by searching for foreign students who work (產學合作專班, 僑外生, 外國留學生); the text mentions foreign students. Cause line: {topic}.",
              src=[{"t": "Judicial Yuan Law and Regulations Retrieving System (judgment.judicial.gov.tw)", "u": u}],
              issues=list(iss), situations=list(sit), stages=list(st))
    out.append(e)

# ---------- Macau ----------
MO_COURT = {"tsi": ("Court of Second Instance, Macau", "appeal"), "tui": ("Court of Final Appeal, Macau", "apex")}
MO_TOPIC = [("聘用外地|外地僱員", "hiring of non-resident workers", ["work permission"], ["residence"], [3]),
            ("禁止入境", "entry ban", ["residence"], ["residence"], [3]),
            ("非法入境", "illegal immigration (criminal)", ["criminal"], ["arrest"], [3]),
            ("逗留|居留", "stay or residence permit", ["residence"], ["residence"], [3])]
for ln in open(INC / "raw/mo_court_2026-12-06.txt", encoding="utf-8"):
    if not ln.strip():
        continue
    c, date, no, typ, subj, terms, pdf = ln.rstrip("\n").split("~")
    court, level = MO_COURT[c]
    topic, iss, sit, st = next((t, i, s, g) for p, t, i, s, g in MO_TOPIC if re.search(p, terms))
    d, m, y = date.split("/")
    e = entry(id=f"c-l-mo-{c}-{slug(no)}", name=f"{court}, case {no} ({topic})", court=court, cc="MO", level=level,
              date=f"{y}-{m}-{d}", cite=f"Proc. {no} ({court.split(',')[0]})",
              branch="criminal" if "刑事" in typ else "administrative",
              plain=f"Listing only; judgment not read. Subject from the court's summary page: {subj}.",
              src=[{"t": "Courts of Macau (court.gov.mo)", "u": f"https://www.court.gov.mo/sentence/zh-{pdf}.pdf"}],
              issues=list(iss), situations=list(sit), stages=list(st))
    out.append(e)

# ---------- de-duplicate against the site and within the batch ----------
kept, skipped = [], Counter()
for e in out:
    key = e.pop("_key", None)
    u = e["src"][0]["u"].rstrip("/")
    c = norm(e["cc"] + e["cite"])
    if u in seen_url or c in seen_cite or (e["cc"] == "JP" and key in jp_keys) or (e["cc"] == "KR" and key and key in kr_keys):
        skipped[e["cc"]] += 1
        continue
    base, n = e["id"], 2
    while e["id"] in ids:
        e["id"] = f"{base}-{n}"; n += 1
    seen_url.add(u); seen_cite.add(c); ids.add(e["id"])
    if key:
        (jp_keys if e["cc"] == "JP" else kr_keys).add(key)
    kept.append(e)

json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(kept), Counter(e["cc"] for e in kept))
print("by level:", Counter((e["cc"], e["level"]) for e in kept))
print("skipped as already on the site or repeated:", dict(skipped))
