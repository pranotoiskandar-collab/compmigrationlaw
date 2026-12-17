"""Compare the two AI codings and write the results of the pilot.

Reads reliability/ai-pilot/claude-codes.csv and gemini-codes.csv. Writes:
  agreements.csv     decisions where both AIs gave the same branch, outcome and stages
                     ("machine pre-check": two machines agree; still NOT human verification)
  disagreements.csv  decisions where they differ, for a person to read against the judgment
  summary.md         agreement rates and Cohen's kappa between the two machines, per variable
The kappa here measures agreement between two AIs only. It is not the human second coding and
must never be reported as such. Nothing in data/ is changed.
"""
import collections
import csv

from common import ONLY, OUT, PILOT, ROOT, SET, codebook_version


def kappa(a, b):
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def read(name, folder=PILOT):
    p = folder / name
    if not p.exists():
        return {}
    with open(p, encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def stages_only():
    """Stages asked again under the newest codebook, on the same decisions: how far do the two AIs agree now,
    and how does that compare with the earlier run (same decisions, earlier codebook)?"""
    c, g = read("claude-codes.csv", OUT), read("gemini-codes.csv", OUT)
    c0, g0 = read("claude-codes.csv"), read("gemini-codes.csv")
    sample = read("sample.csv")
    ids = sorted(set(c) & set(g))
    old = [i for i in ids if i in c0 and i in g0]
    differ = [i for i in ids if c[i]["stages"] != g[i]["stages"]]
    with open(OUT / "stages-disagreements.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "url", "claude_stages", "gemini_stages", "claude_reason", "gemini_reason"])
        for i in differ:
            w.writerow([i, sample.get(i, {}).get("url", ""), c[i]["stages"], g[i]["stages"], c[i]["reason"], g[i]["reason"]])

    def line(label, a, b):
        same = sum(x == y for x, y in zip(a, b))
        return f"| {label} | {same} of {len(a)} | {same / len(a):.0%} | {kappa(a, b):.2f} |" if a else f"| {label} | 0 | - | - |"

    ver = codebook_version()
    L = [f"# Stages asked again under Codebook {ver}: {SET}", "",
         "**Machine checks, not human verification.** Claude and Google Gemini each coded only `stages` again, from "
         f"the same judgment texts, following section 4.8 of Codebook {ver}. Neither saw the other's answers or "
         "IMR's codes. Nothing in the data was changed. Kappa here is between two machines, not people.", "",
         "| Run | Same answer | Agreement | Cohen's kappa (machine vs machine) |", "|---|---|---|---|",
         line(f"Earlier run (same decisions, earlier codebook)", [c0[i]["stages"] for i in old], [g0[i]["stages"] for i in old]),
         line(f"This run (Codebook {ver})", [c[i]["stages"] for i in old], [g[i]["stages"] for i in old])]
    if len(old) != len(ids):
        L.append(line(f"This run, all {len(ids)} decisions", [c[i]["stages"] for i in ids], [g[i]["stages"] for i in ids]))
    L += ["", f"Decisions where the two AIs still give different stages: {len(differ)} (stages-disagreements.csv)."]
    (OUT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def imr_codes():
    """IMR's own codes, read only here, after both AIs have answered (neither AI ever sees them)."""
    out = {}
    for rel in ("data/court-decisions/decisions.csv", "data/court-decisions/hk-cfi-nonrefoulement.csv"):
        with open(ROOT / rel, encoding="utf-8") as f:
            out.update({r["id"]: r for r in csv.DictReader(f)})
    return out


def promise_only():
    """Written-law pilot: do the two AIs give the same three answers? Machine sorting only, not codes."""
    c, g = read("claude-codes.csv", OUT), read("gemini-codes.csv", OUT)
    sample = read("sample.csv")
    ids = sorted(set(c) & set(g))
    qs = ("relied", "facts_found", "remedy")
    rows = []
    for i in ids:
        diffs = [q for q in qs if c[i][q] != g[i][q]]
        unclear = any("unclear" in (c[i][q], g[i][q]) for q in qs)
        row = {"id": i, "pool": sample.get(i, {}).get("pool", ""), "url": sample.get(i, {}).get("url", ""),
               "queue": "read first" if diffs or unclear else "read later (two AIs agree)",
               "differs_on": ";".join(diffs)}
        for q in qs:
            row[f"claude_{q}"], row[f"gemini_{q}"] = c[i][q], g[i][q]
        row["claude_quote"], row["gemini_quote"], row["claude_reason"] = c[i]["operative_quote"], g[i]["operative_quote"], c[i]["reason"]
        rows.append(row)
    rows.sort(key=lambda r: (r["queue"] != "read first", r["pool"], r["id"]))
    with open(OUT / "reading-queue.csv", "w", encoding="utf-8", newline="") as f:
        if rows:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    L = ["# Written-law pilot: machine sorting of the reading queue", "",
         "**Machine sorting, not codes.** Claude and Google Gemini each answered three questions about one written "
         "protection, without seeing each other's answers. A person reads and codes every decision; decisions where the "
         "machines differ or cannot tell are read first. Nothing in the data was changed.", "",
         f"Decisions answered by both: {len(ids)}. Read first: {sum(r['queue'] == 'read first' for r in rows)}.", "",
         "| Question | Same answer | Agreement |", "|---|---|---|"]
    for q in qs:
        same = sum(c[i][q] == g[i][q] for i in ids)
        L.append(f"| {q} | {same} of {len(ids)} | {same / len(ids):.0%} |" if ids else f"| {q} | 0 | - |")
    (OUT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main():
    if ONLY == "promise":
        return promise_only()
    if ONLY == "stages":
        return stages_only()
    c, g = read("claude-codes.csv"), read("gemini-codes.csv")
    imr = imr_codes()
    sample = read("sample.csv")
    ids = sorted(set(c) & set(g))
    agree, differ = [], []
    for i in ids:
        diffs = [v for v in ("branch", "outcome", "stages") if c[i][v] != g[i][v]]
        unclear = "unclear" in (c[i]["outcome"], g[i]["outcome"])
        row = {"id": i, "url": sample.get(i, {}).get("url", ""), "imr_status": sample.get(i, {}).get("status", ""),
               "imr_outcome": imr.get(i, {}).get("outcome", "")}
        for v in ("branch", "outcome", "stages"):
            row[f"claude_{v}"], row[f"gemini_{v}"] = c[i][v], g[i][v]
        row["claude_quote"], row["gemini_quote"] = c[i]["operative_quote"], g[i]["operative_quote"]
        if diffs or unclear:
            row["differs_on"] = ";".join(diffs + (["an AI could not tell the outcome"] if unclear else []))
            differ.append(row)
        else:
            row["label"] = "machine pre-check (two AIs agree; not human verification)"
            agree.append(row)
    for name, rows in (("agreements.csv", agree), ("disagreements.csv", differ)):
        with open(PILOT / name, "w", encoding="utf-8", newline="") as f:
            if rows:
                w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
                w.writeheader()
                w.writerows(rows)
    # Where IMR already has won or lost: do the two AIs, when they agree with each other, agree with IMR?
    both = [i for i in ids if imr.get(i, {}).get("outcome") in ("won", "lost")
            and c[i]["outcome"] == g[i]["outcome"] and c[i]["outcome"] in ("won", "lost")]
    against = [i for i in both if c[i]["outcome"] != imr[i]["outcome"]]
    with open(PILOT / "both-ais-differ-from-imr.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "url", "imr_outcome", "both_ais_outcome", "claude_quote", "gemini_quote", "claude_reason"])
        for i in against:
            w.writerow([i, sample.get(i, {}).get("url", ""), imr[i]["outcome"], c[i]["outcome"],
                        c[i]["operative_quote"], g[i]["operative_quote"], c[i]["reason"]])
    title = "Two-AI coding pilot" if SET == "ai-pilot" else "Two-AI check of coded decisions"
    L = [f"# {title}: results", "",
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
    with_imr = sum(imr.get(i, {}).get("outcome") in ("won", "lost") for i in ids)
    L += ["", f"Decisions where IMR already has won or lost: {with_imr}. Both AIs give the same won/lost answer: "
          f"{len(both)}. Of those, both AIs differ from IMR's code: {len(against)} "
          "(listed in both-ais-differ-from-imr.csv, to be read first by a person). A difference is a reason to look, "
          "not proof that IMR's code is wrong."]
    (PILOT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
