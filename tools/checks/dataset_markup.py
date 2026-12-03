"""Check that every schema.org Dataset in the built site has the fields Google wants.

Google Dataset rich results need "description" (50 to 5,000 characters) and
recommend "license" and "creator". The check reads every JSON-LD block of every
page, follows nested objects (isPartOf, hasPart, dataset, ...) and fails if any
Dataset lacks one of them, or if a JSON-LD block does not parse.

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="site")
    site = pathlib.Path(ap.parse_args().site)
    problems, example, count = collections.Counter(), {}, 0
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
                for i in issues:
                    problems[(i, path)] += 1
                    example.setdefault((i, path), rel)
    print(f"Dataset markup: {count} Dataset objects checked")
    for (issue, path), c in problems.most_common():
        print(f"  {c:>5}  {issue} at {path or '/'} (e.g. {example[(issue, path)]})")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
