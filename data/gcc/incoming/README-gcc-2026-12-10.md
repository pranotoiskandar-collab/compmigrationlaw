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

## Rounds 12-16 (oto: "do 10 more rounds"), 10 Dec 2026

All rows Unverified, text not read; official sources only.

- **Qatar, 33 rows** (`laws-qa-2026-12-10b.csv`, Al Meezan): 21 decrees ratifying bilateral labour agreements and protocols (Sudan, Somalia, Bangladesh, Morocco, Tunisia, Pakistan, Syria, Cambodia, Palestine, Kazakhstan, Uzbekistan, Albania, India, China, Gambia, North Macedonia, Turkey, Oman and Cyprus MoUs), the Qatari Labour Committee, building maintenance and demolition safety, the ILO cooperation programme, the Minimum Wage Committee (CD 33/2020, 21/2024), the Manpower Planning Committee, political refugees' residence (MoI 38/2019), permanent residence committee and benefits, free health care categories, and the entry of seafarers for temporary work on oil and gas sites.
- **Qatar, 4 rows** (`laws-qa-2026-12-10c.csv`): residents' family recruitment (MoI 45/2001) and three UNHCR agreements (2019, 2025, 2026). 30 further search terms found little else.
- **Saudi Arabia: nothing added.** 30 new Umm al-Qura search terms returned only unrelated or already-held texts.
- **Bahrain, 6 rows** (`laws-bh-2026-12-10b.csv`, lloc.gov.bh, 15 new terms, 482 new hits screened): labour-case procedure (MoJ 45/2020), visa rules for GCC residents (amendments to MoI 4/2010; MoI 55/2015 and 34/2022 for residents of Saudi Arabia), and electronic residence transactions (MoI 35/2022). Skipped: 1970s-1990s work permit and OSH decisions (likely superseded), the 2007 midday ban (replaced by Order 3/2013, on the site), and fee-table amendments to MoI 196/2014.
- **Oman, 3 rows** (`laws-om-2026-12-10b.csv`): the 2025 Maritime Labour Regulation and two 2020 Omanisation quota decisions (fisheries, mining). mjla.gov.om has a site search that covers every agency: POST `module.php?m=search&Category=decisions` with `keyword`, `Category=decisions`, `Gov` (agency id, 0 = all), `mode` (0 = any word, 1 = all words); results are `a` links to `decisions/<agency>/show/<id>`.

## Rounds 17-21, 10 Dec 2026

- **UAE federal** (uaelegislation.gov.ae English search, 30 terms, 308 hits not yet linked by id): nothing new. The labour, domestic worker, unemployment insurance, work injury and collective dispute texts are already in the data with MOHRE links.
- **Dubai, 1 row** (`laws-ae-2026-12-10c.csv`, 13 Arabic title searches on dlp.dubai.gov.ae): birth registration for children of two foreign resident parents (Resolution 22/2021). The rest were appointments, judicial police grants to employment-service companies, or government-staff rules. AR 44/2019 on services in labour accommodation looks replaced by AR 110/2020 (on the site).
- **Kuwait:** pam.gov.kw still does not load in Chrome.

Totals after merge: Gulf laws 571 (BH 161, AE 140, QA 93, OM 85, SA 82, KW 10).

## Court decisions, rounds 1-10, 10 Dec 2026

Script: `build/merge-incoming/decisions_gulf_2026_12_10.py`, then `patch_site_decisions.py` with `MERGE_DATE=2026-12-10`. All rows Unverified; holdings paraphrase the court's own published principle; the full judgments were not read. Abu Dhabi Judicial Department rulings are excluded (their terms bar republishing).

- **Rounds 1-3, Qatar Court of Cassation, 6 rulings** (`court-decisions-qa-2026-12-10.csv`, encyclop.sjc.gov.qa text search, 58 terms, 146 candidate principles screened): sponsor liability for a malicious absconding report (151/2011), end-of-service pay for pre-2004 service of foreign workers (105/2008, 211/2019), jurisdiction and applicable law in employment contracts with a foreign element (226/2012, 161/2015), and an unapproved marriage between a Qatari man and a foreign woman (291/2020).
- **Rounds 4-6, Bahrain Court of Cassation, 10 rulings** (`court-decisions-bh-cassation-2026-12-10.csv`, ahkam.sjc.bh, 40 terms, 58 shortlisted): work permit and void employment (133/2022, Shari'a chamber), employing foreign workers without a permit (39/2007, criminal), end-of-service pay for non-Bahrainis (272/2007, 73/2002 seafarers, 83/2007 defence and security staff), passport hand-over order (436/2002), wage claims of recruited workers (318/2006), redundancy order by nationality (156/2004), real estate ownership by non-Bahrainis (513/2006), and contract-based foreign government employees (765/2009).
- **Rounds 7-10, other courts:** DIFC Courts judgments list gives titles only (low yield); Bahrain Constitutional Court (ccb.bh) lists case numbers with PDFs only; Kuwait court and gazette search still down; Saudi judicial portals still blocked.

Totals after merge: 16 new decisions; site total 12,037.

## Rounds 22-31 (gaps), 10 Dec 2026

Asked for more GCC crawling on the gaps: Kuwait, the northern emirates, Oman and Saudi lower-level rules, and decisions. All rows Unverified.

- **Oman, 3 rows** (`laws-om-2026-12-10c.csv`, mjla.gov.om site search, 41 terms, 545 hits not yet linked): the 2026 amendment to the Social Protection Law's executive regulation (R/12/2026), a 2018 amendment to the OSH regulation, and the 2026 executive regulation of the National Records Law. The rest were already in the data, superseded (2013-2019 recruitment suspensions, MD 1/2011 on recruitment agencies) or unrelated.
- **Saudi Arabia, 4 rows** (`laws-sa-2026-12-10b.csv`, Umm al-Qura, 60 terms): the September 2026 regulations of the Jazan, King Abdullah Economic City and Ras Al-Khair special economic zones (expatriate levy exemption, reduced Saudization) and the 2026 executive regulation of the law on real estate ownership by non-Saudis. The search API ranks by date, so older texts are hard to reach.
- **Qatar, 8 rows** (`laws-qa-2026-12-10d.csv`, Al Meezan, 30 new terms): the political asylum law (11/2018) and its benefits decision (CD 13/2019), the health care services law that sets up mandatory health insurance (22/2021), its executive regulation and the 2023 exemption decision, the 2005 labour inspection decision, the Workers' Support and Insurance Fund's 2024 financial regulation, and the 2025 committee on an end-of-service benefit project. Al Meezan now also lists Court of Cassation rulings, but with no case number or date in the search results, so none were taken.
- **Kuwait: nothing added.** The Ministry of Justice legislation list (moj.gov.kw, 90 texts) holds nothing new on labour or residence; pam.gov.kw still does not load.
- **Northern emirates: nothing added.** lsda.shj.ae (Sharjah) does not load; no official legislation portal found for Ras Al Khaimah (government HR rules only), Fujairah or Umm Al Quwain; uaelegislation.gov.ae holds federal texts only.
- **Decisions: nothing added.** 55 of the 438 unread Qatar Cassation candidates from rounds 1-3 were read; the only relevant one (220/2010, sponsorship transfer clause) is already on the site, and the rest use "kafala" in the sense of a court deposit or suretyship. The encyclopedia's bot shield then returned to blocking; ahkam.sjc.bh now returns 403.

Totals after merge: Gulf laws 586 (BH 161, AE 140, QA 101, OM 88, SA 86, KW 10).
