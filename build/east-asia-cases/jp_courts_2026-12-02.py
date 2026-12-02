"""Build data/east-asia/incoming/court-decisions-jp-2026-12-02.csv.

courts.go.jp full-text search on 2 December 2026 (browser on oto's computer)
with 12 extra terms (外国人労働者, 研修生, 技能実習生, 監理団体, 特定技能,
外国人船員, 不法就労, 人身取引, 家事使用人, 外国人漁業, 入管収容, 外国人技能実習).
104 hits were new against raw/jp_courts.csv; most were noise (研修生 also means
staff trainees). The 28 kept here are candidates picked from the case title
only and have NOT been checked for relevance.
"""
import csv, re, sys

ERA = {"令和": 2018, "平成": 1988, "昭和": 1925}
def jdate(s):
    m = re.match(r"(令和|平成|昭和)(\d+)年(\d+)月(\d+)日", s)
    return f"{ERA[m.group(1)] + int(m.group(2))}-{int(m.group(3)):02d}-{int(m.group(4)):02d}" if m else ""

def main(src, out):
    rows = [l.rstrip("\n").split("~") for l in open(src, encoding="utf-8") if l.strip()]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["country", "court_local", "date", "case_no", "case_name_local", "category", "search_term",
                    "official_link", "source", "retrieved", "status", "note"])
        for hid, cat, case, dc, term in rows:
            no, _, name = case.partition(" ")
            court = re.sub(r"^\S+日 ", "", dc).split(" ")[0]
            w.writerow(["JP", court, jdate(dc), no, name, cat, term,
                        f"https://www.courts.go.jp/assets/hanrei/hanrei-pdf-{hid}.pdf", "courts.go.jp", "2026-12-02",
                        "unverified", "Keyword hit in the full text; relevance to migrant workers not yet checked."])
    print(len(rows), "rows")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
