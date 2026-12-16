"""Build the 16 December 2026 Africa batch ("50 more rounds") from the hand-screened crawl lists.

Usage: python3 -I build/africa-crawl/build_2026_12_16.py

Pranoto asked on 16 December 2026 for 50 more Africa crawl rounds. The crawl ran in Pranoto's Chrome (iMac):
  rounds 1-10   AfricanLII cross-LII judgment search, 102 new terms x 3 pages (foreign national, non-citizen, exemption
                permits, refugee reception offices, influx control, repatriation of foreign employees, xenophobia ...):
                about 1,800 hits, 1,200 not yet on the site, 25 kept by hand (raw-2026-12-16/alii.tsv). The source is
                close to exhausted: most hits are land "alienation", bail and commercial cases.
  rounds 11-20  ILO NATLEX, subject "Migrant workers", EVERY results page for 48 sub-Saharan countries (the 15 December
                run read page 1 only). Paging works by loading the results URL with fetch() (which sets the APEX session
                filter) and then refreshing the region records_region_id and clicking its Next link. 447 records,
                291 not yet on the site, 143 kept (raw-2026-12-16/natlex.tsv; repealed instruments and ratification
                acts left out).
  rounds 21-30  AfricanLII lower-level rules (Statutory Instrument, Government Notice, Legal Notice, General Notice, Act),
                40 terms x 2 pages: farm and domestic worker wage instruments, immigration and refugee notices, border
                rules (raw-2026-12-16/laws.tsv).
  Juricaf loaded one search and then froze the tab again: nothing collected.
Hits were screened by hand from the title and summary line; judgments and laws are not yet read (status C, Unverified).

Output:
  data/africa/incoming/court-decisions-2026-12-16.csv
  data/africa/incoming/laws-2026-12-16.csv
"""

import csv
import os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_2026_12_04 as b  # noqa: E402  (shared helpers: namekey, branch, level, known, DEC_COLS, LAW_COLS)
import build_2026_12_04e as e  # noqa: E402  (COURTS, PORTALS, KEEP, BRANCH, party_of of the last batch)

ROOT = b.ROOT
RAW = ROOT / "data/africa/incoming/raw-2026-12-16"
# OUT_SUFFIX=b writes the second pass (rows found after the first commit) to separate files;
# rows already on the site or in the first-pass files are skipped by the usual dedupe.
SUF = os.environ.get("OUT_SUFFIX", "")
OUT_DEC = ROOT / f"data/africa/incoming/court-decisions-2026-12-16{SUF}.csv"
OUT_LAW = ROOT / f"data/africa/incoming/laws-2026-12-16{SUF}.csv"
b.OUT_DEC = OUT_DEC  # so known() skips this file
TODAY = "2026-12-16"

COURTS = dict(e.COURTS) | {
    "eaca": "Court of Appeal for Eastern Africa", "ghacc": "Circuit Court of Ghana",
    "zmhcnr": "High Court of Northern Rhodesia",
    "zacpd": "Cape Provincial Division, Supreme Court of South Africa",
    "ghadc": "District Court of Ghana", "zatpd": "Transvaal Provincial Division, Supreme Court of South Africa",
}
PORTALS = dict(e.PORTALS) | {
    "mu": ("https://africanlii.org/en/akn/", "AfricanLII", "LII (AfricanLII; secondary copy)"),
    "sl": ("https://sierralii.gov.sl/akn/", "SierraLII", "LII (SierraLII, judiciary partnership)"),
}
NATLEX_TIER = "UN-hosted (ILO NATLEX record; text or abstract hosted by the ILO, not the official gazette)"
NATLEX_TYPE = {"Guidance": "Regulation"}  # ministerial instructions and directives
# Checked by hand: two different rulings share the name+year key
KEEP = re.compile(r"^Republic v Appiah$")
norm9 = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
# Checked by hand: NATLEX records of laws already on the site under another title
SAME = {"Law No. 98-040 on the status of refugees", "Kenya Citizenship and Immigration Regulations, 2012 (revised 2018)",
        "Immigration Act, 2011"}
