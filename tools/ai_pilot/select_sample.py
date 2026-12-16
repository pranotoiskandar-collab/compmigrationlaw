"""Choose the pilot sample: about 100 decisions whose full official judgment text opened in the source check.

  python3 tools/ai_pilot/select_sample.py --results reliability/source-results.csv [--exclude ids.txt] [--n 100]

Only decisions whose source opened AND contained our case number are eligible (so the text is the
judgment itself). The sample is spread over the sites the texts come from (at most 8 per site) and
mixes entries IMR has already coded (S or P) with candidates (C). --exclude takes a file of ids to
leave out (for example the human second-coding sample, so the two exercises never overlap).
Fixed seed, so the same inputs give the same sample. Writes reliability/ai-pilot/sample.csv.
"""
import argparse
import collections
import csv
import random
import urllib.parse

from common import PILOT, ROOT

SEED = 20261216


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--exclude")
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--per-site", type=int, default=8)
    a = ap.parse_args()
    skip = set()
    if a.exclude:
        skip = {x.strip() for x in open(a.exclude, encoding="utf-8") if x.strip()}
    dec = {}
    for rel in ("data/court-decisions/decisions.csv", "data/court-decisions/hk-cfi-nonrefoulement.csv"):
        with open(ROOT / rel, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                dec[r["id"]] = r
    pool = collections.defaultdict(list)
    with open(a.results, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["database"] != "court-decisions" or r["category"] != "live" or r["number_found"] != "yes":
                continue
            if r["id"] in skip or r["id"] not in dec:
                continue
            pool[urllib.parse.urlsplit(r["url"]).hostname].append(r["id"])
    rnd = random.Random(SEED)
    chosen = []
    for host in sorted(pool):
        ids = sorted(pool[host])
        rnd.shuffle(ids)
        coded = [i for i in ids if dec[i]["status"] in ("S", "P")]
        rest = [i for i in ids if dec[i]["status"] == "C"]
        take = (coded[: a.per_site // 2] + rest)[: a.per_site]
        chosen += take
    rnd.shuffle(chosen)
    chosen = sorted(chosen[: a.n])
    PILOT.mkdir(parents=True, exist_ok=True)
    with open(PILOT / "sample.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "country", "court", "date", "status", "url"])
        for i in chosen:
            d = dec[i]
            w.writerow([i, d["country"], d["court"], d["date"], d["status"], d["sources"].split("|")[0].strip()])
    print(f"{len(chosen)} decisions from {len({urllib.parse.urlsplit(dec[i]['sources'].split('|')[0].strip()).hostname for i in chosen})} sites; "
          f"{sum(dec[i]['status'] != 'C' for i in chosen)} already coded by IMR")


if __name__ == "__main__":
    main()
