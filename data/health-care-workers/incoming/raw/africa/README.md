# Health care workers database: Africa crawl (6-7 Dec 2026)

Output: `../../africa.csv` (118 rows), built by `build_africa.py` (run from repo root with `python3 -I`).
Columns as agreed for all regions, plus `subnational_unit` after `country_iso2` (blank for national rows).
`XR` = African regional body, `XW` = global instrument (dedupe across regional files at publish), `GB` = UK code that governs recruitment from African states.

## Method

- **Laws and rules (national):** Laws.Africa search API on africanlii.org (`/en/search/api/documents/?search=Q&nature=Act`, and without `nature` to pick up regulations), run same-origin in oto's Chrome. It searches every national LII at once. Terms: nurses and midwives; medical practitioners dentists; health professions council; medical and dental council; pharmacy council; allied health professionals; clinical officers; health workers; community health workers; medical laboratory; foreign medical practitioners registration; temporary registration (foreign); bonding (health); health service commission; physiotherapists; radiographers; psychologists; optometrists; dental therapists; emigration/recruitment of health workers; caregivers; home based care. A second pass (registration of foreign practitioners, persons qualified outside, limited/temporary registration, visiting practitioners, recognition of foreign qualifications) found the sections on foreign-trained practitioners quoted in `notes`.
- **Subnational:** kenyalaw.org search API (same pattern) for county Acts (`/akn/ke-NNN/`); AfricanLII for South African provinces. Kept county health services Acts and community health services Acts. Left out county funds, port health, reproductive/MNCH Acts.
- **Decisions:** same API with `nature=Judgment`; about 65 terms (Cuban doctors, foreign doctor/nurse, expatriate doctors, work permit doctor, foreign medical graduates, internship, limited registration, Foreign Workforce Management, bonded/refund of training costs, nationality + doctor/nurse, refugee doctor/nurse...). Screened on result snippets (document pages sit behind a Cloudflare check, so not read in full). 16 kept.
- **Regional, bilateral, policy:** web search for leads, then official pages opened in oto's Chrome where possible (gov.uk Kenya agreement text, gov.za FWMP page, who.int safeguards list). Rows not opened are marked in `notes`.

Source tier: Kenya Law = official (National Council for Law Reporting). Other LIIs = secondary (LII), as instructed.
Dates for LII laws are the year of the Act; links are work URIs (latest consolidated version).

## Gaps and leads (not in the CSV)

- **Nigeria:** national statutes (Medical and Dental Practitioners Act Cap M8; Nursing and Midwifery (Registration etc.) Act Cap N143) and state laws are not on NigeriaLII or any official site that loaded; 2023 House bill on compulsory 5-year service for medical graduates (bill only). Nigerian state health laws need a person or a state MoJ site.
- **Zimbabwe:** Health Service Amendment Act 2023 (72-hour strike cap for health workers) not on ZimLII; needs Government Gazette/Veritas copy.
- **South Africa:** 2006 policy "Recruitment and Employment of Foreign Health Professionals in the RSA" PDF not located; Nursing Act 2005 not returned by the search (check LawLibrary directly).
- **Bilateral:** Kenya-Cuba health cooperation (2017) has no published text; South Africa-Cuba cooperation treaty (referred to in Aleaga) not found; Ghana-Barbados agreement page on presidency.gov.gh is 404; Morocco reportedly excluded health workers from recruitment talks with Germany (press only); Tunisia-Germany 2013 nursing arrangement (press only).
- **Francophone/Lusophone/Arabic Africa:** not covered by LIIs; Juricaf blocked earlier crawls. North Africa health profession codes (e.g. Morocco, Tunisia, Egypt) still to do.
- **AU protocol article numbers** (14 workers, 18 qualifications) from the ILO summary; opendata.pap.au.int did not finish loading.
- **Decision leads to read:** Ssentongo v Uganda Medical & Dental Practitioners Council [2016] UGHCCD 58 and [2017] UGHCEBD 18; Mohale v Swaziland Medical and Dental Council [2018] SZHC 16; Uundjondjo v Medical and Dental Council of Namibia [2023] NAHCMD 210; Republic v Ministry of Health ex parte Bindi Gadhia [2005] KEHC 939; Kioko v KMPDC [2021] KEHC 13444; Anyona v PS Health [2023] KEELRC 2968 (interns); Kennedy v IRC Kenya [2025] KEELRC 360; Okoiti v Prime CS & CS Foreign and Diaspora Affairs [2026] KEHC 1271; Kenya Association of Radiologists v CS Health [2026] KEHC 8288; Pius Wanjala v EACC [2020] KEELRC 272 (Cuban doctors deal); Allmed Healthcare Professionals v Gauteng DoH [2023] ZAGPJHC 2176 (nursing agencies).
