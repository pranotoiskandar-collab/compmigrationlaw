"""Publish the East Asia round 2 laws (PR #65) on /east-asia/.

Usage: python3 build/merge-incoming/laws_east_asia_2026_12_02.py SITE
Reads data/east-asia/incoming/laws-2026-12-02.csv and adds each row that the page's laws table
does not list yet (same state and official link, or same state and title) to site/east-asia/ea-data.js,
after the last law of the same state, and to data/east-asia/domestic-laws.csv. Idempotent.
Every new row is marked "added 2026-12-02, unverified". The Japanese row for the 2024 amendment of the
Technical Intern Training Act is not a new law: it updates the existing row's note and amendment date.
The 821 Taiwan judgments stay in incoming/ until they are read (follow-up item 282).
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2026-12-02"
J = lambda v: json.dumps(v, ensure_ascii=False)

# Short English topics for the table (descriptive only)
TOPIC = {
    "N0090027": "Employer permits for hiring foreign workers, incl. caregivers and fishing crew",
    "N0090029": "Qualifications and criteria for migrant work (caregivers, domestic helpers, manufacturing, construction, fishing, agriculture)",
    "N0090023": "Procedure for changing employer",
    "N0090031": "Qualifications for professional work (Art. 46(1)(1)-(6))",
    "N0090006": "Enforcement rules of the Employment Service Act",
    "N0090002": "Licensing and supervision of recruitment agencies",
    "N0090028": "Caps on recruitment agency fees",
    "N0090049": "Pre-hiring orientation for employers of home caregivers and helpers",
    "L0070049": "Supplementary training for foreign home caregivers",
    "N0090041": "Work permits for trafficking victims",
    "D0080180": "Enforcement rules of the Human Trafficking Prevention Act",
    "D0080181": "Residence and permanent residence for trafficking victims",
    "D0080223": "Assistance to victims and suspected victims of trafficking",
    "D0080133": "Enforcement rules of the Immigration Act",
    "D0080129": "Visits, residence and permanent residence of foreigners",
    "D0080194": "Deportation procedure",
    "D0080130": "Immigration detention",
    "D0080224": "Reduced penalties for overstay in special circumstances",
    "M0050019": "Overseas hiring and temporary placement of Mainland Chinese fishing crew",
    "M0050001": "Fisheries regulation",
    "M0050037": "Taiwanese investment in foreign-flagged fishing vessels",
    "M0050042": "Operation of foreign-flagged fishing vessels with Taiwanese investment",
    "K0070042": "Seafarers on merchant vessels",
    "K0070040": "Employment of foreign seafarers on merchant vessels",
    "N0030002": "Enforcement rules of the Labor Standards Act",
    "N0050031": "Occupational accident insurance and protection",
    "N0050035": "Voluntary accident insurance enrolment (incl. small employers)",
    "N0050001": "Labor insurance",
    "N0060001": "Occupational safety and health",
    "B0010070": "Enforcement rules of the Labor Incident Act",
    "A0030295": "Recruitment of foreign professionals",
    "G0380269": "Small remittance services for migrant workers",
    "Q0010001": "Status of Mainland Chinese nationals in Taiwan",
}
GROUPS = {"N0090027": "TW-C TW-DWF", "N0090029": "TW-C TW-DWF", "N0090023": "TW-C", "N0090002": "TW-C",
          "N0090028": "TW-C", "N0050031": "TW-C", "M0050019": "TW-DWF",
          "431M60000010005": "JP-SSW", "431M60000010006": "JP-SSW", "428M60000110003": "JP-TITP",
          "507M60000110004": "JP-TITP", "508M60000110002": "JP-TITP", "25": "HK-FDH", "453": "HK-FDH", "485": "HK-FDH"}
JP_TOPIC = {
    "428M60000110003": "Enforcement ordinance for technical intern training",
    "431M60000010005": "Employment contracts and support plans for Specified Skilled Workers",
    "431M60000010006": "Fields open to Specified Skilled Workers, incl. agriculture and fisheries",
    "402M50000010016": "Landing permission criteria for each residence status",
    "356M50000010054": "Enforcement ordinance of the Immigration Control Act",
    "507M60000110004": "Enforcement ordinance for Employment for Skill Development (replaces technical intern training)",
    "508M60000110002": "Fields for Employment for Skill Development (in force 1 April 2027)",
    "322AC0000000141": "Recruitment and job placement, incl. fees",
    "323AC0000000130": "Placement of seafarers, incl. fishing crew",
    "347AC0000000057": "Occupational safety and health",
    "322AC0000000050": "Workers' accident compensation insurance",
    "341AC0000000132": "Labour policy; employer notice of hiring foreign workers",
    "324AC0000000174": "Trade unions",
    "322M40000100023": "Enforcement ordinance of the Labor Standards Act",
    "334M50000800035": "Minimum wages for seafarers",
    "342AC0000000060": "Fishing by foreign vessels (context only)",
    "501AC1000000048": "Japanese language education",
}
HK_TOPIC = {"115A": "Immigration procedure", "115E": "Treatment of immigration detainees",
            "509": "Occupational safety and health", "485": "Mandatory Provident Fund (domestic employees exempt)",
            "365": "Employees' compensation assistance fund", "380": "Wages on employer insolvency",
            "25": "Labour Tribunal (wage and contract claims)", "453": "Small employment claims (Minor Employment Claims Adjudication Board)",
            "602": "Race discrimination", "383": "Bill of Rights"}


def key_of(r):
    u = r["official_link"]
    return u.rsplit("=", 1)[-1] if "pcode=" in u else u.rsplit("/", 1)[-1].replace("cap", "")


def slug(t, n=40):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:n].strip("-")


inc = list(csv.DictReader(open(ROOT / "data/east-asia/incoming/laws-2026-12-02.csv", encoding="utf-8")))
ep = SITE / "east-asia/ea-data.js"
e = ep.read_text(encoding="utf-8")
L = e.split("\n")
a = next(i for i, ln in enumerate(L) if ln.strip() == "laws: [")
b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
existing = [(m.group(1), m.group(2).lower(), m.group(3)) for ln in L[a:b]
            for m in [re.search(r'\{s:"([A-Z]{2})", title:"([^"]*)".*url:"([^"]*)"', ln)] if m]

csvp = ROOT / "data/east-asia/domestic-laws.csv"
crow = list(csv.DictReader(open(csvp, encoding="utf-8")))
fields = list(crow[0].keys())
ids = {r["id"] for r in crow}
added = []
for r in inc:
    s, k, url = r["country"], key_of(r), r["official_link"]
    title = r["title"]
    if k == "428AC0000000089":  # existing TITP row: record the 2024 amendment
        for i in range(a, b):
            if "428AC0000000089" in L[i] and "amended:\"" in L[i]:
                L[i] = re.sub(r'amended:"[^"]*"', 'amended:"2024-06 (Act 60 of 2024; becomes ESD Act 2027-04-01)"', L[i])
        for c in crow:
            if c["url"].endswith("428AC0000000089"):
                c["amended"] = "2024-06 (Act 60 of 2024; becomes ESD Act 2027-04-01)"; c["last_checked"] = DATE
        continue
    if any(es == s and (eu.rstrip("/") == url.rstrip("/") or et == title.lower()) for es, et, eu in existing):
        continue
    topic = TOPIC.get(k) or JP_TOPIC.get(k) or HK_TOPIC.get(k) or ""
    topic += f" (added {DATE}, unverified)"
    year = r["adopted"][:4]
    amended = r["amended"][:7]
    typ = "regulation" if r["kind"] in ("regulation", "subsidiary legislation") else "statute"
    rec = {"s": s, "title": title.strip("[]") if title.startswith("[") else title, "orig": r["title_local"],
           "year": year, "amended": amended, "type": typ, "topic": topic, "groups": GROUPS.get(k, ""),
           "url": url, "link": "text"}
    line = "    {" + ", ".join(f"{f}:{J(rec[f])}" for f in ["s", "title", "orig", "year", "amended", "type", "topic", "groups", "url", "link"]) + "},"
    last = max((i for i in range(a + 1, b) if L[i].lstrip().startswith('{s:' + J(s))), default=b - 1)
    if not L[last].rstrip().endswith(","):
        L[last] = L[last].rstrip() + ","
    L.insert(last + 1, line); b += 1
    existing.append((s, title.lower(), url))
    cid = f"{s.lower()}-{year + '-' if year else ''}{slug(rec['title'])}"
    while cid in ids:
        cid += "-2"
    ids.add(cid)
    crow.append({**{f: rec.get(f, "") for f in fields}, "id": cid, "last_checked": DATE})
    added.append(s)
# no trailing comma before the closing bracket
b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
L[b - 1] = L[b - 1].rstrip().rstrip(",")
ep.write_text("\n".join(L), encoding="utf-8")
order = {"TW": 0, "KR": 1, "HK": 2, "JP": 3}
with open(csvp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fields, lineterminator="\n"); w.writeheader(); w.writerows(crow)
from collections import Counter
print("added", len(added), Counter(added))
