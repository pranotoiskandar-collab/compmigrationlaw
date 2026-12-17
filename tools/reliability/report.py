"""Write reliability/report.md: a plain-language summary of the rule checks and the source check.

  python3 tools/reliability/report.py [--root .] [--out reliability]
  python3 tools/reliability/report.py --country JP --csv jp-flagged.csv   # one country's flagged rows, for a checker

Every number in the report comes from machine checks. A flag means a person should look; it does not
mean the entry is wrong, and no entry has been changed because of a flag.
"""
import argparse
import collections
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from rules import DECISION_FILES, LAW_FILES  # noqa: E402

CHECK_TEXT = {
    "no-date": "Decision has no date",
    "no-country": "No country code",
    "bad-country": "Country code is not a real ISO code",
    "court-not-yet": "Dated before the court existed",
    "court-ended": "Dated after the court stopped existing",
    "court-name-date": "Court existed, but not yet under the name we use",
    "court-country": "Court's name names another country",
    "filed-after": "Case number says it was filed after the decision date",
    "neutral-year": "Neutral citation year differs from the decision date",
    "link-date": "Official link carries a different date",
    "link-number": "Official link carries a different case number",
    "checked-before": "'Last checked' earlier than the decision",
    "region": "Region differs from other decisions of that country",
    "tier-forum": "Tier and forum do not fit together",
    "no-source": "No source link",
    "not-https": "Link is not https://",
    "outcome-no-basis": "Outcome coded without a holding or summary",
    "outcome-text": "Holding text reads the opposite way from the outcome",
    "stage-code": "Stage code outside 1-5",
    "argument-code": "Unknown argument code",
    "coded-no-summary": "Coded entry without a plain summary",
    "court-name": "Court name has a placeholder or mixed scripts",
    "duplicate": "Same court and case number as another entry",
    "law-year": "Law has no year of adoption, or an impossible one",
    "home-page-link": "Link goes to a website's home page, not to the law",
}


def read_csv(p):
    if not p.exists():
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_json(p):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def country_of(root):
    c = {}
    for rel in DECISION_FILES:
        for r in read_csv(root / rel):
            c[r["id"]] = ("decision", r.get("country", ""), r.get("name", ""), r.get("citation", ""), r.get("date", ""))
    for rel in LAW_FILES:
        for r in read_csv(root / rel):
            c[r["id"]] = ("law", r.get("s", ""), r.get("title", ""), r.get("no", ""), r.get("year", ""))
    return c


def country_extract(root, out, country, path):
    info = country_of(root)
    rules = read_csv(out / "rule-flags.csv")
    src = read_csv(out / "source-results.csv")
    srcflags = read_csv(out / "source-flags.csv")
    url = {r["id"]: r["url"] for r in src}
    rows = []
    for f in rules:
        i = info.get(f["id"])
        if i and i[1] == country:
            rows.append({"id": f["id"], "type": i[0], "title": i[2], "citation_or_number": i[3], "date_or_year": i[4],
                         "check": f["check"], "what_it_found": f["explanation"], "source_url": url.get(f["id"], ""),
                         "machine_check": "rule"})
    for f in srcflags:
        i = info.get(f["id"])
        if i and i[1] == country:
            rows.append({"id": f["id"], "type": i[0], "title": i[2], "citation_or_number": i[3], "date_or_year": i[4],
                         "check": "source", "what_it_found": f["explanation"], "source_url": f["url"],
                         "machine_check": "source"})
    for r in src:
        i = info.get(r["id"])
        if i and i[1] == country and r["category"] == "unreachable":
            rows.append({"id": r["id"], "type": i[0], "title": i[2], "citation_or_number": i[3], "date_or_year": i[4],
                         "check": "unchecked", "what_it_found": "The machine could not open the source (" + r["note"]
                         + "). Please check this one by hand.", "source_url": r["url"], "machine_check": "source"})
    fields = ["id", "type", "title", "citation_or_number", "date_or_year", "check", "what_it_found", "source_url", "machine_check"]
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows for {country} written to {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="reliability")
    ap.add_argument("--country")
    ap.add_argument("--csv")
    a = ap.parse_args()
    root = pathlib.Path(a.root).resolve()
    out = root / a.out
    if a.country:
        country_extract(root, out, a.country.upper(), a.csv or f"{a.country.lower()}-flagged.csv")
        return

    rs = read_json(out / "rule-summary.json")
    ss = read_json(out / "source-summary.json")
    rules = read_csv(out / "rule-flags.csv")
    L = ["# Data reliability checks", "",
         "**These are machine checks, not human verification.** A flag means a person should look at the entry. "
         "It does not mean the entry is wrong, and no entry was changed because of a flag. "
         "Machine checks do not replace the planned second coding by a person (Cohen's kappa).", ""]
    if rs:
        L += [f"## Rule checks ({rs['run']})", "",
              f"Looked for impossible or inconsistent values in {rs['decisions_checked']:,} court decisions and "
              f"{rs['laws_and_policies_checked']:,} laws and policies.", "",
              "| What was found | Level | Number |", "|---|---|---|"]
        by = collections.Counter((f["check"], f["level"]) for f in rules)
        for (c, lvl), n in sorted(by.items(), key=lambda x: (x[0][1] != "problem", -x[1])):
            L.append(f"| {CHECK_TEXT.get(c, c)} | {'likely error' if lvl == 'problem' else 'worth a look'} | {n:,} |")
        L += ["", "Entries flagged, by database: " + ", ".join(f"{k} {v:,}" for k, v in sorted(rs["entries_flagged"].items())), "",
              "Full list: `rule-flags.csv`.", ""]
    if ss:
        cat = ss.get("by_category", {})
        L += [f"## Source check ({ss['run']})", "",
              f"Opened {ss['links_checked']:,} official links from GitHub's machines.", "",
              "| Result | Links |", "|---|---|"]
        for k, label in (("live", "Opened"), ("broken", "Broken (the site says the page does not exist)"),
                         ("unreachable", "Unreachable (no answer, or the site refuses automated visitors; not the same as broken)")):
            L.append(f"| {label} | {cat.get(k, 0):,} |")
        t = ss.get("decisions_live_text_checks", {})
        if t:
            L += ["", "For court decisions whose source opened, did the source text contain our details?", "",
                  "| Detail | yes | no | not tested |", "|---|---|---|---|"]
            for k, label in (("number_found", "Case number"), ("date_found", "Decision date"), ("court_found", "Court")):
                c = t.get(k, {})
                nt = sum(v for kk, v in c.items() if kk not in ("yes", "no"))
                L.append(f"| {label} | {c.get('yes', 0):,} | {c.get('no', 0):,} | {nt:,} |")
            op = t.get("operative", {})
            if op:
                L += ["", "Operative part of decisions coded won or lost: " + ", ".join(f"{k} {v}" for k, v in op.items() if k), ""]
        L += ["", "Sites that could not be reached most often:", ""]
        for h, n in list(ss.get("unreachable_sites", {}).items())[:20]:
            L.append(f"- {h}: {n:,}")
        L += ["", "Full lists: `source-results.csv` (every link) and `source-flags.csv` (links a person should look at).", ""]
    L += ["## How to use these results", "",
          "1. Start with 'likely error' rows. Open the official source and correct the entry only if the source clearly shows the right value.",
          "2. Treat 'unreachable' links as unchecked, not wrong: many official sites block machines abroad. Check them from a browser, ideally in the country.",
          "3. Record every correction in a pull request that names the official source, so the change is public.", ""]
    (out / "report.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
