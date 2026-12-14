"""Publish the East Asia crawl of 4 December 2026 as unverified Court Decisions entries (status C).

Usage: python3 build/merge-incoming/decisions_east_asia_2026_12_04.py SITE OUT.json [--with-cfi]
Reads   data/east-asia/incoming/raw/jp_courts_2026-12-04.tsv     (Japan, courts.go.jp, 20 search terms; 253 rows)
        data/east-asia/incoming/raw/kr_lawgokr_2026-12-04.tsv     (Korea, law.go.kr precedents, 11 terms; 79 rows)
        data/east-asia/incoming/raw/tw_judicial_2026-12-04.tsv    (Taiwan, Judicial Yuan, nationality/residence/
                                                                   detention/Employment Service Act causes; 307 rows)
        data/east-asia/incoming/migration-cases-all-2026-11-17.csv + hk-official-links-2026-12-02.csv
                                                                  (Hong Kong backlog: Court of Appeal, District Court
                                                                   and Court of Final Appeal rows whose title names the
                                                                   Director of Immigration, the Torture Claims Appeal
                                                                   Board or another immigration body; official link only)
Writes  OUT.json for patch_site_decisions.py.

Listing only: nobody has read these judgments. The topic line comes from the court's own case title or cause line
(案由). The coding (issues, situations, branch) is a first guess from that line for the checkers. Rows already on the
site (same link, same citation, or the same era/year/number for Japan and Korea) are skipped, so the script is safe
to rerun. Hong Kong Court of First Instance rows (3,627, nearly all leave refusals in non-refoulement judicial
reviews) were held back on 4 December; on 5 December oto chose to publish them in a later PR, which runs this
script again with --with-cfi on the merged data (everything already on the site is skipped).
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


for r in csv.DictReader(open(INC / "raw/jp_courts_2026-12-04.tsv", encoding="utf-8"), delimiter="\t"):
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

# ---------- Korea ----------
KR_RULES = [
    (r"난민", (["asylum"], ["residence"], [3])),
    (r"강제퇴거|출국명령", (["expulsion"], ["residence"], [5])),
    (r"체류|사증", (["residence"], ["residence"], [3])),
    (r"국적|귀화", (["nationality"], ["residence"], [3])),
    (r"인신보호", (["detention"], ["arrest"], [4])),
    (r"직업안정|해외이주", (["recruitment", "criminal"], ["fees"], [1])),
    (r"출입국관리법위반|밀항", (["criminal"], ["arrest"], [3])),
    (r"요양|장해", (["injury"], ["injury"], [3])),
    (r"임금", (["wages"], ["wages"], [3])),
    (r"장애인등록|전세임대", (["welfare"], ["welfare"], [3])),
]
KR_COURT = {"대법원": "Supreme Court of Korea", "서울고등법원": "Seoul High Court", "서울행정법원": "Seoul Administrative Court",
            "서울중앙지방법원": "Seoul Central District Court", "서울지방법원북부지원": "Seoul District Court, Northern Branch",
            "수원지방법원성남지원": "Suwon District Court, Seongnam Branch", "부산고등법원": "Busan High Court",
            "광주고등법원": "Gwangju High Court", "대구고등법원": "Daegu High Court"}
KR_CITY = {"서울": "Seoul", "수원": "Suwon", "부산": "Busan", "대구": "Daegu", "인천": "Incheon", "울산": "Ulsan",
           "제주": "Jeju", "창원": "Changwon", "광주": "Gwangju", "대전": "Daejeon"}
KR_GLOSS = [("난민", "refugee status"), ("강제퇴거", "deportation order"), ("출국명령", "departure order"),
            ("체류", "extension or change of stay"), ("사증", "visa"), ("국적이탈", "renunciation of nationality"),
            ("국적회복", "restoration of nationality"), ("국적비보유", "finding of non-nationality"), ("귀화", "naturalisation"),
            ("국적", "nationality"), ("인신보호", "habeas corpus"), ("직업안정", "Employment Security Act offence"),
            ("해외이주", "Overseas Emigration Act offence"), ("밀항", "Smuggling Prevention Act offence"),
            ("출입국관리법위반", "Immigration Act offence"), ("요양", "work-injury care benefit"),
            ("장해", "disability grade (work injury)"), ("임금", "wages"), ("장애인등록", "disability registration"),
            ("전세임대", "public rental housing")]
for r in csv.DictReader(open(INC / "raw/kr_lawgokr_2026-12-04.tsv", encoding="utf-8"), delimiter="\t"):
    cd = r["court_date_no"].strip()
    m = re.match(r"(\S+)\s+(\d{4})\.\s*(\d+)\.\s*(\d+)\.\s*(\S+)", cd)
    court_l, date, cno = (m.group(1), f"{m.group(2)}-{int(m.group(3)):02d}-{int(m.group(4)):02d}", m.group(5)) if m else ("", "", "")
    court = KR_COURT.get(court_l) or (next((v for k, v in KR_CITY.items() if court_l.startswith(k)), court_l)
                                      + (" High Court" if "고등" in court_l else " District Court")) if court_l else "Court of Korea (to be checked)"
    level = "apex" if court_l == "대법원" else ("appeal" if "고등" in court_l or re.search(r"[노나누]", cno) else "first")
    branch = "administrative" if re.search(r"[구누두]", cno) else ("criminal" if re.search(r"[고노도]", cno) else "private")
    gloss = next((g for k, g in KR_GLOSS if k in r["case_name"]), "")
    u = f"https://www.law.go.kr/LSW/precInfoP.do?precSeq={r['precSeq']}"
    e = entry(id=f"c-l-kr-{r['precSeq']}", name=f"{court}, {cno or 'case no. not shown'} ({r['case_name']}{', ' + gloss if gloss else ''})",
              court=court, cc="KR", level=level, date=date, cite=(cno + " " + court) if cno else f"precSeq {r['precSeq']}",
              branch=branch, plain=f"Listing only; judgment not read. Case name on law.go.kr: {r['case_name']}"
              + (f" ({gloss})." if gloss else ".") + ("" if date else " The search list gives no court or date."),
              src=[{"t": "National Law Information Center (law.go.kr)", "u": u}], **codes(KR_RULES, r["case_name"]))
    e["_key"] = kr_key(cno) if cno else None
    out.append(e)

# ---------- Taiwan ----------
TW_CODE = {"N": ("nationality matters (國籍事務)", ["nationality"], ["residence"], [3]),
           "I": ("Immigration Act (入出國及移民法)", ["residence"], ["residence"], [3]),
           "R": ("residence (居留)", ["residence"], ["residence"], [3]),
           "P": ("permanent residence (永久居留)", ["residence"], ["residence"], [3]),
           "D": ("immigration detention (收容)", ["detention"], ["arrest"], [4]),
           "E": ("Employment Service Act (就業服務法)", ["work permission"], ["residence"], [3]),
           "X": ("Immigration Act offence (違反入出國及移民法)", ["criminal"], ["arrest"], [3]),
           "Y": ("Employment Service Act offence (違反就業服務法)", ["work permission", "criminal"], ["residence"], [3])}
for r in csv.DictReader(open(INC / "raw/tw_judicial_2026-12-04.tsv", encoding="utf-8"), delimiter="\t"):
    code, year, word, num, ymd, _ = r["judicial_id"].split(",")
    topic, iss, sit, st = TW_CODE[r["code"]]
    court = TW_COURT.get(code[:3], code) + ", Taiwan"
    cno = f"{year}年度{word}字第{num}號"
    u = "https://judgment.judicial.gov.tw/FJUD/data.aspx?ty=JD&id=" + urllib.parse.quote(r["judicial_id"], safe="")
    e = entry(id="c-l-tw-" + slug(r["judicial_id"].replace(",", "-")), name=f"{court.replace(', Taiwan', '')}, {cno} ({topic})",
              court=court, cc="TW", level=TW_LEVEL.get(code[:3], "first"), date=f"{ymd[:4]}-{ymd[4:6]}-{ymd[6:8]}",
              cite=f"{cno} {code}", branch=TW_BRANCH.get(code[3], "administrative").split(" ")[0].replace("civil", "private"),
              plain=f"Listing only; judgment not read. The court's cause line: {topic}.",
              src=[{"t": "Judicial Yuan Law and Regulations Retrieving System (judgment.judicial.gov.tw)", "u": u}],
              issues=list(iss), situations=list(sit), stages=list(st))
    out.append(e)

# ---------- Hong Kong backlog ----------
HK_TITLE = re.compile(r"TORTURE CLAIMS|NON-REFOULEMENT|DIRECTOR OF IMMIGRATION|IMMIGRATION|REGISTRATION OF PERSONS|"
                      r"COMMISSIONER FOR LABOUR|入境|酷刑", re.I)
HK_LEVEL = {"Court of Appeal": "appeal", "Court of Final Appeal": "apex", "District Court": "first"}
if "--with-cfi" in sys.argv:  # 5 Dec 2026: oto chose to publish the Court of First Instance rows too
    HK_LEVEL["Court of First Instance"] = "first"
links = {(r["case_no"], r["date"]): r["official_link"] for r in csv.DictReader(open(INC / "hk-official-links-2026-12-02.csv", encoding="utf-8"))
         if r["official_link"]}
links_by_hklii = {r["hklii_url"].rstrip("/"): r["official_link"] for r in csv.DictReader(open(INC / "hk-official-links-2026-12-02.csv", encoding="utf-8"))
                  if r["official_link"]}
for r in csv.DictReader(open(INC / "migration-cases-all-2026-11-17.csv", encoding="utf-8")):
    if r["jurisdiction"] != "HK" or r["court"] not in HK_LEVEL:
        continue
    title, terms = r["title"].strip(), r["matched_terms"]
    cb = r["court"] == "Court of Final Appeal" and title.startswith("CB V. COMMISSIONER OF POLICE")
    if not (HK_TITLE.search(title) or cb):
        continue
    off = links_by_hklii.get(r["url"].rstrip("/"))
    if not off:
        continue
    ncn, _, cno = r["case_no"].partition("; ")
    nr = bool(re.search(r"TORTURE|NON-REFOULEMENT|酷刑", title, re.I)) or "non-refoulement" in terms
    if nr:
        k = dict(issues=["nonrefoulement", "asylum"], situations=["residence"], stages=[5])
    elif cb or "human trafficking" in terms:
        k = dict(issues=["trafficking", "forced"], situations=["forced"], stages=[3])
    elif re.search(r"deportation|removal", terms):
        k = dict(issues=["expulsion"], situations=["residence"], stages=[5])
    elif "right of abode" in terms:
        k = dict(issues=["residence"], situations=["residence"], stages=[3])
    elif "foreign domestic helper" in terms:
        k = dict(issues=["work permission"], situations=["residence"], stages=[3])
    else:
        k = dict(issues=["residence"], situations=["residence"], stages=[3])
    name = title.title().replace(" V. ", " v. ")
    if len(name) > 110:
        name = name[:107].rsplit(" ", 1)[0] + "..."
    e = entry(id=f"c-l-hk-{slug(ncn)}", name=f"{name} ({ncn})", court=f"{r['court']}, Hong Kong", cc="HK",
              level=HK_LEVEL[r["court"]], date=r["date"], cite=f"{ncn}; {cno}".strip("; "),
              branch="criminal" if title.startswith("HKSAR V") else "administrative",
              plain="Listing only; judgment not read. Found by keyword search ("
              + terms.replace(";", ", ") + ") in the Hong Kong Judiciary's judgments.",
              src=[{"t": "Hong Kong Judiciary, Legal Reference System (legalref.judiciary.hk)", "u": off}], **k)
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
