# Gulf and Middle East crawl, 13 December 2026

Rounds 1-42 of the crawl asked for on 13 December 2026 (GCC first, then the wider Middle East and North Africa, with government policy documents).
Every row is unverified: it was gathered from an official portal, or from a copy flagged as secondary in source_tier, and the full text was not read unless the note says so.

| File | Rows | Source |
| --- | --- | --- |
| laws-qa-2026-12-13.csv | 26 | Al Meezan (almeezan.qa) search API: ministerial and cabinet rules, ILO and bilateral labour decrees |
| laws-kw-2026-12-13.csv | 24 | National Assembly database (search.kna.kw; links open the Kuwait Al-Yawm gazette scan) and the Ministry of Justice anti-trafficking committee |
| laws-om-2026-12-13.csv | 8 | Ministry of Justice and Legal Affairs (mjla.gov.om) |
| laws-bh-2026-12-13.csv | 8 | Legislation and Legal Opinion Commission (lloc.gov.bh), 2025-2026 gazette items |
| laws-bh-2026-12-13b.csv | 11 | Bahrain LMRA legislation lists (lmra.gov.bh/ar/legal) and lloc.gov.bh |
| laws-sa-2026-12-13.csv | 9 | Ministry of Human Resources (hrsd.gov.sa) regulations and Saudisation guides |
| laws-sa-2026-12-13b.csv | 1 | Umm al-Qura gazette (uqn.gov.sa) |
| laws-guidance-2026-12-13.csv | 4 | Official guidance (AE workers' rights page, KW leaflets, OM wage protection explainer) |
| ../../../build/migration-policies/rows_2026_12_13.py | 28 | Government policy documents (strategies, action plans, referral mechanisms: QA, AE, SA, OM, KW, TR, PS), kept in the Migration policies (not law) database, not in the law tables. The Qatar workforce strategy and the Bahrain referral mechanism were already there. Rounds 27-29 added the Bahrain labour market plans 2021-22 and 2023-26 and the 2024-2026 Gulf amnesties, grace periods and visa extensions (WAM, QNA, uqn.gov.sa; two news reports flagged as secondary). |
| court-decisions-qa-2026-12-13.csv | 16 | Al Meezan and Supreme Judicial Council rulings (Qatar Court of Cassation), summarised from the full text |
| ../../middle-east/incoming/laws-{ps,ir}-2026-12-13.csv | 5 + 1 | Palestinian Ministry of Labour (new country), qavanin.ir |
| ../../middle-east/incoming/laws-eg-2026-12-13.csv | 16 | Egyptian Ministry of Labour (labour.gov.eg): ministerial decisions on foreign work permits, recruitment and casual/agricultural workers |
| ../../middle-east/incoming/laws-ma-ly-2026-12-13.csv | 6 | Morocco (adala.justice.gov.ma links, Refworld) and Libya (security-legislation.ly; one secondary) |
| ../../middle-east/incoming/laws-tn-2026-12-13.csv | 5 | Tunisia (Refworld, NATLEX; two secondary) |
| ../../middle-east/incoming/laws-iq-krd-2026-12-13.csv | 2 | Kurdistan Region of Iraq (gov.krd) |
| ../../middle-east/incoming/laws-dz-2026-12-13.csv | 3 | Algeria Official Journal (joradp.dz), checked in the issue PDFs |
| ../../middle-east/incoming/laws-sy-ye-2026-12-13.csv | 4 | Syria and Yemen (new countries): Refworld, ILO and WIPO Lex copies, all flagged secondary |
| ../../middle-east/incoming/laws-tr-2026-12-13.csv | 3 | Official Gazette of Türkiye (resmigazete.gov.tr), 2024-2025 amending regulations |

Merge: `python3 build/merge-incoming/laws_gcc_2026_12_13.py`, `python3 build/merge-incoming/laws_me_2026_12_13.py`,
`MERGE_DATE=2026-12-13 python3 build/merge-incoming/national_laws_page.py`, `python3 build/migration-policies/build.py`, and for the rulings
`decisions_gulf_2026_12_13.py site OUT.json` then `patch_site_decisions.py site OUT.json` (with site/court-decisions/data
symlinked to ../../data/court-decisions while it runs).

Not reachable on 13 Dec 2026: mol.gov.qa, mol.gov.jo, moj.gov.jo, molsa.gov.sy, parliament.gov.sy, yemen-nic.info,
iraqld.hjc.iq (Cloudflare block), nccht.gov.ae, nccpimandtip.gov.eg. Kuwait PAM still down.
Also not reachable: adala.justice.gov.ma, legislation.tn, commerce.gov.dz, moj.gov.iq, lsda.shj.ae; gov.il bilateral page gives 404.
Bahrain Minister of Labour Decision 5/2026 on the midday work ban is reported to repeal Ministerial Order 3/2013: both rows now say so (repeal clause not read in the official text).
Totals after round 42: Gulf laws 677, national laws 966, migration policies 109, court decisions 12,580.
