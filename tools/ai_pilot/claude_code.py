"""Code each fetched judgment with Claude through the Anthropic API (the second AI coder for larger sets).

Needs the repository secret ANTHROPIC_API_KEY. Uses the Message Batches API (half price; most batches end
within an hour). Both AIs get exactly the same instructions and excerpt (common.py).
  python3 tools/ai_pilot/claude_code.py --test    # only checks that the key works
  python3 tools/ai_pilot/claude_code.py           # writes <set folder>/claude-codes.csv
If the batch has not ended when the run stops, its id is kept in claude-batch.txt and the next run collects it.
These are machine codes, not human verification. Nothing in data/ is changed.
"""
import argparse
import csv
import os
import sys
import time

import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

from common import FIELDS, ONLY, OUT, PILOT, excerpt, instructions, parse_answer, promise_note

MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-5-5")
FIELDNAMES = ["id", "coder"] + FIELDS


def client():
    if not os.environ.get("ANTHROPIC_API_KEY", "").strip():
        sys.exit("ANTHROPIC_API_KEY is not set. Add it under Settings > Secrets and variables > Actions.")
    return anthropic.Anthropic()


def text_of(msg):
    return "".join(b.text for b in msg.content if b.type == "text")


def collect(c, batch_id, names, out):
    """Write the answers of an ended batch to claude-codes.csv (appending)."""
    n = 0
    with open(out, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        for res in c.messages.batches.results(batch_id):
            i = names.get(res.custom_id)
            if not i:
                continue
            if res.result.type == "succeeded" and res.result.message.stop_reason != "refusal":
                d = parse_answer(text_of(res.result.message))
            else:
                print(f"{i}: {res.result.type}; will be asked again next run")
                continue
            d = d or {f: ("unclear" if f in ("branch", "outcome", "relied", "facts_found", "remedy") else "") for f in FIELDS} | {"reason": "no readable answer"}
            w.writerow({"id": i, "coder": f"Claude ({MODEL})", **d})
            n += 1
    print(f"{n} answers saved")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--wait-minutes", type=int, default=150)
    a = ap.parse_args()
    c = client()
    if a.test:
        r = c.messages.create(model=MODEL, max_tokens=2000, output_config={"effort": "low"},
                              messages=[{"role": "user", "content": 'Reply with this JSON and nothing else: {"ok": true}'}])
        print(f"Key works. Using {MODEL}. Test reply: {text_of(r)[:60]}")
        return
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / "claude-codes.csv"
    if not out.exists():
        with open(out, "w", encoding="utf-8", newline="") as f:
            csv.DictWriter(f, fieldnames=FIELDNAMES).writeheader()
    pending = OUT / "claude-batch.txt"
    texts = sorted((PILOT / "texts").glob("*.txt"))
    names = {f"d{n}": t.stem for n, t in enumerate(texts)}
    if pending.exists():  # an earlier run sent a batch that had not ended yet
        batch_id, *ids = pending.read_text(encoding="utf-8").split()
        names = {f"d{n}": i for n, i in enumerate(ids)}
    else:
        with open(out, encoding="utf-8") as f:
            done = {r["id"] for r in csv.DictReader(f) if r.get("reason") != "no readable answer"}
        todo = [t for t in texts if t.stem not in done]
        print(f"{len(done)} already coded, {len(todo)} to go")
        if not todo:
            return
        guide = instructions()
        names = {f"d{n}": t.stem for n, t in enumerate(todo)}
        reqs = [Request(custom_id=f"d{n}", params=MessageCreateParamsNonStreaming(
            model=MODEL, max_tokens=16000, output_config={"effort": "medium"},
            system=[{"type": "text", "text": guide, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": (promise_note(t.stem) if ONLY == "promise" else "") + "JUDGMENT TEXT:\n" + excerpt(t.read_text(encoding="utf-8"))}]))
            for n, t in enumerate(todo)]
        batch_id = c.messages.batches.create(requests=reqs).id
        pending.write_text(" ".join([batch_id] + [t.stem for t in todo]), encoding="utf-8")
        print(f"Sent batch {batch_id} with {len(reqs)} decisions")
    for _ in range(a.wait_minutes):
        b = c.messages.batches.retrieve(batch_id)
        if b.processing_status == "ended":
            collect(c, batch_id, names, out)
            pending.unlink()
            return
        print(f"{b.processing_status}: {b.request_counts.processing} still being coded")
        time.sleep(60)
    print(f"Batch {batch_id} has not ended yet. The next run collects it.")


if __name__ == "__main__":
    main()
