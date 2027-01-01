# GCC crawl, 1 January 2027 (25 rounds)

New rows from official portals, all unverified (status C for decisions, `checked = no` for laws).
Decisions merged by `build/merge-incoming/decisions_gulf_2027_01_01.py` + `patch_site_decisions.py`
(site 12,819 -> 12,830); laws by `build/merge-incoming/laws_gcc_2027_01_01.py` (Gulf laws 718 -> 720).

| Rounds | Source | Result |
|---|---|---|
| 1-4 | ahkam.sjc.bh (Bahrain Court of Cassation): 418 rulings from 2024-2026 found with 18 search terms in the civil, criminal and commercial chambers; 254 full texts read | 11 BH rulings added: 6 civil (wage level and "absconding" claim, settlement receipt and work-permit expiry, resignation with notice and permit transfer, return ticket, forced-resignation claim, foreign worker outside social insurance and return costs) and 5 criminal (work without a permit sent back under Decree-Law 12/2024, overstaying residence with expulsion, two trafficking convictions, forged domestic-worker return statement). Appeal 273/2024 skipped (joined with 265/2024, already listed); 189/2024 already listed. |
| 5-6 | lloc.gov.bh latest legislation (98 items, to 3 Dec 2026) | nothing new on migrant workers (social insurance decisions of Nov 2026 cover insured Bahrainis) |
| 7-9 | Al Meezan legislation API (20 terms + all 2026 items) | 2 QA: MoI Decision 37/2023 on entry and exit points and its amendment MoI 40/2026; all other labour items already listed |
| 10-11 | Al Meezan rulings (151 not on the site) | none added: no new Court of Cassation labour rulings; the rest are first-instance Investment and Commercial Court cases |
| 12-15 | uqn.gov.sa search (14 terms) | nothing new since the domestic workers regulation of 18 Dec 2026 (already added) |
| 16-19 | mohre.gov.ae resolutions (64), uaelegislation.gov.ae (15 keywords) | all already listed |
| 20-22 | mjla.gov.om (Labour, Social Protection Fund, Interior, Social Development, Health) | all labour items already listed |
| 23 | search.kna.kw | only budget and unrelated decree-laws |
| 24-25 | checks | `tools/check_csv.py` OK; dedupe against site data |
