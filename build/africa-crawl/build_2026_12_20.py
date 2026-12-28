"""Build the 20 December 2026 Africa batch: Sudan first, then other African countries of origin.

Usage: python3 -I build/africa-crawl/build_2026_12_20.py

Pranoto asked on 20 December 2026 for an Africa crawl "with emphasis on Sudan", and then for the other
major African sending countries. The crawl ran in Pranoto's Chrome (macOS):
  Sudan, laws       Ministry of Justice "Sudan Laws" e-book (moj.gov.sd/sudanlaws), 364 full texts in Arabic.
                    It is a Kotobee e-book: each law is a plain page at /sudanlaws/epub/EPUB/xhtml/<file>.html,
                    and the table of contents is /sudanlaws/epub/EPUB/xhtml/contents.html. 22 labour, migration,
                    farm, nationality and refugee laws kept (raw-2026-12-20/moj_sd.tsv). These are official texts.
  Sudan, NATLEX     all 79 Sudan records (every subject); 7 kept that the Ministry e-book does not hold
                    (2021 trafficking amendment, minimum wage decision 2013, 2011 nationality amendment,
                    agreements with Qatar and Egypt).
  North Africa      NATLEX subject 17 (migrant workers) for Egypt, Morocco, Tunisia and Algeria, every page
                    (79 records): emigration, workers-abroad, diaspora institutions and foreign-worker rules kept.
  ESCWA             "Migration Policies in the Arab Region" database (migrationpolicy.unescwa.org) for Sudan,
                    Egypt, Morocco, Tunisia, Algeria, Libya, Mauritania, Somalia, Djibouti and Comoros (97 records):
                    laws not yet on the site kept here (raw-2026-12-20/escwa.tsv); policies go to the migration
                    policies database (build/migration-policies/rows_2026_12_20.py).
  AfricanLII        judgment search for Sudanese and South Sudanese nationals and refugees and for complaints
                    against Sudan (12 terms, 84 hits, 14 kept by hand: raw-2026-12-20/alii.tsv); legislation
                    search for emigration and recruitment terms (raw-2026-12-20/alii_laws.tsv).
No Sudanese court publishes its judgments online (the Sudan Law Journal and Reports is print only), so the
Sudan decisions are rulings of African human rights bodies and of courts in Kenya and Uganda.
Hits were screened by hand from the title and summary line; judgments and laws are not yet read
(status C, Unverified), except where the note quotes the text.

Output:
  data/africa/incoming/court-decisions-2026-12-20.csv
  data/africa/incoming/laws-2026-12-20.csv
"""

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_2026_12_04 as b  # noqa: E402  (shared helpers: namekey, known, DEC_COLS, LAW_COLS, norm)
import build_2026_12_04e as e  # noqa: E402  (party_of)
import build_2026_12_16 as d16  # noqa: E402  (COURTS, PORTALS, NATLEX_TIER)

ROOT = b.ROOT
RAW = ROOT / "data/africa/incoming/raw-2026-12-20"
OUT_DEC = ROOT / "data/africa/incoming/court-decisions-2026-12-20.csv"
OUT_LAW = ROOT / "data/africa/incoming/laws-2026-12-20.csv"
b.OUT_DEC = OUT_DEC  # so known() skips this file
TODAY = "2026-12-20"

MOJ = "https://moj.gov.sd/sudanlaws/epub/EPUB/xhtml/"
MOJ_TIER = "official (Ministry of Justice of Sudan, 'Sudan Laws' collection)"
ESCWA = "https://migrationpolicy.unescwa.org"
ESCWA_TIER = "UN-hosted (UN ESCWA Migration Policies in the Arab Region database; not the official gazette)"
REGIONAL_PORTAL = ("https://africanlii.org/en/akn/", "AfricanLII", "LII (AfricanLII; secondary copy)")
COURTS = dict(d16.COURTS) | {"ughcld": "High Court of Uganda, Land Division"}
norm9 = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())


def tsv(name):
    return list(csv.DictReader(open(RAW / name, encoding="utf-8"), delimiter="\t"))


