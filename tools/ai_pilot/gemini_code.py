"""Code each fetched judgment with Google Gemini (second, independent AI coder).

Needs the repository secret GEMINI_API_KEY. Picks the newest stable "Flash" model the key can use.
  python3 tools/ai_pilot/gemini_code.py --test    # only checks that the key works
  python3 tools/ai_pilot/gemini_code.py           # writes reliability/ai-pilot/gemini-codes.csv
These are machine codes, not human verification. Nothing in data/ is changed.
"""
import argparse
import csv
import os
import re
import sys
import time

import requests

from common import FIELDS, PILOT, instructions, parse_answer

API = "https://generativelanguage.googleapis.com/v1beta"


def key():
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    if not k:
        sys.exit("GEMINI_API_KEY is not set. Add it under Settings > Secrets and variables > Actions.")
    return k


def pick_model(k):
    want = os.environ.get("GEMINI_MODEL", "").strip()
    if want:
        return want
    r = requests.get(f"{API}/models", params={"key": k, "pageSize": 200}, timeout=30)
    r.raise_for_status()
    names = [m["name"].split("/", 1)[1] for m in r.json().get("models", [])
             if "generateContent" in m.get("supportedGenerationMethods", [])]
    flash = [n for n in names if re.fullmatch(r"gemini-\d+(\.\d+)?-flash", n)]
    if not flash:
        flash = [n for n in names if "flash" in n and "lite" not in n and "preview" not in n and "exp" not in n]
    if not flash:
        sys.exit("No Gemini Flash model is available to this key: " + ", ".join(names[:20]))
    return sorted(flash, key=lambda n: [float(x) for x in re.findall(r"\d+(?:\.\d+)?", n)[:1]] or [0])[-1]


def ask(k, model, prompt):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    for attempt in range(6):
        r = requests.post(f"{API}/models/{model}:generateContent", params={"key": k}, json=body, timeout=180)
        if r.status_code in (429, 500, 503):
            time.sleep(20 * (attempt + 1))  # free tier: wait out the per-minute limit
            continue
        r.raise_for_status()
        c = r.json().get("candidates", [])
        return "".join(p.get("text", "") for p in (c[0].get("content", {}).get("parts", []) if c else []))
    raise RuntimeError(f"Gemini kept refusing ({r.status_code}): {r.text[:200]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    k = key()
    model = pick_model(k)
    if a.test:
        reply = ask(k, model, 'Reply with this JSON and nothing else: {"ok": true}')
        print(f"Key works. Model: {model}. Test reply: {reply[:80]}")
        return
    guide = instructions()
    rows = []
    texts = sorted((PILOT / "texts").glob("*.txt"))
    for i, t in enumerate(texts, 1):
        raw = ask(k, model, guide + "\n\nJUDGMENT TEXT:\n" + t.read_text(encoding="utf-8"))
        d = parse_answer(raw) or {f: "" for f in FIELDS} | {"branch": "unclear", "outcome": "unclear", "reason": "no readable answer"}
        rows.append({"id": t.stem, "coder": f"Gemini ({model})", **d})
        print(f"{i}/{len(texts)} {t.stem}: {d['branch']}, {d['outcome']}, stages {d['stages']}")
        time.sleep(4)
    with open(PILOT / "gemini-codes.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "coder"] + FIELDS)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
