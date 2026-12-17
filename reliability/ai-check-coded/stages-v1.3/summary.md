# Stages asked again under Codebook v1.3: ai-check-coded

**Machine checks, not human verification.** Claude and Google Gemini each coded only `stages` again, from the same judgment texts, following section 4.8 of Codebook v1.3. Neither saw the other's answers or IMR's codes. Nothing in the data was changed. Kappa here is between two machines, not people.

| Run | Same answer | Agreement | Cohen's kappa (machine vs machine) |
|---|---|---|---|
| Earlier run (same decisions, earlier codebook) | 225 of 289 | 78% | 0.70 |
| This run (Codebook v1.3) | 239 of 289 | 83% | 0.74 |

Decisions where the two AIs still give different stages: 50 (stages-disagreements.csv).
