# Two-AI check of coded decisions: results

**Machine checks, not human verification.** Claude and Google Gemini each coded the same decisions from the full judgment text, without seeing each other's answers or IMR's codes. Agreement between two machines does not make an entry correct, and nothing in the data was changed. This is separate from the human second coding (Cohen's kappa between people), which is still planned.

Decisions coded by both: 129. Both agree on branch, outcome and stages: 23. Need a person: 106.

| Variable | Same answer | Agreement | Cohen's kappa (machine vs machine) |
|---|---|---|---|
| branch | 113 of 129 | 88% | 0.84 |
| outcome | 92 of 129 | 71% | 0.50 |
| stages | 102 of 129 | 79% | 0.74 |

Decisions where IMR already has won or lost: 127. Both AIs give the same won/lost answer: 31. Of those, both AIs differ from IMR's code: 6 (listed in both-ais-differ-from-imr.csv, to be read first by a person). A difference is a reason to look, not proof that IMR's code is wrong.
