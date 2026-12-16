"""Shared parts of the two-AI coding pilot: the coding instructions and the answer format.

Both AIs get exactly the same instructions, taken from the IMR Codebook (docs/codebook/), so neither
is told what the other answered or what IMR's own coding says.
"""
import json
import os
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
# Which set of decisions: "ai-pilot" (the 100-decision pilot) or "ai-check-coded" (decisions that already
# carry coded values; approved 16 December 2026). Each set keeps its own folder under reliability/.
SET = os.environ.get("AI_CHECK_SET", "ai-pilot")
PILOT = ROOT / "reliability" / SET
FIELDS = ["branch", "outcome", "stages", "migrant_side", "operative_quote", "confidence", "reason"]
BRANCH = {"criminal", "private", "administrative", "constitutional", "unclear"}
OUTCOME = {"won", "lost", "advisory", "unclear"}


def codebook_rules():
    """Sections 4.5 (branch), 4.6 (outcome) and 4.8 (stages) of the current codebook."""
    books = sorted((ROOT / "docs" / "codebook").glob("codebook-v*.md"))
    text = books[-1].read_text(encoding="utf-8")
    out = []
    for head in ("### 4.5 ", "### 4.6 ", "### 4.8 "):
        i = text.find(head)
        j = text.find("\n### ", i + 5)
        out.append(text[i:j].strip())
    return books[-1].name, "\n\n".join(out)


def instructions():
    name, rules = codebook_rules()
    return f"""You are coding one court decision for a research database on migrant workers' rights.
Read the judgment text below and code three things, following these rules from the IMR Codebook ({name}) exactly.

{rules}

Answer with one JSON object and nothing else, with these keys:
- "branch": one of criminal, private, administrative, constitutional, unclear
- "outcome": one of won, lost, advisory, unclear (use unclear if the text does not contain the operative part or you cannot tell who the migrant side is; never guess)
- "stages": the stage numbers 1-5 separated by semicolons, for example "3;4", or "" if none can be found
- "migrant_side": who the migrant side is in this case, in a few words
- "operative_quote": a short exact quote (at most 300 characters, in the judgment's own language) from the operative part that your outcome is based on, or "" if you could not find it
- "confidence": high, medium or low
- "reason": one or two plain sentences explaining the outcome code
"""


def parse_answer(raw):
    m = re.search(r"\{.*\}", raw or "", re.S)
    if not m:
        return None
    try:
        d = json.loads(m.group(0))
    except ValueError:
        return None
    d = {k: (d.get(k) if isinstance(d.get(k), str) else "" if d.get(k) is None else str(d.get(k))) for k in FIELDS}
    d["branch"] = d["branch"].strip().lower()
    d["outcome"] = d["outcome"].strip().lower()
    if d["branch"] not in BRANCH:
        d["branch"] = "unclear"
    if d["outcome"] not in OUTCOME:
        d["outcome"] = "unclear"
    st = sorted({s for s in re.findall(r"[1-5]", d["stages"])})
    d["stages"] = ";".join(st)
    return d


def excerpt(text, head=30000, tail=70000):
    """What each AI reads: the start (parties, court, facts) and the end (the operative part).
    The free Gemini tier limits how much text it takes per minute, and both AIs get exactly the same excerpt."""
    if len(text) <= head + tail:
        return text
    return text[:head] + "\n\n[... middle of the judgment left out ...]\n\n" + text[-tail:]
