"""Build the 4 December 2026 Africa retry files from the hand-screened crawl lists.

Usage: python3 -I build/africa-crawl/build_2026_12_04.py

Pranoto asked on 4 December 2026 to retry the African sources. The cloud proxy still blocks every African portal, so the
crawl ran in Pranoto's Chrome through the search APIs of Kenya Law, ULII (Uganda, plus the African Commission, African
Court, EACJ and the old Court of Appeal for Eastern Africa that ULII hosts), ZimLII, EswatiniLII and NigeriaLII, and
their legislation listings. About 1,500 search hits were screened by hand from the title and summary line; the kept
rows are in raw-2026-12-04/ (one pipe-separated list per source). Judgments are not yet read: status C, Unverified.

Round 2 (same day, evening): MalawiLII, LesLII, ZambiaLII, TanzLII and NamibLII search APIs (mw/ls/zm/tz/na.txt) and
more African Commission decisions hosted on TanzLII (regional.txt). SierraLII and ZanzibarLII gave nothing relevant;
the Ethiopian parliament's published-laws page and NigeriaLII legislation listing did not give usable lists.

Round 3 (same evening): Botswana laws from the official e-Laws portal (Attorney General's Chambers) added to laws.tsv;
Liberia from the LiberLII Supreme Court case lists (search is broken there; titles screened) in other.tsv. Juricaf
(francophone supreme courts) blocked the browser after the first queries, so nothing from it.

Output:
  data/africa/incoming/court-decisions-2026-12-04.csv
  data/africa/incoming/laws-2026-12-04.csv
Rows already on the site or in an earlier incoming file (same document link, or same name and year) are skipped.
"""
import csv, glob, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data/africa/incoming/raw-2026-12-04"
OUT_DEC = ROOT / "data/africa/incoming/court-decisions-2026-12-04.csv"
OUT_LAW = ROOT / "data/africa/incoming/laws-2026-12-04.csv"
DEC_COLS = ["id", "name", "court", "tier", "forum", "level", "country", "region", "date", "citation", "branch", "sector",
            "issues", "situations", "stages", "outcome", "follow_up", "arguments", "status", "reasoning_tools", "question",
            "holding", "plain_en", "plain_id", "sources", "official_link", "source_tier", "site_status", "checked_on", "note"]
LAW_COLS = ["country", "regional_body", "title", "title_original", "number", "type", "topic", "adopted", "in_force",
            "amended", "covers_farm_or_domestic_work", "official_link", "source_tier", "site_status", "checked_on", "note"]
TODAY = "2026-12-04"

