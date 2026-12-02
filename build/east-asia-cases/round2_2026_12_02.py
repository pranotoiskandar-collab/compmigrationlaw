"""East Asia crawl, round 2 (2 December 2026).

Builds two incoming files from what was read on the official portals:

  data/east-asia/incoming/court-decisions-tw-2026-12-02.csv
      Taiwan judgments listed by the Judicial Yuan judgment system
      (judgment.judicial.gov.tw), from raw/tw_judicial_2026-12-02.tsv.
  data/east-asia/incoming/laws-2026-12-02.csv
      Implementing regulations and related statutes for Taiwan
      (law.moj.gov.tw), Japan (laws.e-gov.go.jp API v2) and Hong Kong
      (elegislation.gov.hk), not yet in data/east-asia/domestic-laws.csv or
      incoming/migration-statutes-2026-11-17.csv.

Run from the repository root:  python3 build/east-asia-cases/round2_2026_12_02.py
"""
import csv
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[2]
INC = ROOT / "data" / "east-asia" / "incoming"
CHECKED = "2026-12-02"

# ---------------------------------------------------------------- Taiwan courts
COURT = {
    "JCC": "Constitutional Court", "TPS": "Supreme Court", "TPA": "Supreme Administrative Court",
    "TPB": "Taipei High Administrative Court", "TCB": "Taichung High Administrative Court",
    "KSB": "Kaohsiung High Administrative Court", "KST": "Kaohsiung High Administrative Court (district division)",
    "TPH": "Taiwan High Court", "TCH": "Taiwan High Court, Taichung Branch", "TNH": "Taiwan High Court, Tainan Branch",
    "KSH": "Taiwan High Court, Kaohsiung Branch", "HLH": "Taiwan High Court, Hualien Branch",
    "KMH": "Fujian High Court, Kinmen Branch", "TPD": "Taipei District Court", "SLD": "Shilin District Court",
    "PCD": "New Taipei District Court", "TYD": "Taoyuan District Court", "SCD": "Hsinchu District Court",
    "MLD": "Miaoli District Court", "TCD": "Taichung District Court", "CHD": "Changhua District Court",
    "NTD": "Nantou District Court", "ULD": "Yunlin District Court", "CYD": "Chiayi District Court",
    "TND": "Tainan District Court", "KSD": "Kaohsiung District Court", "CTD": "Ciaotou District Court",
    "PTD": "Pingtung District Court", "TTD": "Taitung District Court", "HLD": "Hualien District Court",
    "ILD": "Yilan District Court", "KLD": "Keelung District Court", "PHD": "Penghu District Court",
    "KMD": "Kinmen District Court", "LCD": "Lienchiang District Court",
    "KSY": "Kaohsiung Juvenile and Family Court", "TPC": "Judicial Yuan Criminal Compensation Court",
    "TPP": "Public Functionaries Disciplinary Sanction Commission",
}
BRANCH = {"M": "criminal", "V": "civil", "A": "administrative", "U": "civil (summary)", "C": "constitutional"}
LEVEL = {"TPS": "apex", "TPA": "apex", "JCC": "apex"}

# English glosses of the court's own cause line (案由)
CAUSE = [
    ("遠洋漁業條例", "Act for Distant Water Fisheries"),
    ("人口販運", "Human Trafficking Prevention Act"),
    ("就業服務法", "Employment Service Act"),
    ("入出國及移民法", "Immigration Act"),
    ("續予收容", "extension of immigration detention"), ("延長收容", "extension of immigration detention"),
    ("停止收容", "release from immigration detention"), ("收容異議", "objection to immigration detention"),
    ("撤銷收容", "annulment of immigration detention"), ("收容", "immigration detention"),
    ("提審", "habeas corpus (Habeas Corpus Act)"),
    ("居留", "residence permit"),
    ("職業安全衛生法", "Occupational Safety and Health Act"),
    ("勞工保險", "labour insurance"), ("勞動基準法", "Labor Standards Act"),
    ("職業災害", "occupational injury compensation"),
    ("資遣費", "severance pay"), ("加班費", "overtime pay"), ("退休金", "pension"),
    ("確認僱傭關係", "existence of employment relationship"),
    ("工資", "unpaid wages"), ("薪資", "unpaid wages"),
    ("妨害自由", "offences against personal liberty"), ("殺人", "homicide"),
    ("過失致死", "negligent homicide"), ("國家賠償", "state compensation"),
    ("損害賠償", "damages"), ("強制猥褻", "indecent assault"), ("強制執行", "enforcement"),
    ("公務人員退休", "civil service pension"),
]


