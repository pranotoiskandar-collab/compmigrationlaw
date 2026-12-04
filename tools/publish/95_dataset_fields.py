"""Every schema.org Dataset on the site carries description, license and creator.

Google Search Console (Dataset rich results) reported, on 3 Dec 2026:
  critical      Missing field "description"
  non-critical  Missing field "license", Missing field "creator"
The database pages themselves were complete. The gaps were the short Dataset
references nested in other markup: "isPartOf" on every decision page and the
"hasPart"/"dataset" lists of the catalogue on /databases/. Google reads each of
them as a Dataset of its own.

This step runs after every other step that writes Dataset markup and fills any
Dataset node, at any depth, that lacks these fields:
- description: the description of the database page with the same URL, or a
  generated academic description when no such page exists (Google wants 50+ chars);
- license: CC BY 4.0 (LICENSE.md: data/ and site/ text are CC BY 4.0);
- creator: the Institute for Migrant Rights only (citations name IMR alone).

It also keeps "isPartOf" and "hasPart" on a Dataset to the types Google accepts
there: a URL or another Dataset. Search Console reported on 4 Dec 2026
'Invalid object type for field "isPartOf"' for Datasets whose isPartOf was the
DataCatalog "Migration Jurisprudence from the South". A catalogue belongs in
"includedInDataCatalog", so the step moves it there; any other non-Dataset
object is replaced by its URL (or dropped if it has none).

tools/checks/dataset_markup.py checks the built site in CI.
"""
import json
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, SITE, ld_blocks  # noqa: E402

LICENSE = "https://creativecommons.org/licenses/by/4.0/"
ORG = {"@type": "Organization", "name": "Institute for Migrant Rights", "alternateName": "IMR", "url": f"{BASE}/"}
MIN = 50


def is_dataset(o):
    t = o.get("@type")
    return "Dataset" in (t if isinstance(t, list) else [t])


def nodes(o):
    if isinstance(o, list):
        for x in o:
            yield from nodes(x)
    elif isinstance(o, dict):
        yield o
        for v in o.values():
            yield from nodes(v)


def key(url):
    return (url or "").split("#")[0].split("?")[0].rstrip("/")


def good(desc):
    return isinstance(desc, str) and len(desc.strip()) >= MIN


pages = [p for p in SITE.rglob("*.html") if "api" not in p.relative_to(SITE).parts[:1]]

# 1. Descriptions of the database pages, by URL (English pages first, so they win).
known = {}
for page in sorted(pages, key=lambda p: p.relative_to(SITE).parts[:1] == ("id",)):
    html = page.read_text(encoding="utf-8")
    if '"Dataset"' not in html:
        continue
    for _s, _e, obj in ld_blocks(html):
        for n in nodes(obj):
            if isinstance(n, dict) and is_dataset(n) and n.get("url") and good(n.get("description")):
                known.setdefault(key(n["url"]), n["description"].strip())


def fallback(n):
    name = (n.get("name") or "IMR database").strip()
    return (f"{name}: a dataset in Migration Jurisprudence from the South, the open comparative research "
            f"databases of the Institute for Migrant Rights on the law governing migrant workers, "
            f"coded from official legal sources.")


def has_type(o, name):
    t = o.get("@type") if isinstance(o, dict) else None
    return name in (t if isinstance(t, list) else [t])


def fix_parts(n):
    """Dataset isPartOf / hasPart may only hold URLs or Datasets (Google Dataset docs)."""
    changed = False
    for field in ("isPartOf", "hasPart"):
        if field not in n:
            continue
        vals = n[field] if isinstance(n[field], list) else [n[field]]
        keep, moved = [], False
        for v in vals:
            if isinstance(v, str) or (isinstance(v, dict) and is_dataset(v)):
                keep.append(v)
                continue
            moved = True
            if field == "isPartOf" and has_type(v, "DataCatalog"):
                n.setdefault("includedInDataCatalog", v)
            elif isinstance(v, dict) and v.get("url"):
                keep.append(v["url"])
        if not moved:
            continue
        changed = True
        if not keep:
            del n[field]
        else:
            n[field] = keep if len(keep) > 1 else keep[0]
    return changed


def fill(obj):
    changed = False
    for n in nodes(obj):
        if not (isinstance(n, dict) and is_dataset(n)):
            continue
        if fix_parts(n):
            changed = True
        if not good(n.get("description")):
            n["description"] = known.get(key(n.get("url")), fallback(n))
            changed = True
        if not n.get("license"):
            n["license"] = LICENSE
            changed = True
        if not n.get("creator"):
            n["creator"] = ORG
            changed = True
    return changed


n_pages = 0
for page in pages:
    html = page.read_text(encoding="utf-8")
    if '"Dataset"' not in html:
        continue
    out = html
    for start, end, obj in reversed(ld_blocks(html)):
        if fill(obj):
            out = out[:start] + json.dumps(obj, ensure_ascii=False) + out[end:]
    if out != html:
        page.write_text(out, encoding="utf-8")
        n_pages += 1
print(f"  dataset fields: description/license/creator filled on {n_pages} pages ({len(known)} database descriptions)")
