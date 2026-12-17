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
# AI_ONLY=promise (law-applied set, 17 December 2026): three questions about one written protection instead.
if ONLY == "promise":
    FIELDS = ["relied", "facts_found", "remedy", "operative_quote", "confidence", "reason"]
RELIED = {"yes", "no", "unclear"}
REMEDY = {"all", "part", "none", "unclear"}

# What each written protection promises (the "promise sheets" of the written-law pilot). Keyed by the pool in
# reliability/law-applied/sample.csv. To be checked against the official text in force on the date of each case.
PROMISES = {
    "ph-money-claims": "Philippines, Migrant Workers and Overseas Filipinos Act (RA 8042) section 10, as amended by RA 10022. Covers overseas Filipino workers. Triggered by dismissal without a valid or legal reason, or by unpaid wages or other money due under the overseas contract. Promise: salary for the unexpired portion of the contract, refund of the placement fee with interest, and the recruitment agency and the foreign employer both liable to pay.",
    "ph-seafarer-disability": "Philippines, POEA Standard Employment Contract for seafarers, section 20(A). Covers Filipino seafarers on foreign ships. Triggered by injury or illness linked to work during the contract. Promise: medical treatment at the employer's cost, sickness allowance until declared fit or assessed, and disability benefits by the contract's schedule.",
    "ph-trafficking-recruitment": "Philippines, Anti-Trafficking in Persons Act (RA 9208 as amended by RA 10364) and illegal recruitment under RA 8042 sections 6-7. Covers victims of trafficking or illegal recruitment. Triggered by recruitment or transport by deception or force for exploitation, or recruiting without a licence. Promise: the offender is convicted and punished, and the victim is not punished for acts they were forced into. Here the migrant side is the victims: a conviction upheld means the promise was given.",
    "tw-wages-injury": "Taiwan, Labor Standards Act (wages Art. 22-23, severance Art. 17, occupational injury compensation Art. 59) and the Labor Occupational Accident Insurance and Protection Act. Covers migrant workers in covered sectors (not domestic care workers). Triggered by unpaid wages, dismissal, or injury at work. Promise: full wages paid directly, severance, and injury compensation.",
    "tw-employment-service-act": "Taiwan, Employment Service Act, including Art. 59 (changing employer). Covers foreign workers on work permits. Triggered by a listed ground such as the employer's death or closure, abuse, or another cause not the worker's fault. Promise: permission to move to a new employer. If the case is a prosecution or fine of an employer or broker, answer relied = no unless the worker's own rights under this Act are at issue, and explain in reason.",
    "tw-detention-review": "Taiwan, Immigration Act Art. 38 and following (court review of immigration detention). Covers foreigners held for removal, including migrant workers who left their employer. Triggered by detention beyond the short first period, or an objection by the detainee. Promise: a judge must approve continued detention within time limits, and release when the legal test is not met. Relied = yes when the detainee or the court relies on these review rules; remedy = all when the court refuses the extension or orders release, none when it approves detention.",
    "hk-nonrefoulement": "Hong Kong, Immigration Ordinance Part VIIC and the unified screening mechanism (non-refoulement). Covers anyone facing removal, including former domestic helpers. Triggered by substantial grounds that the person faces torture or other serious harm if returned. Promise: not sent back while the risk lasts, and a fair screening of the claim. Remedy = all when the court grants permission for judicial review or quashes the decision, none when it refuses.",
    "hk-other": "Hong Kong, Employment Ordinance (Cap. 57; wages due within 7 days of the wage period, rest days, statutory holidays) and residence and equality rights (Basic Law, Hong Kong Bill of Rights). Covers employees including foreign domestic helpers. Triggered by unpaid wages, denied rest days or holidays, or unequal treatment. Promise: the payment is ordered, or the unequal rule is struck down.",
}


def promise_note(decision_id):
    """The promise sheet for this decision's pool, put before the judgment text (promise runs only)."""
    import csv
    with open(PILOT / "sample.csv", encoding="utf-8") as f:
        pool = {r["id"]: r.get("pool", "") for r in csv.DictReader(f)}.get(decision_id, "")
    return f"THE WRITTEN PROTECTION FOR THIS DECISION:\n{PROMISES.get(pool, 'not known')}\n\n"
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
    if ONLY == "promise":
        return promise_instructions()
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


def promise_instructions():
    return """You are reading one court decision for a study of whether written protections for migrant workers are applied by courts.
Before the judgment you are given THE WRITTEN PROTECTION FOR THIS DECISION: who it covers, what triggers it, and what it promises.
Answer three questions from the judgment text only. Never guess; answer unclear when the text does not say.

1. relied: Did the worker side (or, in a prosecution of an abuser, the prosecution on behalf of the victims) rely on this protection, or did the court apply it? yes, no or unclear.
2. facts_found: Did the court find the facts that trigger the protection (for example, that the dismissal had no valid reason, that wages were unpaid, that the injury was work-related)? yes, no or unclear. If the case ended on procedure before the facts were decided, answer no and say so in reason.
3. remedy: Did the court give what the protection promises? all, part, none or unclear. Read this from the operative part (WHEREFORE ... SO ORDERED, 主文, the orders at the end). part = some but not all of the promised remedy, for example a smaller amount than the rule requires.

Answer with one JSON object and nothing else, with these keys:
- "relied": yes, no or unclear
- "facts_found": yes, no or unclear
- "remedy": all, part, none or unclear
- "operative_quote": a short exact quote (at most 300 characters, in the judgment's own language) from the operative part, or "" if you could not find it
- "confidence": high, medium or low
- "reason": two or three plain sentences explaining the three answers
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
    if ONLY == "promise":
        for k, ok in (("relied", RELIED), ("facts_found", RELIED), ("remedy", REMEDY)):
            d[k] = d[k].strip().lower()
            if d[k] not in ok:
                d[k] = "unclear"
        return d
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
