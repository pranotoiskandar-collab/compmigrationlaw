"""Rule checks: look for impossible or inconsistent values in the published data.

These are MACHINE CHECKS. A flag means "a person should look at this entry", not
"this entry is wrong". Nothing in the data is changed by this script.

What it checks (each check has a short name, used in the results file):

  Court decisions (data/court-decisions/decisions.csv and hk-cfi-nonrefoulement.csv)
    no-date            the decision has no date
    no-country         the decision has no country code
    bad-country        the country code is not a real two-letter ISO code
    court-not-yet      the decision is dated before its court existed (tools/reliability/courts.csv)
    court-name-date    the court existed, but not yet under the name we use (an old decision given a modern court name)
    court-ended        the decision is dated after its court stopped existing
    court-country      the court's name names one country but the record has another
    filed-after        the case number shows the case was filed AFTER the date we give for the decision
    neutral-year       a neutral citation like "[2020] HKCFI 123" carries a year different from the decision date
    link-date          the official link itself carries a decision date that differs from ours
    link-number        the official link itself carries a case number that differs from our citation
    checked-before     "last checked" is earlier than the decision date
    region             the region differs from the region used for every other decision of that country
    tier-forum         tier and forum disagree (for example a national court marked as a regional forum)
    no-source          no source link at all
    not-https          a source link that is not a full https:// address
    outcome-no-basis   an outcome (won/lost) is given but there is no holding text that states the result
    outcome-text       the holding text reads the opposite way from the coded outcome (heuristic)
    stage-code         a journey-stage code outside 1-5
    argument-code      an argument code that is not in argument-codes.csv
    coded-no-summary   a coded (S) or checked (P) entry with no plain-language summary
    court-name         a court name with empty brackets, a placeholder, or a mix of English and another script
    duplicate          two entries share the same court and case number

  Laws and policies (every published table with a url column)
    law-year           the year is missing, not four digits, before 1800 or in the future
    no-country / bad-country, no-source, not-https as above
    home-page-link     the link points to a site's home page, not to the law itself

Run:  python3 tools/reliability/rules.py [--root .] [--out reliability]
Writes reliability/rule-flags.csv and reliability/rule-summary.json.
"""
import argparse
import collections
import csv
import datetime
import json
import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "checks"))
from iso_codes import ISO2, EXTRA2  # noqa: E402

TODAY = datetime.date.today().isoformat()

DECISION_FILES = ["data/court-decisions/decisions.csv", "data/court-decisions/hk-cfi-nonrefoulement.csv"]
LAW_FILES = [
    "data/migration-law/national-laws.csv",
    "data/gcc/domestic-laws.csv",
    "data/countries-of-origin/laws-policies.csv",
    "data/east-asia/domestic-laws.csv",
    "data/southeast-asia/domestic-laws.csv",
    "data/migration-policies/policies.csv",
]

FIELDS = ["database", "file", "id", "check", "level", "field", "value", "explanation"]


