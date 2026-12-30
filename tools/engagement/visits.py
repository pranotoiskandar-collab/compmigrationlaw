"""Per-visit engagement for theimr.org: the ladder for whole visits, and the paths people take.

The weekly scorecard (scorecard.py) counts events. This script follows each visit from start to end, using
GoatCounter's CSV export, which gives every hit an anonymous visit number (it changes every 8 hours and says
nothing about who the visitor is). It prints only totals; the raw export is read in memory and never saved.

It needs the GoatCounter API token "engagement-scorecard (read + export)" (secretariat@theimr.org account):
- in a cloud session, saved as a network secret for theimr.goatcounter.com (header Authorization: Bearer ...);
  the proxy adds it, so the script sends a placeholder;
- elsewhere, in the environment variable GOATCOUNTER_TOKEN.
Never put the token in this repository.

It also needs the GoatCounter setting "Individual pageviews" (Settings > Data collection) switched on:
without it GoatCounter keeps only totals and every export is empty. Visits are stored from the day it is switched on.

    python3 tools/engagement/visits.py 2026-12-16 2026-12-22

Steps and cleaning rules: docs/engagement-measurement.md.
"""
import argparse
import collections
import csv
import gzip
import io
import json
import os
import sys
import time
import urllib.request

BASE = "https://theimr.goatcounter.com/api/v0"
TOKEN = os.environ.get("GOATCOUNTER_TOKEN", "placeholder-added-by-proxy")
TEAM_COUNTRY = "AE"
SPAM_REFS = ("aocr.org",)

READ = ("event/read/", "event/scroll/")
USE = ("event/download", "event/tool/", "event/ask/", "event/trafficking-check/start", "event/out/")
ACT = ("event/help/", "event/helpful/yes", "event/helpful/suggested")
ACT_PAGES = ("/legal-clinic/thanks", "/volunteer/thanks", "/open-data/thanks", "/support/thanks")
STEPS = ["1 Arrive", "2 Read", "3 Explore", "4 Use", "5 Act"]


def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + TOKEN, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def export_rows(export_id=None):
    """Start a CSV export of every hit (or reuse one), wait for it, and return its rows (in memory only).
    GoatCounter allows only a few exports in a short time (HTTP 429): reuse the id printed by an earlier run."""
    if export_id:
        ex = {"id": export_id}
    else:
        ex = json.loads(call("POST", "/export", {"format": "csv"}))
    print(f"(GoatCounter export {ex['id']}; reuse it with --export {ex['id']})", file=sys.stderr)
    for _ in range(90):
        time.sleep(10)
        ex = json.loads(call("GET", f"/export/{ex['id']}"))
        if ex.get("finished_at"):
            break
    else:
        raise SystemExit("The export did not finish within 15 minutes; try again later.")
    data = gzip.decompress(call("GET", f"/export/{ex['id']}/download")).decode("utf-8")
    return list(csv.DictReader(io.StringIO(data)))


def step(hits):
    """Highest ladder step one visit reached."""
    paths = [h["path"] for h in hits]
    views = [p for p, h in zip(paths, hits) if not h["event"]]
    if any(p.startswith(ACT) for p in paths) or any(v.startswith(ACT_PAGES) for v in views):
        return 4
    if any(p.startswith(USE) for p in paths):
        return 3
    if len(set(views)) >= 2 or any(p.startswith(("event/search/", "event/role/")) for p in paths):
        return 2
    if any(p.startswith(READ) for p in paths):
        return 1
    return 0


def source(ref):
    r = (ref or "").lower()
    if not r:
        return "(unknown)"
    if "google" in r:
        return "Google"
    if any(x in r for x in ("chatgpt", "perplexity", "copilot", "gemini", "claude.ai")):
        return "Chatbots"
    return ref


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("start", help="first day, YYYY-MM-DD (UTC)")
    ap.add_argument("end", help="last day, YYYY-MM-DD (UTC)")
    ap.add_argument("--export", type=int, help="reuse an earlier export by its id")
    a = ap.parse_args()

    visits = collections.defaultdict(list)
    removed = collections.Counter()
    rows = export_rows(a.export)
    if not rows:
        raise SystemExit("The export is empty: switch on Settings > Data collection > Individual pageviews in GoatCounter.")
    for r in rows:
        day = r["Date"][:10]
        if not (a.start <= day <= a.end):
            continue
        path = r[next(k for k in r if k.endswith("Path"))]
        ref = r.get("Referrer", "")
        if r.get("Bot", "0") not in ("", "0"):
            removed["Marked as bot by GoatCounter"] += 1
            continue
        if r.get("Location", "").startswith(TEAM_COUNTRY):
            removed["Our team (United Arab Emirates)"] += 1
            continue
        if "deploy-preview" in ref or any(s in ref for s in SPAM_REFS):
            removed["Test pages and spam sources"] += 1
            continue
        if path.startswith("/report") or "/report/" in path:
            removed["/report page"] += 1
            continue
        visits[r["Session"]].append({"path": path, "event": r["Event"] == "true", "ref": ref, "date": r["Date"]})

    ladder = collections.Counter()
    by_source = collections.defaultdict(collections.Counter)
    entries = collections.Counter()
    pairs = collections.Counter()
    pages_per = []
    for hits in visits.values():
        hits.sort(key=lambda h: h["date"])
        views = [h for h in hits if not h["event"]]
        if not views:
            continue
        s = step(hits)
        ladder[s] += 1
        src = source(views[0]["ref"])
        by_source[src][s] += 1
        entries[views[0]["path"]] += 1
        pages_per.append(len(views))
        for x, y in zip(views, views[1:]):
            if x["path"] != y["path"]:
                pairs[(x["path"], y["path"])] += 1

    n = sum(ladder.values())
    print(f"# Whole visits, {a.start} to {a.end} (UTC)\n")
    print(f"Visits: {n}. Removed hits: " + ", ".join(f"{k} {v}" for k, v in removed.items()) + ".\n")
    print("| Highest step reached | Visits | Share | Reached this step or higher |\n| --- | --- | --- | --- |")
    for i, name in enumerate(STEPS):
        up = sum(ladder[j] for j in range(i, 5))
        print(f"| {name} | {ladder[i]} | {100 * ladder[i] / n:.0f}% | {100 * up / n:.0f}% |" if n else f"| {name} | 0 | - | - |")
    if pages_per:
        pages_per.sort()
        print(f"\nPages per visit: median {pages_per[len(pages_per) // 2]}, "
              f"{100 * sum(1 for p in pages_per if p >= 2) / len(pages_per):.0f}% of visits opened 2 or more pages.\n")
    print("| First source | Visits | Reached step 3 or higher |\n| --- | --- | --- |")
    for src, c in sorted(by_source.items(), key=lambda kv: -sum(kv[1].values()))[:12]:
        t = sum(c.values())
        print(f"| {src} | {t} | {100 * sum(c[j] for j in (2, 3, 4)) / t:.0f}% |")
    print("\n| Entry page | Visits |\n| --- | --- |")
    for p, c in entries.most_common(10):
        print(f"| {p} | {c} |")
    print("\n| Most common next step (from, to) | Visits |\n| --- | --- |")
    for (x, y), c in pairs.most_common(10):
        print(f"| {x} → {y} | {c} |")


if __name__ == "__main__":
    main()