COURTS = {
    # Kenya
    "kehc": "High Court of Kenya", "keelrc": "Employment and Labour Relations Court of Kenya",
    "keca": "Court of Appeal of Kenya", "kesc": "Supreme Court of Kenya", "keic": "Industrial Court of Kenya",
    # Uganda
    "ughc": "High Court of Uganda", "ughccd": "High Court of Uganda, Civil Division",
    "ughccrd": "High Court of Uganda, Criminal Division", "ughcicd": "High Court of Uganda, International Crimes Division",
    "ughcacd": "High Court of Uganda, Anti-Corruption Division", "ugcommc": "High Court of Uganda, Commercial Division",
    "ugca": "Court of Appeal of Uganda", "ugsc": "Supreme Court of Uganda", "ugic": "Industrial Court of Uganda",
    "ugrsb": "Uganda Registration Services Bureau (Registrar of Companies)", "ugeoc": "Equal Opportunities Commission (Uganda)",
    # Zimbabwe
    "zwhhc": "High Court of Zimbabwe, Harare", "zwbhc": "High Court of Zimbabwe, Bulawayo", "zwsc": "Supreme Court of Zimbabwe",
    "zwcc": "Constitutional Court of Zimbabwe", "zwmsvhc": "High Court of Zimbabwe, Masvingo",
    "zwchhc": "High Court of Zimbabwe, Chinhoyi", "zwmthc": "High Court of Zimbabwe, Mutare",
    # Eswatini
    "szhc": "High Court of Eswatini", "szsc": "Supreme Court of Eswatini", "szic": "Industrial Court of Eswatini",
    "szica": "Industrial Court of Appeal of Eswatini", "szcmac": "Conciliation, Mediation and Arbitration Commission (Eswatini)",
    # Round 2 (same day): Malawi, Lesotho, Zambia, Tanzania, Namibia
    "mwhc": "High Court of Malawi", "mwhcciv": "High Court of Malawi, Civil Division", "mwsc": "Supreme Court of Appeal of Malawi",
    "lshc": "High Court of Lesotho", "lsca": "Court of Appeal of Lesotho",
    "zmhc": "High Court for Zambia", "zmsc": "Supreme Court of Zambia", "zmca": "Court of Appeal of Zambia",
    "zmcc": "Constitutional Court of Zambia",
    "tzhc": "High Court of Tanzania", "tzca": "Court of Appeal of Tanzania",
    "nahc": "High Court of Namibia", "nahcmd": "High Court of Namibia, Main Division", "nasc": "Supreme Court of Namibia",
}
PORTALS = {
    "KE": ("https://new.kenyalaw.org/akn/ke/judgment/", "Kenya Law",
           "official (Kenya Law, National Council for Law Reporting)"),
    "UG": ("https://ulii.org/en/akn/ug/judgment/", "ULII", "official (ULII, Law Development Centre with the Judiciary)"),
    "ZW": ("https://zimlii.org/akn/zw/judgment/", "ZimLII", "LII (judiciary partnership)"),
    "SZ": ("https://eswatinilii.org/akn/sz/judgment/", "EswatiniLII", "LII (EswatiniLII, judiciary partnership)"),
    "MW": ("https://malawilii.org/akn/mw/judgment/", "MalawiLII", "LII (MalawiLII, judiciary partnership)"),
    "LS": ("https://lesotholii.org/akn/ls/judgment/", "LesLII", "LII (LesLII, judiciary partnership)"),
    "ZM": ("https://zambialii.org/akn/zm/judgment/", "ZambiaLII", "LII (ZambiaLII, judiciary partnership)"),
    "TZ": ("https://tanzlii.org/en/akn/tz/judgment/", "TanzLII", "LII (TanzLII, Judiciary of Tanzania partnership)"),
    "NA": ("https://namiblii.org/en/akn/na/judgment/", "NamibLII", "LII (NamibLII, judiciary partnership)"),
}
ORIGIN = re.compile(r"abroad|Saudi|Middle East|recruit|foreign employment|foreign contract|work abroad|employed in Mozambique|"
                    r"employed abroad|Kenyan worker employed|Ugandan women|Exemption Permit", re.I)
STATE = re.compile(r"^(Republic|Rex|R|S|The State|THE STATE|State|Uganda|King|The King|Attorney General v Bonnel)\b|"
                   r" v (Republic|Rex|R|S|Uganda|The King|State)$|v Republic\b|v Uganda\b|v Rex\b|v The King\b|v S\b")
ADMIN = re.compile(r"Immigration|Minister|Cabinet Secretary|Director|Attorney[- ]General|Registrar|Commissioner|"
                   r"Ministry|Principal Secretary|Inspector[- ]General|National Employment Authority|Council of Legal Education|"
                   r"Government|Department|Home Affairs|Homeland Security|Immigration Selection Board", re.I)
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
norm = lambda s: re.sub(r"[^a-z]", "", s.lower())


# Checked by hand: name+year key collides with a different case already on the site.
KEEP = re.compile(r"Makini School|Paresh Kamlakar|Immigration Officer in Charge Moi")
GENERIC = re.compile(r"^(republic|r|rex|regina|uganda|s|state|the state|attorney general|the attorney general|director of public prosecutions|dpp)$")


def namekey(name, date):
    """First party + year; when the first party is the State (Republic, Uganda, S...), use the next party."""
    parts = [norm(p) for p in re.split(r"\s+v\.?\s+", name)]
    first = parts[0]
    if GENERIC.match(first.strip()) and len(parts) > 1:
        first = parts[1]
    return (first[:25], date[:4])


def _akn(u):
    m = re.search(r"/akn/[a-z-]+/[a-z]+/[a-z0-9-]+/\d{4}/[\w-]+", u or "")
    return m.group(0) if m else u


def known():
    """Links, citations and name+year keys already on the site or in incoming files."""
    links, keys = set(), set()
    files = [ROOT / "data/court-decisions/decisions.csv"] + [Path(p) for p in glob.glob(str(ROOT / "data/*/incoming/court-decisions*.csv"))]
    for f in files:
        if f == OUT_DEC:
            continue
        for r in csv.DictReader(open(f, encoding="utf-8")):
            blob = " ".join(r.get(k, "") or "" for k in ("sources", "official_link", "citation"))
            links.update(m.split("/eng")[0] for m in re.findall(r"/akn/[a-z-]+/judgment/[a-z0-9-]+/\d{4}/\d+", blob))
            links.update(re.findall(r"\[\d{4}\] [A-Z]+[A-Za-z]* \d+", blob))
            if r.get("name"): keys.add(namekey(r["name"], r.get("date") or ""))
    return links, keys


