"""Fill the recommended Google Dataset Search fields on every database page.

oto, 4 Dec 2026: make the IMR datasets fully discoverable in Google Dataset
Search. Google's Dataset guidelines (developers.google.com/search/docs/
appearance/structured-data/dataset) require name and description and recommend
creator, license, url, identifier, keywords, version, temporalCoverage,
spatialCoverage, variableMeasured, measurementTechnique, distribution
(DataDownload with encodingFormat and contentUrl), includedInDataCatalog and
isAccessibleForFree. Step 95 already guarantees description, license and creator
on every Dataset node; this step works on the top-level Dataset of each database
page and:

- computes temporalCoverage and spatialCoverage from the data when the page has
  none (court decisions by decision date and country, national laws by year and
  state, domestic workers by instrument year and coded country);
- adds variableMeasured from the database's codebook when the page has none;
- adds measurementTechnique (how the data were made), version (the collection
  release in tools/citation.json) when missing, and keywords where missing;
- moves dateModified forward to the latest "last_checked" date in the data;
- lists every published data file of the database as a DataDownload (CSV in
  site/<db>/data/, JSON in /api/v1/datasets/<db>/), not only the main tables;
- gives each database its own identifier. The pages all carried the collection's
  Zenodo concept DOI as "identifier", which tells Google that ten different
  datasets are the same one. The DOI now goes in "isPartOf" (a URL, which Google
  accepts there) and in "citation"; "identifier" is the database's own address;
- adds Dataset markup to /international-standards/ and /ratifications/, which
  publish open data but had none;
- makes the /databases/ catalogue list every database page under "dataset".

tools/checks/dataset_markup.py checks the result in CI.
"""
import datetime
import json
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, BY_ISO2, DATA, ROOT, SITE, ld_blocks, name, read_csv  # noqa: E402

CITE = json.loads((ROOT / "tools" / "citation.json").read_text(encoding="utf-8"))
DOI_URL = "https://doi.org/" + CITE["doi"]
RELEASE = CITE["collection_version"]
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
ORG = {"@type": "Organization", "name": "Institute for Migrant Rights", "alternateName": "IMR", "url": f"{BASE}/"}
CATALOG = {"@type": "DataCatalog", "name": "Migration Jurisprudence from the South", "url": f"{BASE}/databases/"}
CITATION = (f"Institute for Migrant Rights. {CITE['collection_title']}. Version {RELEASE}. Zenodo. {DOI_URL}")
TODAY = datetime.date.today().isoformat()

# How each database was made. Flat and factual.
CODED = ("Doctrinal coding of official legal texts (statutes, regulations, treaties and their ratification "
         "records) against a published codebook, with the source of each coding recorded")
TECHNIQUE = {
    "court-decisions": "Collection of decisions from official court websites and legal information institutes; "
                       "coding of each decision against a published codebook (court, forum, stage of migration, "
                       "outcome, arguments, follow-up), with a link to the official source",
    "migration-law": CODED + "; norms ranked by binding quality and relevance to migrant and farm workers",
    "migration-law/national-laws": "Listing of national laws on migrant workers from official legislation "
                                   "databases and legal information institutes, each with a link to its source "
                                   "and a verification status",
    "gcc": CODED + "; population and employment figures from national statistics offices and UN DESA",
    "east-asia": CODED,
    "southeast-asia": CODED,
    "countries-of-origin": CODED + "; outflow figures from national migration agencies",
    "domestic-workers": CODED + " (provisions of ILO Convention No. 189)",
    "government-hate-speech": "Compilation of country-level indicators from published cross-national datasets; "
                              "legal frameworks classified against a published codebook",
    "government-hate-speech/elections": CODED + "; election results from official electoral bodies",
    "international-standards": "Rule-based tagging of each court decision and national law in the IMR databases "
                               "to ILO conventions, articles of the UN Migrant Workers Convention and objectives "
                               "of the Global Compact for Migration, with a published rule list and review sample",
    "ratifications": "Ratification records collected from ILO NORMLEX and the UN Treaty Collection and "
                     "rechecked weekly",
}

