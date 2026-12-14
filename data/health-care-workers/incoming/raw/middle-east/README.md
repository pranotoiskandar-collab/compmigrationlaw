# Health care workers database: Middle East crawl (6-7 Dec 2026)

Rows: `../../middle-east.csv` (103 rows, 13 countries). Build: `python3 -I data/health-care-workers/incoming/raw/middle-east/build.py` from the repo root. The rows live in `rows_gulf.py` (AE, SA, BH, OM, KW, QA) and `rows_wider.py` (LB, TR, IL, JO, IQ, EG, IR); edit those, then rebuild.

Columns: id, region, country_iso2, subnational_unit (blank for national rows), type (law | regulation | guidance | agreement | decision | report), title_original, title_en, issuer_or_court, date, status (in force | repealed | unknown), url_official, source_tier, topics, occupation, summary_en, notes.

## How it was gathered

All pages were opened in Pranoto's Chrome (cloud fetches to these sites are blocked).

- **UAE federal**: uaelegislation.gov.ae keyword search (`/en/search?keyword=`), then each item's page for number, date and "Legislation State". English is a courtesy translation.
- **Dubai**: Dubai Legislation Portal (dlp.dubai.gov.ae); DHA PDFs checked with HTTP requests on dha.gov.ae.
- **Sharjah**: Sharjah Executive Council news page for the July 2025 decision (text not found).
- **Saudi Arabia**: SCFHS "Regulations content" page (links to PDFs), MOH rules page, Umm al-Qura search (`/search?query=`, items `/details?p=`).
- **Bahrain**: NHRA "Regulations" page for health professionals (all laws and NHRA decisions listed there).
- **Oman**: mjla.gov.om royal decrees by year (`/decrees/1/year/YYYY/page/N`) and Ministry of Health decisions (`/decisions/7/page/N`).
- **Lebanon**: legiliban exact-title search (`LegisltaionSearch.aspx?searchText=...&AndOr=EXACT...`), headers from `Law.aspx?lawId=`.
- **Türkiye**: mevzuat.gov.tr consolidated texts (read through the page's iframe) and Resmî Gazete daily indexes.
- **Israel**: gov.il service page and PIBA PDFs (checked with HTTP requests).
- **Jordan, Iraq**: Jordanian Nursing Council and Iraqi Ministry of Justice PDFs (existence checked, not read).
- **Egypt**: ILO NATLEX entry for Law 13/2025; GAFI investor guide for Law 415/1954.
- **Iran**: qavanin.ir title search ("پزشکان خارجی").
- **Decisions**: 9 rows reused from IMR's court decisions database (Israel caregiver cases, Qatar unlicensed nursing, Lebanese State Shura Council rulings on foreign or naturalised health professionals). Abu Dhabi ADJD rulings are not used (republishing not allowed).

Most rows say in `notes` whether the text was read or only listed. Many PDFs were only checked to exist (HTTP 200).

## Not reachable this round (try again, or a person in the region)

- doh.gov.ae (Abu Dhabi Department of Health: PQR page, law and legislation list, licensing standards): error page in Chrome, blocked in the cloud.
- almeezan.qa (Qatar): error page in Chrome on 7 Dec (worked in earlier crawls). Qatar laws to add: medicine and dentistry practice law, Law 8/1991 (licence needed for nursing, per the Cassation ruling), DHP rules (dhp.moph.gov.qa).
- Kuwait: law 70/2020 text and MOH executive rules not found on an official site.
- natlex/qavanin show a bot check on the first load; one normal tab load clears it. qavanin title search froze the tab on scripted repeats.

## Still to do

- Read the PDFs marked "not read" and fill in numbers, dates and articles on foreign-trained staff.
- Saudi domestic workers regulation: check whether a home nurse or carer is among its 14 occupations. UAE: same for the domestic workers law's occupation list.
- Jordan: Medical and Health Liability Law 25/2018 and nursing practice by-law 36/2021 on an official site (LOB, Official Gazette); Ministry of Labour list of professions closed to non-Jordanians (health entries).
- Egypt: Law 415/1954 and nursing law on an official site.
- Bilateral agreements on health workers (e.g. Philippines-Bahrain MOA on health services cooperation, 2007): find official texts.
- WHO Code national reports (rounds 4-5) for each country.
- Kurdistan Region (Iraq) health profession rules.