NUM = {"si": "SI", "gn": "GN", "ln": "LN", "genn": "General Notice"}


def decisions():
    links, keys = b.known()
    rows, skipped, ids = [], [], set()

    def add(row, link):
        cites = set(re.findall(r"\[\d{4}\] [A-Z]+[A-Za-z]* \d+", row["citation"]))
        key = b.namekey(row["name"], row["date"])
        if b._akn(link) in links or cites & links or (key in keys and not (e.KEEP.search(row["name"]) or KEEP.search(row["name"]))):
            skipped.append(row["name"]); return
        base, n = row["id"], 2
        while row["id"] in ids:
            row["id"] = f"{base}-{n}"; n += 1
        ids.add(row["id"]); keys.add(key); links.update(cites); links.add(b._akn(link))
        rows.append(row)

    for line in open(RAW / "alii.tsv", encoding="utf-8"):
        if not line.strip():
            continue
        path, title, issue = line.rstrip("\n").split("\t")
        jur, _, code, year, num = path.split("@")[0].split("/")[:5]
        date = path.split("@")[1]
        cite = re.search(r"\[\d{4}\] [A-Z]+[A-Za-z]* \d+", title).group(0)
        name = re.sub(r"\s*\[\d{4}\].*$", "", title).strip()
        name = re.sub(r"\s*\((?:[A-Z0-9][^()]*\d[^()]*)\)$", "", name).strip()  # drop "(Civil Appeal No. 68 of 1953)"
        name = re.sub(r"\s*\(Civil Case No\. 265 of 1949 \(Mombasa\)\)$", "", name)  # nested brackets
        casenos = re.findall(r"\(([^()]*\d[^()]*)\)\s*\[", title)
        citation = cite + (f"; {casenos[-1]}" if casenos else "")
        court = COURTS[code]
        base, portal, tier = PORTALS[jur.split("-")[0]]
        url = base + path
        party = e.party_of(name)
        if code == "eaca":
            # Colonial appeal court for Kenya, Uganda and Tanganyika: filed under the territory (Kenya unless named)
            cc = "TZ" if "Tanganyika" in issue + name else "UG" if "Uganda" in issue + name else "KE"
            row = dict(id=f"af-eaca-{b.slug(party)[:40].strip('-')}-{year}", court=court, tier="national",
                       forum="destination", level="appeal", country=cc, branch="administrative")
            issue += ". Colonial-era appeal court; year as listed on AfricanLII"
        else:
            cc = jur.split("-")[0].upper()
            row = dict(id=f"af-{cc.lower()}-{b.slug(party)[:40].strip('-')}-{year}", court=court, tier="national",
                       forum="origin" if b.ORIGIN.search(issue) else "destination", level=b.level(code, court),
                       country=cc, branch=b.branch(name, code, issue))
        if code in ("achpr", "afchpr", "acerwc"):
            # Regional human rights bodies: filed under the respondent state, like the other ACHPR rows on the site
            cc = {"Njoku v Egypt": "EG"}[name]
            row.update(id=f"af-{cc.lower()}-{b.slug(party)[:40].strip('-')}-{year}", tier="regional", forum="regional",
                       level="regional", country=cc)
        add(dict.fromkeys(b.DEC_COLS, "") | row | dict(
            name=name, region="africa", date=date, citation=citation, status="C", sources=url,
            official_link=url if tier.startswith("official") else "", source_tier=tier, site_status="new",
            note=f"Unverified (AI-gathered from the AfricanLII search listing on {TODAY}; judgment not yet read). "
                 f"Issue: {issue}"), url)

    site_ids = {r["id"] for r in csv.DictReader(open(ROOT / "data/court-decisions/decisions.csv", encoding="utf-8"))}
    for row in rows:
        if "c-l-" + row["id"].removeprefix("af-") in site_ids:
            row["id"] += "-" + row["citation"].split(";")[0].split()[-1]
    with open(OUT_DEC, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.DEC_COLS); w.writeheader(); w.writerows(rows)
    print("decisions", len(rows), "skipped", len(skipped), skipped)