def level(code, court):
    if code in ("ugsc", "kesc", "zwsc", "zwcc", "szsc", "lsca") or "Supreme" in court or "Constitutional" in court:
        return "apex"
    if code in ("keca", "ugca", "szica") or "Appeal" in court:
        return "appeal"
    return "first"


def branch(name, code, issue):
    # Judicial review styled "S (on the application of X) v Minister" / "State v Director ... ex parte X"
    if re.search(r"on the application|\(oao|ex[ -]parte", name, re.I) and ADMIN.search(name):
        return "administrative"
    if re.match(r"(S|State|The State) v ", name) and ADMIN.search(name.split(" v ", 1)[1]):
        return "administrative"
    if re.search(r"^(The )?People v |^Director of Public Prosecutions? v|\bvs? Republic$", name) or "Detention of" in name:
        return "administrative" if ("Detention of" in name or "ex-parte" in name.lower()) else "criminal"
    if code in ("keelrc", "keic", "ugic", "szic", "szica", "szcmac"):
        return "private"
    if STATE.search(name) or re.search(r"traffick|unlawful presence|illegal entry|smuggling|offence|sentence|bail|convict", issue, re.I) \
            and not ADMIN.search(name):
        return "criminal"
    if ADMIN.search(name):
        return "administrative"
    if re.search(r"constitution|petition", name + issue, re.I):
        return "constitutional"
    return "private"


