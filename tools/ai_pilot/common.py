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
# AI_ONLY=stages: ask only about stages (section 4.8 of the newest codebook), on the same decisions and texts.
# Those answers go to a subfolder named after the codebook version, so earlier answers are kept.
ONLY = os.environ.get("AI_ONLY", "").strip()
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


def codebook_version():
    books = sorted((ROOT / "docs" / "codebook").glob("codebook-v*.md"))
    return books[-1].stem.replace("codebook-", "")


OUT = PILOT / f"{ONLY}-{codebook_version()}" if ONLY else PILOT


def instructions():
    name, rules = codebook_rules()
    if ONLY == "stages":
        return stages_instructions()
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


def stages_instructions():
    books = sorted((ROOT / "docs" / "codebook").glob("codebook-v*.md"))
    text = books[-1].read_text(encoding="utf-8")
    i = text.find("### 4.8 ")
    rules = text[i:text.find("\n### ", i + 5)].strip()
    return f"""You are coding one court decision for a research database on migrant workers' rights.
Read the judgment text below and code one thing, the stages of the migrant journey, following these rules from the IMR Codebook ({books[-1].name}) exactly.

{rules}

Answer with one JSON object and nothing else, with these keys:
- "stages": the stage numbers 1-5 separated by semicolons, for example "3;4", or "" if rule 12 applies
- "confidence": high, medium or low
- "reason": one or two plain sentences naming, for each stage you give, the disputed event it is based on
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
    if ONLY:  # only stages were asked
        d["branch"] = d["outcome"] = ""
        d["stages"] = ";".join(sorted(set(re.findall(r"[1-5]", d["stages"]))))
        return d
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
