# GCC subnational and technical rules crawl, 10 December 2026

All rows are unverified (gathered by AI from official portals) and go into the Gulf laws table with
checked = "no". Script: `build/merge-incoming/laws_gcc_2026_12_10.py` (idempotent; adds each row after
the last row of its country, skips links already present).

## Round 1 (UAE first)

`laws-ae-2026-12-10.csv` (44 rows):

- Federal, UAE Legislation platform (uaelegislation.gov.ae, 366 search hits screened): 8 rows (equal pay
  decree-law 2018, people of determination at work, NAFIS fund and contributions, Emirati Talent
  Competitiveness Council, ports/borders security, non-resident foreigners arrested at ports, PPE/OSH scheme).
- Federal, MOHRE Resolutions & Circulars list (64 items, all compared with the table): 26 rows not yet in the
  table (procedures manuals for recruitment agencies, domestic recruitment, labour disputes, work permits and
  inspection; OSH and labour accommodation manuals; Emiratisation rules; student work; private tutor permits;
  fines exemptions; grievance committee).
- Dubai Legislation Portal (145 hits screened): 4 rows (labour accommodation land lease amendment 2001,
  deportation/travel-ban review tribunal 2025, unified population register 2024, health professions 2024).
- Free zones with their own employment law: DIFC Employment Law 2/2019 (consolidated 2024), its
  2022 Regulations and the 2020 and 2021 amendment laws (difc.com); ADGM Employment Regulations 2024
  (ADGM rulebook).
- Abu Dhabi: Law 23/2005 on health insurance (Department of Health compilation PDF).

Searched, nothing new or not working: Ras Al Khaimah legislation search (labour category holds only
government HR laws); Sharjah Official Gazette search (og.shj.ae) returns no results; Dubai government-HR,
budget and company texts left out on purpose (not about private-sector or migrant workers).

## Rounds 2-7 (oto: "another 10 rounds"), 10 Dec 2026

All rows Unverified, text not read; official sources only.

- **UAE, Arabic-only federal search** (uaelegislation.gov.ae `/ar/search`, 13 terms, 304 hits): nothing new that bears on migrant work. The relevant hits (Labour Relations, Domestic Workers, Unemployment Insurance, MOHRE fees, alternative end-of-service, group accommodation manual, collective disputes committee) were already in the data.
- **Qatar, 17 rows** (`laws-qa-2026-12-10.csv`) from Al Meezan (almeezan.qa). The site now loads in the app browser. JSON API: `https://api.moj.gov.qa/api/v1/Search/search-all?searchTerm=T&searchMode=exact&pageNumber=P&pageSize=100&lang=2`; link = `https://almeezan.qa` + `legislationURL`. Rows include recruitment committee decisions, family-area housing rules, the domestic-worker recruitment price cap, executive-regulation amendments for the residence law, permanent residence rules, and the 1983/1984 Interior rules. Skipped: Law 22/2019 and CD 4/2021 + 17/2025 (already noted in existing rows), MD 21/2021 (amends MD 8/2005, which MD 61/2026 likely replaces).
- **Kuwait: nothing added.** pam.gov.kw does not load (app browser or Chrome). The Kuwait Al-Yawm gazette lists decisions by number only, and its agency search returns a server error.
- **Saudi Arabia, 15 rows** (`laws-sa-2026-12-10.csv`) from Umm al-Qura. The redesigned uqn.gov.sa search runs on `/api/widget/52/json?query=T&order=DESC&pgno=N&subsection_id=0` (6 items a page, `permalink` field). Old `/details?p=ID` links still resolve. Added: the national OSH policy, the OSH Council, the 2026 OSH licensing and high-risk occupations regulations, the unified visa platform, CoM 359/1444 amending the Residence Law (fees), the flexible-work guide, the forced-labour policy approval, and 7 bilateral labour agreements (Pakistan, Thailand x2, Burundi x2, Sierra Leone x2, Uzbekistan).
- **Bahrain, 43 rows** (`laws-bh-2026-12-10.csv`) from lloc.gov.bh. Method: 24 keyword title searches, with page size raised to 400 through the page's own `fetchResult`. Added: 2013-2014 OSH ministerial decisions, workers' accommodation (MoL 40/2014, MoH 76/2020), basic health care for establishment workers, working-time decisions, the OSH Council, the 2023 LMRA reorganisation decree, Interior rules on residence (personal sponsorship, fees 196/2014, flexi and professional permit regularisation, multiple re-entry), unemployment insurance amendments, trade union law amendments, private security guard wages, and the 2004 registration of the Migrant Workers Protection Society. Skipped: pre-2006 work permit decisions and 1970s OSH decisions (likely superseded by Law 19/2006, Law 36/2012 and the 2013-2014 decisions), and COVID-era measures.
- **Oman, 4 rows** (`laws-om-2026-12-10.csv`) from mjla.gov.om agency lists (`/decisions/ar/<agency id>`: 1095 Labour, 1159 Social Protection Fund, 6 Interior, 1143 Special Economic Zones and Free Zones Authority, 7 Health, 234 Social Development, 46 Muscat Municipality, 1155 Al Dakhiliyah Governorate). Added: the Social Protection Law executive regulation, the 2026 work injury regulation, the 2026 Nationality Law executive regulation, and the 2026 SEZ and free zones executive regulation. The page-1 Labour list was already covered.
- **UAE emirates, Ajman, 4 rows** (`laws-ae-2026-12-10b.csv`) from the Ajman Department of Legal Affairs portal (ajmanlegal.gov.ae/ar/laws-and-policies, 28 pages and about 280 items, paged by clicking `#page_N a`; PDFs under `/assets/download/<hash>/`). The rows are the Ajman Free Zone dispute committee rules. Nothing else in the Ajman list bears on migrant work: the HR law covers government staff only.
- **Dead ends this time:** Umm Al Quwain and Fujairah (no official legislation portal found), Abu Dhabi (still no portal), Kuwait (above), and laws.boe.gov.sa (still hangs).

Totals after merge: Gulf laws 524 (AE 139, BH 155, SA 82, OM 82, QA 56, KW 10).
