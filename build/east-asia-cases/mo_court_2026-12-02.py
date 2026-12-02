"""Build data/east-asia/incoming/court-decisions-mo-2026-12-02.csv.

Input: "~"-separated list exported from the court.gov.mo judgment search
(court~date~case_no~type~subjects~search_terms~pdf_id), searched by subject
on 2 December 2026 in a browser on oto's computer. Decisions already in
raw/mo_court.csv (17 November) are left out. Hits for 勞動關係 or 工作意外
were kept only when the subjects mention non-resident workers, stay or entry.
"""
import csv, sys

COURT = {"tsi": ("Court of Second Instance", "中級法院", "appellate"),
         "tui": ("Court of Final Appeal", "終審法院", "supreme")}
TYPE = {"司法上訴": "Judicial review (administrative, first instance at the Court of Second Instance)",
        "刑事上訴": "Criminal appeal", "效力之中止": "Suspension of effects of an administrative act",
        "行政司法裁判上訴": "Appeal in administrative judicial proceedings",
        "統一司法見解": "Appeal to unify case law"}
TOPIC = [("聘用外地|外地僱員|非本地勞工|外地勞工|輸入勞工", "hiring of non-resident workers"),
         ("非法工作", "illegal work"), ("禁止入境", "entry ban"),
         ("逗留許可|居留許可|非本地居民", "stay or residence permit"),
         ("非法移民|非法入境", "illegal immigration (criminal)"), ("收容", "harbouring")]

def main(src, out):
    rows = [l.rstrip("\n").split("~") for l in open(src, encoding="utf-8") if l.strip()]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["country", "court", "court_local", "level", "date", "case_no", "proceeding", "subjects_local",
                    "topic", "search_terms", "official_link", "source", "retrieved", "status", "note"])
        for court, date, no, typ, subj, terms, pdf in rows:
            en, ko, lvl = COURT[court]
            d, m, y = date.split("/")
            topic = next(t for p, t in TOPIC if any(k in terms for k in p.split("|")))
            link = f"https://www.court.gov.mo/sentence/zh-{pdf}.pdf" if pdf else ""
            note = "Listing only; not read. Subjects are the court's own headnote keywords."
            if not pdf:
                note += " No Chinese text linked (translation only); find the Portuguese original on court.gov.mo."
            w.writerow(["MO", en, ko, lvl, f"{y}-{m}-{d}", no, TYPE.get(typ, typ), subj, topic, terms,
                        link, "court.gov.mo", "2026-12-02", "unverified", note])
    print(len(rows), "rows")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
