"""Add China and Mongolia laws found in the East Asia crawl of 4 December 2026 to data/migration-law/national-laws.csv.

Usage: python3 build/merge-incoming/laws_east_asia_2026_12_04.py
       then python3 build/merge-incoming/national_laws_page.py (rebuilds /migration-law/national-laws/)
Idempotent: a row whose link, or country and title, is already in the table is not added twice.

China: National Database of Laws and Regulations (flk.npc.gov.cn). Each law has a stable page
https://flk.npc.gov.cn/detail?id=<id>; the dates are the publication and entry-into-force dates the database shows.
Mongolia: Unified Legal Information System (legalinfo.mn). The page for each act was opened and its date read.
The three China rows and four Mongolia rows already in the table linked to the database front page; they now link to
the act itself. The 2001 Mongolian labour-migration law was replaced by the Law on Labour Force Migration (revised),
adopted 24 December 2021; the 2001 row stays (older decisions apply it) with a note that it is repealed.
Descriptive only: no scores or rankings. English titles are working translations.
"""
import csv, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATE = "2026-12-04"
P = ROOT / "data/migration-law/national-laws.csv"
FL = "https://flk.npc.gov.cn/detail?id="
LI = "https://legalinfo.mn/mn/detail?lawId="
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")

# existing rows: id -> new link (and an optional extra note)
UPGRADE = {
    "cn-1980-nationality-law": (FL + "2c909fdd678bf17901678bf5aba10073", ""),
    "cn-2012-exit-and-entry-administration-law": (FL + "2c909fdd678bf17901678bf73ebd064f", " In force since 1 July 2013."),
    "mn-1995-law-on-citizenship": (LI + "525", ""),
    "mn-2001-law-on-sending-labour-force-abroad-and-receiving-lab":
        (LI + "35", " Repealed: legalinfo.mn marks it void from the entry into force of the Law on Labour Force Migration "
                     "(revised), adopted 24 December 2021 (row below). Kept because earlier decisions apply it."),
    "mn-2010-law-on-the-legal-status-of-foreign-citizens": (LI + "211", " Revised version adopted 8 July 2010."),
    "mn-2012-law-on-combating-trafficking-in-persons": ("https://legalinfo.mn/mn/detail/554", " Adopted 19 January 2012."),
}

