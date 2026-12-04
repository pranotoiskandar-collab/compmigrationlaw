"""Build the incoming CSVs for the Pacific crawl of 4 December 2026.

Run:  python3 -I build/pacific-crawl/build_2026_12_04.py
Inputs (raw lists from the crawl, in build/pacific-crawl/raw-2026-12-04/):
  paclii_cases_raw.tsv  cases found in the PacLII year lists by title (country, court code, citation, name, date, path, topic)
  paclii_laws_raw.tsv   acts and regulations 2015-2026 from the PacLII sessional indexes
  nz_era_raw.tsv        New Zealand Employment Relations Authority determinations found by keyword
Outputs:
  data/pacific/incoming/court-decisions-2026-12-04.csv
  data/pacific/incoming/laws-2026-12-04.csv

How the rows were found (cloud network blocked; all browsing in the built-in browser on Pranoto's Mac):
- PacLII full-text search (sinosrch.cgi on pacliirms.paclii.org and worldlii.org) shows a bot check, so it was not used.
  Instead every year list of the superior courts of 13 Pacific Island states, 1995-2026, was read (about 400 pages)
  and cases were picked by title (a party such as the Director of Immigration, or words such as deportation,
  refugee, work permit, trafficking). Cases whose title does not show the subject (for example "State v X" for a
  trafficking trial) are missed; a person with search access should run the full-text queries (follow-up doc).
- NZ Employment Relations Authority: keyword search of determinations.era.govt.nz for "migrant exploitation",
  "migrant worker(s)" and "RSE scheme". The PDF texts were not opened.
- Laws: PacLII year indexes (num_act and sub_leg, 2015-2026); legislation.govt.nz title search; Federal Register of
  Legislation title search for "Labour Mobility".
"""
import csv, pathlib, re
from datetime import datetime

ROOT = pathlib.Path(__file__).resolve().parents[2]
RAW = ROOT / "build/pacific-crawl/raw-2026-12-04"
OUT = ROOT / "data/pacific/incoming"
TODAY = "2026-12-04"
PACLII = "https://www.paclii.org"
PAC_TIER = "PacLII (University of the South Pacific legal information institute; publishes court and parliament texts; not a government site)"
ERA_TIER = "official (Employment Relations Authority of New Zealand, determinations database)"
FRL = "official (Federal Register of Legislation)"
NZL = "official (New Zealand Legislation)"

LAW_COLS = ["country", "regional_body", "title", "title_original", "number", "type", "topic", "adopted",
            "in_force", "amended", "covers_farm_or_domestic_work", "official_link", "source_tier",
            "site_status", "checked_on", "note"]
DEC_COLS = ["country", "court", "date", "case_no", "name", "sector", "situations", "topic_first_read",
            "official_link", "source_tier", "status", "site_status", "checked_on", "note", "coding_tag"]

COURTS = {
    "PGSC": "Supreme Court of Papua New Guinea", "PGNC": "National Court of Papua New Guinea",
    "FJSC": "Supreme Court of Fiji", "FJCA": "Court of Appeal of Fiji", "FJHC": "High Court of Fiji",
    "FJMC": "Magistrates Court of Fiji", "FJET": "Employment Relations Tribunal of Fiji",
    "FJCitAT": "Citizenship Appeals Tribunal of Fiji", "FJAT": "Arbitration Tribunal of Fiji",
    "SBCA": "Court of Appeal of Solomon Islands", "SBHC": "High Court of Solomon Islands",
    "SBMC": "Magistrates Court of Solomon Islands",
    "VUCA": "Court of Appeal of Vanuatu", "VUSC": "Supreme Court of Vanuatu", "VUMC": "Magistrates Court of Vanuatu",
    "WSCA": "Court of Appeal of Samoa", "WSSC": "Supreme Court of Samoa", "WSDC": "District Court of Samoa",
    "TOCA": "Court of Appeal of Tonga", "TOSC": "Supreme Court of Tonga", "TOMC": "Magistrates Court of Tonga",
    "KICA": "Court of Appeal of Kiribati", "KIHC": "High Court of Kiribati", "KIMC": "Magistrates Court of Kiribati",
    "TVCA": "Court of Appeal of Tuvalu", "TVHC": "High Court of Tuvalu",
    "CKCA": "Court of Appeal of the Cook Islands", "CKHC": "High Court of the Cook Islands",
    "NUHC": "High Court of Niue", "PWSC": "Supreme Court of Palau",
    "MHSC": "Supreme Court of the Marshall Islands", "MHHC": "High Court of the Marshall Islands",
    "FMSC": "Supreme Court of the Federated States of Micronesia",
    # full-text search round (afternoon of 4 Dec 2026)
    "NRSC": "Supreme Court of Nauru", "NRCA": "Court of Appeal of Nauru", "NRDC": "District Court of Nauru",
    "NRHCA": "High Court of Australia (appeal from Nauru)", "PGDC": "District Court of Papua New Guinea",
    "TVSMC": "Senior Magistrate's Court of Tuvalu", "CK-UKPC": "Privy Council (appeal from the Cook Islands)",
    "ASLawRp": "High Court of American Samoa (American Samoa Reports)",
}


