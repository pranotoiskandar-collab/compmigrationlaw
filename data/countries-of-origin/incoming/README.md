# Countries of origin: incoming laws (2026-11-18)

`laws-2026-11-18.csv` has 16 rows for Nepal, Pakistan and Bangladesh, in the CONTRIBUTING.md law columns plus `site_status`.

- 8 rows are **link upgrades**: the law is already in `laws-policies.csv`, which points only to the portal's front page. The new link opens the law itself.
- 8 rows are **new**: Nepal's Foreign Employment Tribunal Rules 2068, Trafficking Rules 2065 and National Policy against Trafficking in Persons 2082; Pakistan's Prevention of Smuggling of Migrants Act 2018; Bangladesh's Overseas Employment and Migrants (Amendment) Acts 2023 and 2026, the Human Trafficking and Migrant Smuggling Prevention and Suppression Act 2026, and the repealed Emigration Ordinance 1982.
- **Needs an editor:** Laws of Bangladesh marks the 2012 Prevention and Suppression of Human Trafficking Act as repealed. The site still lists it as current; the 2026 Act appears to replace it.
- Sources: lawcommission.gov.np, pakistancode.gov.pk, bdlaws.minlaw.gov.bd (all official). Links found with each portal's own search on 2026-11-18. `adopted` is the year in the title only; in-force dates and coverage still have to be read from the texts, so every row is Unverified.
- Not reached this time: India Code (site migration), peraturan.bpk.go.id (Cloudflare), officialgazette.gov.ph (Cloudflare), vbpl.vn (search did not respond), slbfe.lk.

## Sri Lanka (2026-11-18)

- `laws-lk-2026-11-18.csv`: official link for the Sri Lanka Bureau of Foreign Employment Act No. 21 of 1985. The site currently links only to the Bureau's front page. The new link goes to the English text the Bureau publishes. LawNet (lawnet.gov.lk) failed with a certificate error, so other Sri Lankan laws are listed in the follow-up doc.

## South and Southeast Asia (2026-11-21)

- `laws-2026-11-21.csv`: 146 rows for Bangladesh (28), Viet Nam (25), Pakistan (23), Nepal (23), Sri Lanka (20), Indonesia (14), India (12) and Cambodia (1). 123 are new. 23 are already on the site (`site_status` starts with "ON SITE"); for those the row gives a better official link, for example the Act's own India Code or Pakistan Code page instead of a ministry front page.
- Sources: Laws of Bangladesh (bdlaws.minlaw.gov.bd), Pakistan Code, Nepal Law Commission, India Code (indiacode.gov.in), Parliament of Sri Lanka (Acts as passed), the Government of Viet Nam legal documents system (vanban.chinhphu.vn), JDIH of the Ministry of Manpower (Indonesia) and the Ministry of Labour and Vocational Training (Cambodia). The last two are ministry copies, marked "official agency copy".
- Numbers we could not read from the page are left blank, not guessed. New laws found include Viet Nam Law 22/2026/QH16 (amending the law on contract-based overseas workers), Indonesia UU No. 2 Tahun 2026 on the Protection of Domestic Workers and the Sri Lanka Immigration Bill (No. 85, presented 7 October 2026).
- Portals we could not reach are listed in `unreachable-portals-asia-2026-11-21.md` and in Part O (items 260 to 275) of the follow-up doc.

## Cambodia and Myanmar (2026-12-02)