def load_courts():
    rows = []
    with open(HERE / "courts.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append((re.compile(r["court_pattern"]), r["from"], r["to"], r["what_the_dates_mean"]))
    return rows


# Countries named in English court names -> ISO code. Only names that cannot be confused.
COUNTRY_WORDS = {
    "Hong Kong": "HK", "Macau": "MO", "Taiwan": "TW", "Korea": "KR", "Japan": "JP", "Philippines": "PH",
    "Indonesia": "ID", "Malaysia": "MY", "Malaya": "MY", "Singapore": "SG", "Thailand": "TH", "Myanmar": "MM",
    "Nepal": "NP", "India": "IN", "Pakistan": "PK", "Bangladesh": "BD", "Sri Lanka": "LK", "Maldives": "MV",
    "Kenya": "KE", "Uganda": "UG", "Tanzania": "TZ", "Zambia": "ZM", "Zimbabwe": "ZW", "Malawi": "MW",
    "Namibia": "NA", "Botswana": "BW", "Lesotho": "LS", "Eswatini": "SZ", "South Africa": "ZA", "Ghana": "GH",
    "Nigeria": "NG", "Seychelles": "SC", "Mauritius": "MU", "Liberia": "LR", "Sierra Leone": "SL",
    "Bahrain": "BH", "Qatar": "QA", "Kuwait": "KW", "Lebanon": "LB", "Israel": "IL", "Iraq": "IQ", "Iran": "IR",
    "Egypt": "EG", "Türkiye": "TR", "Brazil": "BR", "Chile": "CL", "Peru": "PE", "Colombia": "CO",
    "Ecuador": "EC", "Guatemala": "GT", "Bolivia": "BO", "Mexico": "MX", "Argentina": "AR", "Canada": "CA",
    "Fiji": "FJ", "Nauru": "NR", "Vanuatu": "VU", "Solomon Islands": "SB", "Papua New Guinea": "PG",
    "Kiribati": "KI", "Samoa": "WS", "Tonga": "TO", "Tuvalu": "TV", "Palau": "PW", "New Zealand": "NZ",
    "Australia": "AU", "Brunei": "BN", "Viet Nam": "VN", "Cook Islands": "CK", "Marshall Islands": "MH",
    "Micronesia": "FM",
}
# Courts whose name names a country but which legitimately hear cases about other countries.
COURT_COUNTRY_EXEMPT = re.compile(r"appeal from|appeals from|Privy Council|American Samoa|Eastern Africa|Northern Rhodesia")

ERAS = {"明治": 1867, "大正": 1911, "昭和": 1925, "平成": 1988, "令和": 2018}


def filing_years(citation):
    """Years in which the case was filed or registered, read from the case number. Each is (year, how)."""
    out = []
    c = citation
    for m in re.finditer(r"(\d{2,3})年度", c):  # Taiwan, ROC calendar
        out.append((int(m.group(1)) + 1911, f"ROC year {m.group(1)}"))
    for era, base in ERAS.items():  # Japan, era years
        for m in re.finditer(era + r"(\d{1,2}|元)", c):
            n = 1 if m.group(1) == "元" else int(m.group(1))
            out.append((base + n, f"{era}{m.group(1)}"))
    for m in re.finditer(r"(?<!\d)((?:19|20)\d\d)(?=[가-힣])", c):  # Korea: 2014누45828
        out.append((int(m.group(1)), "Korean case number"))
    for m in re.finditer(r"(?<!\d)((?:19|20)\d\d)(?=(?:Nu|Du|Da|Do|Gu|Guhap|Gohap|Ma|Heonma|Heonba|Heonga)\d)", c):
        out.append((int(m.group(1)), "Korean case number"))
    for m in re.finditer(r"\b(?:Black|Red) Case No\.?\s*\d+/(\d{4})", c):  # Thailand, Buddhist era
        y = int(m.group(1))
        out.append((y - 543 if y > 2400 else y, f"Thai case year {y}"))
    for m in re.finditer(r"\b(?:Petition|Order) No\.?\s*\d+/(\d{4})", c):
        y = int(m.group(1))
        if y > 2400:
            out.append((y - 543, f"Thai case year {y}"))
    for m in re.finditer(r"\b[A-Z]{2,6}\s?\d{1,6}/((?:19|20)\d\d)\b", c):  # HCAL1250/2019, CACV 12/2020
        out.append((int(m.group(1)), "case number"))
    for m in re.finditer(r"\b(?:Appeal|Decision|Proc\.|Case|Petition|Application|Appeal No\.)\s*\d+/((?:19|20)\d\d)\b", c):
        out.append((int(m.group(1)), "case number"))
    for m in re.finditer(r"\bof\s+((?:19|20)\d\d)\b", c):  # Petition E153 of 2026
        if not re.search(r"\bAct\b|\bLaw\b", c[max(0, m.start() - 40):m.start()]):
            out.append((int(m.group(1)), "case number"))
    for m in re.finditer(r"\.((?:19|20)\d\d)\.5\.\d\d\.\d{4}", c):  # Brazil CNJ number ...-68.2019.5.02.0447
        out.append((int(m.group(1)), "case number"))
    return out


NEUTRAL = re.compile(r"\[((?:19|20)\d\d)\]\s*([A-Z][A-Za-z]{1,9})\s+(\d+)")


def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip())


