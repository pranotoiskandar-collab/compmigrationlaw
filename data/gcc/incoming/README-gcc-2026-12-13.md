# Gulf and Middle East crawl, 13 December 2026

Rounds 1-19 of the crawl asked for on 13 December 2026 (GCC first, then the wider Middle East, with government policy documents).
Every row is unverified: it was gathered from an official portal and the full text was not read.

| File | Rows | Source |
| --- | --- | --- |
| laws-qa-2026-12-13.csv | 26 | Al Meezan (almeezan.qa) search API: ministerial and cabinet rules, ILO and bilateral labour decrees |
| laws-kw-2026-12-13.csv | 24 | National Assembly database (search.kna.kw; links open the Kuwait Al-Yawm gazette scan) and the Ministry of Justice anti-trafficking committee |
| laws-om-2026-12-13.csv | 8 | Ministry of Justice and Legal Affairs (mjla.gov.om) |
| laws-bh-2026-12-13.csv | 8 | Legislation and Legal Opinion Commission (lloc.gov.bh), 2025-2026 gazette items |
| laws-sa-2026-12-13.csv | 9 | Ministry of Human Resources (hrsd.gov.sa) regulations and Saudisation guides |
| laws-guidance-2026-12-13.csv | 4 | Official guidance (AE workers' rights page, KW leaflets, OM wage protection explainer) |
| ../../../build/migration-policies/rows_2026_12_13.py | 16 | Government policy documents (strategies, action plans, referral mechanisms: QA, AE, SA, OM, KW, TR, PS), kept in the Migration policies (not law) database, not in the law tables. The Qatar workforce strategy and the Bahrain referral mechanism were already there. |
| court-decisions-qa-2026-12-13.csv | 2 | Al Meezan rulings (Court of Cassation), summarised from the full text |
| ../../middle-east/incoming/laws-{ps,eg,ir}-2026-12-13.csv | 5 + 2 + 1 | Palestinian Ministry of Labour (new country), Egyptian Ministry of Labour (Arab labour conventions), qavanin.ir |

Merge: `python3 build/merge-incoming/laws_gcc_2026_12_13.py`, `python3 build/merge-incoming/laws_me_2026_12_13.py`,
`MERGE_DATE=2026-12-13 python3 build/merge-incoming/national_laws_page.py`, `python3 build/migration-policies/build.py`, and for the rulings
`decisions_gulf_2026_12_13.py site OUT.json` then `patch_site_decisions.py site OUT.json` (with site/court-decisions/data
symlinked to ../../data/court-decisions while it runs).

Not reachable on 13 Dec 2026: mol.gov.qa, mol.gov.jo, moj.gov.jo, molsa.gov.sy, parliament.gov.sy, yemen-nic.info,
iraqld.hjc.iq (Cloudflare block), nccht.gov.ae, nccpimandtip.gov.eg. Kuwait PAM still down.
To check: Bahrain Minister of Labour Decision 5/2026 on the midday work ban may replace Ministerial Order 3/2013.
