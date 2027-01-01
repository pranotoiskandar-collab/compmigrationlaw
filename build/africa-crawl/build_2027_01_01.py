"""Build the 1 January 2027 Africa batch: recent migration rulings from the AfricanLII cross-LII search.

Usage: python3 -I build/africa-crawl/build_2027_01_01.py

Pranoto asked on 1 January 2027 for a broader Middle East and Africa crawl (25 rounds). ILO NATLEX and the ESCWA
migration policy database now answer with a bot check (Cloudflare) in Pranoto's Chrome, so the Africa rounds used
AfricanLII, which still answers:
  rounds 1-10  AfricanLII cross-LII judgment search (/en/search/api/documents/?search=Q&nature=Judgment&ordering=-date),
               80 terms (immigration, deportation, refugees and asylum, statelessness and nationality, trafficking and
               smuggling, migrant, foreign, domestic, farm and plantation workers, recruitment, jobs abroad, Gulf
               destinations, kafala, passport confiscation, and "<nationality> national" for 20 nationalities), three
               result pages each, newest first: 1,417 distinct hits, almost all from 2025-2026 (Kenya, South Africa,
               Tanzania, Uganda, Zimbabwe, Malawi, Zambia, Lesotho, Seychelles, African Court).
               287 passed a first filter (a migration word in the title, or several specific search terms); each was
               checked by hand against the title and search snippets, and 86 kept (raw-2027-01-01/alii.tsv).
               Land, succession, tax, election and company cases that only mention a passport, a visa or a
               "prohibition" were dropped, as were duplicates published twice under an anonymised name.
  rounds 11-13 the same API for legislation (natures Act, Statutory Instrument, Government Notice, Legal Notice,
               General Notice, Regulation), 25 terms x 2 pages: 1,080 hits, 200 with a migration or labour word in the
               title, 77 kept by hand (raw-2027-01-01/alii_laws.tsv): immigration acts and regulations, refugee rules,
               trafficking acts, recruitment-abroad rules, minimum-wage and farm-wage orders, farm collective agreements.
               Rows already on the site (same link or same country and title) are skipped.
Judgments are not yet read (status C, Unverified); "(check)" in the issue marks a topic read only from the snippet.

Output:
  data/africa/incoming/court-decisions-2027-01-01.csv
  data/africa/incoming/laws-2027-01-01.csv
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_2026_12_04 as b  # noqa: E402
import build_2026_12_16 as d16  # noqa: E402
import build_2026_12_20 as a  # noqa: E402  (same readers and dedup; only the folders differ)
import build_2026_12_25 as c  # noqa: E402  (fix_regional)

a.RAW = a.ROOT / "data/africa/incoming/raw-2027-01-01"
a.OUT_DEC = b.OUT_DEC = c.a.OUT_DEC = a.ROOT / "data/africa/incoming/court-decisions-2027-01-01.csv"
a.TODAY = "2027-01-01"
# Provincial divisions of the South African High Court sit under their own AKN jurisdiction codes on LawLibrary.
for _j in ("za-ec", "za-gp", "za-wc", "za-kzn", "za-jhb", "za-fs", "za-nw"):
    d16.PORTALS.setdefault(_j, d16.PORTALS["za"])

a.OUT_LAW = a.ROOT / "data/africa/incoming/laws-2027-01-01.csv"


# Checked by hand: already on the site under another title or link
SAME = {"Immigration Regulations, 2014"}


def laws():
    """AfricanLII legislation hits (the 20 Dec reader assumes the year is the third path part; here it is not always)."""
    import csv, re
    have, have9 = set(), set()
    for r in csv.DictReader(open(a.ROOT / "data/migration-law/national-laws.csv", encoding="utf-8")):
        have.add(r["url"].split("/eng")[0].replace("https://", "").split("/akn/")[-1]); have9.add((r["s"], a.norm9(r["title"])))
    for f in (a.ROOT / "data/africa/incoming").glob("laws-*.csv"):
        if f == a.OUT_LAW:
            continue
        for r in csv.DictReader(open(f, encoding="utf-8")):
            have.add(r["official_link"].split("/eng")[0].split("/akn/")[-1]); have9.add((r["country"], a.norm9(r["title"])))
    rows, skip = [], []
    for r in a.tsv("alii_laws.tsv"):
        parts = r["path"].split("/")
        cc = parts[0].upper()
        year = next(x for x in parts[2:] if re.fullmatch(r"\d{4}", x))
        link = d16.PORTALS[parts[0]][0].replace("/judgment/", "/") + r["path"]
        key = r["path"].split("/eng")[0]
        t9 = a.norm9(re.sub(r"\s*\((?:GN \d+ of \d{4}|\d{4})\)$", "", r["title"]))
        if r["title"] in SAME or key in have or (cc, t9) in have9 or (cc, a.norm9(r["title"])) in have9:
            skip.append(r["title"]); continue
        have.add(key); have9.add((cc, a.norm9(r["title"])))
        num = (f"{d16.NUM[parts[2]]} {parts[4].upper()} of {year}" if parts[2] in d16.NUM
               else f"Act {parts[3]} of {year}")
        rows.append(dict.fromkeys(b.LAW_COLS, "") | dict(
            country=cc, title=r["title"], number=num, type=r["type"], topic=r["topic"], adopted=year,
            covers_farm_or_domestic_work=r["farm"], official_link=link, source_tier=d16.PORTALS[parts[0]][2],
            site_status="new", note=f"Listed on the source on {a.TODAY}. Found through the AfricanLII legislation "
                                    "search (consolidated copy); check the gazette text and whether it is still in force."))
    with open(a.OUT_LAW, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.LAW_COLS); w.writeheader(); w.writerows(rows)
    print("laws", len(rows), "skipped", len(skip))


def natlex_laws():
    """Rounds 14-21: full NATLEX lists (all subjects) for SY, YE, IQ, JO (Middle East) and CM, CI, GA, RW (Africa).
    Written to a second file, laws-2027-01-01b.csv, because the AfricanLII rows were merged first."""
    import csv
    out = a.ROOT / "data/africa/incoming/laws-2027-01-01b.csv"
    have, have9 = set(), set()
    for r in csv.DictReader(open(a.ROOT / "data/migration-law/national-laws.csv", encoding="utf-8")):
        have.add(r["url"]); have9.add((r["s"], a.norm9(r["title"])))
    rows, skip = [], []
    for r in a.tsv("natlex.tsv"):
        link = f"https://natlex.ilo.org/dyn/natlex2/r/natlex/fe/details?p3_isn={r['isn']}"
        if link in have or (r["country"], a.norm9(r["title"])) in have9:
            skip.append(r["title"]); continue
        have.add(link); have9.add((r["country"], a.norm9(r["title"])))
        rows.append(dict.fromkeys(b.LAW_COLS, "") | dict(
            country=r["country"], title=r["title"], title_original=r["title_original"], number=r["number"],
            type=r["type"], topic=r["topic"], adopted=r["adopted"], covers_farm_or_domestic_work=r["farm"],
            official_link=link, source_tier=d16.NATLEX_TIER, site_status="new",
            note=f"Listed on the source on {a.TODAY}. " + (r["note"] + " " if r["note"] else "") +
                 f"ILO NATLEX record {r['isn']}; check the official gazette text and whether it is still in force."))
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.LAW_COLS); w.writeheader(); w.writerows(rows)
    print("natlex laws", len(rows), "skipped", len(skip), skip)


if __name__ == "__main__":
    if "--natlex" in sys.argv:  # second step, after the AfricanLII rows were merged
        natlex_laws()
    else:
        a.decisions()
        c.fix_regional()
        laws()