# --- outcome wording (only for entries with a coded outcome) -------------------------------------------
# The migrant-side outcome is what is coded. A court "dismissing" a petition is a loss for the migrant only
# when the migrant brought it, so these phrases are read only when they name the worker/migrant/applicant side
# clearly. Anything else is left alone. This is a heuristic: it finds entries worth a second look.
MIGRANT = r"(?:worker|workers|migrant|migrants|employee|employees|seafarer|seafarers|domestic worker|applicant|applicants|petitioner|petitioners|refugee|asylum seeker|claimant|claimants|complainant|plaintiff|plaintiffs)"
LOST_TXT = [
    rf"\b{MIGRANT}(?:'s|’s|s')? (?:claim|claims|appeal|appeals|petition|petitions|application|applications|case|complaint) (?:was|were) (?:dismissed|rejected|denied|refused)",
    rf"\b(?:dismissed|rejected|denied|refused) the {MIGRANT}(?:'s|’s|s')? (?:claim|claims|appeal|petition|application|complaint)",
    rf"\b{MIGRANT} lost (?:the|their|his|her) (?:case|appeal|claim)",
]
WON_TXT = [
    rf"\b{MIGRANT}(?:'s|’s|s')? (?:claim|claims|appeal|appeals|petition|petitions|application|applications|complaint) (?:was|were) (?:allowed|granted|upheld|accepted)",
    rf"\b(?:allowed|granted|upheld) the {MIGRANT}(?:'s|’s|s')? (?:claim|claims|appeal|petition|application|complaint)",
    rf"\bin favou?r of the {MIGRANT}",
    rf"\b{MIGRANT} won (?:the|their|his|her) (?:case|appeal|claim)",
]


def text_reading(text):
    t = text.lower()
    lost = any(re.search(p, t) for p in LOST_TXT)
    won = any(re.search(p, t) for p in WON_TXT)
    if lost and not won:
        return "lost"
    if won and not lost:
        return "won"
    return ""


