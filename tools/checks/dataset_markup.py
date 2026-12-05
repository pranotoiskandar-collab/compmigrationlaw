"""Check that every schema.org Dataset in the built site has the fields Google wants.

Google Dataset rich results need "description" (50 to 5,000 characters) and
recommend "license" and "creator". The check reads every JSON-LD block of every
page, follows nested objects (isPartOf, hasPart, dataset, ...) and fails if any
Dataset lacks one of them, or if a JSON-LD block does not parse.

It also fails when a Dataset's "isPartOf" or "hasPart" holds anything but a URL
or a Dataset (Search Console, 4 Dec 2026: 'Invalid object type for field
"isPartOf"' for a DataCatalog there; a catalogue goes in "includedInDataCatalog"),
or when "includedInDataCatalog" is not a DataCatalog.

The top-level Dataset of each database page must also carry Google's recommended
fields (tools/publish/96_dataset_search.py fills them): url, identifier, keywords,
version, dateModified, temporalCoverage, spatialCoverage, variableMeasured,
measurementTechnique, includedInDataCatalog, and at least one DataDownload with
encodingFormat and contentUrl. No two database pages may share an identifier:
Google treats Datasets with the same identifier as one dataset.

    python3 tools/checks/dataset_markup.py --site site
"""
import argparse
import collections
import json
import pathlib
import re
import sys

RX = re.compile(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", re.S | re.I)


def nodes(o, path=""):
    if isinstance(o, list):
        for x in o:
            yield from nodes(x, path)
    elif isinstance(o, dict):
        yield path or "/", o
        for k, v in o.items():
            yield from nodes(v, path if k == "@graph" else f"{path}/{k}")


def is_type(o, name):
    t = o.get("@type")
    return name in (t if isinstance(t, list) else [t])


def type_name(v):
    return str(v.get("@type")) if isinstance(v, dict) else type(v).__name__


RECOMMENDED = ("url", "identifier", "keywords", "version", "dateModified", "temporalCoverage",
               "spatialCoverage", "variableMeasured", "measurementTechnique", "includedInDataCatalog",
               "distribution")
# Fields a database may lack for a stated reason (page path: fields)
EXEMPT = {
    # A compilation of indicators from several sources and periods; no single period to state.
    "government-hate-speech/index.html": {"temporalCoverage"},
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="site")
    site = pathlib.Path(ap.parse_args().site)
    problems, example, count = collections.Counter(), {}, 0
    ids = collections.defaultdict(set)
    for page in site.rglob("*.html"):
        html = page.read_text(encoding="utf-8", errors="ignore")
        if "ld+json" not in html:
            continue
        rel = str(page.relative_to(site))
        for m in RX.finditer(html):
            try:
                obj = json.loads(m.group(1))
            except ValueError:
                problems[("JSON-LD does not parse", "")] += 1
                example.setdefault(("JSON-LD does not parse", ""), rel)
                continue
            for path, n in nodes(obj):
                t = n.get("@type")
                if "Dataset" not in (t if isinstance(t, list) else [t]):
                    continue
                count += 1
                d = n.get("description")
                issues = []
                if not isinstance(d, str) or not 50 <= len(d.strip()) <= 5000:
                    issues.append("description missing or not 50-5000 characters")
                if not n.get("license"):
                    issues.append("license missing")
                if not n.get("creator"):
                    issues.append("creator missing")
                for field in ("isPartOf", "hasPart"):
                    vals = n.get(field, [])
                    for v in vals if isinstance(vals, list) else [vals]:
                        if not (isinstance(v, str) or (isinstance(v, dict) and is_type(v, "Dataset"))):
                            issues.append(f"{field} is a {type_name(v)}, not a URL or Dataset")
                cats = n.get("includedInDataCatalog", [])
                for v in cats if isinstance(cats, list) else [cats]:
                    if not (isinstance(v, dict) and is_type(v, "DataCatalog")):
                        issues.append(f"includedInDataCatalog is a {type_name(v)}, not a DataCatalog")
                if path == "/" and "/d/" not in rel and not rel.startswith(("id/", "api/")):
                    for f in RECOMMENDED:
                        if not n.get(f) and f not in EXEMPT.get(rel, ()):
                            issues.append(f"database page lacks {f}")
                    for dd in n.get("distribution") or []:
                        if not (isinstance(dd, dict) and dd.get("contentUrl") and dd.get("encodingFormat")):
                            issues.append("DataDownload without contentUrl or encodingFormat")
                    for i in n.get("identifier") if isinstance(n.get("identifier"), list) else [n.get("identifier")]:
                        if i:
                            ids[str(i)].add(rel)
                for i in issues:
                    problems[(i, path)] += 1
                    example.setdefault((i, path), rel)
    for i, rels in ids.items():
        if len(rels) > 1:
            key_ = (f"identifier {i} shared by {len(rels)} database pages", "/")
            problems[key_] += 1
            example.setdefault(key_, sorted(rels)[0])
    print(f"Dataset markup: {count} Dataset objects checked")
    for (issue, path), c in problems.most_common():
        print(f"  {c:>5}  {issue} at {path or '/'} (e.g. {example[(issue, path)]})")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
