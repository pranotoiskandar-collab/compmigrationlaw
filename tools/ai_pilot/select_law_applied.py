"""Draw the random sample for the "is the written law applied?" pilot (approved by Pranoto, 17 December 2026).

Up to 60 unread decisions (outcome still "unknown") from each of eight pools of Philippine, Taiwanese and
Hong Kong decisions, one pool per written protection. Fixed seed 20261217, so the draw can be repeated.
Items in the human second-coding samples are left out, so those coders stay blind.
Writes reliability/law-applied/sample.csv for the two-AI machine pre-check. Nothing in data/ changes.
  python3 tools/ai_pilot/select_law_applied.py [--exclude ids.txt]
"""
import argparse
import csv
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
SEED, PER_POOL = 20261217, 60


def pools(d):
    has = lambda v, labs: any(x in labs for x in v.split(";"))
    tw, ph, hk = (d[d.country == c] for c in ("TW", "PH", "HK"))
    return {
        "ph-money-claims": ph[ph.issues.apply(lambda v: has(v, {"wages", "dismissal", "dismissed"}))],
        "ph-seafarer-disability": ph[ph.issues.apply(lambda v: has(v, {"injury", "disability", "death"}))],
        "ph-trafficking-recruitment": ph[ph.issues.apply(lambda v: has(v, {"trafficking", "recruitment", "criminal"}))],
        "tw-wages-injury": tw[tw.name.str.contains("labour claim|unpaid wages|severance|occupational injury|wages", case=False)],
        "tw-employment-service-act": tw[tw.name.str.contains(r"\(Employment Service Act\)", regex=True)],
        "tw-detention-review": tw[tw.name.str.contains("detention", case=False)],
        "hk-nonrefoulement": hk[hk.issues.str.contains("nonrefoulement")],
        "hk-other": hk[~hk.issues.str.contains("nonrefoulement")],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exclude", help="file of ids to leave out (human second-coding items)")
    a = ap.parse_args()
    skip = set()
    if a.exclude:
        skip = {x.strip() for x in open(a.exclude, encoding="utf-8") if x.strip()}
    d = pd.read_csv(ROOT / "data/court-decisions/decisions.csv", keep_default_na=False, low_memory=False)
    taken, rows = set(), []
    for name, s in pools(d).items():
        s = s[(s.outcome == "unknown") & ~s.id.isin(skip) & ~s.id.isin(taken) & (s.sources != "")]
        pick = s.sample(n=min(PER_POOL, len(s)), random_state=SEED)
        taken |= set(pick.id)
        for _, r in pick.iterrows():
            rows.append({"id": r.id, "country": r.country, "court": r.court, "date": r.date, "status": r.status,
                         "url": r.sources.split()[0], "pool": name, "pool_size": len(s)})
    out = ROOT / "reliability" / "law-applied"
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "sample.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(pd.DataFrame(rows).groupby("pool").size().to_string(), f"\n{len(rows)} decisions")


if __name__ == "__main__":
    main()