def check_decisions(root, flags, courts):
    arg_codes = set()
    p = root / "data/court-decisions/argument-codes.csv"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            arg_codes = {r["code"] for r in csv.DictReader(f)}

    rows = []
    for rel in DECISION_FILES:
        path = root / rel
        if not path.exists():
            continue
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rows.append((rel, r))

    region_mode = collections.defaultdict(collections.Counter)
    for _, r in rows:
        if r.get("tier") == "national" and r.get("country"):
            region_mode[r["country"]][r.get("region", "")] += 1

    seen = collections.defaultdict(list)

    for rel, r in rows:
        rid = r.get("id", "")

        def add(check, level, field, value, why):
            flags.append({"database": "court-decisions", "file": rel, "id": rid, "check": check, "level": level,
                          "field": field, "value": norm(value)[:160], "explanation": why})

        date = r.get("date", "").strip()
        country = r.get("country", "").strip()
        court = r.get("court", "").strip()
        citation = r.get("citation", "")
        sources = [s.strip() for s in r.get("sources", "").split("|") if s.strip()]
        year = int(date[:4]) if re.match(r"^\d{4}", date) else None

        if not date:
            add("no-date", "check", "date", "", "No decision date. Look up the date in the official source.")
        if not country:
            add("no-country", "problem", "country", "", "No country code.")
        elif country not in ISO2 and country not in EXTRA2 and not (country.startswith("X") and r.get("tier") != "national"):
            add("bad-country", "problem", "country", country, f"'{country}' is not a two-letter ISO country code.")

        # court existence
        if date:
            for rx, start, end, why in courts:
                if rx.search(court):
                    name_only = "name dates from" in why
                    if start and date[:len(start)] < start[:len(date)]:
                        add("court-name-date" if name_only else "court-not-yet", "check" if name_only else "problem", "date", date,
                            f"Dated {date}, but '{court}' only existed (under this name) from {start}. {why}".strip())
                    if end and date[:len(end)] > end[:len(date)]:
                        add("court-ended", "problem", "date", date,
                            f"Dated {date}, but '{court}' stopped existing (under this name) on {end}. {why}".strip())
                    break
            if court == "Supreme Court of the Union (Myanmar)" and "1962-03" <= date[:7] <= "2011-03":
                add("court-name-date", "check", "court", court,
                    f"Dated {date}, but Myanmar had no 'Supreme Court of the Union' between March 1962 and March 2011 "
                    "(the top court was the Chief Court, then the Central Court, then the Supreme Court). "
                    "The court name, or the date, needs checking.")

        # court name names a different country
        if country and not COURT_COUNTRY_EXEMPT.search(court) and r.get("tier") == "national":
            named = {code for word, code in COUNTRY_WORDS.items() if re.search(r"\b" + re.escape(word) + r"\b", court)}
            if "Korea" in court:
                named.discard("KP")
            if named and country not in named:
                add("court-country", "problem", "country", country,
                    f"The court '{court}' is in {', '.join(sorted(named))}, but the record says {country}.")

        # case number filed after the decision
        if year:
            for fy, how in filing_years(citation):
                if fy > year:
                    add("filed-after", "problem", "citation", citation,
                        f"The case number ({how}) says the case was filed in {fy}, after the decision date {date}.")
                    break
            for m in NEUTRAL.finditer(citation):
                if m.group(2).endswith("LR") or m.group(2) in ("EACA", "SCR", "AC", "WLR", "All", "SA"):
                    continue  # a law-report series: the volume year can differ from the judgment year
                ny = int(m.group(1))
                if ny != year:
                    add("neutral-year", "check", "date", date,
                        f"Neutral citation [{ny}] {m.group(2)} {m.group(3)} carries the year {ny}, but the decision date is {date}. "
                        "A neutral citation normally carries the year of judgment.")
                    break

        # what the official link itself says
        if sources and len(date) == 10:
            u = urllib.parse.unquote(sources[0])
            d8 = date.replace("-", "")
            m = re.search(r"judgment\.judicial\.gov\.tw/.*?id=[A-Z]+,\d+,[^,]+,\d+,(\d{8}),", u)
            m = m or re.search(r"/akn/[a-z-]+/judgment/[a-z]+/\d{4}/\d+/[a-z]{3}@(\d{4}-\d\d-\d\d)", u)
            if m:
                linked = m.group(1).replace("-", "")
                if linked != d8:
                    add("link-date", "problem", "date", date,
                        f"The official link carries the date {linked[:4]}-{linked[4:6]}-{linked[6:]}, but the record says {date}.")
        if sources:
            u = urllib.parse.unquote(sources[0])
            m = re.search(r"elitigation\.sg/gd/s/(\d{4})_([A-Z]+)_(\d+)", u) or \
                re.search(r"/akn/[a-z-]+/judgment/([a-z]+)/(\d{4})/(\d+)/", u)
            if m:
                g = m.groups()
                if g[0].isdigit():
                    yr, court_code, num = g
                else:
                    court_code, yr, num = g
                cits = [(a, b.upper(), c) for a, b, c in NEUTRAL.findall(citation)]
                if cits and (yr, court_code.upper(), num) not in cits:
                    add("link-number", "problem", "citation", citation,
                        f"The official link points to [{yr}] {court_code.upper()} {num}, but the citation says "
                        + "; ".join(f"[{a}] {b} {c}" for a, b, c in cits) + ".")
            m = re.search(r"judgment\.judicial\.gov\.tw/.*?id=[A-Z]+,(\d+),([^,]+),(\d+),", u)
            if m:
                roc, word, num = m.groups()
                if not re.search(rf"{roc}年度{re.escape(word)}字第{num}號", citation):
                    add("link-number", "problem", "citation", citation,
                        f"The official link points to {roc}年度{word}字第{num}號, which is not the citation in the record.")

        lc = r.get("last_checked", "").strip()
        if lc and date and len(date) >= 10 and lc[:10] < date[:10]:
            add("checked-before", "problem", "last_checked", lc,
                f"'Last checked' ({lc}) is earlier than the decision date ({date}).")

        if r.get("tier") == "national" and country in region_mode:
            mode, n = region_mode[country].most_common(1)[0]
            if r.get("region") != mode and n >= 3:
                add("region", "check", "region", r.get("region", ""),
                    f"Other national decisions from {country} use region '{mode}'.")
        tier, forum = r.get("tier", ""), r.get("forum", "")
        if (tier == "national") != (forum in ("origin", "destination", "national")) or \
           (tier in ("regional", "international") and forum != tier):
            add("tier-forum", "check", "forum", f"{tier}/{forum}", f"Tier '{tier}' and forum '{forum}' do not fit together.")

        if not sources:
            add("no-source", "problem", "sources", "", "No source link.")
        for s in sources:
            if not s.startswith("https://"):
                add("not-https", "check", "sources", s, "Link is not a full https:// address (old http links can break or be unsafe).")

        outcome = r.get("outcome", "")
        holding = r.get("holding", "").strip()
        if outcome in ("won", "lost"):
            if not holding and not r.get("plain_en", "").strip():
                add("outcome-no-basis", "check", "outcome", outcome,
                    "An outcome is coded, but the record has no holding or summary saying what the court decided.")
            reading = text_reading(holding + " " + r.get("plain_en", ""))
            if reading and reading != outcome:
                add("outcome-text", "check", "outcome", outcome,
                    f"Coded '{outcome}', but the holding/summary reads as '{reading}' for the migrant side. "
                    "Check the operative part of the judgment.")

        for st in [s for s in r.get("stages", "").split(";") if s.strip()]:
            if st.strip() not in {"1", "2", "3", "4", "5"}:
                add("stage-code", "problem", "stages", r.get("stages", ""), f"Stage '{st}' is not one of 1-5.")
        if arg_codes:
            for a in [a for a in r.get("arguments", "").split(";") if a.strip()]:
                code = a.split("=")[0].strip()
                if code and code not in arg_codes:
                    add("argument-code", "problem", "arguments", a, f"Argument code '{code}' is not in argument-codes.csv.")

        if r.get("status") in ("S", "P") and not r.get("plain_en", "").strip():
            add("coded-no-summary", "check", "plain_en", "", "Coded entry without a plain-language summary.")

        if re.search(r"\(\s*\)|to be checked|\[|\bTBC\b", court) or \
           (re.search(r"[぀-ヿ一-鿿가-힯]", court) and re.search(r"[A-Za-z]", court)):
            add("court-name", "check", "court", court, "Court name has empty brackets, a placeholder or mixed scripts.")

        if citation.strip() and not re.search(r"to be added|\[case number", citation):
            seen[(court.lower(), norm(citation).lower())].append(rid)

    for (court, cit), ids in seen.items():
        if len(ids) > 1:
            for rid in ids:
                flags.append({"database": "court-decisions", "file": "", "id": rid, "check": "duplicate",
                              "level": "check", "field": "citation", "value": cit[:160],
                              "explanation": f"Same court and case number as {', '.join(i for i in ids if i != rid)}. "
                                             "May be one decision entered twice, or separate rulings with one number."})
    return len(rows)


