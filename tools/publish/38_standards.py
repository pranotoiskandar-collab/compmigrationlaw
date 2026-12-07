"""International standards tags (data/international-standards/) on the published site.

1. site/court-decisions/standards-data.js: the tags of every decision, for the filter and the
   decision panel in /court-decisions/ (cd.js reads window.CD_STD), plus the script tag before cd.js.
2. An "International standards" section on every decision page (/court-decisions/d/<id>/),
   just before "Sources", with the ratification status of the state where IMR has it.
3. site/international-standards/standards.json for the /international-standards/ page, and
   site/international-standards/laws-tags.json for the standards filter on /laws/.

The tags themselves are made by tools/standards/tag_standards.py and committed as CSV.
Idempotent: the section and script tag are added once.
"""
import html
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import DATA, SITE, iso2, name, read_csv, write_json  # noqa: E402

STD = DATA / "international-standards"
if not (STD / "decisions.csv").exists():
    sys.exit(0)

codes = read_csv(STD / "standards.csv")
IDX = {c["code"]: i for i, c in enumerate(codes)}
BYCODE = {c["code"]: c for c in codes}
FAMS = [("ILO", "ILO conventions", "Konvensi ILO"),
        ("ICRMW", "UN Migrant Workers Convention (1990)", "Konvensi Pekerja Migran PBB (1990)"),
        ("GCM", "Global Compact for Migration (2018)", "Kesepakatan Global untuk Migrasi (2018)"),
        ("UN", "Other UN treaties", "Perjanjian PBB lainnya")]
COLS = ["ilo", "icrmw", "gcm", "other_un"]
# Fixed English text on the decision pages; the Indonesian is in id-extra.json (written by tag_standards.py)
NOTE = ("Which international standards speak to the subject of this decision. The tags come from rules applied to the coded "
        "issues and the summary, with AI assistance; they do not mean that the court cited these standards or that they bind the state.")
NOTE_C = "This decision is an unchecked candidate, so the tags follow its guessed topic and are provisional."
RAT_NOTE = "Ratification, as recorded in IMR’s ratification data"


def tags_of(row):
    return [s for k in COLS for s in row[k].split("; ") if s]


dec_tags = read_csv(STD / "decisions.csv")
law_tags = read_csv(STD / "laws.csv")
decisions = {d["id"]: d for d in read_csv(DATA / "court-decisions" / "decisions.csv")}

# ---- ratification status, where IMR records it ------------------------------------
RAT = {}  # (standard code, iso2) -> "ratified 2005-03-02" / "signed"
rat_checked = {}
for r in read_csv(DATA / "ratifications" / "ratifications.csv"):
    code = {"ICRMW": "ICRMW", "C097": "ILO-C097", "C143": "ILO-C143", "C189": "ILO-C189", "C190": "ILO-C190"}.get(r["instrument"])
    if code:
        RAT[(code, r["iso2"])] = (r["status"], r["date_ratified"] or r["date_signed"])
        rat_checked[code] = max(rat_checked.get(code, ""), r["last_checked"])
ATLAS = {"P29": "ILO-P029", "C129": "ILO-C129", "C181": "ILO-C181", "C184": "ILO-C184"}
for r in read_csv(DATA / "atlas" / "ratifications.csv"):
    code, cc = ATLAS.get(r["instrument"]), iso2(r["country"])
    if code and cc:
        RAT[(code, cc)] = ("ratified", r["date"])
        rat_checked[code] = "2026-11-12"
RAT_KNOWN = set(rat_checked) | {"ICRMW"}


def rat_line(cc, tags):
    out = []
    for s in tags:
        base = "ICRMW" if s.startswith("ICRMW") else s
        if base not in RAT_KNOWN or base in [o[0] for o in out]:
            continue
        st = RAT.get((base, cc))
        if base == "ICRMW":
            label = "UN Migrant Workers Convention"
        elif base == "ILO-P029":
            label = "P29"
        else:
            label = "C" + str(int(base[5:]))
        if st and st[0] == "ratified":
            out.append((base, (label, "ratified", (st[1] or "")[:4])))
        elif st:
            out.append((base, (label, "signed, not ratified", "")))
        else:
            out.append((base, (label, "not ratified", "")))
    return [o[1] for o in out]


# ---- 1. data for the interactive collection ----------------------------------------
js = {"codes": [[c["code"], c["family"], c["short_en"], c["short_id"], c["url"], c["reference"]] for c in codes],
      "fams": FAMS, "t": {}}
for r in dec_tags:
    t = tags_of(r)
    if t:
        js["t"][r["id"]] = ",".join(str(IDX[s]) for s in t)
