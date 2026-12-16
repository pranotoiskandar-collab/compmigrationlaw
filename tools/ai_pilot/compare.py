"""Compare the two AI codings and write the results of the pilot.

Reads reliability/ai-pilot/claude-codes.csv and gemini-codes.csv. Writes:
  agreements.csv     decisions where both AIs gave the same branch, outcome and stages
                     ("machine double-checked": two machines agree; still NOT human verification)
  disagreements.csv  decisions where they differ, for a person to read against the judgment
  summary.md         agreement rates and Cohen's kappa between the two machines, per variable
The kappa here measures agreement between two AIs only. It is not the human second coding and
must never be reported as such. Nothing in data/ is changed.
"""
import collections
import csv

from common import PILOT


def kappa(a, b):
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def read(name):
    with open(PILOT / name, encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def main():
    c, g = read("claude-codes.csv"), read("gemini-codes.csv")
    sample = read("sample.csv")
    ids = sorted(set(c) & set(g))
    agree, differ = [], []
    for i in ids:
        diffs = [v for v in ("branch", "outcome", "stages") if c[i][v] != g[i][v]]
        unclear = "unclear" in (c[i]["outcome"], g[i]["outcome"])
        row = {"id": i, "url": sample.get(i, {}).get("url", ""), "imr_status": sample.get(i, {}).get("status", "")}
        for v in ("branch", "outcome", "stages"):
            row[f"claude_{v}"], row[f"gemini_{v}"] = c[i][v], g[i][v]
        row["claude_quote"], row["gemini_quote"] = c[i]["operative_quote"], g[i]["operative_quote"]
        if diffs or unclear:
            row["differs_on"] = ";".join(diffs + (["an AI could not tell the outcome"] if unclear else []))
            differ.append(row)
        else:
            row["label"] = "machine double-checked (two AIs agree; not human verification)"
            agree.append(row)
    for name, rows in (("agreements.csv", agree), ("disagreements.csv", differ)):
        with open(PILOT / name, "w", encoding="utf-8", newline="") as f:
            if rows:
                w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
                w.writeheader()
                w.writerows(rows)
    L = ["# Two-AI coding pilot: results", "",
         "**Machine checks, not human verification.** Claude and Google Gemini each coded the same decisions from the "
         "full judgment text, without seeing each other's answers or IMR's codes. Agreement between two machines does "
         "not make an entry correct, and nothing in the data was changed. This is separate from the human second "
         "coding (Cohen's kappa between people), which is still planned.", "",
         f"Decisions coded by both: {len(ids)}. Both agree on branch, outcome and stages: {len(agree)}. "
         f"Need a person: {len(differ)}.", "",
         "| Variable | Same answer | Agreement | Cohen's kappa (machine vs machine) |", "|---|---|---|---|"]
    for v in ("branch", "outcome", "stages"):
        a, b = [c[i][v] for i in ids], [g[i][v] for i in ids]
        same = sum(x == y for x, y in zip(a, b))
        k = kappa(a, b)
        L.append(f"| {v} | {same} of {len(ids)} | {same / len(ids):.0%} | {k:.2f} |" if ids else f"| {v} | 0 | - | - |")
    (PILOT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