def main():
    links, keys = known()
    rows, skipped, ids = [], [], set()

    def add(row, link):
        cites = set(re.findall(r"\[\d{4}\] [A-Z]+[A-Za-z]* \d+", row["citation"]))
        key = namekey(row["name"], row["date"])
        if _akn(link) in links or cites & links or (key in keys and not KEEP.search(row["name"])):
            skipped.append(row["name"])
            return
        base = row["id"]
        n = 2
        while row["id"] in ids:
            row["id"] = f"{base}-{n}"; n += 1
        ids.add(row["id"]); keys.add(key); links.update(cites); links.add(_akn(link))
        rows.append(row)

    # National courts on Laws.Africa platforms
    for cc in ("KE", "UG", "ZW", "SZ", "MW", "LS", "ZM", "TZ", "NA"):
        base, portal, tier = PORTALS[cc]
        dates = {}
        if cc == "KE":
            dates = dict(l.split("\t") for l in open(RAW / "ke_dates.tsv", encoding="utf-8").read().split("\n") if l)
        for line in open(RAW / f"{cc.lower()}.txt", encoding="utf-8"):
            if not line.strip():
                continue
            path, name, citation, issue = [x.strip() for x in line.rstrip("\n").split("|")]
            if "@" in path:
                date = path.split("@")[1]
            else:
                date = dates[path]
                path = f"{path}/eng@{date}"
            code = path.split("/")[0]
            court = COURTS[code]
            url = base + path
            party = re.sub(r"^(Re:? |In re:? |In Re:? |In the matter of |Republic|Rex|R|S|State|The People|Uganda|The King|King|THE STATE|The State|Director of Public Prosecutions?|Director of Public Prosecution) v[s]? ", "", name)
            party = re.sub(r"^(In Re:? (an )?Application by |In Re:? Detention of |In Re:? )", "", party)
            party = party.split(" vs ")[0]
            party = party.split(" v ")[0].split(";")[0].split(" & ")[0].split(" and ")[0]
            add(dict.fromkeys(DEC_COLS, "") | dict(
                id=f"af-{cc.lower()}-{slug(party)[:40].strip('-')}-{date[:4]}", name=name, court=court, tier="national",
                forum="origin" if ORIGIN.search(issue) else "destination", level=level(code, court), country=cc,
                region="africa", date=date, citation=citation, branch=branch(name, code, issue), status="C",
                sources=url, official_link=url if tier.startswith("official") else "", source_tier=tier, site_status="new",
                note=f"Unverified (AI-gathered from the {portal} search listing on {TODAY}; judgment not yet read). Issue: {issue}"), url)

    # Nigeria (NigeriaLII, secondary)
    for r in csv.DictReader(open(RAW / "ng.tsv", encoding="utf-8"), delimiter="\t"):
        court = r["court"]
        party = r["name"].split(" v ")[0]
        add(dict.fromkeys(DEC_COLS, "") | dict(
            id=f"af-ng-{slug(party)[:40].strip('-')}-{r['date'][:4]}", name=r["name"], court=court, tier="national",
            forum="destination", level="apex" if "Supreme" in court else ("appeal" if "Appeal" in court else "first"),
            country="NG", region="africa", date=r["date"], citation=r["citation"], branch="private", status="C",
            sources=r["url"], source_tier="LII (secondary)", site_status="new",
            note=f"Unverified (AI-gathered from the NigeriaLII search listing on {TODAY}; judgment not yet read). Issue: {r['issue']}"), r["url"])

    # Other national courts (round 3): Liberia via LiberLII case lists
    for r in csv.DictReader(open(RAW / "other.tsv", encoding="utf-8"), delimiter="\t"):
        party = r["name"].split(" v ")[0]
        add(dict.fromkeys(DEC_COLS, "") | dict(
            id=f"af-{r['country'].lower()}-{slug(party)[:40].strip('-')}-{r['date'][:4]}", name=r["name"], court=r["court"],
            tier="national", forum="destination", level="apex" if "Supreme" in r["court"] else "first",
            country=r["country"], region="africa", date=r["date"], citation=r["citation"],
            branch=branch(r["name"], "", r["issue"]), status="C", sources=r["url"], source_tier=r["tier"], site_status="new",
            note=f"Unverified (AI-gathered from the {r['portal']} on {TODAY}; judgment not yet read). Issue: {r['issue']}"), r["url"])

    # Regional and historic regional courts hosted on ULII / AfricanLII
    for line in open(RAW / "regional.txt", encoding="utf-8"):
        if not line.strip():
            continue
        path, name, citation, court, cc, issue = [x.strip() for x in line.rstrip("\n").split("|")]
        date = path.split("@")[1]
        url = "https://ulii.org/en/akn/" + path
        historic = "Eastern Africa" in court
        party = name.split(" v ")[0]
        add(dict.fromkeys(DEC_COLS, "") | dict(
            id=f"af-{'eaca' if historic else 'reg'}-{slug(party)[:40].strip('-')}-{date[:4]}", name=name, court=court,
            tier="national" if historic else "regional", forum="destination" if historic else "regional",
            level="appeal" if historic else "regional", country=cc, region="africa", date=date, citation=citation,
            branch="administrative" if historic else "constitutional", status="C", sources=url,
            source_tier="LII (ULII / AfricanLII copy; not the body's own site)", site_status="new",
            note=f"Unverified (AI-gathered from the ULII search listing on {TODAY}; decision not yet read)."
                 + (" Colonial-era appeal court for Kenya, Uganda and Tanganyika; year as listed on ULII." if historic else "")
                 + f" Issue: {issue}"), url)

    with open(OUT_DEC, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, DEC_COLS); w.writeheader(); w.writerows(rows)

    # Laws
    have = set()
    for f in [ROOT / "data/migration-law/national-laws.csv"]:
        for r in csv.DictReader(open(f, encoding="utf-8")):
            have.add(_akn(r["url"].split("/eng")[0])); have.add((r["s"], norm(r["title"])))
    for f in glob.glob(str(ROOT / "data/africa/incoming/laws-*.csv")):
        if Path(f) == OUT_LAW:
            continue
        for r in csv.DictReader(open(f, encoding="utf-8")):
            have.add(_akn((r["official_link"] or "").split("/eng")[0])); have.add((r["country"], norm(r["title"])))
    laws, lskip = [], []
    for r in csv.DictReader(open(RAW / "laws.tsv", encoding="utf-8"), delimiter="\t"):
        if _akn(r["link"].split("/eng")[0]) in have or (r["country"], norm(r["title"])) in have:
            lskip.append(r["title"]); continue
        laws.append(dict.fromkeys(LAW_COLS, "") | dict(
            country=r["country"], title=r["title"], number=r["number"], type=r["type"], topic=r["topic"],
            adopted=r["adopted"], covers_farm_or_domestic_work=r["farm"], official_link=r["link"], source_tier=r["tier"],
            site_status="new", note=f"Listed on the source on {TODAY}. {r['note']}"))
    with open(OUT_LAW, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, LAW_COLS); w.writeheader(); w.writerows(laws)

    print("decisions", len(rows), "skipped", len(skipped), skipped)
    print("laws", len(laws), "skipped", len(lskip), lskip)


if __name__ == "__main__":
    main()