# Coverage computed from the data: (csv, date or year column, country column)
COVERAGE = {
    "court-decisions": ("court-decisions/decisions.csv", "date", "country"),
    "migration-law/national-laws": ("migration-law/national-laws.csv", "year", "s"),
    "domestic-workers": ("domestic-workers/instruments.csv", "year", None),
    "international-standards": ("court-decisions/decisions.csv", "date", "country"),
    "ratifications": ("ratifications/ratifications.csv", "date_ratified", "iso2"),
}
SPATIAL_FROM = {"domestic-workers": ("domestic-workers/codings.csv", "country")}

# Codebook and label column for variableMeasured
CODEBOOK = {
    "domestic-workers": ("domestic-workers/codebook.csv", "label"),
    "government-hate-speech": ("government-hate-speech/codebook.csv", "label"),
    "migration-law": ("migration-law/codebook.csv", "variable"),
    "migration-law/national-laws": ("migration-law/national-laws-codebook.csv", "variable"),
    "international-standards": ("international-standards/codebook.csv", "variable"),
    "ratifications": ("ratifications/codebook.csv", "column"),
}

KEYWORDS = {
    "migration-law/national-laws": ["migrant workers", "migration law", "labor law", "national legislation",
                                    "immigration law", "trafficking in persons", "refugee law", "Africa",
                                    "Middle East", "South Asia", "Pacific", "Americas", "comparative law"],
    "international-standards": ["migrant workers", "international labour standards", "ILO conventions",
                                "UN Migrant Workers Convention", "ICRMW", "Global Compact for Migration",
                                "court decisions", "national legislation", "comparative law"],
    "ratifications": ["treaty ratification", "ILO C97", "ILO C143", "ILO C189", "ILO C190",
                      "UN Migrant Workers Convention", "ICRMW", "migrant workers", "international law"],
}

# Files that are internal bookkeeping, not data for users
SKIP_FILES = {"duplicates"}
# Data folders published with each database (default: the database's own folder)
FOLDERS = {"migration-law": ["migration-law", "atlas"]}
# Files in a shared folder that belong to another database page
NOT_HERE = {"migration-law": ("national-laws",)}

# Pages that publish open data but had no Dataset markup
NEW = {
    "international-standards": "International standards for migrant workers: court decisions and national laws "
                               "tagged to ILO conventions, the UN Migrant Workers Convention and the Global "
                               "Compact for Migration",
    "ratifications": "Ratification tracker: ILO conventions C97, C143, C189, C190 and the UN Migrant Workers "
                     "Convention",
}


def is_dataset(o):
    t = o.get("@type") if isinstance(o, dict) else None
    return "Dataset" in (t if isinstance(t, list) else [t])


def top_datasets(obj):
    if isinstance(obj, list):
        for x in obj:
            yield from top_datasets(x)
    elif isinstance(obj, dict):
        if "@graph" in obj:
            yield from top_datasets(obj["@graph"])
        elif is_dataset(obj):
            yield obj


def years(rows, col):
    ys = sorted(int(m.group(0)) for r in rows for m in [re.match(r"(1[89]|20)\d\d", (r.get(col) or "").strip())] if m)
    ys = [y for y in ys if y <= int(TODAY[:4]) + 1]
    return f"{ys[0]}/{ys[-1]}" if ys else None


def places(rows, col):
    codes = sorted({c.strip() for r in rows for c in re.split(r"[;,]", r.get(col) or "") if re.fullmatch(r"[A-Z]{2}", c.strip())})
    names = sorted({name(c) for c in codes if c in BY_ISO2})  # states only, not regional courts
    return [{"@type": "Place", "name": n} for n in names] or None


# Data files whose last_checked dates stand for the database (default: its folder)
CHECKED = {"migration-law/national-laws": ["migration-law/national-laws.csv"]}


