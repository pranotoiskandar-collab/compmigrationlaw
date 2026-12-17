"""Code each fetched judgment with Google Gemini (second, independent AI coder).

Needs the repository secret GEMINI_API_KEY. Picks the newest stable "Flash" model the key can use.
  python3 tools/ai_pilot/gemini_code.py --test    # only checks that the key works
  python3 tools/ai_pilot/gemini_code.py           # writes reliability/ai-pilot/gemini-codes.csv
These are machine codes, not human verification. Nothing in data/ is changed.
"""
import argparse
import concurrent.futures
import csv
import os
import re
import sys
import threading
import time

import requests

from common import FIELDS, ONLY, OUT, PILOT, excerpt, instructions, parse_answer, promise_note

API = "https://generativelanguage.googleapis.com/v1beta"


def key():
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    if not k:
        sys.exit("GEMINI_API_KEY is not set. Add it under Settings > Secrets and variables > Actions.")
    return k


def candidates(k):
    want = os.environ.get("GEMINI_MODEL", "").strip()
    if want:
        return [want]
    r = requests.get(f"{API}/models", params={"key": k, "pageSize": 200}, timeout=30)
    r.raise_for_status()
    names = [m["name"].split("/", 1)[1] for m in r.json().get("models", [])
             if "generateContent" in m.get("supportedGenerationMethods", [])]
    print("Models this key can use:", ", ".join(names))
    bad = re.compile(r"preview|exp|lite|image|tts|live|audio|thinking|embedding|latest|\d{3}$")
    flash = [n for n in names if "flash" in n and not bad.search(n)]
    ver = lambda n: float((re.findall(r"\d+(?:\.\d+)?", n) or ["0"])[0])
    return sorted(flash, key=ver, reverse=True) or names


def ask(k, model, prompt, timeout=300, tries=6):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    last = ""
    for attempt in range(tries):
        try:
            r = requests.post(f"{API}/models/{model}:generateContent", params={"key": k}, json=body, timeout=timeout)
        except requests.exceptions.Timeout:
            last = "no answer in time"
            continue
        if r.status_code in (429, 500, 503):
            last = f"{r.status_code} {r.text[:200]}"
            time.sleep(20 * (attempt + 1))  # free tier: wait out the per-minute limit
            continue
        r.raise_for_status()
        c = r.json().get("candidates", [])
        return "".join(p.get("text", "") for p in (c[0].get("content", {}).get("parts", []) if c else []))
    raise RuntimeError(f"Gemini did not answer ({last})")


def pick_model(k):
    """The newest stable Flash model that actually answers a test question."""
    for m in candidates(k):
        try:
            reply = ask(k, m, 'Reply with this JSON and nothing else: {"ok": true}', timeout=60, tries=2)
            print(f"Using {m}. Test reply: {reply[:60]}")
            return m
        except Exception as e:  # noqa: BLE001
            print(f"{m} did not work: {str(e)[:150]}")
    sys.exit("No Gemini model answered.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    k = key()
    model = pick_model(k)
    if a.test:
        print("Key works.")
        return
    guide = instructions()
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / "gemini-codes.csv"
    fields = ["id", "coder"] + FIELDS
    done = set()
    if out.exists():  # resume: a free key allows only so many questions a day
        with open(out, encoding="utf-8") as f:
            done = {r["id"] for r in csv.DictReader(f) if r.get("reason") != "no readable answer"}
    else:
        with open(out, "w", encoding="utf-8", newline="") as f:
            csv.DictWriter(f, fieldnames=fields).writeheader()
    texts = [t for t in sorted((PILOT / "texts").glob("*.txt")) if t.stem not in done]
    print(f"{len(done)} already coded, {len(texts)} to go")
    # Free key: one at a time with a pause. Paid key (billing on): GEMINI_WORKERS questions at once.
    workers = int(os.environ.get("GEMINI_WORKERS", "1"))
    pause = 15 if workers == 1 else 0
    lock = threading.Lock()
    stop = threading.Event()

    def one(t):
        if stop.is_set():
            return
        try:
            raw = ask(k, model, guide + "\n\n" + (promise_note(t.stem) if ONLY == "promise" else "") + "JUDGMENT TEXT:\n" + excerpt(t.read_text(encoding="utf-8")))
        except RuntimeError as e:
            stop.set()
            print(f"Stopped: {str(e)[:120]}. The next run carries on from here.")
            return
        d = parse_answer(raw) or {f: ("unclear" if f in ("branch", "outcome", "relied", "facts_found", "remedy") else "") for f in FIELDS} | {"reason": "no readable answer"}
        with lock:
            with open(out, "a", encoding="utf-8", newline="") as f:
                csv.DictWriter(f, fieldnames=fields).writerow({"id": t.stem, "coder": f"Gemini ({model})", **d})
            print(f"{t.stem}: " + ", ".join(f"{k} {d.get(k, '')}" for k in FIELDS[:3]))
        time.sleep(pause)  # free tier: stay under the per-minute limits

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(one, texts))


if __name__ == "__main__":
    main()
