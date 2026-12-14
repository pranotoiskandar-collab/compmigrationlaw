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

## South Asia, three rounds (2026-12-04)

- `laws-south-asia-2026-12-04.csv`: 34 laws and official documents. India (14, India Code): the Inter-State Migrant Workmen Act 1979, the Foreigners Act 1946 and Registration of Foreigners Act 1939 (both repealed by the Immigration and Foreigners Act 2025, kept for the case law), the Passport (Entry into India) Act 1920, the Immigration (Carriers' Liability) Act 2000, the Indian Emigration Act 1922, citizenship amendments, Punjab's human smuggling and travel professionals Acts, the Meghalaya Migrant Workers Act 2020, the Bihar inter-state migrant workmen Act and the Maharashtra Domestic Workers Welfare Board Act 2008. Bangladesh (6, BMET copies): the Overseas Employment and Migrants Rules 2017, the recruiting agent classification rules 2020, the Emigration Rules 2002, the Wage Earners' Welfare Fund Rules 2002, the 2020 returnee loan policy and the 2023 complaints order. Pakistan (4, BEOE): the Emigration Rules 1979 as updated in 2023 (replaces the BEOE front-page link), S.R.O. 1058(I)/2023, the procedure for overseas employment and a 2022 demand-verification guideline. Bhutan (6, Judiciary of Bhutan laws page) and the Maldives (4, MV Laws of the Attorney General's Office, Dhivehi texts) go to the national-laws table.
- `court-decisions-south-asia-2026-12-04.csv`: 3 new decisions (Peshawar High Court on a wife's citizenship by declaration; two Bangladesh High Court Division writs by travel agencies over Umrah overstays in Saudi Arabia). The Peshawar High Court reported judgments were searched again; almost all hits were already in the 2 December files. The Maldives Supreme Court list (718 judgments) was screened by party names; the only immigration case is already in the 2 December file.
- Published on 2026-12-04 (build/merge-incoming/decisions_south_asia_2026_12_04.py, laws_south_asia_2026_12_04.py): 373 decisions from the 2 December files and this one, status C (unchecked), coding from the crawl category. Held back: the 46 Supreme Court of India rows marked "relevance to be checked".
- Not reachable: Supreme Court of Pakistan (Cloudflare block page and 403), Lahore, Sindh and Balochistan High Court judgment searches, Delhi High Court (captcha), Afghanistan Ministry of Justice laws site, Punjab and Khyber Pakhtunkhwa code sites (error pages). The Bhutan Immigration Act 2007 and the Maldives Citizenship Act 9/95 were not found on an official site.

## South Asia, five more rounds (2026-12-04, evening)

- `laws-south-asia-2026-12-04b.csv`: 19 laws and official documents. India (10, India Code): the Kerala Non-Resident Keralites' Welfare Act 2008 and NRI (Keralites) Commission Act 2015, the Punjab State Commission for NRIs Act 2011, the Assam Private Placement Agencies Act 2019, the Maharashtra Domestic Workers Welfare Board Rules 2010, the Tamil Nadu domestic workers' scheme 2007, the Foreigners Law (Application and Amendment) Act 1962, the Plantations Labour Act 1951 and its 2017 Assam amendment, and the Building and Other Construction Workers Act 1996 (the last two central Acts repealed by the 2020 OSH Code). Nepal (8, Department of Foreign Employment files on the government file server): directives on seasonal workers (2079) and on technical interns for Japan (2066), procedures on fraud-complaint mediation, orientation training and recruitment agency branch offices, and the third to fifth amendments to the Foreign Employment Rules. Bhutan (1): the Immigration Act 2007 (Judiciary of Bhutan copy), which the first rounds had not found.
- `court-decisions-mv-et-2026-12-04.csv`: 158 decisions of the Employment Tribunal of the Maldives (employmenttribunal.gov.mv). The Tribunal lists 1,788 decisions with party names in Dhivehi. We transliterated the claimants' names and kept the cases where the claimant is clearly a foreign worker (a foreign nationality stated, or a clearly non-Maldivian name); 12 doubtful or duplicate rows were dropped. Worker names are not repeated in the file. Judgments are in Dhivehi and were not read. 28 rows have no usable date in the list.
- Published on 2026-12-04 (build/merge-incoming/decisions_mv_et_2026_12_04.py, laws_south_asia_2026_12_04b.py), status C (unchecked).
- Checked, nothing new: Bangladesh Supreme Court judgment search, Sri Lanka Bureau of Foreign Employment, Bhutan judgments list, Sri Lanka Supreme Court judgments list (searches case numbers only; no subject search). Not reachable: Supreme Court of Pakistan, Lahore High Court, Pakistan Code, Nepal Foreign Employment Tribunal site (fet.gov.np), Afghanistan Ministry of Justice and Ministry of Refugees sites, MV Laws search (Maldives Citizenship Act still not found).

## South Asia, six more rounds (2026-12-04, night)

- `laws-south-asia-2026-12-04c.csv`: 18 laws. India (16, India Code, searched by title through the India Code search service for migrant, emigrant, inter-state, bonded, citizenship, passport, placement, non-resident, contract labour and similar terms): state rules under the Inter-State Migrant Workmen Act (Punjab, Haryana, Rajasthan, Goa, Andaman and Nicobar), the Chhattisgarh (2013) and Maharashtra (2025) private placement agencies Acts and the Chhattisgarh rules, the Tamil Nadu Non-Resident Tamils' Welfare Act 2011 and Board Rules 2022, the Passport Rules 1980, the Citizenship Rules 2009, the National Register of Citizens rules 2003, the Bonded Labour System (Abolition) Rules 1976, the Contract Labour Act 1970 and the Unorganised Workers' Social Security Act 2008. Bangladesh (2): the Control of Entry Act 1952 and the Passport (Offences) Act 1952, found by screening the full alphabetical index of Laws of Bangladesh (English and Bangla titles); everything else on migration there was already on the site.
- `court-decisions-south-asia-2026-12-04c.csv`: 3 Supreme Court of Nepal decisions from the newest Nepal Kanoon Patrika issues (records 10450-10700 screened): habeas corpus for a Pakistani national held by the Department of Immigration for overstaying, a citizenship mandamus, and a writ that cites the Foreign Employment Act.
- `court-decisions-mv-et-2026-12-04b.csv`: 20 more Employment Tribunal of the Maldives claims by foreign workers, from a second screen of the claimant names (nationalities stated include the Philippines, China, India, the United Kingdom, the United States, Ireland, Italy and Barbados).
- Published on 2026-12-04 (decisions_south_asia_2026_12_04c.py, decisions_mv_et_2026_12_04.py with MV_ET_IN, laws_south_asia_2026_12_04c.py), status C.
- Checked, nothing new: Islamabad High Court (22 search terms through the court's own search service; no migration judgment dated after the 2 December crawl) and the Sri Lanka Court of Appeal judgment lists for 2014-2026 (screened by the court's keywords; all 15 migration-related judgments were already on the site).

## Southeast Asia re-crawl (2026-12-03)

- `laws-la-2026-12-03.csv`: 32 Lao laws, decrees, ministerial agreements and provincial instructions from the Lao Official Gazette (laoofficialgazette.gov.la, Ministry of Justice). Picked from the 1,484 instruments the Gazette lists as in force by searching the Lao titles for labour, foreign/alien, entry-exit, border, trafficking, nationality and visa terms. Includes the Labour Law (2013), the Law on Entry, Exit and Management of Foreigners (2014), the Anti-Human Trafficking Law (2015), the Law on Passports (2022), the 2020 Decree on sending Lao workers abroad, the 2021 agreement on foreign workers in Laos, the 2022 agreement on domestic workers, the 2024 agreement on seasonal workers in Korea and the 2026 agreement on labour in agriculture. English titles are IMR working translations; each row links to the Gazette record and gives the PDF in `note`. Laos had no rows before.
- `laws-tl-2026-12-03.csv`: 18 Timor-Leste laws and decree-laws from the Jornal da República index of the Ministry of Justice (mj.gov.tl/jornal): the Migration and Asylum Law 11/2017 and its 2021 amendment, the Trafficking Law 3/2017, the Labour Law 4/2012, the Bayu-Undan labour and migration regime, nationality, passports, the Migration Service statute and the 2022 decree-law on protecting Timorese citizens abroad. Timor-Leste had no rows before.
- `court-decisions-vn-2026-12-03.csv`: 6 official precedents (án lệ) of Viet Nam's Supreme People's Court from anle.toaan.gov.vn: two on human trafficking (65/2023/AL, 66/2023/AL) and four on property of Vietnamese people who emigrated (02/2016, 32/2020, 35/2020, 68/2023). All 90 precedents were screened by title. Viet Nam had no decisions before.
- Not reached: Viet Nam's judgment publication portal (congbobanan.toaan.gov.vn) did not load from the cloud, from the built-in browser or from Chrome. Timor-Leste's court decision search (tribunais.tl/busca.htm) is "under maintenance" and its jurisprudence site asks for a login. Both are in the follow-up doc.

## 2026-12-04 (Southeast Asia retry)

- `court-decisions-id-ph-2026-12-04.csv`: 7 decisions of the Constitutional Court of Indonesia (mkri.id) not yet on the site, found with the Court's own search for pekerja migran, tenaga kerja asing, tenaga kerja Indonesia, keimigrasian, perdagangan orang and kewarganegaraan: the Job Creation Law labour-cluster ruling 168/PUU-XXI/2023, a withdrawn 2026 petition on Law 18/2017, the 2013 overseas-voters case, three Citizenship Law cases and the 2007 death-penalty case where foreign petitioners were refused standing. Plus 1 Philippine Supreme Court decision on naturalization (Republic v. Wall, 2026) from the E-Library; every other migration-related E-Library decision posted for 2026 (up to August) was already on the site.

## 2026-12-04 (Cambodia and Myanmar, another round)

- `laws-kh-mlvt-2026-12-04.csv`: 16 Cambodian instruments from the Ministry of Labour and Vocational Training's lists of prakas, sub-decrees and notices (all 351 list entries read): Inter-Ministerial Prakas No. 86/21 (Safe and Fair advisory committee) and 15 ministry notices and one instruction from 2025-2026 on recruitment abroad (bans on recruitment to Africa, Armenia, Russia, and to fishing and mining work; Israel, Viet Nam and Singapore schemes), returnees from Thailand, and work permits for foreigners. Notices are typed "guidance" (official guidance, not legislation). Titles translated by IMR; texts not read.
- `court-decisions-mm-2026-12-04.csv`: 2 Myanmar Supreme Court rulings from the law reports search (rcms.usc.gov.mm) with seven new search terms (abroad, immigration, refugees, passports, entry, overseas employment, trafficking). 77 new results were screened from their headnotes; the rest were land, inheritance, customs and procedure cases.
- Checked, nothing to add: Cambodia's Constitutional Council (ccc.gov.kh, all 243 decisions 1998-2026; none on migration, nearest are the trade union law reviews); the Myanmar Supreme Court's main site (its "judgments" pages list cases due for judgment, not texts). Cambodia publishes no court judgments online.

## 2026-12-04 (Myanmar, Ministry of Labour notices)

- `laws-mm-mol-2026-12-04.csv`: 9 Ministry of Labour notices and orders on overseas employment (2024-2026) from mol.gov.mm, found through the site's own search: Overseas Worker Identification Card (OWIC) rules and fees, departure checks and permits for workers home on leave, PJ passports, pre-departure requirements, and the 2024 order requiring remittances through official channels. Typed "guidance" (the order "regulation") (official guidance, not legislation). The site is run by the government in power since February 2021. Titles were translated by IMR from the Burmese titles; the texts were not read because the site stopped responding part-way through the crawl.
- `laws-kh-ncct-2026-12-04.csv`: Cambodia's two five-year national strategic plans against trafficking in persons (2014-2018 in Khmer, 2019-2023 in English and Khmer) from the National Committee for Counter Trafficking (ncct.gov.kh), typed "policy". The committee's law page holds only the 2008 trafficking law (already on the site) and the Palermo Protocol.
- `laws-kh-immigration-2026-12-04.csv`: 3 Cambodian instruments from the General Department of Immigration's official-documents list (immigration.gov.kh): the 2025 Law on the Amendment of the Law on Nationality, the 2025 constitutional amendment of Article 33 (nationality) and the 2025 decision setting up the commission against online scams. The list loads from a database, so each link is the item page, not a PDF. Titles translated by IMR; texts not read.
- Correction (later on 2026-12-04, after the texts could be read): the 2023-07-20 item was a news report of a meeting, not a notice, and was removed; the 2024-09-05 item is an order (အမိန့်ကြော်ငြာစာ) with a PDF and is now typed as such.

- `laws-vn-vbpl-2026-12-04.csv` (4 Dec 2026, evening): 10 Vietnamese decrees, circulars and Supreme People's Court
  guidance from the Ministry of Justice National Database of Legal Documents (vbpl.vn), found by title searches for
  overseas work, nationality, trafficking and exit/entry: service standards for sending workers abroad (04/2026/TT-BNV),
  the guest-worker database, language-training norms, Decree 38/2020, the 2025 nationality decree and forms circular,
  the Judges' Council resolution on trafficking offences, the 2026 expulsion decree and border exit-control circulars.
  Each link is the database's own page. Script `build/merge-incoming/laws_vn_vbpl_2026_12_04.py`.
- `laws-la-2026-12-04.csv` (4 Dec 2026, evening): 9 more Lao laws, decrees and instructions from the Lao Official
  Gazette (laoofficialgazette.gov.la). The whole list (1,484 documents) was read and titles with migration-related words
  not yet on the site were screened by hand: citizen database and ID cards (2025), social security amendment (2025),
  Attapeu labour contracts (2023), honorary citizenship (2022), National Border Law (2021), family registration law and
  instruction, Law on Representative Offices Abroad (2018) and labour dispute decree (2018). Foreign exchange, trade and
  transit-of-goods items that matched only on "foreign" or "transit" were dropped. Script
  `build/merge-incoming/laws_la_gazette_2026_12_04.py`.
- `laws-mm-mol-2026-12-04b.csv` (4 Dec 2026, evening): 10 more Myanmar Ministry of Labour notices (2022-2026) from
  mol.gov.mm, found with the site's search for "ပြည်ပ" (abroad) and "OWIC": departure permits, agency licences and tax,
  Overseas Worker Identification Card rules and fees, pre-departure orientation. Type "guidance"; the site is run by
  the government in power since February 2021. News items, a warning naming two agencies, and lists of names were left
  out. Script `build/merge-incoming/laws_mm_mol_2026_12_04b.py`.
- `laws-id-jdih-bp2mi-2026-12-04.csv` (4 Dec 2026, evening): 11 regulations of the former migrant worker agency
  (BP2MI 2021-2023, BNP2TKI 2010-2015) that JDIH KP2MI still shows as in force (list "Peraturan Kepala BP2MI", 144 items
  read): computerised protection system, volunteer communities, assistance to workers in distress, Nunukan border
  placement, one-stop services, service standards, pre-departure briefing, seafarers and fishing crew on foreign ships,
  overseas job exchange. Repealed items and internal administration rules were left out. Script
  `build/merge-incoming/laws_id_jdih_bp2mi_2026_12_04.py`.
- `laws-ph-dmw-advisories-2026-12-04.csv` (4 Dec 2026, evening): 22 more Department of Migrant Workers issuances
  (2022-2026) from dmw.gov.ph: five department orders not on the site, the 2024 whitelisting memorandum circular, and 16
  of the 191 listed advisories (fees and escrow, agency licences, domestic workers' minimum pay and reform, insurance,
  OFW Pass, watchlist clearance, deployment bans and restricted markets). Office notices, maintenance, awards and the
  routine IBF war-zone list updates were left out. POEA issuances on both the new and the old DMW site are "under
  maintenance". Script `build/merge-incoming/laws_ph_dmw_2026_12_04b.py`.
- `laws-tl-2026-12-04.csv` (4 Dec 2026, evening): 4 more Timor-Leste decree-laws from the Jornal da República
  (mj.gov.tl/jornal), after screening the full lists of laws (325) and decree-laws (977): e-passport validity extension
  (2023), amendment of the anti-trafficking commission decree (2023), allowance for nationals abroad (2020) and visas on
  arrival and in transit (2010). All migration laws on the laws list were already on the site. Script
  `build/merge-incoming/laws_tl_jornal_2026_12_04.py`.
- `laws-id-bpk-perda-2026-12-05.csv`: 42 Indonesian regulations on migrant worker protection from the legal database of
  the Audit Board of Indonesia (peraturan.bpk.go.id, part of the national JDIH network), searched on 5 December 2026 for
  "pelindungan pekerja migran" and "perlindungan tenaga kerja indonesia" (650 results). 39 are provincial and district
  regulations (Peraturan Daerah, Peraturan Gubernur, Peraturan Bupati) from East, Central and West Java, Yogyakarta,
  Lampung, West and East Nusa Tenggara, West Sulawesi and West and South Kalimantan; eight older district regulations
  made under the 2004 overseas workers law are kept with a note that they may no longer be applied. Also the 2023
  Social Affairs regulation on trafficking victims and migrant workers in difficulty and the two 2024 Presidential
  Regulations on the ministry and agency. Regulations the database shows as repealed or replaced, and national
  regulations already on the page or revoked in 2026, were left out. Published by
  `build/merge-incoming/laws_id_bpk_perda_2026_12_05.py`.
- `laws-vn-vbpl-2026-12-05.csv`: 3 more Vietnamese instruments from the National Database of Legal Documents (vbpl.vn),
  title searches on 5 December 2026 (workers going abroad, foreign workers, exit, trafficking; 289 hits): Circular
  71/2026/TT-BCA on exit bans and refusal of entry, Circular 04/2015/TT-BCA on entry, exit and residence forms for
  foreigners, and Joint Circular 01/2013 on prosecuting trafficking. The other in-force national hits were already on the
  page. Published by `build/merge-incoming/laws_vn_vbpl_2026_12_05.py`.
- `laws-ph-dmw-2026-12-05.csv`: 20 more 2026 issuances of the Philippine Department of Migrant Workers, read from the
  issuances list behind dmw.gov.ph on 5 December 2026 (88 items screened): the SPINB circular on returning nurses and
  health workers and 19 advisories on seafarers in war zones, illegal recruitment, Japan's pension and Specified Skilled
  Worker rules, minimum pay abroad, destination-country rules and service on foreign employers in disciplinary cases.
  Official guidance, not legislation. Published by `build/merge-incoming/laws_ph_dmw_2026_12_05.py`.
- `laws-id-bpk-2026-12-05b.csv`: 45 more Indonesian laws and regulations from the BPK legal database
  (peraturan.bpk.go.id), title searches on 5 December 2026 for trafficking, migrant workers, immigration, citizenship
  and foreigners (821 results read). Trafficking: the Palermo Protocol and ASEAN convention ratifications, the 2008
  victim-services and task-force regulations, two women's ministry regulations and 24 provincial, district and city
  rules from sending and border areas. Migrant workers: return coordination (2013), the protection team and the task
  force for workers facing the death penalty (2011, 2012), the 2024 Manpower regulation on placement officers and
  families, health-check fees (2015) and South Sulawesi's one-stop unit. Immigration and citizenship: the 2011
  Immigration Law, its 2024 amendment and 2013 implementing regulation, the 2025 rules on supervision and
  administrative action and on diaspora visas, the 2006 Citizenship Law, the 2022 procedure amendment and the 2023
  rule on children with dual citizenship. Repealed rules and local levies on foreign worker permits were left out.
  Published by `build/merge-incoming/laws_id_bpk_2026_12_05b.py`.
- `laws-id-bpk-perda-2026-12-05b.csv`: 61 more Indonesian regulations from the BPK legal database (peraturan.bpk.go.id),
  read on 5 December 2026 with title searches for 30 phrases (migrant workers, TKI, recruitment, one-roof services,
  trafficking, task forces, domestic workers, crew, returns, forced labour) and the full lists by issuer (BNP2TKI,
  BP2MI, KP2MI, Foreign Affairs, Manpower): 1,660 results, 296 not repealed and not yet on the site. Kept 9 provincial
  and district rules on migrant workers (loans, one-door and one-roof services, agency branches, older TKI rules kept
  with a note), 43 regional anti-trafficking rules, task forces and action plans, and 9 national rules (2021 and 2023
  amendments to the national anti-trafficking task force, immigration monitoring against trafficking, KP2MI One Data
  2026, fishing crew 2026, STCW-F and ILO C88 ratifications, 2011 instructions on nationals in Egypt and Libya). Left
  out: repealed rules, older regency rules replaced by newer ones on the site, ended action plans, local-hiring rules,
  internal administration and "TKI" hits meaning a councillors' allowance. Published by
  `build/merge-incoming/laws_id_bpk_perda_2026_12_05b.py`.
- `laws-id-jdih-regional-2026-12-05.csv`: 19 Indonesian regional rules from official provincial and regency JDIH sites
  (Central Java, Lampung, East Java, Cirebon Regency, East and West Nusa Tenggara), read on 5 December 2026: provincial
  regulations on overseas workers and trafficking (NTT, NTB), anti-trafficking task forces, action plans and victim
  services, migrant worker protection teams and forums, online registration at the Cirebon one-roof service, and the
  2018 NTT departure moratorium. Every row links to the JDIH page that shows it as in force. Nothing new on Cianjur,
  Indramayu or East Lombok; West Java JDIH refused access. Published by
  `build/merge-incoming/laws_id_jdih_regional_2026_12_05.py`.

## Subnational rules (2026-12-07)

`laws-subnational-2026-12-07.csv`: 9 rules made below the national level, merged into `laws-policies.csv` and `oc-data.js` by `build/merge-incoming/laws_subnational_2026_12_07.py`. All Unverified.

- Philippines (4): Pangasinan Provincial Ordinance 149-2011 (OFW desk), La Union Provincial Ordinance 140-2018 (Migrants Protection Act), Quezon City Ordinance SP-2500 s. 2016 (Migrants Resource Center), Mandaluyong Ordinance 975 s. 2024 (OFW help desk; page opened). La Union and Quezon City link to official news items because the ordinance texts are not online.
- Indonesia (2): Gresik Regency Regulation 11/2025 (migrant worker protection; JDIH Gresik blocks visitors from outside Indonesia) and Sukabumi Regency Regulation 8/2023 (manpower; migrant provisions not yet read). The other sending regencies named for this crawl (Sukabumi 2009 and 2025, Central Lombok, Kendal, Malang, Brebes, Demak, Wonosobo, Banyuwangi) are already on the site. Ponorogo Regulation 7/2021 and East Lombok Regulation 5/2021 were found only on secondary sites.
- Pakistan (2): Sindh Women Agricultural Workers' Act 2019 (Sindh Act V of 2020) and Punjab Overseas Pakistanis Commission Act 2014. The Punjab, Sindh and Khyber Pakhtunkhwa code sites did not load from oto's Chrome, so neither page was opened.
- India (1): Kerala Non-Resident Indians' (Keralites) Commission Act 2015 (Act 3 of 2016), India Code. Most other state Acts and rules on migrants are already on the site.

### Subnational round 3 (2026-12-07)

`laws-subnational-2026-12-07c.csv`: 56 rows, merged by `build/merge-incoming/laws_subnational_2026_12_07c.py` into `laws-policies.csv` and `oc-data.js`. Topics carry "(added 2026-12-07, unverified)".

- Vietnam (23): provincial People's Council resolutions and People's Committee decisions on support for workers going abroad under contract (loans, training, fees), from the national legal database vbpl.vn (local documents, title search). Only rules still in force and running into 2026 or later. After the 2025 province mergers some issuing provinces now sit inside larger ones (Bến Tre in Vĩnh Long, Hòa Bình in Phú Thọ, Yên Bái in Lào Cai); the note says so.
- Indonesia (21): provincial and regency regulations from peraturan.bpk.go.id whose BPK summary mentions migrant workers and that are not marked repealed, e.g. Sampang 3/2026, Cianjur 14/2025, Pamekasan 7/2025, East Java Perda 4/2016, Pergub 17/2017 and 24/2018, Tuban Perbup 39/2021. Older rules likely replaced (Cianjur 1/2012, Sukabumi 13/2005, Jembrana 4/2013) were left out.
- Pakistan (7): Sindh Domestic Workers Welfare Act 2026, Home Based Workers Act 2018, Bonded Labour System (Abolition) Act 2015, Minimum Wages Act 2015, Payment of Wages Act 2015 (sindhlaws.gov.pk PDFs); Khyber Pakhtunkhwa Bonded Labour Act 2015; Punjab Domestic Workers Act 2019 (Assembly bill page; the Punjab code site did not load).
- Philippines (5): Pangasinan municipal anti-trafficking ordinances (San Nicolas, Rosales, Sison, Pozorrubio, Urbiztondo), linked to the Provincial Board issuance pages that review them.
- Not found online: Thai provincial border-worker announcements, Telangana Gulf ex-gratia orders, Nepali provincial rules on foreign employment.

### Subnational and implementing rules, round 4 (2026-12-07)

`laws-subnational-2026-12-07d.csv`: 54 rows, merged by `build/merge-incoming/laws_subnational_2026_12_07d.py`. Topics carry "(added 2026-12-07, unverified)".

- Vietnam (39), vbpl.vn local documents, shown as in force: 25 provincial and city decisions delegating work permit procedures for foreign workers after Decree 219/2025/ND-CP, 4 coordination regulations on managing foreign workers (Hanoi, Hai Phong, Da Nang, Bac Ninh), 7 People's Council resolutions on work permit fees (2025-2026), Hai Phong's free trade zone skilled-worker criteria, and 3 rules on support for trafficking victims (two made under the old Decree 09/2013; the note says to check).
- Indonesia (14), peraturan.bpk.go.id: recent provincial and regency manpower regulations whose abstract covers migrant or foreign workers (East Kalimantan, Lampung, West Nusa Tenggara, North Kalimantan, Central Lombok, Palangka Raya, Hulu Sungai Selatan, Banyumas, Bekasi), Konawe's foreign worker health screening rule, and four local-hiring regulations (Nunukan, Malinau, Kutai Kartanegara, Bengkalis). Separate perda on foreign worker permit fees (2016-2023) were left out: Law 1/2022 moved all local levies into one consolidated perda per region.
- India (1): Occupational Safety, Health and Working Conditions (Central) Rules, 2026 (national implementing rules; labour.gov.in PDF, not opened). The Labour Codes took effect on 21 Nov 2025; state rules under them replace the state Inter-State Migrant Workmen Rules already on the site, which should be checked. Most state OSH rules found were drafts or on sites that did not load.