def latest_check(db):
    """Latest last_checked date in the database's data, not after today."""
    best = ""
    folder = DATA / db
    files = [DATA / f for f in CHECKED[db]] if db in CHECKED else (folder.glob("*.csv") if folder.is_dir() else [])
    for f in files:
        for r in read_csv(f):
            d = (r.get("last_checked") or "")[:10]
            if re.fullmatch(r"\d{4}-\d\d-\d\d", d) and best < d <= TODAY:
                best = d
    return best


def variables(db):
    """Variable labels, or, where the codebook names columns, PropertyValue with the definition."""
    path, col = CODEBOOK[db]
    out, seen = [], set()
    for r in read_csv(DATA / path):
        v = (r.get(col) or "").strip()
        if not v or v in seen:
            continue
        seen.add(v)
        d = (r.get("definition") or r.get("meaning") or "").strip()
        out.append({"@type": "PropertyValue", "name": v, "description": d} if d and col != "label" else v)
    return out or None


def downloads(db, taken):
    """Every published CSV of the database and its JSON twin in the API."""
    out = []
    for src in FOLDERS.get(db, [db]):
        out += _downloads(src, taken, NOT_HERE.get(db, ()))
    return out


def _downloads(db, taken, not_here):
    out = []
    folder = SITE / db / "data"
    api = SITE / "api" / "v1" / "datasets" / db
    for f in sorted(folder.glob("*")) if folder.is_dir() else []:
        if f.stem in SKIP_FILES or f.suffix not in (".csv", ".bib") or f.stem.startswith(not_here):
            continue
        u = f"{BASE}/{db}/data/{f.name}"
        if u not in taken:
            fmt = "text/csv" if f.suffix == ".csv" else "application/x-bibtex"
            out.append({"@type": "DataDownload", "name": f.name, "encodingFormat": fmt, "contentUrl": u})
        j = api / f"{f.stem}.json"
        ju = f"{BASE}/api/v1/datasets/{db}/{j.name}"
        if f.suffix == ".csv" and j.exists() and ju not in taken:
            out.append({"@type": "DataDownload", "name": f"{f.stem} (JSON)", "encodingFormat": "application/json",
                        "contentUrl": ju})
    return out


def db_of(page):
    rel = page.relative_to(SITE).parent
    return str(rel).replace("\\", "/")


def enrich(n, db, taken_elsewhere):
    url = n.get("url") or f"{BASE}/{db}/"
    n["url"] = url
    # identifier: the database's own, not the collection DOI shared by all
    ids = n.get("identifier")
    ids = [ids] if isinstance(ids, str) else list(ids or [])
    ids = [i for i in ids if CITE["doi"] not in str(i)]
    n["identifier"] = ids[0] if len(ids) == 1 else (ids or url)
    parts = n.get("isPartOf")
    parts = [parts] if parts and not isinstance(parts, list) else list(parts or [])
    if DOI_URL not in parts:
        parts.append(DOI_URL)
    n["isPartOf"] = parts[0] if len(parts) == 1 else parts
    n.setdefault("citation", CITATION)
    n.setdefault("version", RELEASE)
    n.setdefault("isAccessibleForFree", True)
    n["includedInDataCatalog"] = CATALOG
    n.setdefault("publisher", ORG)
    if db in TECHNIQUE:
        n.setdefault("measurementTechnique", TECHNIQUE[db])
    if not n.get("keywords") and db in KEYWORDS:
        n["keywords"] = KEYWORDS[db]
    if db in COVERAGE:
        path, dcol, ccol = COVERAGE[db]
        rows = read_csv(DATA / path)
        if not n.get("temporalCoverage") and years(rows, dcol):
            n["temporalCoverage"] = years(rows, dcol)
        if not n.get("spatialCoverage"):
            if db in SPATIAL_FROM:
                p2, c2 = SPATIAL_FROM[db]
                sp = places(read_csv(DATA / p2), c2)
            else:
                sp = places(rows, ccol) if ccol else None
            if sp:
                n["spatialCoverage"] = sp
    if not n.get("variableMeasured") and db in CODEBOOK:
        n["variableMeasured"] = variables(db)
    last = latest_check(db)
    if last and last > str(n.get("dateModified") or ""):
        n["dateModified"] = last
    dist = n.get("distribution") or []
    dist = dist if isinstance(dist, list) else [dist]
    have = {d.get("contentUrl") for d in dist if isinstance(d, dict)}
    dist += downloads(db, have | taken_elsewhere)
    for d in dist:
        if isinstance(d, dict):
            d.setdefault("@type", "DataDownload")
    if dist:
        n["distribution"] = dist
    return n