def laws():
    out = []
    for line in open(RAW / "laws.tsv", encoding="utf-8"):
        if not line.strip():
            continue
        path, title, nature, topic, farm, note = line.rstrip("\n").split("\t")
        parts = path.split("@")[0].split("/")
        cc = parts[0].upper()
        if parts[2] in NUM:
            kind, year, no = NUM[parts[2]], parts[3], parts[4].upper()
            number, typ = f"{kind} {no} of {year}", "Regulation"
        else:
            year, no = parts[2], parts[3]
            number, typ = f"Act {no} of {year}", "Law"
        base, portal, tier = PORTALS[parts[0]]
        out.append(dict(country=cc, title=title, number=number, type=typ, topic=topic, adopted=year, farm=farm,
                        link=base + path, tier=tier, note=f"{note} Found through the {nature} listing of the "
                        f"AfricanLII search; text not yet checked."))
    for r in csv.DictReader(open(RAW / "natlex.tsv", encoding="utf-8"), delimiter="\t"):
        out.append(dict(country=r["country"], title=r["title"], title_original=r["title_original"], number=r["number"],
                        type=NATLEX_TYPE.get(r["type"], r["type"]), topic=r["topic"], adopted=r["adopted"], farm=r["farm"],
                        link=f"https://natlex.ilo.org/dyn/natlex2/r/natlex/fe/details?p3_isn={r['isn']}",
                        tier=NATLEX_TIER, note=f"{r['note']} ILO NATLEX record {r['isn']}; check the official gazette "
                        "text and whether it is still in force."))
    # Same title twice in one country (e.g. several 2026 horticulture agreements): add the instrument number
    seen = {}
    for r in out:
        seen.setdefault((r["country"], r["title"]), []).append(r)
    for group in seen.values():
        if len(group) > 1:
            for r in group:
                r["title"] += f" ({r['number']})"

    have, have9 = set(), set()
    for r in csv.DictReader(open(ROOT / "data/migration-law/national-laws.csv", encoding="utf-8")):
        have.add(r["url"].split("/eng")[0]); have.add((r["s"], b.norm(r["title"])))
        have9.add((r["s"], norm9(r["title"])))
    rows, lskip = [], []
    for r in out:
        if r["link"].split("/eng")[0] in have:
            lskip.append(r["title"]); continue
        if (r["country"], norm9(r["title"])) in have9 and r["type"] == "Regulation" and "/akn/" in r["link"]:
            r["title"] += f" ({r['number']})"  # another instrument with the same title (e.g. a second 2025 agreement)
        if (r["country"], norm9(r["title"])) in have9 or r["title"] in SAME:
            lskip.append(r["title"]); continue
        if (r["country"], b.norm(r["title"])) in have:  # norm() drops years: only principal acts are skipped this way
            if r["type"] == "Law" and not re.search(r"Amendment|\d{4}", r["title"]):
                lskip.append(r["title"]); continue
        rows.append(dict.fromkeys(b.LAW_COLS, "") | dict(
            country=r["country"], title=r["title"], title_original=r.get("title_original", ""), number=r["number"],
            type=r["type"], topic=r["topic"], adopted=r["adopted"], covers_farm_or_domestic_work=r["farm"],
            official_link=r["link"], source_tier=r["tier"], site_status="new",
            note=f"Listed on the source on {TODAY}. {r['note']}"))
    with open(OUT_LAW, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.LAW_COLS); w.writeheader(); w.writerows(rows)
    print("laws", len(rows), "skipped", len(lskip), lskip)


if __name__ == "__main__":
    decisions()
    laws()