import json  # noqa: E402
(SITE / "court-decisions" / "standards-data.js").write_text(
    "/* International standards tags for the court decisions (data/international-standards/decisions.csv). Generated at publish. */\n"
    "window.CD_STD=" + json.dumps(js, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
idx_page = SITE / "court-decisions" / "index.html"
if idx_page.exists():
    s = idx_page.read_text(encoding="utf-8")
    if "standards-data.js" not in s and '<script src="cd.js" defer></script>' in s:
        s = s.replace('<script src="cd.js" defer></script>', '<script src="standards-data.js" defer></script>\n<script src="cd.js" defer></script>', 1)
        idx_page.write_text(s, encoding="utf-8")

# ---- 2. section on each decision page -------------------------------------------------
MARK = 'id="cd-standards"'
pages = 0
for r in dec_tags:
    t = tags_of(r)
    p = SITE / "court-decisions" / "d" / r["id"] / "index.html"
    if not t or not p.exists():
        continue
    s = p.read_text(encoding="utf-8")
    if MARK in s or "<h2>Sources</h2>" not in s:
        continue
    d = decisions.get(r["id"], {})
    items = []
    for fam, en, _id in FAMS:
        fs = [x for x in t if BYCODE[x]["family"] == fam]
        if not fs:
            continue
        links = "; ".join(f'<a href="{html.escape(BYCODE[x]["url"])}" rel="noopener">{html.escape(BYCODE[x]["short_en"])}</a>' for x in fs)
        items.append(f"<li><b>{html.escape(en)}</b>: {links}</li>")
    note = f"<span>{NOTE}</span>"
    if d.get("status") == "C":
        note += f" <span>{NOTE_C}</span>"
    sec = (f'<section {MARK}><h2>International standards</h2><p class="g-note">{note} '
           '<a href="/international-standards/#method">How the tags are made</a></p>'
           f'<ul>{"".join(items)}</ul>')
    cc = d.get("country", "")
    if d.get("tier") == "national" and cc:
        rl = rat_line(cc, t)
        if rl:
            sec += (f'<p class="g-note"><span>{RAT_NOTE}</span> (<span>{html.escape(name(cc))}</span>): '
                    + "; ".join(f"<span>{html.escape(lab)}</span> <span>{st}</span>{(' ' + yr) if yr else ''}" for lab, st, yr in rl)
                    + '. <a href="/ratifications/">Ratification tracker</a></p>')
    sec += "</section>\n"
    s = s.replace("<h2>Sources</h2>", sec + "<h2>Sources</h2>", 1)
    p.write_text(s, encoding="utf-8")
    pages += 1
print(f"International standards: section added to {pages} decision pages")

# ---- 3. data for /international-standards/ and /laws/ ----------------------------------
out = {"codes": js["codes"], "fams": FAMS, "decisions": [], "laws": []}
for r in dec_tags:
    t = tags_of(r)
    d = decisions.get(r["id"])
    if not t or not d:
        continue
    out["decisions"].append([r["id"], d["name"], d["country"], d["date"][:4], d["region"], d["status"], d["tier"],
                             [IDX[s] for s in t]])
LAWFILES = {"migration-law": "national-laws.csv", "gcc": "domestic-laws.csv", "east-asia": "domestic-laws.csv",
            "southeast-asia": "domestic-laws.csv", "countries-of-origin": "laws-policies.csv"}
src = {}
for db, f in LAWFILES.items():
    for l in read_csv(DATA / db / f):
        src[f"{db}/{l['id']}"] = l
keys = {}
for r in law_tags:
    t = tags_of(r)
    l = src.get(r["id"], {})
    if t:
        out["laws"].append([r["id"], r["title"], r["country"], (l.get("year") or "")[:4], l.get("url", ""), r["database"],
                            [IDX[s] for s in t]])
        keys[f"{r['database']}|{r['country']}|{r['title']}"] = [IDX[s] for s in t]
out["names"] = {cc: [name(cc), name(cc, "id")] for cc in sorted({x[2] for x in out["decisions"]} | {x[2] for x in out["laws"]}) if cc}
out["dbs"] = {"migration-law": ["Migration Law Atlas", "Atlas Hukum Migrasi", "/migration-law/"],
              "gcc": ["Gulf States", "Negara-Negara Teluk", "/gcc/"], "east-asia": ["East Asia", "Asia Timur", "/east-asia/"],
              "southeast-asia": ["Southeast Asia", "Asia Tenggara", "/southeast-asia/"],
              "countries-of-origin": ["Countries of Origin", "Negara Asal", "/countries-of-origin/"]}
write_json(SITE / "international-standards" / "standards.json", out)
write_json(SITE / "international-standards" / "laws-tags.json", {"codes": js["codes"], "fams": FAMS, "k": keys})
print(f"International standards: {len(out['decisions'])} decisions and {len(out['laws'])} laws in standards.json")
