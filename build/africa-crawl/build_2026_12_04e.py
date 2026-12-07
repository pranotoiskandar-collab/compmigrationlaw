"""Build the fourth 4 December 2026 Africa batch ("ten more rounds") from the hand-screened crawl lists.

Usage: python3 -I build/africa-crawl/build_2026_12_04d.py

Pranoto asked late on 4 December 2026 for ten more rounds. Same method as the third batch (build_2026_12_04c.py):
AfricanLII cross-LII search API in Pranoto's Chrome, new terms only.
  rounds 1-9  40 terms x up to 3 pages (work permit, residence permit, special pass, deportation order, refugee camp,
              refoulement, UNHCR, Somali/Ethiopian/Burundian/Congolese/Rwandan/Malawian/Mozambican nationals, dual
              citizenship, deprivation of citizenship, trafficking in persons, forced labour, house help, Qatar, Oman,
              Lebanon, work visa, illegal entry ...): 961 hits, 676 not matched to the site, 144 kept by hand
              (raw-2026-12-04e/alii.tsv). Generic labour, land, family and commercial hits were dropped.
  round 10    legislation search, 20 terms (205 hits): 19 acts and regulations not yet listed (laws.tsv).
The site's known set was read from the published decisions.csv/sources.csv; name+year dedupe below catches the rest.

Third batch docstring follows, kept for the method.

Second batch (build_2026_12_04b.py):

Pranoto asked on 4 December 2026 for five more crawl rounds. The cloud proxy still blocks the African portals, so the
crawl ran in Pranoto's Chrome through the Laws.Africa search APIs:
  round 1  Juricaf (francophone supreme courts): still blocked after the earlier run, nothing collected;
  round 2  South Africa on LawLibrary: 24 search terms, 399 hits, 57 kept (raw-2026-12-04b/za.tsv);
  round 3  AfricanLII cross-LII search (it also returns Kenya, Uganda, Tanzania, Namibia, Malawi and the regional
           bodies) for 15 migration terms: 332 hits, 64 kept (alii.tsv);
  round 4  laws from the LII legislation search (14 terms, 192 acts): 23 not yet on the site (laws.tsv);
  round 5  GhaLII (12 terms, 173 hits): 12 kept, mostly regional decisions hosted there (end of alii.tsv).
Hits were screened by hand from the title and summary line; judgments are not yet read (status C, Unverified).

Output:
  data/africa/incoming/court-decisions-2026-12-04b.csv
  data/africa/incoming/laws-2026-12-04b.csv
Rows already on the site or in an earlier incoming file (same document link, citation, or name and year) are skipped.
"""
import csv, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_2026_12_04 as b  # noqa: E402  (shared helpers: COURTS, namekey, branch, level, known)

ROOT = b.ROOT
RAW = ROOT / "data/africa/incoming/raw-2026-12-04e"
OUT_DEC = ROOT / "data/africa/incoming/court-decisions-2026-12-04e.csv"
OUT_LAW = ROOT / "data/africa/incoming/laws-2026-12-04e.csv"
b.OUT_DEC = OUT_DEC  # so known() skips this file, not the first batch
TODAY = "2026-12-04"

COURTS = dict(b.COURTS) | {
    "zacc": "Constitutional Court of South Africa", "zasca": "Supreme Court of Appeal of South Africa",
    "zalac": "Labour Appeal Court of South Africa", "zalcjhb": "Labour Court of South Africa, Johannesburg",
    "zalcct": "Labour Court of South Africa, Cape Town", "zalcd": "Labour Court of South Africa, Durban",
    "zagpphc": "High Court of South Africa, Gauteng Division, Pretoria",
    "zagpjhc": "High Court of South Africa, Gauteng Local Division, Johannesburg",
    "zakzdhc": "High Court of South Africa, KwaZulu-Natal Local Division, Durban",
    "zafshc": "High Court of South Africa, Free State Division, Bloemfontein",
    "zawchc": "High Court of South Africa, Western Cape Division, Cape Town",
    "zaecmhc": "High Court of South Africa, Eastern Cape Division, Mthatha",
    "zaecghc": "High Court of South Africa, Eastern Cape Division, Makhanda",
    "zaecpehc": "High Court of South Africa, Eastern Cape Division, Gqeberha",
    "zaecellc": "High Court of South Africa, East London Circuit Local Division",
    "zanwhc": "High Court of South Africa, North West Division, Mahikeng",
    "nahcnld": "High Court of Namibia, Northern Local Division", "tzhcld": "High Court of Tanzania (Labour Division)",
    "ghahc": "High Court of Ghana", "ghasc": "Supreme Court of Ghana", "ghaca": "Court of Appeal of Ghana",
    "achpr": "African Commission on Human and Peoples' Rights", "afchpr": "African Court on Human and Peoples' Rights",
    "ecowascj": "ECOWAS Community Court of Justice", "eacj": "East African Court of Justice",
    "acerwc": "African Committee of Experts on the Rights and Welfare of the Child",
    "keelc": "Environment and Land Court of Kenya",
    "kemc": "Magistrates' Court of Kenya", "scc": "Small Claims Court of Kenya",
    "mwirc": "Industrial Relations Court of Malawi", "scsc": "Supreme Court of Seychelles",
    "scca": "Court of Appeal of Seychelles", "zatpd": "Transvaal Provincial Division, Supreme Court of South Africa",
    "nalcmd": "Labour Court of Namibia, Main Division", "ugcc": "Constitutional Court of Uganda",
}
REGIONAL = {"achpr", "afchpr", "ecowascj", "eacj", "acerwc"}
# Respondent state of each regional decision kept (the site files regional rows under that country)
REG_CC = {"Senegal": "SN", "Lesotho": "LS", "Uganda": "UG", "Tanzania": "TZ", "Cote D'Ivoire": "CI", "Cameroon": "CM",
          "Mozambique": "MZ", "Ghana": "GH", "Sudan": "SD"}