def check_laws(root, flags):
    n = 0
    this_year = int(TODAY[:4])
    for rel in LAW_FILES:
        path = root / rel
        if not path.exists():
            continue
        db = rel.split("/")[1]
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                n += 1
                rid = r.get("id", "")

                def add(check, level, field, value, why):
                    flags.append({"database": db, "file": rel, "id": rid, "check": check, "level": level,
                                  "field": field, "value": norm(value)[:160], "explanation": why})

                y = r.get("year", "").strip()
                if not y and "-nd-" in rid:
                    pass  # recorded on purpose as "no date known"
                elif not y:
                    am = r.get("amended", "").strip()
                    add("law-year", "check", "year", "",
                        "No year of adoption" + (f" (only the latest amendment, {am}, is recorded)." if am else "."))
                elif not re.fullmatch(r"\d{4}", y):
                    add("law-year", "check", "year", y, "Year is not four digits.")
                elif not (1800 <= int(y) <= this_year):
                    add("law-year", "problem", "year", y, "Year is before 1800 or in the future.")
                c = r.get("s", r.get("country", "")).strip()
                if not c:
                    add("no-country", "problem", "s", "", "No country code.")
                elif c not in ISO2 and c not in EXTRA2:
                    add("bad-country", "problem", "s", c, f"'{c}' is not a two-letter ISO country code.")
                url = r.get("url", "").strip()
                if not url:
                    add("no-source", "problem", "url", "", "No source link.")
                else:
                    if not url.startswith("https://"):
                        add("not-https", "check", "url", url, "Link is not a full https:// address.")
                    path_part = urllib.parse.urlsplit(url).path
                    if path_part in ("", "/") and not urllib.parse.urlsplit(url).query:
                        add("home-page-link", "check", "url", url,
                            "The link goes to the home page of a website, not to this law. A reader cannot check the entry from it.")
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="reliability")
    a = ap.parse_args()
    root = pathlib.Path(a.root).resolve()
    out = root / a.out
    out.mkdir(parents=True, exist_ok=True)

    flags = []
    n_dec = check_decisions(root, flags, load_courts())
    n_law = check_laws(root, flags)

    flags.sort(key=lambda f: (f["database"], f["level"] != "problem", f["check"], f["id"]))
    with open(out / "rule-flags.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(flags)

    by_check = collections.Counter((f["check"], f["level"]) for f in flags)
    entries = collections.Counter(f["database"] for f in {(f["database"], f["id"]): f for f in flags}.values())
    summary = {
        "run": TODAY,
        "kind": "machine check (rules), not human verification",
        "decisions_checked": n_dec,
        "laws_and_policies_checked": n_law,
        "flags": len(flags),
        "entries_flagged": dict(entries),
        "by_check": {f"{c} ({lvl})": n for (c, lvl), n in sorted(by_check.items())},
    }
    with open(out / "rule-summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
