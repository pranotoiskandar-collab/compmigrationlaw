# Releases

Each release of this repository is archived on Zenodo with its own DOI (see
[docs/RELEASING.md](docs/RELEASING.md)). Release tags use the year and month:
`v2026.11` is the November 2026 release; `v2026.11.1` corrects it.

The databases keep their own version numbers. Each release lists them, so a
reader can match a citation such as "Court Decisions, version 0.1" to the
archived files.

## v2027.01 (not yet published; counts of 1 January 2027)

Zenodo: DOI to be added after the release is archived.

| Database | Page | Version | Last updated |
|---|---|---|---|
| Migration Law Atlas (with farmworker view) | /migration-law/ | version of 20 November 2026 | 2026-12-02 |
| National migration laws (part of the Atlas) | /migration-law/national-laws/ | version of 20 November 2026 | rows added up to 2026-12-31 |
| Court Decisions | /court-decisions/ | 0.2 | rows added up to 2026-12-31 |
| Migrant Workers in the Gulf States | /gcc/ | 1.4 | rows added up to 2026-12-31 |
| Migrant Workers in East Asia | /east-asia/ | 1.5 | rows added up to 2026-12-31 |
| Migrant Workers in Southeast Asia | /southeast-asia/ | 1.0 | rows added up to 2026-12-31 |
| Countries of Origin | /countries-of-origin/ | 1.3 | rows added up to 2026-12-31 |
| Migrant Domestic Workers | /domestic-workers/ | 1.3 | 2026-11-11 |
| Migration policies | /migration-policies/ | first release | rows added up to 2026-12-31 |
| International standards tags | data/international-standards/ | first release | 2026-12 |
| Government Hate Speech: country data | /government-hate-speech/ | version of 31 October 2026 | 2026-10-31 |
| Hate Speech, Voting and the Legal Protection of Non-Citizens | /government-hate-speech/elections/ | 1.0 | 2026-10-31 |

Counts are taken from main at commit 86199531 (31 December 2026) and compared with the counts quoted in v2026.12.1 (commit 01643f2e). New rows were published on the site as they came in, in the batched merges of 15 to 31 December 2026. Every new row is marked Unverified until a person has read the source.

- Court Decisions: 12,580 -> 12,819 decisions (239 new), 122 -> 127 countries (new: Burundi, Cabo Verde, Mali, South Sudan, Togo). The largest additions: Malaysia 86, Tanzania 36, Kenya 30, South Africa 22, Qatar 8, Uganda 7. Status: 225 fully coded from secondary sources (S), 32 checked against the judgment (P), 12,562 candidates (C). Regions: Asia 8,849, Africa 1,510, Americas 942, Middle East and Gulf 842, Pacific 577, UN and global bodies 53, Europe (comparators) 46. The separate Hong Kong Court of First Instance file stays at 3,577 rulings.
- National laws table: 966 -> 1,811 laws, 59 -> 92 states (Africa 915, Asia 372, Middle East 340, Pacific 104, Americas 67, United States comparators 13), including lower-level regulations.
- Countries of Origin: national laws and policies 1,030 -> 1,188; bilateral and other instruments 85 -> 90. Coded countries stay at 8.
- Gulf States: domestic laws 677 -> 718. East Asia: 419 -> 430. Southeast Asia: 325 -> 360.
- Migration policies: 109 -> 120. Free legal assistance directory: 92 -> 97 entries, still in 37 countries.
- Unchanged: Migration Law Atlas 122 norms (31 global, 62 regional, 25 national, 4 key reports); farmworker view 106 norms; Migrant Domestic Workers 115 instruments; International standards 73; ratifications 895 records; 8 countries of origin.
- Documents refreshed to these counts on 1 January 2027: annual report (EN/ID), data paper figures and texts, outreach materials.

## v2026.12.1 (16 December 2026; counts of 15 December 2026)

Zenodo: https://doi.org/10.5281/zenodo.25265148 (this release); https://doi.org/10.5281/zenodo.24389324 (all versions).

| Database | Page | Version | Last updated |
|---|---|---|---|
| Migration Law Atlas (with farmworker view) | /migration-law/ | version of 20 November 2026 | 2026-12-02 |
| National migration laws (part of the Atlas) | /migration-law/national-laws/ | version of 20 November 2026 | 2026-12-13 |
| Court Decisions | /court-decisions/ | 0.2 | rows added up to 2026-12-14 |
| Migrant Workers in the Gulf States | /gcc/ | 1.4 | rows added up to 2026-12-14 |
| Migrant Workers in East Asia | /east-asia/ | 1.5 | rows added up to 2026-12-14 |
| Migrant Workers in Southeast Asia | /southeast-asia/ | 1.0 | rows added up to 2026-12-14 |
| Countries of Origin | /countries-of-origin/ | 1.3 | rows added up to 2026-12-14 |
| Migrant Domestic Workers | /domestic-workers/ | 1.3 | 2026-11-11 |
| Migration policies (new) | /migration-policies/ | first release | 2026-12 |
| International standards tags (new) | data/international-standards/ | first release | 2026-12 |
| Government Hate Speech: country data | /government-hate-speech/ | version of 31 October 2026 | 2026-10-31 |
| Hate Speech, Voting and the Legal Protection of Non-Citizens | /government-hate-speech/elections/ | 1.0 | 2026-10-31 |

