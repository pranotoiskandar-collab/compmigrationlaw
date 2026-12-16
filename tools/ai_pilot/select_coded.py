"""Choose the decisions for the two-AI check of coded values (approved by Pranoto Iskandar, 16 December 2026).

  AI_CHECK_SET=ai-check-coded python3 tools/ai_pilot/select_coded.py [--exclude ids.txt]

Takes every court decision that already carries coded values a machine can check against the judgment:
an outcome of won or lost, or status S (selected and coded) or P (published after a person checked it).
Leaves out the 100 pilot decisions (already double-coded) and, with --exclude, the human second-coding
items, so the human coders stay blind. Writes reliability/ai-check-coded/sample.csv. Nothing in data/ changes.
"""
import argparse
import csv

from common import PILOT, ROOT


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exclude")
    a = ap.parse_args()
    skip = set()
    if a.exclude:
        skip = {x.strip() for x in open(a.exclude, encoding="utf-8") if x.strip()}
    pilot = ROOT / "reliability" / "ai-pilot" / "sample.csv"
    if pilot.exists():
        with open(pilot, encoding="utf-8") as f:
            skip |= {r["id"] for r in csv.DictReader(f)}
    chosen = []
    for rel in ("data/court-decisions/decisions.csv", "data/court-decisions/hk-cfi-nonrefoulement.csv"):
        with open(ROOT / rel, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                url = (r.get("sources") or "").split("|")[0].strip()
                coded = r.get("outcome") in ("won", "lost") or r.get("status") in ("S", "P")
                if coded and url.startswith("http") and r["id"] not in skip:
                    chosen.append([r["id"], r["country"], r["court"], r["date"], r["status"], url])
    chosen.sort()
    PILOT.mkdir(parents=True, exist_ok=True)
    with open(PILOT / "sample.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "country", "court", "date", "status", "url"])
        w.writerows(chosen)
    print(f"{len(chosen)} coded decisions chosen ({len(skip)} pilot or second-coding ids left out)")


if __name__ == "__main__":
    main()