PORTALS = {
    "za": ("https://lawlibrary.org.za/akn/", "LawLibrary", "LII (LawLibrary, Laws.Africa; not the court's own site)"),
    "ke": ("https://new.kenyalaw.org/akn/", "Kenya Law", "official (Kenya Law, National Council for Law Reporting)"),
    "ug": ("https://ulii.org/en/akn/", "ULII", "official (ULII, Law Development Centre with the Judiciary)"),
    "tz": ("https://tanzlii.org/en/akn/", "TanzLII", "LII (TanzLII, Judiciary of Tanzania partnership)"),
    "na": ("https://namiblii.org/en/akn/", "NamibLII", "LII (NamibLII, judiciary partnership)"),
    "mw": ("https://malawilii.org/akn/", "MalawiLII", "LII (MalawiLII, judiciary partnership)"),
    "gh": ("https://ghalii.org/akn/", "GhaLII", "LII (GhaLII)"),
    "zw": ("https://zimlii.org/akn/", "ZimLII", "LII (ZimLII, judiciary partnership)"),
    "zm": ("https://zambialii.org/akn/", "ZambiaLII", "LII (ZambiaLII, judiciary partnership)"),
    "ls": ("https://lesotholii.org/akn/", "LesLII", "LII (LesLII, judiciary partnership)"),
    "sc": ("https://seylii.org/akn/", "SeyLII", "LII (SeyLII, Judiciary of Seychelles partnership)"),
    "sz": ("https://eswatinilii.org/akn/", "EswatiniLII", "LII (EswatiniLII, judiciary partnership)"),
    "aa": ("https://africanlii.org/en/akn/", "AfricanLII", "LII (AfricanLII copy; not the body's own site)"),
}
# Checked by hand: the name+year key collides with a different judgment already on the site.
KEEP = re.compile(r"v Ahmed and Others|v Saidi and Others|Haki na Sheria Initiative & 3 others v Attorney General|^Kituo cha Sheria v Attorney General$|Wanjala v Onguka|Trajter v Minister of Home Affairs|Kenya Council of Employment and Migration Agencies|Zarko Knezevic|Agnes Nemakonde|^S v Bashala$|Assets Recovery Agency|^Republic v Principal Immigration Officer$|^P L v Minister|Planet Motors|^Ahmed v Director of Immigration|Himatlal")
STRIP = re.compile(r"^(S|The State|State|Republic|The Republic|Uganda|Rex|R) vs? |^S ?\((?:O|o)n application of ")


# Branch set by hand where the keyword rules guess wrong (judicial review, habeas corpus, electoral-roll petitions)
BRANCH = {"Nahimana": "administrative", "Sheikh Mohammad Nassor": "administrative", "Gulam Mohaned": "administrative",
          "Ramadan": "constitutional",
          "Christian Advocates": "constitutional", "Lei v Goremusandu": "administrative"}
# Seychelles: the Supreme Court is the first-instance superior court; the Court of Appeal is the apex court
LEVEL = {"scsc": "first", "scca": "apex"}
ORIGIN_NAMES = ("Mwau v Principal", "Erick Andika", "Nyirongo v Attorney")


def party_of(name):
    p = STRIP.sub("", name)
    return re.split(r" vs? | & | and |;|\(", p)[0].strip()