def decisions():
    links, keys = b.known()
    rows, skipped, ids = [], [], set()
    for r in tsv("alii.tsv"):
        path, title = r["path"], r["title"]
        jur, _, code, year = path.split("@")[0].split("/")[:4]
        date = path.split("@")[1]
        cite = re.search(r"\[\d{4}\] [A-Z]+[A-Za-z]* \d+", title).group(0)
        casenos = re.findall(r"\(([^()]*\d[^()]*)\)\s*\[", title)
        name = re.sub(r"\s*\((?:[A-Z][^()]*\d[^()]*)\)\s*\[.*$|\s*\[\d{4}\].*$", "", title).strip()
        citation = cite + (f"; {casenos[-1]}" if casenos else "")
        base, portal, tier = REGIONAL_PORTAL if jur == "aa-au" else d16.PORTALS[jur]
        url = base + path
        cc = r["country"]
        regional = jur == "aa-au"
        party = e.party_of(name)
        row = dict.fromkeys(b.DEC_COLS, "") | dict(
            id=f"af-{cc.lower()}-{b.slug(party)[:40].strip('-')}-{year}", name=name, court=COURTS[code],
            tier="regional" if regional else "national", forum=r["forum"],
            level="regional" if regional else b.level(code, COURTS[code]), country=cc, region="africa",
            date=date, citation=citation,
            branch="constitutional" if regional else b.branch(name, code, r["issue"]), status="C",
            sources=url, official_link=url if tier.startswith("official") else "", source_tier=tier,
            site_status="new",
            note=f"Unverified (AI-gathered from the AfricanLII search listing on {TODAY}; judgment not yet read). "
                 f"Issue: {r['issue']}")
        key = b.namekey(name, date)
        if b._akn(url) in links or cite in links or key in keys:
            skipped.append(name); continue
        base_id, n = row["id"], 2
        while row["id"] in ids:
            row["id"] = f"{base_id}-{n}"; n += 1
        ids.add(row["id"]); keys.add(key); links.add(cite); links.add(b._akn(url))
        rows.append(row)
    site_ids = {r["id"] for r in csv.DictReader(open(ROOT / "data/court-decisions/decisions.csv", encoding="utf-8"))}
    for row in rows:
        if "c-l-" + row["id"].removeprefix("af-") in site_ids:
            row["id"] += "-" + row["citation"].split(";")[0].split()[-1]
    with open(OUT_DEC, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.DEC_COLS); w.writeheader(); w.writerows(rows)
    print("decisions", len(rows), "skipped", len(skipped), skipped)


def laws():
    out = []
    for r in tsv("moj_sd.tsv"):
        out.append(dict(country="SD", title=r["title"], title_original=r["title_original"],
                        number=f"Act of {r['year']}", type=r["type"], topic=r["topic"], adopted=r["adopted"],
                        farm=r["farm"], link=MOJ + r["file"] + ".html", tier=MOJ_TIER,
                        note=f"{r['note']} Arabic text read on the Ministry of Justice site (title, contents and "
                             "the parts quoted here); check amendments after 2015, where the collection ends."))
    for r in tsv("natlex.tsv"):
        out.append(dict(country=r["country"], title=r["title"], title_original=r["title_original"],
                        number=r["number"], type=r["type"], topic=r["topic"], adopted=r["adopted"], farm=r["farm"],
                        link=f"https://natlex.ilo.org/dyn/natlex2/r/natlex/fe/details?p3_isn={r['isn']}",
                        tier=d16.NATLEX_TIER, note=(r["note"] + " " if r["note"] else "") +
                        f"ILO NATLEX record {r['isn']}; check the official gazette text and whether it is still in force."))
    for r in tsv("escwa.tsv"):
        out.append(dict(country=r["country"], title=r["title"], title_original="", number=r["number"],
                        type=r["type"], topic=r["topic"], adopted=r["adopted"], farm=r["farm"],
                        link=ESCWA + r["path"], tier=ESCWA_TIER,
                        note=(r["note"] + " " if r["note"] else "") + "Listed in the ESCWA database; find the official "
                             "gazette text."))
    for r in tsv("alii_laws.tsv"):
        cc = r["path"].split("/")[0]
        base = d16.PORTALS[cc][0].replace("/judgment/", "/")
        out.append(dict(country=cc.upper(), title=r["title"], title_original="", number=r["number"], type=r["type"],
                        topic=r["topic"], adopted=r["path"].split("/")[2], farm=r["farm"], link=base + r["path"],
                        tier=d16.PORTALS[cc][2],
                        note=(r["note"] + " " if r["note"] else "") + "Found through the AfricanLII legislation search; "
                             "text not yet checked."))

    have, have9 = set(), set()
    for r in csv.DictReader(open(ROOT / "data/migration-law/national-laws.csv", encoding="utf-8")):
        have.add(r["url"].split("/eng")[0]); have9.add((r["s"], norm9(r["title"])))
    for f in (ROOT / "data/africa/incoming").glob("laws-*.csv"):
        if f == OUT_LAW:
            continue
        for r in csv.DictReader(open(f, encoding="utf-8")):
            have.add(r["official_link"].split("/eng")[0]); have9.add((r["country"], norm9(r["title"])))
    rows, lskip = [], []
    for r in out:
        if r["link"].split("/eng")[0] in have or (r["country"], norm9(r["title"])) in have9:
            lskip.append(r["title"]); continue
        have.add(r["link"].split("/eng")[0]); have9.add((r["country"], norm9(r["title"])))
        rows.append(dict.fromkeys(b.LAW_COLS, "") | dict(
            country=r["country"], title=r["title"], title_original=r["title_original"], number=r["number"],
            type=r["type"], topic=r["topic"], adopted=r["adopted"], covers_farm_or_domestic_work=r["farm"],
            official_link=r["link"], source_tier=r["tier"], site_status="new",
            note=f"Listed on the source on {TODAY}. {r['note']}"))
    with open(OUT_LAW, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.LAW_COLS); w.writeheader(); w.writerows(rows)
    print("laws", len(rows), "skipped", len(lskip), lskip)


if __name__ == "__main__":
    decisions()
    laws()