- `laws-kh-mm-2026-12-02.csv`: 40 rows. Cambodia (21): the Labour Law and its amendments, sub-decrees, prakas and decisions on sending workers abroad, passports and travel documents for migrant workers, foreign workers and their inspection, domestic workers, regularisation of Cambodian workers in Thailand, returnees from Thailand and the 2026 ban on goods made with forced labour, all from the Ministry of Labour and Vocational Training (mlvt.gov.kh); and the 2008 Law on Suppression of Human Trafficking and Sexual Exploitation from the National Committee for Counter Trafficking (ncct.gov.kh). Myanmar (19): the laws and rules the Ministry of Labour lists as in force (mol.gov.mm), including the Overseas Employment Law 1999 and the Employment Restriction Act 1959.
- English titles of Cambodian rows are IMR working translations; numbers and dates come from the listing or the file name and are flagged "to be checked" where not read from the text. Sub-Decree 190 (2011) is already on the site.
- The Myanmar Ministry of Labour site is run by the government in power since February 2021; the row `source_tier` says so. The Anti Trafficking in Persons Law 2022 was not found on a reachable official site: the Myanmar Law Information System (mlis.gov.mm) did not load. See the follow-up doc.
- `court-decisions-mm-2026-12-02.csv`: 49 candidate decisions from the Myanmar Law Reports, found with the Supreme Court's law report search (rcms.usc.gov.mm) for immigration, citizenship, foreigners, passports, refugees, trafficking, overseas employment, Thailand and Malaysia in the full text, then kept only where the headnote or case line mentions immigration, citizenship, foreigners, deportation, passports or trafficking. Most are 1953 to 1996 cases on citizenship, the Immigration (Emergency Provisions) Act, foreigners registration and deportation. `date` is the law report year. Each `official_link` opens the report on rcms.usc.gov.mm. All rows are unverified. The one trafficking/overseas-employment case already on the site (Ma Thida, 2021) is not repeated.
- Cambodian court decisions: no official public database was found.

## South Asia (2026-12-02)

- `court-decisions-south-asia-2026-12-02.csv`: 42 new decisions found on official court sites, all `unverified`. Sri Lanka Court of Appeal (13, from the yearly judgment lists 2010-2026, screened by keyword), Peshawar High Court (28: Afghan refugees and Proof of Registration cards, citizenship, the Emigration Ordinance, migrant smuggling, exit controls), Supreme Court of Bangladesh (1). Cases already on the site were left out.
- `laws-in-2026-12-02.csv`: two Indian central Acts from India Code (Immoral Traffic (Prevention) Act 1956; Bharatiya Nyaya Sanhita 2023).
- Not reachable from here: Supreme Court of Pakistan search (403), Sindh High Court (timeouts), Islamabad High Court (404), Supreme Court of India and eCourts judgment search (captcha or refused). These are listed in the follow-up document for a manual check.

## South Asia, second attempt (2026-12-02)

- `court-decisions-south-asia-2026-12-02b.csv`: 290 more decisions from official court sites, all `unverified`.
  - Islamabad High Court (229): the judgment search works now. Keyword searches (emigration, immigration, refugee, Afghan, smuggling, trafficking, overseas Pakistani, foreign national, citizenship, deport, Exit from Pakistan, Proof of Registration, alien, Foreigners Act) gave 1,267 hits. Kept 229 that mention migration law, refugees, foreigners or citizenship. Exit-control cases (ECL, PCL, blacklist) were kept only when reported.
  - Supreme Court of Nepal (46): Nepal Kanoon Patrika case categories for trafficking (jiu masne bechne; human trafficking and transportation), foreign employment, citizenship, passport and immigration. Only decisions not already on the site. Dates are Bikram Sambat, with the approximate AD year in `date`.
  - Supreme Court of Sri Lanka (9): screened from all 2,799 judgments on the court list by party names (Bureau of Foreign Employment, Controller General of Immigration and Emigration).
  - Supreme Court of the Maldives (2): screened from 726 judgments by their English summaries. Most summaries are in Dhivehi only, so more cases may exist.
  - Supreme Court of India (4): its judgment search and the SCR search (scr.sci.gov.in) both need a captcha, and Digital SCR does not load, so these come from the Landmark Judgment Summaries page (126 summaries, 2000-2026, screened by keyword). In re Section 6A of the Citizenship Act is already on the site.
- Still not reachable: Supreme Court of Pakistan (search returns 403), Lahore High Court judgment portal (does not load), Sindh High Court search (request never returns), Supreme Court of India full judgment search (captcha).
- `court-decisions-in-scr-2026-12-02.csv`: 86 Supreme Court of India decisions from the Supreme Court Reports search (scr.sci.gov.in). The search needs a captcha, which Pranoto typed in; we ran two searches: the phrase "Foreigners Act" (76 results) and any of deportation, deported, refugee(s), Rohingya, trafficking, emigration, emigrant, bonded, migrant(s) (183 results). 238 unique results were screened. All Foreigners Act results are kept except 8 already on the site; 46 of them only cite the Act and are marked "relevance to be checked". From the second search only clearly migration-related cases are kept (Partition-era evacuee property, tax and similar "refugee" matches left out). Each row gives the neutral and SCR citation; the PDF opens after another captcha on the same site.