def main():
    links, keys = b.known()
    rows, skipped, ids = [], [], set()

    def add(row, link):
        cites = set(re.findall(r"\[\d{4}\] [A-Z]+[A-Za-z]* \d+", row["citation"]))
        key = b.namekey(row["name"], row["date"])
        if b._akn(link) in links or cites & links or (key in keys and not KEEP.search(row["name"])):
            skipped.append(row["name"]); return
        base, n = row["id"], 2
        while row["id"] in ids:
            row["id"] = f"{base}-{n}"; n += 1
        ids.add(row["id"]); keys.add(key); links.update(cites); links.add(b._akn(link))
        rows.append(row)

    lines = [l.rstrip("\n").split("\t") for f in ("alii.tsv",) for l in open(RAW / f, encoding="utf-8") if l.strip()]
    for path, title, issue in lines:
        path = path.split("akn/", 1)[-1]
        jur, _, code, year, num = path.split("@")[0].split("/")[:5]
        date = path.split("@")[1]
        cite = re.search(r"\[\d{4}\] [A-Z]+[A-Za-z]* \d+", title).group(0)
        name = re.sub(r"\s*\[\d{4}\].*$", "", title).strip()
        name = re.sub(r"\s*\((?:[A-Z0-9][^()]*\d[^()]*)\)$", "", name).strip()  # drop "(Petition E126 of 2025)"
        casenos = re.findall(r"\(([^()]*\d[^()]*)\)\s*\[", title)
        citation = cite + (f"; {casenos[-1]}" if casenos else "")
        court = COURTS[code]
        cc = jur.split("-")[0].upper()
        base, portal, tier = PORTALS[jur.split("-")[0]]
        url = base + path
        party = party_of(name)
        if code in REGIONAL:
            resp = next((v for k, v in REG_CC.items() if k.lower() in name.lower()), "")
            row = dict(id=f"af-reg-{b.slug(party)[:40].strip('-')}-{year}", court=court, tier="regional", forum="regional",
                       level="regional", country=resp, branch="constitutional")
        else:
            row = dict(id=f"af-{cc.lower()}-{b.slug(party)[:40].strip('-')}-{year}", court=court, tier="national",
                       forum="origin" if b.ORIGIN.search(issue) else "destination", level=b.level(code, court),
                       country=cc, branch=b.branch(name, code, issue))
        row["level"] = LEVEL.get(code, row["level"])
        if name.startswith(ORIGIN_NAMES) or any(n in name for n in ORIGIN_NAMES):
            row["forum"] = "origin"
        row["branch"] = next((v for k, v in BRANCH.items() if k in name), row["branch"])
        add(dict.fromkeys(b.DEC_COLS, "") | row | dict(
            name=name, region="africa", date=date, citation=citation, status="C", sources=url,
            official_link=url if tier.startswith("official") else "", source_tier=tier, site_status="new",
            note=f"Unverified (AI-gathered from the {portal} search listing on {TODAY}; judgment not yet read). "
                 f"Issue: {issue}"), url)

    # Different rulings whose generated id matches an entry already on the site: add the case number.
    site_ids = set()
    for r in csv.DictReader(open(ROOT / "data/court-decisions/decisions.csv", encoding="utf-8")):
        site_ids.add(r["id"])
    for row in rows:
        if "c-l-" + row["id"].removeprefix("af-") in site_ids:
            row["id"] += "-" + row["citation"].split()[-1]
    with open(OUT_DEC, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.DEC_COLS); w.writeheader(); w.writerows(rows)

    LKEEP = {r["title"] for r in csv.DictReader(open(RAW / "laws.tsv", encoding="utf-8"), delimiter="\t")}  # norm() drops years: link-only dedupe here
    have = set()
    for r in csv.DictReader(open(ROOT / "data/migration-law/national-laws.csv", encoding="utf-8")):
        have.add(b._akn(r["url"].split("/eng")[0])); have.add((r["s"], b.norm(r["title"])))
    laws, lskip = [], []
    for r in csv.DictReader(open(RAW / "laws.tsv", encoding="utf-8"), delimiter="\t"):
        if b._akn(r["link"].split("/eng")[0]) in have or ((r["country"], b.norm(r["title"])) in have and r["title"] not in LKEEP):
            lskip.append(r["title"]); continue
        laws.append(dict.fromkeys(b.LAW_COLS, "") | dict(
            country=r["country"], title=r["title"], number=r["number"], type=r["type"], topic=r["topic"],
            adopted=r["adopted"], covers_farm_or_domestic_work=r["farm"], official_link=r["link"], source_tier=r["tier"],
            site_status="new", note=f"Listed on the source on {TODAY}. {r['note']}"))
    with open(OUT_LAW, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.LAW_COLS); w.writeheader(); w.writerows(laws)

    print("decisions", len(rows), "skipped", len(skipped), skipped)
    print("laws", len(laws), "skipped", len(lskip), lskip)


if __name__ == "__main__":
    main()