def gloss(cause):
    for zh, en in CAUSE:
        if zh in cause:
            return en
    return ""


def tw_rows():
    raw = INC / "raw" / "tw_judicial_2026-12-02.tsv"
    out = []
    with raw.open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            parts = r["judicial_id"].split(",")
            code, year, word, num, ymd = parts[0], parts[1], parts[2], parts[3], parts[4]
            terms = r["search_terms"]
            farm = any(t in terms for t in ("漁工", "境外僱用", "遠洋", "農業"))
            out.append({
                "country": "TW",
                "court": COURT.get(code[:3], code) + ", Taiwan",
                "court_code": code,
                "branch": BRANCH.get(code[3], ""),
                "level": LEVEL.get(code[:3], ""),
                "date": f"{ymd[:4]}-{ymd[4:6]}-{ymd[6:8]}",
                "case_no": f"{year}年度{word}字第{num}號",
                "cause_zh": r["cause"].strip(),
                "topic_from_official_summary": gloss(r["cause"]),
                "farm_or_fishing": "yes" if farm else "",
                "search_terms": terms,
                "official_link": "https://judgment.judicial.gov.tw/FJUD/data.aspx?ty=JD&id="
                                 + urllib.parse.quote(r["judicial_id"], safe=""),
                "site_status": "new",
                "note": "Listing only; judgment not read. Cause line (案由) is the court's own.",
            })
    out.sort(key=lambda x: x["date"], reverse=True)
    out.sort(key=lambda x: (x["level"] != "apex", x["farm_or_fishing"] != "yes"))
    return out