def law(c, title, number, typ, topic, adopted, link, tier, checked="", note="", farm="", in_force="", amended=""):
    return dict(country=c, regional_body="", title=title, title_original="", number=number, type=typ, topic=topic,
                adopted=adopted, in_force=in_force, amended=amended, covers_farm_or_domestic_work=farm,
                official_link=link, source_tier=tier, site_status="new", checked_on=checked, note=note)


IDX = "Title and year from the PacLII sessional index (4 Dec 2026); text not opened in this crawl. Check commencement date."
laws = []
for r in csv.DictReader(open(RAW / "paclii_laws_raw.tsv", encoding="utf-8"), delimiter="\t"):
    typ = "Regulation" if r["db"] == "sub_leg" else "Law"
    note = IDX + (" " + r["note"] if r["note"] else "")
    laws.append(law(r["country"], r["title"], "", typ, r["topic"], r["year"],
                    f"{PACLII}/{r['country'].lower()}/legis/{r['db']}/{r['code']}", PAC_TIER, "", note))

# Australia: PALM scheme instruments (Federal Register of Legislation, title search "Labour Mobility", 4 Dec 2026)
AU_NOTE = "Found by title search on the Federal Register of Legislation (4 Dec 2026); making date from the Register. "
for fid, title, made, typ, topic, extra in [
    ("F2022L00270", "Migration Amendment (Pacific Australia Labour Mobility) Regulations 2022", "2022-03-03", "Regulation",
     "visas; PALM scheme", "Amending regulations, now spent (status 'Repealed' on the Register after commencement)."),
    ("F2024L00333", "Migration Amendment (Pacific Australia Labour Mobility Scheme) Regulations 2024", "2024-03-14", "Regulation",
     "visas; PALM scheme; family accompaniment", "Amending regulations, now spent (status 'Repealed' on the Register after commencement)."),
    ("C2022A00074", "Income Tax Amendment (Labour Mobility Program) Act 2022", "2022-12-05", "Law",
     "tax; PALM and Seasonal Worker Programme workers", "In force."),
    ("F2020L01474", "Taxation Administration (Remedial Power – Seasonal Labour Mobility Program) Determination 2020", "2020-11-19", "Regulation",
     "tax; seasonal workers", "Repealed."),
    ("F2024L00323", "A New Tax System (Family Assistance) (Pacific Australia Labour Mobility Scheme—Family Tax Benefit) Determination 2024", "2024-03-13", "Regulation",
     "social security; PALM family accompaniment", "In force."),
    ("F2024L00440", "Family Assistance (Pacific Australia Labour Mobility Scheme—Child Care Subsidy) Determination 2024", "2024-04-10", "Regulation",
     "social security; PALM family accompaniment", "In force."),
    ("F2024L00320", "Social Security (Dependants–Concession Cards) Amendment (Visa Holders Connected with the Pacific Australia Labour Mobility Scheme) Declaration 2024", "2024-03-13", "Regulation",
     "social security; PALM family accompaniment", "Amending instrument, now spent."),
    ("F2024N00334", "Health Insurance (Eligible persons – Participants in the family accompaniment pilot under the Pacific Australia Labour Mobility (PALM) scheme) Order 2024", "2024-04-16", "Regulation",
     "health; PALM family accompaniment", "Notifiable instrument, in force."),
]:
    laws.append(law("AU", title, fid, typ, topic, made, f"https://www.legislation.gov.au/{fid}/asmade/details", FRL,
                    TODAY, AU_NOTE + extra, farm="yes"))

NZ_NOTE = "Opened on legislation.govt.nz (4 Dec 2026). "
laws += [
    law("NZ", "Immigration (Fiscal Sustainability and System Integrity) Amendment Act 2025", "2025 No 75", "Law (amending law)",
        "mobility; employer compliance; exploitation offence; detention", "2025-11-27",
        "https://www.legislation.govt.nz/act/public/2025/75/en/latest/", NZL, TODAY,
        NZ_NOTE + "Assent 27 Nov 2025; in force 28 Nov 2025 with exceptions. New s 351A: offence of exploiting victims by "
        "charging a premium for employment; amends powers to enter employers' premises to check employees (s 277A), "
        "visa conditions (ss 52-53), detention and release on conditions (ss 316-324K) and the immigration levy.",
        in_force="2025-11-28"),
    law("NZ", "Immigration (Mass Arrivals) Amendment Act 2024", "2024 No 17", "Law (amending law)",
        "mobility; detention; asylum seekers", "2024", "https://www.legislation.govt.nz/act/public/2024/17/en/latest/", NZL, TODAY,
        NZ_NOTE + "Changes mass-arrival warrants of commitment, detention without warrant up to 96 hours and approval of "
        "detention premises (ss 313, 317A-317C, 324A, 330)."),
    law("NZ", "Regulatory Systems (Immigration and Workforce) Amendment Act 2025", "2025 No 10", "Law (amending law)",
        "labor; employment agreements", "2025", "https://www.legislation.govt.nz/act/public/2025/10/en/latest/", NZL, TODAY,
        NZ_NOTE + "Omnibus Act; amends Employment Relations Act ss 64-65 (keeping and content of individual employment "
        "agreements). Check the immigration parts before publishing."),
]
laws[-1]["site_status"] = "to check"  # omnibus Act: publish only once its migration content is confirmed

