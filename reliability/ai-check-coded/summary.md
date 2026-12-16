# Two-AI check of coded decisions: results

**Machine checks, not human verification.** Claude and Google Gemini each coded the same decisions from the full judgment text, without seeing each other's answers or IMR's codes. Agreement between two machines does not make an entry correct, and nothing in the data was changed. This is separate from the human second coding (Cohen's kappa between people), which is still planned.

Decisions coded by both: 299. Both agree on branch, outcome and stages: 149. Need a person: 150.

| Variable | Same answer | Agreement | Cohen's kappa (machine vs machine) |
|---|---|---|---|
| branch | 283 of 299 | 95% | 0.92 |
| outcome | 254 of 299 | 85% | 0.76 |
| stages | 235 of 299 | 79% | 0.71 |

Decisions where IMR already has won or lost: 297. Both AIs give the same won/lost answer: 189. Of those, both AIs differ from IMR's code: 7 (listed in both-ais-differ-from-imr.csv, to be read first by a person). A difference is a reason to look, not proof that IMR's code is wrong.
