# Machine-coding pass, 8 December 2026

Fills empty coded fields in `data/court-decisions/decisions.csv` (and the same entries in
`decisions.json` and `site/court-decisions/cd-data.js`).

    python3 build/coding-gaps/fill_gaps_2026_12_08.py
    python3 build/merge-incoming/tag_disability_2026_12_07.py
    python3 tools/standards/tag_standards.py      # then restore data/international-standards/laws.csv if only its dates changed

What it does
- Fills only EMPTY fields; an existing value is never changed. Rows with status P are not touched. Status stays C or S.
- `sector`, `issues`, `situations`: rules in `classify.py` that read the entry's own name, court, citation and English summary.
  Sector values reuse the ones already in the data, plus "work, sector not specified" (the case is about work but the text
  names no sector) and "not specified" (no sign of a work sector, e.g. immigration offences, citizenship).
- `question`, `holding`: only where the summary or the court's own listing already states the result.
  `holdings.tsv` is hand-written (AI-assisted) from those summaries, English and Indonesian; Chilean Supreme Court
  protection appeals and the Supreme Court Reports of India use the outcome the court itself lists (template in the script).
  No holding is written for a "listing only" entry whose result is not in the summary.
- Every filled field is named in the new `machine_coded` column (`mc` in the JSON). The decision panel and the static
  decision pages say these fields are machine-coded and not checked by a person.
- Indonesian holdings go to `tools/publish/held-id.json`.

Not a coder for the inter-coder reliability (kappa) test, and it touches none of the sampled variables
(branch, outcome, follow_up, stages, arguments).