Counts are taken from main at commit 01643f2e (14 December 2026). New rows were published on the site as they came in, in the batched merges of 2 to 14 December 2026. Every new row is marked Unverified until a person has read the source.

- Court Decisions: 2,578 -> 12,580 decisions (10,002 new), 97 -> 122 countries (29 new). The largest additions: Taiwan 3,662, Hong Kong 812, Japan 503, Brazil 468, Kenya 419, Thailand 390, Republic of Korea 300, Pakistan 266, South Africa 259, Macao 234, Malaysia 217, Bahrain 216, Maldives 190, Lebanon 176, Israel 157. Status: 225 fully coded from secondary sources (S), 32 checked against the judgment (P, Supreme Court of the Philippines), 12,323 candidates (C). A separate file, hk-cfi-nonrefoulement.csv, lists 3,577 Hong Kong Court of First Instance non-refoulement rulings.
- National laws table: 254 -> 966 laws, 36 -> 59 states (Africa 290, Middle East 270, Asia 235, Pacific 104, Americas 67), including lower-level regulations.
- Migration Law Atlas: 111 -> 122 norms (31 global, 62 regional, 25 national, 4 key reports).
- Countries of Origin: national laws and policies 173 -> 1,030 (now including Laos, Cambodia, Myanmar and Timor-Leste); bilateral and other instruments 68 -> 85. Coded countries stay at 8.
- Gulf States: domestic laws 150 -> 677. East Asia: 35 -> 419. Southeast Asia: 41 -> 325.
- New: Migration policies (109 policies, kept apart from the law files) and International standards tags (73 standards; tags on decisions and laws).
- Unchanged: farmworker view 106 norms; Migrant Domestic Workers 115 instruments in 44 jurisdictions; ratifications 895 records for 17 instruments in 187 countries.
- Documents refreshed to these counts on 15 December 2026: annual report (EN/ID), data paper figures and texts, outreach materials.
- Added in the 15 December 15:00 batch (PR #229), after the documents were refreshed: 80 decisions (12,660 in all, still 122 countries), 219 national laws (1,185 from 84 states), 19 Gulf domestic laws (696), 1 migration policy (110). The release archive holds these rows; the documents quote the 01643f2e counts until the 1 January 2027 refresh.

## v2026.12 (2 December 2026)

Zenodo: https://doi.org/10.5281/zenodo.24737675 (this release); https://doi.org/10.5281/zenodo.24389324 (all versions).

| Database | Page | Version | Last updated |
|---|---|---|---|
| Migration Law Atlas (with farmworker view) | /migration-law/ | version of 20 November 2026 | 2026-11-20 |
| National migration laws (part of the Atlas) | /migration-law/national-laws/ | version of 20 November 2026 | 2026-11-21 |
| Court Decisions | /court-decisions/ | 0.2 | 2026-11-20 (rows added 2026-11-21) |
| Migrant Workers in the Gulf States | /gcc/ | 1.4 | 2026-11-20 (row added 2026-11-21) |
| Migrant Workers in East Asia | /east-asia/ | 1.5 | 2026-11-13 |
| Migrant Workers in Southeast Asia | /southeast-asia/ | 1.0 | 2026-11-13 (rows added 2026-11-21) |
| Countries of Origin | /countries-of-origin/ | 1.3 | 2026-11-20 (rows added 2026-11-21) |
| Migrant Domestic Workers | /domestic-workers/ | 1.3 | 2026-11-11 |
| Government Hate Speech: country data | /government-hate-speech/ | version of 31 October 2026 | 2026-10-31 |
| Hate Speech, Voting and the Legal Protection of Non-Citizens | /government-hate-speech/elections/ | 1.0 | 2026-10-31 |

All rows below were published on the site on 21 November 2026. Every new row is marked Unverified until a person has read the source.

- Court Decisions: 1,912 -> 2,578 decisions (666 new, all status C, "Unverified: unchecked candidate"): Philippine Supreme Court 542 (E-Library screens of 21 November 2026), Zambia 39, Tanzania 36, Namibia 29, Malawi 10 and Lesotho 2 (Laws.Africa legal information institutes), Sri Lanka Court of Appeal 6, Bangladesh 2. Still 97 countries; 225 fully coded.
- National laws table: 133 -> 254 laws, 25 -> 36 states (121 new): Tanzania 25, Zambia 19, Namibia 18, Türkiye 17, Eswatini 10, Lesotho 8, Malawi 6, Israel 4, Egypt, Jordan, Lebanon, Morocco and Papua New Guinea 2 each, Algeria, Iraq, Libya and Tunisia 1 each.
- Countries of Origin: national laws and policies 51 -> 173 (Viet Nam 22, Bangladesh 22, Pakistan 19, Nepal 17, Sri Lanka 17, Indonesia 12, India 11, Philippines 1, Cambodia 1).
- Southeast Asia: domestic laws 31 -> 41 (Thai laws). Gulf States: UAE Federal Decree-Law 24/2023 on human trafficking added (149 -> 150).
- Unchanged: Migration Law Atlas 111 norms; farmworker view 106; Migrant Domestic Workers 115 instruments in 44 jurisdictions.
- Ratifications: weekly NORMLEX and UN Treaty Collection updates (23 and 30 November 2026).
- Documents refreshed to these counts on 1 December 2026: annual report (EN/ID), flyer (EN/ID), volunteer materials, teaching pack, data paper figures.

## v2026.11.1 (20 November 2026)

Zenodo: https://doi.org/10.5281/zenodo.24411389 (this release); https://doi.org/10.5281/zenodo.24389324 (all versions).

| Database | Page | Version | Last updated |
|---|---|---|---|
| Migration Law Atlas (with farmworker view) | /migration-law/ | version of 20 November 2026 | 2026-11-20 |
| National migration laws (new table, part of the Atlas) | /migration-law/national-laws/ | version of 20 November 2026 | 2026-11-20 |
| Court Decisions | /court-decisions/ | 0.2 | 2026-11-20 |
| Migrant Workers in the Gulf States | /gcc/ | 1.4 | 2026-11-20 |
| Migrant Workers in East Asia | /east-asia/ | 1.5 | 2026-11-13 |
| Migrant Workers in Southeast Asia | /southeast-asia/ | 1.0 | 2026-11-13 |
| Countries of Origin | /countries-of-origin/ | 1.3 | 2026-11-20 |
| Migrant Domestic Workers | /domestic-workers/ | 1.3 | 2026-11-11 |
| Government Hate Speech: country data | /government-hate-speech/ | version of 31 October 2026 | 2026-10-31 |
| Hate Speech, Voting and the Legal Protection of Non-Citizens | /government-hate-speech/elections/ | 1.0 | 2026-10-31 |

- 20 November 2026: every incoming row waiting in `data/*/incoming/` was published.
  - Court Decisions: 1,540 → 1,912 decisions (372 new, all "Unverified: unchecked candidate"): Supreme Court of Chile 162, Nauru 144 (PacLII, a secondary source), Philippines unpaid wages 32, Fiji 12, UN treaty bodies 15, East African Court of Justice 1, Australia 3, New Zealand 2, Vanuatu 1.
  - New table `data/migration-law/national-laws.csv` (133 national laws of 25 states without a regional page), shown at /migration-law/national-laws/.
  - Migration Law Atlas: 14 regional instruments added (97 → 111 norms).
  - Countries of Origin: 8 laws added (44 → 52), 9 links to the official text. Gulf States: 5 Qatar labour agreements added, 15 official ratification-decree links.

## v2026.11 (20 November 2026)

Zenodo: https://doi.org/10.5281/zenodo.24389325 (this release); https://doi.org/10.5281/zenodo.24389324 (all versions).

| Database | Page | Version | Last updated |
|---|---|---|---|
| Migration Law Atlas (with farmworker view) | /migration-law/ | version of 11 November 2026 | 2026-11-11 |
| Court Decisions | /court-decisions/ | 0.1 | 2026-11-01 |
| Migrant Workers in the Gulf States | /gcc/ | 1.3.1 | 2026-11-12 |
| Migrant Workers in East Asia | /east-asia/ | 1.5 | 2026-11-13 |
| Migrant Workers in Southeast Asia | /southeast-asia/ | 1.0 | 2026-11-13 |
| Countries of Origin | /countries-of-origin/ | 1.2 | 2026-11-11 |
| Migrant Domestic Workers | /domestic-workers/ | 1.3 | 2026-11-11 |
| Government Hate Speech: country data | /government-hate-speech/ | version of 31 October 2026 | 2026-10-31 |
| Hate Speech, Voting and the Legal Protection of Non-Citizens | /government-hate-speech/elections/ | 1.0 | 2026-10-31 |

First archived release. Adds `CITATION.cff`, `.zenodo.json` and a "How to
cite" block on every database page.
