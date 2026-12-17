# Two-AI coding pilot

Approved by Pranoto Iskandar on 16 December 2026 as a pilot of about 100 decisions.

**These are machine checks, not human verification.** Two AI systems, Claude (Anthropic) and Gemini (Google),
each code the same court decisions from the full official judgment text. Neither sees the other's answer or
IMR's own codes. Both get the same instructions, taken word for word from the IMR Codebook (branch, outcome,
stages: sections 4.5, 4.6 and 4.8).

- Where both give the same branch, outcome and stages, the decision is labelled **machine pre-check**.
  That means two machines agree. It does not mean a person has checked it.
- Where they differ, or either cannot tell, the decision goes on a short list for a person to read.
- **Nothing in `data/` is changed** by the pilot. Results stay in `reliability/ai-pilot/`.
- The pilot is separate from the human second coding (Cohen's kappa between people). Items in the human
  second-coding samples are left out of the pilot, and the kappa reported here is between two machines only.

## Steps

1. `select_sample.py` chooses about 100 decisions whose official judgment opened in the monthly source check
   and contains our case number (fixed seed 20261216).
2. `.github/workflows/ai-pilot.yml` (on GitHub's machines): checks the Gemini key, fetches the judgments
   (`fetch_texts.py`), has Gemini code them (`gemini_code.py`), and, once Claude's coding is in
   `reliability/ai-pilot/claude-codes.csv`, compares the two (`compare.py`).
3. Claude codes the same texts in a separate session, from the same instructions (`common.py`).

The Gemini key is the repository secret `GEMINI_API_KEY` (free Google AI Studio key). On the free plan Google
may use what is sent to improve its products; only public court judgments are sent.

## Second set: decisions that already carry codes (approved 16 December 2026)

After the pilot, Pranoto approved a two-AI check of the decisions that already carry coded values a machine can
check (outcome won or lost, or status S or P): `select_coded.py` writes `reliability/ai-check-coded/sample.csv`
(438 decisions; the 100 pilot decisions and the human second-coding items are left out). Run the workflow by hand
with the input `set: ai-check-coded`. For this set Claude codes through the Anthropic API (`claude_code.py`,
secret `ANTHROPIC_API_KEY`, Message Batches at half price) and Gemini runs on a paid key, several questions at once.
`compare.py` also checks the outcome against IMR's own code, which neither AI ever sees: decisions where both AIs
agree with each other but not with IMR are listed in `both-ais-differ-from-imr.csv`, for a person to read first.
Still machine checks only: nothing in `data/` changes, and none of this counts as human second coding.

## Asking only about stages again (after a codebook change)

When the rules for one variable change, both AIs can be asked about that variable alone, on the same
decisions and the same texts. Run the workflow with `set` = `ai-pilot` or `ai-check-coded` and
`only` = `stages`. The AIs read only section 4.8 of the newest codebook. The answers go to a folder
named after the codebook version, for example `reliability/ai-check-coded/stages-v1.3/`, so the
earlier answers stay as they were. `summary.md` there compares agreement in the earlier run and the
new one, on the same decisions. Machine checks, not human verification; nothing in `data/` changes.

## Third set: is the written law applied? (approved 17 December 2026)

A random sample of decisions nobody has read yet, from eight pools of Philippine, Taiwanese and Hong Kong
decisions (one pool per written protection, such as unpaid wages or the right to change employer).
`select_law_applied.py` writes `reliability/law-applied/sample.csv` (up to 60 per pool, seed 20261217; human
second-coding items left out). Run the workflow by hand with `set` = `law-applied`. The machines only sort the
queue: a person reads and codes every decision before any figure is used. Philippine E-Library judgments block
GitHub's machines, so those texts are fetched on IMR's own computer (`AI_CHECK_SET=law-applied bash
tools/ai_pilot/pack_local_texts.sh`). Nothing in `data/` changes.
