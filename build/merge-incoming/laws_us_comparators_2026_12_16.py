"""Add a few key US federal laws and rules to data/migration-law/national-laws.csv as BACKGROUND COMPARATORS.

oto, 16 Dec 2026: the United States is not a focus country ("America, not US"); its laws are added
"just for the background comparators". Region "comparator" keeps them apart on the page and in counts by region.
Every row was opened on its official source (uscode.house.gov, eCFR API) on 2026-12-16; checks are in the note.
Safe to rerun: rows whose id already exists are skipped.
"""
import csv, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PATH = os.path.join(ROOT, "data/migration-law/national-laws.csv")
DATE = "2026-12-16"
CMP = "Background comparator only: the United States is not a focus country of IMR. "
USC = "official text (US Code, Office of the Law Revision Counsel, uscode.house.gov)"
CFR = "official text (Electronic Code of Federal Regulations, ecfr.gov)"

ROWS = [
 ("us-1952-ina-218-admission-of-temporary-h-2a-workers", "Immigration and Nationality Act, section 218: Admission of temporary H-2A workers (8 U.S.C. 1188)",
  "8 U.S.C. 1188", "1986", "statute", "work permits; foreign workers; labor", "farm", "https://uscode.house.gov/us/usc/t8/s1188/", USC,
  "Section added by the Immigration Reform and Control Act of 1986. Labour certification for temporary farm workers: no qualified US workers available and no adverse effect on US wages and conditions. Title and farm terms (\"agricultural labor\") read on the official page on 2026-12-16."),
 ("us-1952-ina-214-admission-of-nonimmigrants", "Immigration and Nationality Act, section 214: Admission of nonimmigrants (8 U.S.C. 1184)",
  "8 U.S.C. 1184", "1952", "statute", "mobility; work permits; foreign workers", "", "https://uscode.house.gov/us/usc/t8/s1184/", USC,
  "Rules for temporary workers (H-1B, H-2B caps and conditions). Title read on the official page on 2026-12-16."),
 ("us-1986-ina-274a-unlawful-employment-of-aliens", "Immigration and Nationality Act, section 274A: Unlawful employment of aliens (8 U.S.C. 1324a)",
  "8 U.S.C. 1324a", "1986", "statute", "labor; foreign workers; inspection", "farm", "https://uscode.house.gov/us/usc/t8/s1324a/", USC,
  "Employer sanctions and work-authorisation checks, added by the Immigration Reform and Control Act of 1986; names agricultural associations, employers and farm labor contractors. Read on the official page on 2026-12-16."),
 ("us-1983-migrant-and-seasonal-agricultural-worker-protection-act", "Migrant and Seasonal Agricultural Worker Protection Act (29 U.S.C. 1801 and following)",
  "Pub. L. 97-470; 29 U.S.C. 1801", "1983", "statute", "labor; recruitment; wages; registration", "farm", "https://uscode.house.gov/us/usc/t29/s1801/", USC,
  "Registration of farm labor contractors; disclosure, wage, housing and transport protections for migrant and seasonal farm workers. Statement of purpose read on the official page on 2026-12-16."),
 ("us-1938-flsa-13-exemptions-agriculture-domestic", "Fair Labor Standards Act, section 13: Exemptions (29 U.S.C. 213)",
  "29 U.S.C. 213", "1938", "statute", "labor; wages", "farm; domestic", "https://uscode.house.gov/us/usc/t29/s213/", USC,
  "Exempts many farm workers from minimum wage (small farms) and from overtime, and live-in domestic workers from overtime. Agriculture exemption text read on the official page on 2026-12-16."),
 ("us-1935-nlra-2-definitions-excluding-farm-domestic", "National Labor Relations Act, section 2: Definitions (29 U.S.C. 152)",
  "29 U.S.C. 152", "1935", "statute", "labor", "farm; domestic", "https://uscode.house.gov/us/usc/t29/s152/", USC,
  "The definition of \"employee\" leaves out agricultural laborers and domestic workers, so they have no federal right to organise or bargain. Text read on the official page on 2026-12-16."),
 ("us-2000-forced-labor-18-usc-1589", "Forced labor (18 U.S.C. 1589)",
  "18 U.S.C. 1589", "2000", "statute", "trafficking", "", "https://uscode.house.gov/us/usc/t18/s1589/", USC,
  "Crime added by the Trafficking Victims Protection Act of 2000. Title read on the official page on 2026-12-16."),
 ("us-2000-trafficking-victims-protection-act-definitions", "Trafficking Victims Protection Act: Definitions (22 U.S.C. 7102)",
  "Pub. L. 106-386; 22 U.S.C. 7102", "2000", "statute", "trafficking; protection", "", "https://uscode.house.gov/us/usc/t22/s7102/", USC,
  "Defines severe forms of trafficking, including labour trafficking. Title read on the official page on 2026-12-16."),
 ("us-cfr-20-655-b-h-2a-labor-certification", "Labor certification process for temporary agricultural employment (H-2A workers): 20 CFR part 655, subpart B",
  "20 CFR 655 subpart B", "", "regulation", "work permits; recruitment; wages; foreign workers", "farm", "https://www.ecfr.gov/current/title-20/chapter-V/part-655/subpart-B", CFR,
  "Employer duties for H-2A jobs: wage rates, housing, transport, the three-fourths guarantee. Heading checked with the eCFR API (current to 2026-12-14) on 2026-12-16. Year left blank: the subpart is amended often."),
 ("us-cfr-20-655-a-h-2b-labor-certification", "Labor certification process for temporary non-agricultural employment (H-2B workers): 20 CFR part 655, subpart A",
  "20 CFR 655 subpart A", "", "regulation", "work permits; recruitment; wages; foreign workers", "", "https://www.ecfr.gov/current/title-20/chapter-V/part-655/subpart-A", CFR,
  "Heading checked with the eCFR API (current to 2026-12-14) on 2026-12-16."),
 ("us-cfr-29-500-migrant-and-seasonal-agricultural-worker-protection", "Migrant and Seasonal Agricultural Worker Protection: 29 CFR part 500",
  "29 CFR 500", "", "regulation", "labor; recruitment; registration", "farm", "https://www.ecfr.gov/current/title-29/subtitle-B/chapter-V/subchapter-B/part-500", CFR,
  "Rules carrying out the Migrant and Seasonal Agricultural Worker Protection Act. Heading checked with the eCFR API on 2026-12-16."),
 ("us-cfr-29-501-enforcement-h-2a-contractual-obligations", "Enforcement of contractual obligations for temporary agricultural workers (H-2A): 29 CFR part 501",
  "29 CFR 501", "", "regulation", "labor; inspection; foreign workers", "farm", "https://www.ecfr.gov/current/title-29/subtitle-B/chapter-V/subchapter-B/part-501", CFR,
  "Wage and Hour Division enforcement of H-2A job terms. Heading checked with the eCFR API on 2026-12-16."),
 ("us-cfr-29-552-flsa-domestic-service", "Application of the Fair Labor Standards Act to domestic service: 29 CFR part 552",
  "29 CFR 552", "", "regulation", "labor; wages; domestic work", "domestic", "https://www.ecfr.gov/current/title-29/subtitle-B/chapter-V/subchapter-B/part-552", CFR,
  "Heading checked with the eCFR API on 2026-12-16."),
]

with open(PATH, encoding="utf-8", newline="") as f:
    rd = csv.DictReader(f); cols = rd.fieldnames; rows = list(rd)
have = {r["id"] for r in rows}
add = 0
for (i, title, no, year, typ, topic, fd, url, tier, note) in ROWS:
    if i in have:
        continue
    rows.append({"id": i, "s": "US", "region": "comparator", "title": title, "orig": "", "no": no, "year": year, "amended": "",
                 "type": typ, "topic": topic, "farm_domestic": fd, "url": url, "link": "text", "source_tier": tier,
                 "status": "Unverified", "note": CMP + note, "last_checked": DATE})
    add += 1
with open(PATH, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)
print(f"added {add} US comparator rows; national laws now {len(rows)}")