# country, title, original title, year, amended, type, topic, farm/domestic, url, note
NEW = [
    ("CN", "Regulations on the Administration of the Entry and Exit of Foreigners", "中华人民共和国外国人入境出境管理条例", "2013", "2025",
     "regulation", "entry; stay; residence permits; detention; deportation", "", FL + "ff80818199614db0019975a126dd3125",
     "State Council. Published 21 July 2013; revised version published 7 August 2025, in force 1 October 2025."),
    ("CN", "State Council Provisions on Exit and Entry Administration", "国务院关于出境入境管理的规定", "2026", "",
     "regulation", "entry; exit", "", FL + "ff8081819fad3f6e019fd114c3ea1aa9",
     "State Council. Published 22 July 2026, in force 15 September 2026."),
    ("CN", "Regulations on Exit and Entry Border Inspection", "中华人民共和国出境入境边防检查条例", "1995", "",
     "regulation", "border control", "", FL + "ff8080816f3cbb3c016f41448b9c1f7d", "State Council, 20 July 1995."),
    ("CN", "Regulations on the Administration of Foreign Labour Service Cooperation", "对外劳务合作管理条例", "2012", "",
     "regulation", "labour migration (sending workers abroad); recruitment agencies", "", FL + "ff8080816f3cbb3c016f41103e211490",
     "State Council, 4 June 2012. Governs Chinese workers sent abroad by licensed enterprises."),
    ("CN", "Labour Law", "中华人民共和国劳动法", "1994", "2018", "statute", "labour", "", FL + "ff8080816f135f46016f20f16ee11737",
     "National People's Congress Standing Committee; version of 29 December 2018."),
    ("CN", "Labour Contract Law", "中华人民共和国劳动合同法", "2007", "2012", "statute", "labour", "", FL + "2c909fdd678bf17901678bf74d7106b3",
     "Amended 28 December 2012, in force 1 July 2013."),
    ("CN", "Implementing Regulations of the Labour Contract Law", "中华人民共和国劳动合同法实施条例", "2008", "", "regulation", "labour", "",
     FL + "ff8080816f3cbb3c016f40927caf049c", "State Council, 18 September 2008."),
    ("CN", "Employment Promotion Law", "中华人民共和国就业促进法", "2007", "2015", "statute", "labour; non-discrimination", "",
     FL + "2c909fdd678bf17901678bf7b34f07df", "Version of 24 April 2015. Art. 31 covers rural workers moving to cities for work."),
    ("CN", "Labour Dispute Mediation and Arbitration Law", "中华人民共和国劳动争议调解仲裁法", "2007", "", "statute", "labour; access to justice", "",
     FL + "2c909fdd678bf17901678bf64f28039d", "In force 1 May 2008."),
    ("CN", "Social Insurance Law", "中华人民共和国社会保险法", "2010", "2018", "statute", "social security", "",
     FL + "ff8080816f135f46016f210989b9179a", "Version of 29 December 2018. Art. 97 covers foreigners employed in China."),
    ("CN", "Regulations on Work-Related Injury Insurance", "工伤保险条例", "2003", "2010", "regulation", "social security; work injury", "",
     FL + "ff8080816f3cbb3c016f40d5bc0f0659", "State Council; revised 20 December 2010, in force 1 January 2011."),
    ("CN", "Regulations on Ensuring Payment of Wages to Rural Migrant Workers", "保障农民工工资支付条例", "2019", "", "regulation",
     "wages (internal rural migrant workers)", "farm work relevant", FL + "ff808081774c7a3d01776c41674315b2",
     "State Council, 30 December 2019, in force 1 May 2020. About internal rural migrant workers (农民工), not foreign workers."),
    ("CN", "Seafarers Regulations", "中华人民共和国船员条例", "2007", "2023", "regulation", "seafarers", "",
     FL + "ff8081818a22132f018a6e3598eb2301", "State Council; version of 20 July 2023."),
    ("CN", "Supreme People's Court Interpretation on Trafficking of Women and Children", "最高人民法院关于审理拐卖妇女儿童犯罪案件具体应用法律若干问题的解释",
     "2016", "", "decision", "trafficking", "", FL + "402881e45ffbbe41015ffbe2373b01a4",
     "Judicial interpretation; published 21 December 2016, in force 1 January 2017."),
    ("MN", "Law on Labour Force Migration (revised)", "Ажиллах хүчний шилжилт хөдөлгөөний тухай хууль (шинэчилсэн найруулга)",
     "2021", "2024", "statute", "labour migration (sending and receiving workers)", "", LI + "16390388880621",
     "Adopted 24 December 2021; replaces the 2001 law on sending labour abroad and receiving foreign workers. Amended 20 January "
     "2023 and 12 January 2024 (separate acts on legalinfo.mn)."),
    ("MN", "Government Resolution No. 113 of 2025 on the number and share of foreign workers in 2026",
     "Монгол Улсад 2026 онд хөдөлмөр эрхлэх гадаад ажилтны тоо, хувь хэмжээг тогтоох тухай", "2025", "", "regulation",
     "labour migration (quota)", "", LI + "17433464143202", "Government of Mongolia, 1 October 2025. Annual quota for 2026."),
]

R = list(csv.DictReader(open(P, encoding="utf-8")))
fields = list(R[0].keys())
up = 0
for r in R:
    if r["id"] in UPGRADE and not r["url"].startswith(UPGRADE[r["id"]][0]):
        url, extra = UPGRADE[r["id"]]
        r["url"] = url
        r["source_tier"] = r["source_tier"].replace("; link to the database front page", "")
        r["note"] = (r["note"].rstrip() + extra + f" Link to the act checked {DATE}.").strip()
        r["last_checked"] = DATE
        up += 1
have = {r["url"] for r in R} | {(r["s"], norm(r["title"])) for r in R}
add = Counter()
for s, title, orig, year, amended, typ, topic, farm, url, note in NEW:
    if url in have or (s, norm(title)) in have:
        continue
    x = dict.fromkeys(fields, "")
    x.update({"id": f"{s.lower()}-{year}-{slug(title)}"[:60].rstrip("-"), "s": s, "region": "asia", "title": title, "orig": orig,
              "year": year, "amended": amended, "type": typ, "topic": f"{topic} (added {DATE}, unverified)", "farm_domestic": farm,
              "url": url, "link": "text",
              "source_tier": "official (National Database of Laws and Regulations, flk.npc.gov.cn)" if s == "CN"
              else "official (Unified Legal Information System, legalinfo.mn)",
              "status": "Unverified", "note": f"Found in the East Asia crawl of {DATE}; the page was opened, the text not read. {note}",
              "last_checked": DATE})
    last = max(i for i, r in enumerate(R) if r["s"] == s)  # insert after the country's last row, never re-sort
    R.insert(last + 1, x); have |= {url, (s, norm(title))}; add[s] += 1
with open(P, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(R)
print("links upgraded:", up, "added:", sum(add.values()), dict(add))
