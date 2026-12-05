"""Publish the East Asia crawl of lower-level rules (5 December 2026) on /east-asia/ and the national-laws table.

Usage: python3 build/merge-incoming/laws_east_asia_regs_2026_12_05.py SITE

Pranoto asked for the technical and procedural rules under the main laws: enforcement rules, ministerial
ordinances and orders, agency notices and guidelines. Sources (official only):
  data/east-asia/incoming/raw/tw_subsidiary_2026-12-05.tsv        Taiwan, law.moj.gov.tw "授權子法" lists of the
                                                                  Employment Service, Labor Standards, Immigration,
                                                                  Nationality, Trafficking, Seafarer, Labor Incident,
                                                                  Union, Labor Dispute and Cross-Strait Acts
  data/east-asia/incoming/raw/tw_mol_admin_rules_2026-12-05.tsv   Taiwan, Ministry of Labor administrative rules
                                                                  (laws.mol.gov.tw, 行政規則)
  data/east-asia/incoming/raw/kr_lawgokr_regs_2026-12-05.tsv      Korea, law.go.kr decrees, rules and
                                                                  administrative rules (고시, 훈령, 예규)
  JP and HK rows below                                            e-Gov API v2, MHLW, elegislation.gov.hk
  data/east-asia/incoming/laws-mo-2026-12-02.csv                  Macau administrative regulations (bo.dsaj.gov.mo)
Repealed rules (law.moj.gov.tw "廢", e-Gov repeal_status) were left out. Ministry notices, guidelines and
administrative rules get type "guidance" (not legislation). Rows already listed (same state and link, same
state and title, or the same Taiwan pcode) are skipped, so the script is safe to rerun. Every new row is marked
"added 2026-12-05, unverified". English titles marked "unofficial translation" are ours.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2026-12-05"
RAW = ROOT / "data/east-asia/incoming/raw"
J = lambda v: json.dumps(v, ensure_ascii=False)
TAG = f" (added {DATE}, unverified)"


def tsv(name):
    return list(csv.DictReader(open(RAW / name, encoding="utf-8"), delimiter="\t"))


def slug(t, n=40):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:n].strip("-")


# ---------------- Taiwan ----------------
TW_TOPIC = {
    "N0090064": "Intermediate skilled workers: eligibility and permits", "L0050018": "Health checks for migrant workers",
    "N0090051": "Home leave for migrant workers", "N0030005": "Wage arrears fund: payment of unpaid wages on closure",
    "N0030006": "Leave entitlements", "N0030027": "Confidential handling of labour inspection complaints",
    "D0080182": "Shelter for trafficking victims", "D0080183": "Subsidies for trafficking victims",
    "D0080139": "Temporary entry permits", "D0080222": "Good conduct test for permanent residence",
    "D0080197": "Court review of immigration detention: transfer and remote hearings",
    "D0080134": "Immigration service agencies", "D0080168": "Transnational marriage brokerage (non-profit only)",
    "D0080166": "Discrimination complaints by residents, incl. migrants", "D0080170": "Temporary holding of passengers at the border",
    "D0080171": "Immigration interviews (incl. marriage migrants)", "D0080131": "Immigration inspection visits",
    "D0080138": "Rewards for reporting immigration violations", "D0030028": "Naturalisation: language and civics test",
    "D0030034": "Naturalisation: good conduct test", "D0030022": "Enforcement rules of the Nationality Act",
    "M0050072": "Video recording systems on distant-water fishing vessels", "K0070049": "Minimum wages and overtime for seafarers",
    "K0070023": "Seafarers' service rules", "K0070061": "Enforcement rules of the Seafarer Act",
    "B0010069": "Procedure in labour courts", "B0010066": "Labour mediators in the district courts",
    "N0020002": "Enforcement rules of the Labor Union Act", "N0020015": "Mediation of labour disputes",
    "N0020018": "Legal aid and living costs in labour disputes", "N0020017": "Adjudication of unfair labour practices",
    "Q0060003": "Residence and settlement of Mainland Chinese spouses", "Q0020007": "Forcible exit of Mainland, Hong Kong and Macau residents",
    "Q0020012": "Detention of Mainland, Hong Kong and Macau residents", "Q0060002": "Entry permits for Mainland Chinese nationals",
    "Q0010002": "Enforcement rules of the Cross-Strait Act",
}
TW_GROUPS = {"N0090064": "TW-C", "L0050018": "TW-C", "N0090051": "TW-C", "N0030005": "TW-C", "N0030006": "TW-C",
             "N0030027": "TW-C", "M0050072": "TW-DWF", "K0070049": "TW-DWF", "FL015166": "TW-C", "FL044060": "TW-C",
             "FL047733": "TW-C", "FL077644": "TW-C", "FL040006": "TW-C", "FL105306": "TW-C", "FL055445": "TW-C",
             "FL045626": "TW-C", "FL101140": "TW-C", "FL040928": "TW-C", "FL045535": "TW-C", "FL101006": "TW-C"}

new = []
for r in tsv("tw_subsidiary_2026-12-05.tsv"):
    new.append(dict(s="TW", title=r["en"], orig=r["orig"], year="", amended=r["date"][:7], type="regulation",
                    topic=TW_TOPIC[r["pcode"]], groups=TW_GROUPS.get(r["pcode"], ""),
                    url=f"https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode={r['pcode']}", link="text", key=r["pcode"]))
for r in tsv("tw_mol_admin_rules_2026-12-05.tsv"):
    new.append(dict(s="TW", title=r["en"] + " (unofficial translation)", orig=r["orig"], year="", amended=r["date"][:7],
                    type="guidance", topic="Ministry of Labor administrative rule: " + r["topic"], groups=TW_GROUPS.get(r["id"], ""),
                    url=f"https://laws.mol.gov.tw/FLAW/FLAWDAT01.aspx?id={r['id']}", link="text", key=r["id"]))

# ---------------- Korea ----------------
KR_GROUPS = {"244037": "KR-E9", "271599": "KR-E9", "2100000199671": "KR-E9", "2100000206852": "KR-E9",
             "2100000197515": "KR-E9", "2000000016711": "KR-E9", "2379": "KR-E9", "2200000022886": "KR-E9",
             "2100000229788": "KR-E9", "2100000242146": "KR-E9", "2100000182609": "KR-E9", "2100000271328": "KR-E10",
             "2100000253006": "KR-E10", "284017": "KR-E10", "288175": "KR-E10"}
for r in tsv("kr_lawgokr_regs_2026-12-05.tsv"):
    dec = r["kind"] == "decree"
    url = (f"https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq={r['seq']}" if dec
           else f"https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq={r['seq']}")
    title = r["en"] if dec else r["en"] + " (unofficial translation)"
    topic = r["topic"] if dec else f"{r['issuer_no']}: {r['topic']}"
    new.append(dict(s="KR", title=title, orig=r["orig"], year="", amended=r["date"][:7], type="regulation" if dec else "guidance",
                    topic=topic, groups=KR_GROUPS.get(r["seq"], ""), url=url, link="text", key=r["seq"]))

# ---------------- Japan (e-Gov API v2; MHLW) ----------------
JP = [  # law_id, year, amended (last amendment in force), English title, original, topic
    ("410CO0000000178", "1998", "2026-10", "Cabinet Order for Enforcement of the Immigration Control and Refugee Recognition Act",
     "出入国管理及び難民認定法施行令", "Cabinet Order implementing the Immigration Control Act"),
    ("429CO0000000136", "2017", "2026-10", "Cabinet Order for Enforcement of the Technical Intern Training Act",
     "外国人の技能実習の適正な実施及び技能実習生の保護に関する法律施行令", "Cabinet Order implementing the Technical Intern Training Act"),
    ("359M50000010039", "1984", "2016-04", "Ordinance for Enforcement of the Nationality Act", "国籍法施行規則",
     "Naturalisation and nationality procedure"),
    ("322M40002000012", "1947", "2026-10", "Ordinance for Enforcement of the Employment Security Act", "職業安定法施行規則",
     "Placement agencies: licensing and fees charged to job seekers"),
    ("323M40000800032", "1948", "2026-10", "Ordinance for Enforcement of the Mariners Employment Security Act", "船員職業安定法施行規則",
     "Placement of seafarers, incl. fishing crew"),
    ("322M40000800023", "1947", "2026-10", "Ordinance for Enforcement of the Mariners Act", "船員法施行規則",
     "Seafarers' working conditions and records"),
    ("334M50002000016", "1959", "2024-03", "Ordinance for Enforcement of the Minimum Wage Act", "最低賃金法施行規則",
     "Minimum wage procedure"),
]
for lid, yr, am, en, ja, tp in JP:
    new.append(dict(s="JP", title=en, orig=ja, year=yr, amended=am, type="regulation", topic=tp,
                    groups="JP-TITP" if lid == "429CO0000000136" else "", url=f"https://laws.e-gov.go.jp/law/{lid}",
                    link="text", key=lid))
new.append(dict(s="JP", title="Guidelines for Employers on Improving the Employment Management of Foreign Workers (MHLW Notice No. 276 of 2007)",
                orig="外国人労働者の雇用管理の改善等に関して事業主が適切に対処するための指針", year="2007", amended="2026-10",
                type="guidance", topic="Ministry of Health, Labour and Welfare guideline: hiring, working conditions, housing, notification of foreign workers",
                groups="JP-TITP JP-SSW", url="https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/koyou/jigyounushi/page11.html",
                link="text", key="mhlw-276-2007"))

# ---------------- Hong Kong (elegislation.gov.hk) ----------------
for cap, en, tp in [("115B", "Immigration (Places of Detention) Order (Cap. 115B)", "Places designated for immigration detention"),
                    ("115D", "Immigration (Unauthorized Entrants) Order (Cap. 115D)", "Who counts as an unauthorised entrant (removal)"),
                    ("25A", "Labour Tribunal (General) Rules (Cap. 25A)", "Procedure in the Labour Tribunal (wage and contract claims)")]:
    new.append(dict(s="HK", title=en, orig="", year="", amended="", type="regulation", topic=tp, groups="HK-FDH" if cap == "25A" else "",
                    url=f"https://www.elegislation.gov.hk/hk/cap{cap}", link="text", key=cap))

# ---------------- write /east-asia/ data and data/east-asia/domestic-laws.csv ----------------
ep = SITE / "east-asia/ea-data.js"
L = ep.read_text(encoding="utf-8").split("\n")
a = next(i for i, ln in enumerate(L) if ln.strip() == "laws: [")
b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
existing = [(m.group(1), m.group(2).lower(), m.group(3)) for ln in L[a:b]
            for m in [re.search(r'\{s:"([A-Z]{2})", title:"([^"]*)".*url:"([^"]*)"', ln)] if m]
csvp = ROOT / "data/east-asia/domestic-laws.csv"
crow = list(csv.DictReader(open(csvp, encoding="utf-8")))
fields = list(crow[0].keys())
ids = {r["id"] for r in crow}
added, skipped = Counter(), Counter()
for rec in new:
    s, url, key = rec["s"], rec["url"], rec.pop("key")
    if any(es == s and (eu.rstrip("/") == url.rstrip("/") or et == rec["title"].lower()
                        or (s == "TW" and eu.endswith("pcode=" + key))) for es, et, eu in existing):
        skipped[s] += 1
        continue
    rec["topic"] += TAG
    line = "    {" + ", ".join(f"{f}:{J(rec[f])}" for f in ["s", "title", "orig", "year", "amended", "type", "topic", "groups", "url", "link"]) + "},"
    last = max((i for i in range(a + 1, b) if L[i].lstrip().startswith('{s:' + J(s))), default=b - 1)
    if not L[last].rstrip().endswith(","):
        L[last] = L[last].rstrip() + ","
    L.insert(last + 1, line); b += 1
    existing.append((s, rec["title"].lower(), url))
    cid = f"{s.lower()}-{rec['year'] + '-' if rec['year'] else ''}{slug(rec['title'])}"
    while cid in ids:
        cid += "-2"
    ids.add(cid)
    crow.append({**{f: rec.get(f, "") for f in fields}, "id": cid, "last_checked": DATE})
    added[s] += 1
b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
L[b - 1] = L[b - 1].rstrip().rstrip(",")
ep.write_text("\n".join(L), encoding="utf-8")
with open(csvp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fields, lineterminator="\n"); w.writeheader(); w.writerows(crow)

# ---------------- Macau: national-laws.csv (after the last MO row; never re-sort) ----------------
np_ = ROOT / "data/migration-law/national-laws.csv"
nrows = list(csv.DictReader(open(np_, encoding="utf-8")))
nf = list(nrows[0].keys())
have = {(r["s"], r["url"].rstrip("/")) for r in nrows} | {(r["s"], r["no"]) for r in nrows}
MO_TOPIC = {"38/2021": "entry, stay and residence: main implementing rules", "8/2010": "labour migration: implementing rules for non-resident workers",
            "13/2010": "labour migration: conditions attached to permits to employ non-resident workers",
            "17/2004": "labour migration: prohibition of illegal work", "25/2024": "trade unions: implementing rules"}
mo_new = []
for r in csv.DictReader(open(ROOT / "data/east-asia/incoming/laws-mo-2026-12-02.csv", encoding="utf-8")):
    if r["kind"] != "regulation" or "repealed" in r["title"]:
        continue
    no = r["number"].replace("Administrative Regulation ", "")
    if ("MO", r["official_link"].rstrip("/")) in have or ("MO", no) in have:
        continue
    yr = r["adopted"][:4]
    mo_new.append({"id": f"mo-{yr}-{slug(r['title'], 60)}", "s": "MO", "region": "asia", "title": r["title"],
                   "orig": r["title_local"], "no": no, "year": yr, "amended": "", "type": "regulation",
                   "topic": MO_TOPIC.get(no, ""), "farm_domestic": "yes" if r["covers_farm_or_domestic_work"] == "yes" else "",
                   "url": r["official_link"], "link": "text", "source_tier": "official (Boletim Oficial, bo.dsaj.gov.mo)",
                   "status": "Unverified", "note": f"Lower-level rules crawl of {DATE}. " + r["note"], "last_checked": DATE})
if mo_new:
    last = max(i for i, r in enumerate(nrows) if r["s"] == "MO")
    nrows[last + 1:last + 1] = [{f: x.get(f, "") for f in nf} for x in mo_new]
    with open(np_, "w", newline="", encoding="utf-8") as fh:  # this file uses CRLF line ends
        w = csv.DictWriter(fh, nf, lineterminator="\r\n"); w.writeheader(); w.writerows(nrows)
print("east-asia added", sum(added.values()), dict(added), "skipped", dict(skipped), "| national-laws MO added", len(mo_new))