# ---------- decisions ----------
decs = []
for r in csv.DictReader(open(RAW / "paclii_cases_raw.tsv", encoding="utf-8"), delimiter="\t"):
    court = COURTS[r["court"]]
    decs.append(dict(country=r["country"], court=court, date=r["date"], case_no=r["cite"], name=r["name"],
                     sector=r.get("sector", ""), situations=r["situations"], topic_first_read=r["topic"],
                     official_link=PACLII + r["path"], source_tier=PAC_TIER, status="Unverified", site_status=r["site_status"],
                     checked_on=r.get("checked_on", ""),
                     note="Unverified (AI-gathered). Found by title in the PacLII year list (4 Dec 2026). "
                          + ("Opened briefly on 4 Dec 2026 to confirm the subject; not read in full." if r.get("checked_on")
                             else "Judgment not opened; topic inferred from the title and parties.")))

# Full-text search hits (PacLII sinosrch from Pranoto's Chrome, afternoon of 4 Dec 2026). Each judgment's text was
# fetched and scanned for migration terms; the topic is a first read from the passage around the first hit.
TAG_SECTOR = {"REF": "asylum seekers and refugees"}
TAG_SITS = {"WP": "residence", "EMP": "dismissed", "OFF": "arrest", "DEP": "residence;arrest", "DET": "arrest;residence",
            "REF": "residence", "TRAF": "forced", "IMM": "arrest", "CIT": "residence", "SOC": "welfare", "RES": "residence"}
TITLE = re.compile(r"^(?P<name>.+?) (?P<cite>\[\d{4}\] [A-Za-z\-]+ \d+.*) \((?P<date>\d{1,2} \w+ \d{4})\)$")
for r in csv.DictReader(open(RAW / "paclii_fulltext_raw.tsv", encoding="utf-8"), delimiter="\t"):
    m = TITLE.match(r["title"])
    cc, rest = r["path"].lstrip("/").split("~")
    code = rest.split("/")[0]
    path = "/" + cc + "/cases/" + rest + ".html"
    topic = r["topic"] or ("Appeal against the refusal of refugee status or complementary protection in Nauru "
                           "(regional processing caseload); judgment not read.")
    decs.append(dict(country=cc.upper(), court=COURTS[code], date=datetime.strptime(m["date"], "%d %B %Y").strftime("%Y-%m-%d"),
                     case_no=m["cite"].replace("Appael", "Appeal"), name=m["name"], sector=TAG_SECTOR.get(r["tag"], ""),
                     situations=TAG_SITS[r["tag"]], topic_first_read=topic, official_link=PACLII + path,
                     source_tier=PAC_TIER, status="Unverified", site_status="new", checked_on="", coding_tag=r["tag"],
                     note="Unverified (AI-gathered). Found by PacLII full-text search (4 Dec 2026); the judgment text was "
                          "scanned for migration terms, not read in full."))

AGRI = re.compile(r"horticult|\bhort\b|orchard|berry|vine|vineyard|silvicult|farm|agricultur", re.I)
for r in csv.DictReader(open(RAW / "nz_era_raw.tsv", encoding="utf-8"), delimiter="\t"):
    date = datetime.strptime(r["date"], "%d %B %Y").strftime("%Y-%m-%d")
    q = r["query"]
    inspector = "labour inspector" in r["name"].lower()
    publish = inspector or "migrant exploitation" in q or "RSE" in q or bool(AGRI.search(r["name"]))
    topic = ("Labour Inspector proceeding (employment standards: arrears, penalties) " if inspector else "Employment claim ")
    topic += f"listed by the Authority's keyword search for \"{q.split(';')[0]}\"; determination not read."
    decs.append(dict(country="NZ", court=f"Employment Relations Authority of New Zealand ({r['office']})", date=date,
                     case_no=r["cite"], name=r["name"], sector="agriculture" if AGRI.search(r["name"]) else "",
                     situations="wages" if inspector else "", topic_first_read=topic,
                     official_link=f"https://determinations.era.govt.nz/determination/view/{r['view']}",
                     source_tier=ERA_TIER, status="Unverified", site_status="new" if publish else "to screen",
                     checked_on="",
                     note="Unverified (AI-gathered). Keywords matched: " + q + ". PDF linked from the official page."
                          + ("" if publish else " Not published: the keyword hit alone does not show a migrant-worker issue; read first.")))

with open(OUT / "laws-2026-12-04.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, LAW_COLS); w.writeheader(); w.writerows(laws)
with open(OUT / "court-decisions-2026-12-04.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, DEC_COLS); w.writeheader(); w.writerows(decs)
print("laws", len(laws), "decisions", len(decs))