# ---------------------------------------------------------------- laws
TWL = "https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode="
TW = [  # pcode, official English title, Chinese title, latest amendment (ROC date as shown), kind, farm/domestic
    ("N0090027", "Regulations on the Permission and Administration of the Employment of Foreign Workers", "雇主聘僱外國人許可及管理辦法", "2025-12-30", "regulation", "yes"),
    ("N0090029", "Review Standards and Employment Qualifications for Foreign Workers Engaged in Work Specified in Subparagraphs 8 to 10, Paragraph 1, Article 46 of the Employment Service Act", "外國人從事就業服務法第四十六條第一項第八款至第十款工作資格及審查標準", "2026-04-11", "regulation", "yes"),
    ("N0090023", "Regulations Governing Employment Transfer Procedures and Employment Qualifications for Foreigners Engaging in the Jobs Specified in Subparagraph 8 to 11 of Paragraph 1 of Article 46 of the Employment Service Act", "外國人受聘僱從事就業服務法第四十六條第一項第八款至第十一款規定工作之轉換雇主或工作程序準則", "2026-04-11", "regulation", "yes"),
    ("N0090031", "Qualifications and Criteria Standards for Foreigners Undertaking the Jobs Specified Under Subparagraph 1 to 6 of Paragraph 1 of Article 46 of the Employment Service Act", "外國人從事就業服務法第四十六條第一項第一款至第六款工作資格及審查標準", "2024-08-01", "regulation", "no"),
    ("N0090006", "Enforcement Rules of Employment Service Law", "就業服務法施行細則", "2024-06-18", "regulation", ""),
    ("N0090002", "Regulations for Permission and Supervision of Private Employment Services Institution", "私立就業服務機構許可及管理辦法", "2024-01-30", "regulation", "yes"),
    ("N0090028", "Standards for Fee-charging Items and Amounts of the Private Employment Services Institution", "私立就業服務機構收費項目及金額標準", "2017-04-06", "regulation", "yes"),
    ("N0090049", "Implementation Regulations of Employers' Orientation Program Before Hiring a Foreign Worker to Render Home Care or Household Assistance", "雇主聘僱外國人從事家庭看護工作或家庭幫傭聘前講習實施辦法", "2020-06-20", "regulation", "yes"),
    ("L0070049", "[Regulations on Supplementary Training for Foreigners Engaged in Home Care Work]", "外國人從事家庭看護工作補充訓練辦法", "2017-06-03", "regulation", "yes"),
    ("N0090041", "Regulations on Work Permit and Administration for Human Trafficking Victims", "人口販運被害人工作許可及管理辦法", "2023-12-29", "regulation", ""),
    ("D0080180", "The Enforcement Rules of the Human Trafficking Prevention Act", "人口販運防制法施行細則", "2023-12-28", "regulation", ""),
    ("D0080181", "Regulations Governing the Residence, and the Ad Hoc Permanent Residence for Human Trafficking Victims", "人口販運被害人居留及專案永久居留許可辦法", "2023-12-28", "regulation", ""),
    ("D0080223", "Regulations for the Assistance of Victims or Suspected Victims of Human Trafficking", "人口販運被害人及疑似人口販運被害人協助辦法", "2023-12-28", "regulation", ""),
    ("D0080133", "The Enforcement Rules of the Immigration Act", "入出國及移民法施行細則", "2023-12-28", "regulation", ""),
    ("D0080129", "Regulations Governing Visiting, Residency, and Permanent Residency of Aliens", "外國人停留居留及永久居留辦法", "2025-12-30", "regulation", ""),
    ("D0080194", "Regulations Governing Forcible Deportation of Foreigners", "外國人強制驅逐出國處理辦法", "2024-02-27", "regulation", ""),
    ("D0080130", "Regulations Governing the Detention of the Aliens", "外國人收容管理規則", "2015-12-01", "regulation", ""),
    ("D0080224", "Regulations Governing the Recognition and Reduction Standards of Special Reasons in Article 74-1 of the Immigration Act", "入出國及移民法第七十四條之一特殊事由之認定及減免處罰標準", "2025-10-01", "regulation", ""),
    ("M0050019", "[Regulations on Overseas Employment and Temporary Placement of Mainland Chinese Fishing Crew by Taiwan Fishing Vessel Owners]", "臺灣地區漁船船主境外僱用及接駁暫置大陸地區漁船船員許可及管理辦法", "2026-04-07", "regulation", "yes"),
    ("M0050001", "Fisheries Act", "漁業法", "2018-12-26", "statute", "yes"),
    ("M0050037", "Act Governing the Investment and Operation of Non-Republic of China (ROC) Flagged Fishing Vessels", "投資經營非我國籍漁船管理條例", "2016-07-20", "statute", "yes"),
    ("M0050042", "Regulations on the Investment in or the Operation of Foreign Flag Fishing Vessels", "投資經營非我國籍漁船作業辦法", "2018-01-23", "regulation", "yes"),
    ("K0070042", "The Seafarer Act", "船員法", "2021-04-28", "statute", "no"),
    ("K0070040", "Regulations Governing the Management and Employment of Foreign National Seafarers", "外國籍船員僱用許可及管理規則", "2022-01-07", "regulation", "no"),
    ("N0030002", "Enforcement Rules of the Labor Standards Act", "勞動基準法施行細則", "2024-03-27", "regulation", ""),
    ("N0050031", "Labor Occupational Accident Insurance and Protection Act", "勞工職業災害保險及保護法", "2021-04-30", "statute", "yes"),
    ("N0050035", "Regulations Governing Enrollment into the Insurance in Accordance with Article 10 of Labor Occupational Accident Insurance and Protection Act", "勞工職業災害保險及保護法第十條規定參加保險辦法", "2026-11-17", "regulation", "yes"),
    ("N0050001", "Labor Insurance Act", "勞工保險條例", "2026-01-21", "statute", ""),
    ("N0060001", "Occupational Safety and Health Act", "職業安全衛生法", "2025-12-19", "statute", ""),
    ("B0010070", "The Enforcement Rules of the Labor Incident Act", "勞動事件法施行細則", "2023-08-23", "regulation", ""),
    ("A0030295", "Act for the Recruitment and Employment of Foreign Professionals", "外國專業人才延攬及僱用法", "2025-09-24", "statute", "no"),
    ("G0380269", "Regulations Governing Small Amount Remittance Services for Foreign Migrant Workers", "外籍移工國外小額匯兌業務管理辦法", "2024-12-04", "regulation", ""),
    ("Q0010001", "Act Governing Relations between the People of the Taiwan Area and the Mainland Area", "臺灣地區與大陸地區人民關係條例", "2022-06-08", "statute", ""),
]

