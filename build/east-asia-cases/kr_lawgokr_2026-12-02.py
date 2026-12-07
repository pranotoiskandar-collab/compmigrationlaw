"""Build data/east-asia/incoming/court-decisions-kr-2026-12-02.csv.

Input: a "~"-separated listing exported from law.go.kr precedent search
(precSeq~court~date~case_no~case_name~topic), collected on 2 December 2026
through a browser on oto's computer (law.go.kr refuses cloud connections).
Search terms: 외국인근로자, 외국인 근로자, 이주노동자, 고용허가, 사업장 변경,
외국인 선원, 계절근로, 외국인보호, 강제퇴거, 난민인정, 인신매매.
Decisions already listed in earlier incoming files (by precSeq) and clearly
off-topic results (tax, national security, sexual offences) were dropped.
Topic = the migration theme whose words occur most often in the full text.
"""
import csv, re, sys

COURTS = [("대법원", "Supreme Court", "supreme"), ("서울고등법원", "Seoul High Court", "appellate"),
          ("부산고등법원", "Busan High Court", "appellate"), ("대구고등법원", "Daegu High Court", "appellate"),
          ("광주고등법원", "Gwangju High Court", "appellate"), ("서울행정법원", "Seoul Administrative Court", "first instance"),
          ("서울중앙지방법원", "Seoul Central District Court", "first instance"), ("서울서부지방법원", "Seoul Western District Court", "first instance"),
          ("서울북부지방법원", "Seoul Northern District Court", "first instance"), ("서울민사지방법원", "Seoul Civil District Court", "first instance"),
          ("서울지방법원", "Seoul District Court", "first instance")]
CITY = {"부산": "Busan", "울산": "Ulsan", "인천": "Incheon", "대구": "Daegu", "전주": "Jeonju", "창원": "Changwon",
        "춘천": "Chuncheon", "대전": "Daejeon", "광주": "Gwangju", "의정부": "Uijeongbu", "수원": "Suwon", "청주": "Cheongju"}
TOPIC = {"inj": "work injury or death (industrial accident insurance)", "wage": "wages, severance or dismissal",
         "ref": "refugee status", "dep": "deportation or immigration detention", "stay": "stay, visa or status",
         "sea": "seafarers or fishers", "tr": "trafficking", "fw": "foreign workers (general)"}
NAMES = [(r"유족", "Claim against refusal of survivors' benefits and funeral expenses"),
         (r"평균임금", "Claim against refusal to correct average wage (benefit base)"),
         (r"보험료", "Claim against insurance premium assessment"),
         (r"요양", "Claim against refusal of medical care benefits (work injury)"),
         (r"산재", "Industrial accident insurance dispute"),
         (r"부당이득금징수|급여액징수", "Claim against recovery of benefits paid"),
         (r"부당해고", "Unfair dismissal (review of Labour Relations Commission decision)"),
         (r"부당비행정지", "Unfair suspension from flying (review of Labour Relations Commission decision)"),
         (r"퇴직금", "Severance pay"), (r"임금", "Wages"), (r"근로기준법위반", "Labor Standards Act offence"),
         (r"직업안정", "Employment Security Act offence (unlicensed job placement)"),
         (r"어선법", "Fishing Vessels Act offence"), (r"해상강도", "Piracy and assault at sea (criminal)"),
         (r"여행증명서", "Claim against refusal of travel certificate"),
         (r"육아휴직", "Claim against restriction and recovery of parental leave benefit"),
         (r"조기 재취업", "Claim against refusal of early re-employment allowance"),
         (r"정보공개", "Claim against refusal to disclose information"),
         (r"채무부존재", "Declaration that no debt exists"), (r"손해배상\(국\)", "State liability damages"),
         (r"손해배상", "Damages"), (r"부당이득금", "Unjust enrichment")]

def court_en(k):
    for ko, en, lvl in COURTS:
        if k == ko: return en, lvl
    m = re.match(r"(.+?)(고등법원|지방법원)(.*)$", k)
    if m:
        city = CITY.get(m.group(1), m.group(1))
        return f"{city} {'High' if m.group(2)=='고등법원' else 'District'} Court" + (f" ({m.group(3)})" if m.group(3) else ""), \
               "appellate" if m.group(2) == "고등법원" else "first instance"
    return k, ""

def main(src, out):
    rows = [l.rstrip("\n").split("~") for l in open(src, encoding="utf-8") if l.strip()]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["country", "court", "court_local", "level", "date", "case_no", "case_name_local", "case_name_gloss",
                    "topic", "official_link", "source", "retrieved", "status", "note"])
        for seq, court, date, no, name, topic in rows:
            en, lvl = court_en(court)
            gloss = next((g for p, g in NAMES if re.search(p, name)), "")
            note = "Listing only; not read."
            if not date:
                note += f" Decision date not shown in the search list; case filed in {no[:4]}."
            w.writerow(["KR", en, court, lvl, date, no, name, gloss, TOPIC[topic],
                        f"https://www.law.go.kr/LSW/precInfoP.do?precSeq={seq}", "law.go.kr (판례)",
                        "2026-12-02", "unverified", note])
    print(len(rows), "rows")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
