# Two-AI check of coded decisions: results

**Machine checks, not human verification.** Claude and Google Gemini each coded the same decisions from the full judgment text, without seeing each other's answers or IMR's codes. Agreement between two machines does not make an entry correct, and nothing in the data was changed. This is separate from the human second coding (Cohen's kappa between people), which is still planned.

Decisions coded by both: 185. Both agree on branch, outcome and stages: 107. Need a person: 78.

| Variable | Same answer | Agreement | Cohen's kappa (machine vs machine) |
|---|---|---|---|
| branch | 184 of 185 | 99% | 0.99 |
| outcome | 176 of 185 | 95% | 0.92 |
| stages | 141 of 185 | 76% | 0.73 |

Decisions where IMR already has won or lost: 0. Both AIs give the same won/lost answer: 0. Of those, both AIs differ from IMR's code: 0 (listed in both-ais-differ-from-imr.csv, to be read first by a person). A difference is a reason to look, not proof that IMR's code is wrong.