JPL = "https://laws.e-gov.go.jp/law/"
JP = [  # law_id, English (IMR translation in brackets unless official), Japanese title, law number, promulgated, latest amendment promulgated, in force of that version, farm/domestic, note
    ("428M60000110003", "[Ordinance for Enforcement of the Technical Intern Training Act]", "外国人の技能実習の適正な実施及び技能実習生の保護に関する法律施行規則", "平成二十八年法務省・厚生労働省令第三号", "2016-11-28", "2026-09-30", "2026-10-01", "yes", ""),
    ("431M60000010005", "[Ministerial Ordinance on Standards for Specified Skilled Worker Employment Contracts and Support Plans for Specified Skilled Workers (i)]", "特定技能雇用契約及び一号特定技能外国人支援計画の基準等を定める省令", "平成三十一年法務省令第五号", "2019-03-15", "2026-09-30", "2026-10-01", "yes", ""),
    ("431M60000010006", "[Ministerial Ordinance Specifying the Industrial Fields for the Specified Skilled Worker Status]", "出入国管理及び難民認定法別表第一の二の表の特定技能の項の下欄に規定する産業上の分野等を定める省令", "平成三十一年法務省令第六号", "2019-03-15", "2026-03-31", "2026-04-01", "yes", "Lists the fields, including agriculture and fisheries."),
    ("402M50000010016", "[Ministerial Ordinance on the Landing Permission Criteria (Immigration Control Act Art. 7(1)(ii))]", "出入国管理及び難民認定法第七条第一項第二号の基準を定める省令", "平成二年法務省令第十六号", "1990-05-24", "2026-11-16", "2026-11-16", "", ""),
    ("356M50000010054", "[Ordinance for Enforcement of the Immigration Control and Refugee Recognition Act]", "出入国管理及び難民認定法施行規則", "昭和五十六年法務省令第五十四号", "1981-10-28", "2026-11-16", "2026-11-16", "", ""),
    ("507M60000110004", "[Ordinance for Enforcement of the Act on the Proper Implementation of Employment for Skill Development]", "外国人の育成就労の適正な実施及び育成就労外国人の保護に関する法律施行規則", "令和七年法務省・厚生労働省令第四号", "2025-09-30", "2026-09-30", "2026-10-01", "yes", "Implements the Employment for Skill Development system that replaces technical intern training."),
    ("508M60000110002", "[Ministerial Ordinance Specifying the Fields for Employment for Skill Development]", "外国人の育成就労の適正な実施及び育成就労外国人の保護に関する法律第二条第二号及び第三号ロの主務省令で定める分野を定める省令", "令和八年法務省・厚生労働省令第二号", "2026-03-31", "2026-03-31", "2027-04-01", "yes", "Not yet in force (e-Gov status UnEnforced); in force 2027-04-01."),
    ("428AC0000000089", "Act on Proper Technical Intern Training and Protection of Technical Intern Trainees (to become the Act on the Proper Implementation of Employment for Skill Development and Protection of Foreign Nationals in Employment for Skill Development)", "外国人の技能実習の適正な実施及び技能実習生の保護に関する法律", "平成二十八年法律第八十九号", "2016-11-28", "2024-06-21", "2027-04-01", "yes", "Already listed; this row records the 2024 amendment (令和六年法律第六十号), which renames the Act and replaces technical intern training with Employment for Skill Development from 2027-04-01 (e-Gov revision status UnEnforced)."),
    ("322AC0000000141", "Employment Security Act", "職業安定法", "昭和二十二年法律第百四十一号", "1947-11-30", "2024-06-14", "2026-04-01", "", ""),
    ("323AC0000000130", "Mariners Employment Security Act", "船員職業安定法", "昭和二十三年法律第百三十号", "1948-07-10", "2025-06-11", "2026-10-01", "yes", "Covers fishing-vessel crew."),
    ("347AC0000000057", "Industrial Safety and Health Act", "労働安全衛生法", "昭和四十七年法律第五十七号", "1972-06-08", "2025-05-14", "2026-10-01", "", ""),
    ("322AC0000000050", "Industrial Accident Compensation Insurance Act", "労働者災害補償保険法", "昭和二十二年法律第五十号", "1947-04-07", "2026-07-17", "2026-07-17", "", "Agriculture: small private farms are covered only optionally (provisional measures); to confirm against the Act's supplementary provisions."),
    ("341AC0000000132", "[Act on Comprehensive Promotion of Labor Policies (Labor Policy Comprehensive Promotion Act)]", "労働施策の総合的な推進並びに労働者の雇用の安定及び職業生活の充実等に関する法律", "昭和四十一年法律第百三十二号", "1966-07-21", "2025-06-11", "2026-10-01", "", "Includes the employer duty to notify the hiring of foreign workers."),
    ("324AC0000000174", "Labor Union Act", "労働組合法", "昭和二十四年法律第百七十四号", "1949-06-01", "2026-06-24", "2026-06-24", "", ""),
    ("322M40000100023", "[Ordinance for Enforcement of the Labor Standards Act]", "労働基準法施行規則", "昭和二十二年厚生省令第二十三号", "1947-08-30", "2026-03-31", "2026-04-01", "", ""),
    ("334M50000800035", "[Ministerial Ordinance on Minimum Wages for Seafarers]", "船員の最低賃金に関する省令", "昭和三十四年運輸省令第三十五号", "1959-07-10", "2008-09-01", "2008-10-01", "", ""),
    ("342AC0000000060", "Act on Regulation of Fishing Operations by Foreign Nationals", "外国人漁業の規制に関する法律", "昭和四十二年法律第六十号", "1967-07-14", "2022-06-17", "2025-06-01", "", "Regulates foreign vessels' fishing, not foreign crew employment; context only."),
    ("501AC1000000048", "Act on Promotion of Japanese Language Education", "日本語教育の推進に関する法律", "令和元年法律第四十八号", "2019-06-28", "2023-06-16", "2023-12-01", "", ""),
]

