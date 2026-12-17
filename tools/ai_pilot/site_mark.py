"""Write the list of decisions that get the "machine double-checked" mark on /court-decisions/.

A decision gets the mark only when Claude and Gemini, reading the judgment separately, gave the same
type of case (branch) and the same outcome (won or lost), and both match the code IMR publishes.
Stages are not part of the mark (see /data-quality/#machine). The mark is a machine check, not human
verification, and nothing in data/ is changed by it.

Usage: python3 tools/ai_pilot/site_mark.py RESULTS_DIR [RESULTS_DIR ...]
Each RESULTS_DIR holds claude-codes.csv and gemini-codes.csv of one set (copied from the branch
reliability-checks, folders reliability/ai-pilot and reliability/ai-check-coded).
Writes site/court-decisions/ai-check.js.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def codes(path):
    with open(path, encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def main(dirs):
    imr = {}
    for rel in ("data/court-decisions/decisions.csv", "data/court-decisions/hk-cfi-nonrefoulement.csv"):
        with open(ROOT / rel, encoding="utf-8") as f:
            imr.update({r["id"]: r for r in csv.DictReader(f)})
    marked, checked = [], 0
    for d in dirs:
        c, g = codes(Path(d) / "claude-codes.csv"), codes(Path(d) / "gemini-codes.csv")
        for i in sorted(set(c) & set(g)):
            checked += 1
            m = imr.get(i)
            if not m or m["outcome"] not in ("won", "lost"):
                continue
            if c[i]["branch"] == g[i]["branch"] == m["branch"] and c[i]["outcome"] == g[i]["outcome"] == m["outcome"]:
                marked.append(i)
    out = ROOT / "site/court-decisions/ai-check.js"
    out.write_text("/* Decisions marked \"machine double-checked\": two AI models (Claude and Gemini) read the judgment "
                   "separately and both gave the same type of case and outcome as IMR's code. Machine check, not human "
                   "verification. Made by tools/ai_pilot/site_mark.py; see /data-quality/#machine. */\n"
                   "window.CD_AICHECK=" + json.dumps({"date": "2026-12-17", "checked": checked, "ids": sorted(set(marked))},
                                                     separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"{checked} decisions read by both AIs; {len(set(marked))} marked")


if __name__ == "__main__":
    main(sys.argv[1:])
