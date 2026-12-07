"""Add the Americas regional instruments found on 2 December 2026 (PR #74) to the Migration Law Atlas regional tier.

Usage (from the repository root): python3 build/merge-incoming/regional_americas_2026_12_02.py SITE
Reads data/americas/incoming/regional-instruments-2026-12-02.csv. Writes data/migration-law/migration-norms.csv,
the DM block in build/farmworker-norms/atlas-source/migration_block.js and the same block in
site/migration-law/index.html (same method as laws_round2_2026_11_20.py). The CARICOM row is skipped: the Revised
Treaty of Chaguaramas is already in the Atlas. Every new row says it is unverified. Safe to rerun.
Codes: B (authority) 5 = treaty in force, 2 = declaration, resolution or report; R = relevance to farm work;
RM = relevance to migration (see the codebook).
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2026-12-02"
MNP = ROOT / "data/migration-law/migration-norms.csv"
FIELDS = ["id", "name", "citation", "family", "authority_B", "relevance_R", "adopted", "in_force", "provisions", "drivers",
          "link", "tier", "relevance_RM", "topics", "last_checked"]
MN = list(csv.DictReader(open(MNP, encoding="utf-8-sig")))


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


have = {norm(r["name"]) for r in MN}
DECL = "Regional declaration"
CODE = {  # title prefix: (B, R, RM, family, topics)
    "Resolution 4/19": (2, 1, 5, DECL, ["Labor migration", "Non-discrimination & equality", "Borders, entry & return"]),
    "Resolution 2/18": (2, 1, 5, DECL, ["Refugees & asylum", "Labor migration"]),
    "Resolution 2/21": (2, 1, 5, DECL, ["Refugees & asylum", "Borders, entry & return"]),
    "Resolution 2/24": (2, 1, 4, DECL, ["Refugees & asylum", "Borders, entry & return"]),
    "Resolution 3/08": (2, 1, 4, DECL, ["Borders, entry & return"]),
    "Human Mobility: Inter-American Standards": (2, 1, 4, DECL, ["Refugees & asylum", "Borders, entry & return"]),
    "Multilateral Agreement on Social Security of MERCOSUR": (5, 2, 4, "Regional treaty", ["Social security", "Labor migration"]),
    "MERCOSUR Socio-Labour Declaration": (2, 2, 4, DECL, ["Labor migration", "Non-discrimination & equality"]),
    "Action Plan for the MERCOSUR Citizenship Statute": (2, 1, 4, DECL, ["Labor migration", "Borders, entry & return"]),
    "Decision 503": (5, 1, 4, "Regional treaty", ["Borders, entry & return"]),
    "Inter-American Convention against Racism": (5, 1, 3, "Regional treaty", ["Non-discrimination & equality"]),
}
BODY = {"Inter-American Commission on Human Rights": "IACHR (OAS)", "Organization of American States": "Organization of American States"}
new = []
for r in csv.DictReader(open(ROOT / "data/americas/incoming/regional-instruments-2026-12-02.csv", encoding="utf-8")):
    key = next((k for k in CODE if r["title"].startswith(k)), None)
    if not key or norm(r["title"]) in have:
        continue
    B, R, RM, fam, tops = CODE[key]
    prov = r["migration_provisions"].strip()
    if r["official_link"].rstrip("/") == "https://normas.mercosur.int":
        prov += " Link is the MERCOSUR norms database; search it for the decision number."
    prov += " (Unverified: added 2026-12-02 from the regional body's site; provisions still to be checked against the text.)"
    body = BODY.get(r["body"], r["body"])
    row = {"id": f"{r['adopted'][:4]}-{slug(body + ' ' + r['title'])}"[:45].rstrip("-"), "name": r["title"],
           "citation": body + (f", {r['adopted'][:4]}" if r["adopted"] else ""), "family": fam, "authority_B": str(B),
           "relevance_R": str(R), "adopted": r["adopted"], "in_force": r["in_force"], "provisions": prov, "drivers": "",
           "link": r["official_link"], "tier": "R", "relevance_RM": str(RM), "topics": "; ".join(tops), "last_checked": DATE}
    MN.append(row); new.append(row); have.add(norm(r["title"]))
with open(MNP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, FIELDS, extrasaction="ignore", restval="", lineterminator="\n"); w.writeheader(); w.writerows(MN)


def dm_row(r):
    return json.dumps([r["name"], r["citation"], r["family"], int(r["authority_B"]), int(r["relevance_R"]), r["adopted"], r["in_force"],
                       r["provisions"], r["drivers"], r["link"], r["tier"], int(r["relevance_RM"]), r["topics"].split("; ")], ensure_ascii=False)


for p in [ROOT / "build/farmworker-norms/atlas-source/migration_block.js", SITE / "migration-law/index.html"]:
    t = p.read_text(encoding="utf-8")
    for r in new:
        if json.dumps(r["name"], ensure_ascii=False) + "," in t:
            continue
        k = t.index("// ---------- NATIONAL ----------")
        t = t[:k] + dm_row(r) + ",\n" + t[k:]
    if p.suffix == ".html":
        t = re.sub(r'("dateModified": *")[^"]*(")', rf"\g<1>{DATE}\2", t, count=1)
    p.write_text(t, encoding="utf-8")
print("Atlas regional tier: added", len(new), [r["name"][:40] for r in new])