HKL = "https://www.elegislation.gov.hk/hk/cap"
HK = [  # cap, title, farm/domestic, note
    ("115A", "Immigration Regulations", "", ""),
    ("115E", "Immigration (Treatment of Detainees) Order", "", ""),
    ("509", "Occupational Safety and Health Ordinance", "", ""),
    ("485", "Mandatory Provident Fund Schemes Ordinance", "excluded", "Domestic employees are exempt persons under s. 4(3); to confirm the provision against the current version."),
    ("365", "Employees Compensation Assistance Ordinance", "", ""),
    ("380", "Protection of Wages on Insolvency Ordinance", "", ""),
    ("25", "Labour Tribunal Ordinance", "yes", "Main forum for helpers' wage claims."),
    ("453", "Minor Employment Claims Adjudication Board Ordinance", "yes", ""),
    ("602", "Race Discrimination Ordinance", "", ""),
    ("383", "Hong Kong Bill of Rights Ordinance", "", ""),
]

LAW_COLS = ["country", "title", "title_local", "number", "kind", "adopted", "in_force", "amended",
            "covers_farm_or_domestic_work", "official_link", "checked_on", "note"]


def law_rows():
    rows = []
    for pc, en, zh, amended, kind, farm in TW:
        rows.append({"country": "TW", "title": en, "title_local": zh, "number": f"pcode {pc}", "kind": kind,
                     "adopted": "", "in_force": "", "amended": amended, "covers_farm_or_domestic_work": farm,
                     "official_link": TWL + pc, "checked_on": CHECKED,
                     "note": ("English title in brackets is an IMR translation; " if en.startswith("[") else "")
                     + "Amended = latest amendment date shown on law.moj.gov.tw; first adoption date still to add."})
    for lid, en, ja, num, prom, amd, inf, farm, note in JP:
        rows.append({"country": "JP", "title": en, "title_local": ja, "number": num,
                     "kind": "statute" if "AC" in lid else "regulation", "adopted": prom, "in_force": inf,
                     "amended": amd, "covers_farm_or_domestic_work": farm, "official_link": JPL + lid,
                     "checked_on": CHECKED,
                     "note": " ".join(x for x in [("English title in brackets is an IMR translation." if en.startswith("[") else ""),
                                                  "in_force = enforcement date of the latest revision on e-Gov.", note] if x)})
    for cap, en, farm, note in HK:
        rows.append({"country": "HK", "title": f"{en} (Cap. {cap})", "title_local": "", "number": f"Cap. {cap}",
                     "kind": "subsidiary legislation" if cap[-1].isalpha() else "ordinance", "adopted": "",
                     "in_force": "", "amended": "", "covers_farm_or_domestic_work": farm,
                     "official_link": HKL + cap, "checked_on": CHECKED,
                     "note": " ".join(x for x in ["Title confirmed on elegislation.gov.hk; version date to add.", note] if x)})
    return rows


def write(path, rows, cols):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(path.relative_to(ROOT), len(rows))


if __name__ == "__main__":
    tw = tw_rows()
    write(INC / "court-decisions-tw-2026-12-02.csv", tw,
          ["country", "court", "court_code", "branch", "level", "date", "case_no", "cause_zh",
           "topic_from_official_summary", "farm_or_fishing", "search_terms", "official_link", "site_status", "note"])
    write(INC / "laws-2026-12-02.csv", law_rows(), LAW_COLS)
