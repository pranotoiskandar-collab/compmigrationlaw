# Two-AI coding pilot

Approved by Pranoto Iskandar on 16 December 2026 as a pilot of about 100 decisions.

**These are machine checks, not human verification.** Two AI systems, Claude (Anthropic) and Gemini (Google),
each code the same court decisions from the full official judgment text. Neither sees the other's answer or
IMR's own codes. Both get the same instructions, taken word for word from the IMR Codebook (branch, outcome,
stages: sections 4.5, 4.6 and 4.8).

- Where both give the same branch, outcome and stages, the decision is labelled **machine double-checked**.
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
