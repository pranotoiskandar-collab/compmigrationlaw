"""Choose the pilot sample: about 100 decisions whose full official judgment text opened in the source check.

  python3 tools/ai_pilot/select_sample.py --results reliability/source-results.csv [--exclude ids.txt] [--n 100]

Only decisions whose source opened AND contained our case number are eligible (so the text is the
judgment itself). The sample is spread over the sites the texts come from (at most 8 per site) and
mixes entries that already carry a won/lost outcome with entries that do not. --exclude takes a file of ids to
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
    # Half from entries that already carry a won/lost outcome (most of them set while crawling and never
    # checked by a person), so the pilot also gives an early error rate for those outcomes; the other half
    # from the rest. At most --per-site decisions from one website, so no single court dominates.
    # IMR's outcome is never shown to either AI.
    per_host = collections.Counter()

    def draw(want, keep):
        got = []
        hosts = sorted(pool)
        lists = {}
        for h in hosts:
            ids = sorted(i for i in pool[h] if keep(i))
            rnd.shuffle(ids)
            lists[h] = ids
        while len(got) < want and any(lists[h] and per_host[h] < a.per_site for h in hosts):
            for h in rnd.sample(hosts, len(hosts)):  # one per site per round, in random order
                if len(got) >= want:
                    break
                if lists[h] and per_host[h] < a.per_site:
                    got.append(lists[h].pop())
                    per_host[h] += 1
        return got

    chosen = draw(a.n // 2, lambda i: dec[i]["outcome"] in ("won", "lost"))
    taken = set(chosen)
    chosen += draw(a.n - len(chosen), lambda i: i not in taken and dec[i]["outcome"] not in ("won", "lost"))
    chosen = sorted(chosen[: a.n])
    PILOT.mkdir(parents=True, exist_ok=True)
    with open(PILOT / "sample.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "country", "court", "date", "status", "url"])
        for i in chosen:
            d = dec[i]
            w.writerow([i, d["country"], d["court"], d["date"], d["status"], d["sources"].split("|")[0].strip()])
    print(f"{len(chosen)} decisions from {len({urllib.parse.urlsplit(dec[i]['sources'].split('|')[0].strip()).hostname for i in chosen})} sites; "
          f"{sum(dec[i]['outcome'] in ('won', 'lost') for i in chosen)} already carry a won/lost outcome")


if __name__ == "__main__":
    main()