# ---------------------------------------------------------------- 1. new markup
for db, title in NEW.items():
    page = SITE / db / "index.html"
    if not page.exists():
        continue
    html = page.read_text(encoding="utf-8")
    if '"Dataset"' in html:
        continue
    m = re.search(r'<meta name="description" content="([^"]+)"', html)
    obj = {"@context": "https://schema.org", "@type": "Dataset", "name": title, "url": f"{BASE}/{db}/",
           "description": (m.group(1) if m else title), "license": LICENSE, "creator": ORG,
           "inLanguage": ["en", "id"]}
    block = '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"
    page.write_text(html.replace("</head>", block + "</head>", 1), encoding="utf-8")

# ---------------------------------------------------------------- 2. database pages
pages = []
for page in SITE.rglob("index.html"):
    rel = page.relative_to(SITE)
    if rel.parts[0] in ("api", "id", "press") or "d" in rel.parts[:-1] or len(rel.parts) > 3:
        continue
    html = page.read_text(encoding="utf-8")
    if '"Dataset"' not in html:
        continue
    if any(True for _s, _e, o in ld_blocks(html) for _ in top_datasets(o)):
        pages.append(page)

# downloads each page already lists, so a file is not claimed twice
claimed = {}
for page in pages:
    for _s, _e, o in ld_blocks(page.read_text(encoding="utf-8")):
        for n in top_datasets(o):
            for d in n.get("distribution") or []:
                if isinstance(d, dict) and d.get("contentUrl"):
                    claimed[d["contentUrl"]] = db_of(page)

catalogue = []
for page in sorted(pages):
    db = db_of(page)
    elsewhere = {u for u, owner in claimed.items() if owner != db}
    html = page.read_text(encoding="utf-8")
    out = html
    for start, end, obj in reversed(ld_blocks(html)):
        hits = list(top_datasets(obj))
        if not hits:
            continue
        for n in hits:
            enrich(n, db, elsewhere)
            catalogue.append({k: n[k] for k in ("@type", "name", "url", "description", "license", "creator")
                              if k in n})
        out = out[:start] + json.dumps(obj, ensure_ascii=False) + out[end:]
    if out != html:
        page.write_text(out, encoding="utf-8")

# ---------------------------------------------------------------- 3. the catalogue
cat_page = SITE / "databases" / "index.html"
if cat_page.exists() and catalogue:
    html = cat_page.read_text(encoding="utf-8")
    out = html
    for start, end, obj in reversed(ld_blocks(html)):
        if isinstance(obj, dict) and obj.get("@type") == "DataCatalog":
            obj.pop("hasPart", None)
            obj["dataset"] = sorted(catalogue, key=lambda d: d["url"])
            obj["identifier"] = DOI_URL
            obj["dateModified"] = max([obj.get("dateModified") or ""] + [latest_check(db_of(p)) for p in pages])
            out = out[:start] + json.dumps(obj, ensure_ascii=False) + out[end:]
    cat_page.write_text(out, encoding="utf-8")

# ---------------------------------------------------------------- 4. citation blocks
# The "How to cite" blocks read version and date from the page's Dataset markup,
# which this step may have moved forward; render them again so they match.
sys.path.insert(0, str(ROOT / "tools"))
import cite_blocks  # noqa: E402

collection_meta = cite_blocks.meta_of((SITE / "databases" / "index.html").read_text(encoding="utf-8"))
for cp in cite_blocks.CFG["pages"]:
    f, old, new = cite_blocks.process(cp, collection_meta)
    if new != old:
        f.write_text(new, encoding="utf-8")

print(f"  dataset search: {len(pages)} database pages completed, {len(catalogue)} datasets in the catalogue")
