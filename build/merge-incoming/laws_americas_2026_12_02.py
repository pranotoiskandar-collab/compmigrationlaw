"""Add the 32 Americas laws found on 2 December 2026 (PR #74) to data/migration-law/national-laws.csv.

Usage (from the repository root): python3 build/merge-incoming/laws_americas_2026_12_02.py
Then: MERGE_DATE=2026-12-02 python3 build/merge-incoming/national_laws_page.py
Reads data/americas/incoming/laws-2026-12-02.csv. All rows are Unverified (found on official portals with AI help,
not yet read by a person). Rows whose id is already in the table are skipped, so the script is safe to rerun.
"""
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NL = ROOT / "data/migration-law/national-laws.csv"
rows = list(csv.DictReader(open(NL, encoding="utf-8")))
cols = list(rows[0].keys())
have = {r["id"] for r in rows}

TIER = {"laws-lois.justice.gc.ca": "official text (Justice Laws website, Government of Canada)",
        "www.ontario.ca": "official text (e-Laws, Government of Ontario)",
        "www.bclaws.gov.bc.ca": "official text (BC Laws, Province of British Columbia)",
        "web2.gov.mb.ca": "official text (Manitoba Laws)",
        "www.canada.ca": "official guidance (Employment and Social Development Canada)",
        "www.diputados.gob.mx": "official text (Chamber of Deputies, Leyes Federales Vigentes)",
        "www.bcn.cl": "official text (Library of the National Congress, LeyChile)",
        "servicios.infoleg.gob.ar": "official text (InfoLEG, Ministry of Justice)",
        "www.planalto.gov.br": "official text (Presidency, Planalto legislation portal)",
        "www.impo.com.uy": "official text (IMPO, Official Gazette)",
        "www.secretariasenado.gov.co": "official text (Senate, consolidated legislation)"}


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")[:60]


def topic(t):
    t = t.lower()
    if "refugee" in t:
        return "protection"
    if "recruitment" in t or "foreign nationals" in t or "foreign worker" in t:
        return "labor; recruitment"
    if "seasonal agricultural worker program" in t:
        return "labor; work permits"
    if "immigration and refugee protection regulations" in t:
        return "mobility; labor; work permits"
    if "migration" in t or "immigration" in t:
        return "mobility"
    return "labor"


def farm_dom(r):
    t = (r["title"] + " " + r["note"]).lower()
    if r["covers_farm_or_domestic_work"] == "excluded":
        return "excludes: farm (hours of work, overtime, some holidays)"
    if r["covers_farm_or_domestic_work"] != "yes":
        return ""
    f = any(w in t for w in ("agricultur", "farm", "rural", "field worker"))
    d = any(w in t for w in ("domestic", "caregiver"))
    return "; ".join(x for x, y in (("farm", f), ("domestic", d)) if y) or "yes"


added = 0
for r in csv.DictReader(open(ROOT / "data/americas/incoming/laws-2026-12-02.csv", encoding="utf-8")):
    year = (r["adopted"] or "")[:4]
    rid = f"{r['country'].lower()}-{year}-{slug(r['title'])}"
    if rid in have:
        continue
    guide = r["kind"] == "official guidance"
    host = r["official_link"].split("/")[2]
    note = r["note"].strip()
    if r["in_force"]:
        note = (f"In force {r['in_force']}. " + note).strip()
    note = note.replace("oto's computer", "our browser")
    rows.append(dict(zip(cols, [rid, r["country"], "americas", r["title"], r["title_local"],
                                r["number"] if r["number"] != r["title_local"] else "", year, (r["amended"] or "")[:4],
                                "guidance" if guide else r["kind"], topic(r["title"]), farm_dom(r), r["official_link"],
                                "guidance" if guide else "text", TIER.get(host, "official text"), "Unverified",
                                ("Found on the official portal on 2026-12-02; text not yet checked. " + note).strip(),
                                r["checked_on"] or "2026-12-02"])))
    have.add(rid); added += 1
with open(NL, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)
print("added", added, "now", len(rows))
