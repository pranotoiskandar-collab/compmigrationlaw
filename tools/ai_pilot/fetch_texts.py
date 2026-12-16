"""Fetch the full judgment text for every decision in reliability/ai-pilot/sample.csv.

Runs on GitHub's machines (official court sites block IMR's cloud workspace). Writes
reliability/ai-pilot/texts/<id>.txt. Nothing in data/ is changed.
"""
import argparse
import csv
import datetime
import hashlib
import sys

from common import PILOT, ROOT

sys.path.insert(0, str(ROOT / "tools" / "reliability"))
from source_check import Fetcher, fetch_text  # noqa: E402

MAX_CHARS = 150_000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip", help="file of ids not to fetch (for example those GitHub already reached)")
    a = ap.parse_args()
    skip = set()
    if a.skip:
        skip = {x.strip() for x in open(a.skip, encoding="utf-8") if x.strip()}
    out = PILOT / "texts"
    out.mkdir(parents=True, exist_ok=True)
    f = Fetcher(per_host=2, timeout=40, delay=0.5)
    ok = 0
    manifest = []
    with open(PILOT / "sample.csv", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["id"] not in skip]
    # Texts fetched earlier on IMR's own computer (sites that block GitHub) arrive already unpacked in texts/,
    # with their own manifest; they are kept as they are and not fetched again.
    earlier = {}
    if (PILOT / "texts-manifest-imac.csv").exists():
        with open(PILOT / "texts-manifest-imac.csv", encoding="utf-8") as fh:
            earlier = {m["id"]: m for m in csv.DictReader(fh)}
    for r in rows:
        if r["id"] in earlier and (out / f"{r['id']}.txt").exists():
            manifest.append({k: earlier[r["id"]].get(k, "") for k in ("id", "url", "final_url", "fetched_utc", "sha256", "characters")})
            ok += 1
            print(f"ok    {r['id']}  fetched earlier on IMR's own computer")
            continue
        cat, code, final, text, note = fetch_text(f, r["url"])
        text = (text or "").strip()
        if cat == "live" and len(text) > 1500:
            text = text[:MAX_CHARS]
            (out / f"{r['id']}.txt").write_text(text, encoding="utf-8")
            manifest.append({"id": r["id"], "url": r["url"], "final_url": final,
                             "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                             "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), "characters": len(text)})
            ok += 1
            print(f"ok    {r['id']}  {len(text):,} characters")
        else:
            print(f"FAIL  {r['id']}  {cat} {code} {note} ({len(text)} characters)")
    # Which text, from where, when: so other studies can reuse exactly the same texts.
    with open(PILOT / "texts-manifest.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["id", "url", "final_url", "fetched_utc", "sha256", "characters"])
        w.writeheader()
        w.writerows(manifest)
    print(f"{ok} of {len(rows)} judgments fetched")


if __name__ == "__main__":
    main()
