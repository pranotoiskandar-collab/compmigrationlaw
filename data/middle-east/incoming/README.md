# Middle East (outside the GCC): incoming

Crawl of 2026-11-20. Covers Egypt, Lebanon, Iraq and Israel. The six GCC states are in `data/gcc/`, and Jordan's main laws came in on 2026-11-18 (`data/migration-law/incoming/jordan-laws-2026-11-18.csv`), so they are not repeated here. All rows are Unverified until an editor places them.

## Files

| File | Rows | What it holds |
| --- | --- | --- |
| `laws-2026-11-20.csv` | 13 | Egypt: trafficking law 64/2010, migrant smuggling law 82/2016, Decree-Law 89/1960 on foreigners and four amending laws. Lebanon: trafficking law 164/2011, Order 319/1962 on foreigners. Iraq: residence law 76/2017, trafficking law 28/2012. Israel: Entry into Israel Law 1952, the Thailand-Israel agreement on agricultural workers (TIC) |

## Sources and how to read `source_tier`

- **official**: the government's own site (Lebanon Ministry of Justice; Israel Population and Immigration Authority on gov.il).
- **UN-hosted copy (UNODC SHERLOC)**: the text as filed with the UN Office on Drugs and Crime legislation database. This is a UN site, not the national gazette. Use it as a reliable copy and replace with the gazette link when an editor finds one.

## Not found from the cloud or the browser

Syria, Yemen and Iran have no official law database that could be reached, and the main texts for Egypt (Asylum Law 2024, Labour Law 2025), Iraq (Labour Law 37/2015) and Israel (Knesset texts) sit behind bot checks or failed to load. No court decisions were reachable for these countries. All of these are listed in `../../pacific/incoming/unreachable-portals-2026-11-20.md` and in the follow-up doc for a person to look up.

Descriptive only: rows record what the law says, with no ranking or assessment.

## 2026-11-21: Türkiye and North Africa

| File | Rows | What it holds |
| --- | --- | --- |
| `laws-2026-11-21.csv` | 22 | Türkiye 17: Law 6458 on Foreigners and International Protection, Law 6735 on International Labour Force, the Temporary Protection Regulation, the 2016 regulations on work permits for people under temporary and international protection, the Labour Law 4857, the Settlement, Passport and Citizenship Laws, the Penal Code articles on smuggling and trafficking, and newer regulations (2022 implementing regulation of Law 6735, 2025 regulation on recovering deportation costs from employers). North Africa 5 (from UNODC SHERLOC): Morocco Laws 02-03 and 27-14, Tunisia Organic Law 2016-61, Algeria Law 23-04, Libya Law 19 of 2010. |

Turkish rows link to the official Presidency legislation portal (mevzuat.gov.tr) and give the Official Gazette (Resmî Gazete) date and number read from the portal. The English titles are our translations. Where a note says "check", the point comes from our reading of the law's scope and must be confirmed against the text. North African rows are kept here with Egypt; they are UN-hosted copies and still need gazette links.

Türkiye Constitutional Court decisions and Moroccan, Tunisian, Algerian and Libyan gazette links are in the follow-up Google Doc, Part N.

## 2026-12-03: retry of blocked portals (Gulf, Iraq, Israel, Türkiye)

| File | Rows | What it holds |
| --- | --- | --- |
| `court-decisions-2026-12-03.csv` | 189 | Iraq 4: Federal Supreme Court rulings on the Residence of Foreigners Law (2016, two in 2018) and on nationality for Palestinians (2010), with the court's own one-line principle. Israel 76: Supreme Court judgments (2005-2026) found by searching the court's database for "foreign workers", "foreign worker" (f.), "Foreign Workers Law", "asylum seekers", "infiltrators" and "agricultural workers" (Hebrew), kept where the parties show a migration case (Ministry of Interior or Population Authority, Kav LaOved, Hotline for Refugees and Migrants, manpower companies, named migrants). Türkiye 109: Constitutional Court individual-application judgments on the merits (2015-2026) that mention deportation (*sınır dışı etme*); 89 found a violation and 20 found none. |
| `laws-ae-2026-12-03.csv` | 8 | UAE federal texts not yet on the Gulf page: Executive Regulation of the Entry and Residence Law (Cabinet Resolution 65/2022), classification of establishments (18/2022), unemployment insurance rules (97/2022), the 2025 workers' insurance benefits fund (210/2025), family and domestic worker sponsorship (9/1995), and others. |
| `link-upgrades-2026-12-03.csv` | 9 | Official full-text links for 8 Israeli decisions already on the site (most now point to the court homepage) and a direct link for UAE Federal Decree-Law 29/2021. |

**How to read the status.** Iraqi rows give the court's published principle. Israeli and Turkish rows come from the courts' own search lists: case number, parties, date, and (for Türkiye) the outcome. The topic is inferred from the parties and the search term and must be confirmed by reading the judgment. Rows marked "check" are the least certain. Turkish rows that looked like cases about Turkish citizens (the keyword appears in passing) were left out.

**Portals.** The UAE federal legislation portal and Iraq's Federal Supreme Court site opened this time; Israel's Supreme Court database (supremedecisions.court.gov.il) and the Türkiye Constitutional Court database opened in the browser on the editor's computer. Still unreachable: Saudi Bureau of Experts (laws.boe.gov.sa), Kuwait Constitutional Court, gov.il (blank page). Egypt's Supreme Constitutional Court search works but the free-text search gave no migration rulings on a first try.

Descriptive only: rows record what the court or the law says, with no ranking or assessment.

## 2026-12-04: new sources (Egypt, Jordan, more Türkiye and Iraq)

| File | Rows | What it holds |
| --- | --- | --- |
| `court-decisions-2026-12-04.csv` | 15 | Egypt 5: Supreme Constitutional Court rulings on nationality through a foreign mother (2019), the tax on Egyptians working abroad (1999), passport refusals and wives' passports (2000), and housing leases of non-Egyptian tenants whose residence ends (2002, 2016), with the court's own subject line and operative part. Türkiye 6: Constitutional Court individual applications on the merits found by searching for administrative detention of foreigners ("idari gözetim", "geri gönderme merkezi"), kept only where the applicant appears to be a foreign national. Iraq 4: Federal Supreme Court appeal rulings (2007-2009) that a child of an Iraqi mother and a foreign father is Iraqi. |
| `laws-jo-2026-12-04.csv` | 9 | Jordan Ministry of Labour texts posted on mol.gov.jo: 2012 Instructions on employing and recruiting non-Jordanian workers, 2020 Instructions on Syrian workers, 2024 Instructions on domestic worker recruitment offices, the decision on domestic worker recruitment costs, a 2017 decision on domestic worker insurance, the 2025 day-labourer free permit and 2024 specialised-skills permit principles, and two farm texts (inspection of agricultural activity, safety and health at agricultural worksites, 2021). |
| `link-upgrades-2026-12-04.csv` | 1 | The ministry now posts an Arabic edition of the Comprehensive Guide on work permits dated 30 November 2026. |

**How to read the status.** Egyptian and Iraqi rows give the court's own words (subject line, operative part or published principle). Turkish rows come from the court's search list only; that the applicant is a foreign national is inferred from the name. Jordanian titles come from the ministry's lists and PDF headings; two of the PDFs are scans, and gazette numbers are still to be read.

**Not reachable or not usable on 4 December 2026** (details in the follow-up Google Doc): Egypt Court of Cassation (cc.gov.eg) is subscription-only and its terms ban bulk copying; Iraq's Legal Database (iraqld.hjc.iq) blocks our address; Jordan Constitutional Court (cco.gov.jo), Morocco (sgg.gov.ma, adala.justice.gov.ma), Tunisia (legislation.tn) and the Saudi Ministry of Justice judicial portal (sjp.moj.gov.sa) did not load; Lebanon's Ministry of Justice legal database (ldb.justice.gov.lb) needs a login; Bahrain Constitutional Court (ccb.bh) posts about 90 judgments as untitled PDFs, which a person needs to screen; Oman's legal portal (mjla.gov.om) has a certificate error today.

## 2026-12-04, round 5 (Gulf files in data/gcc/incoming/)

- `../../gcc/incoming/court-decisions-bh-2026-12-04.csv`: 1 Constitutional Court of Bahrain ruling (Case D/7/2011, Labour Market Regulation Law art. 36(d), employer fined for employing a foreign worker without a permit; claim rejected). All 93 rulings on ccb.bh were downloaded from the court's list and screened by their text layer for foreign workers, residence, nationality, sponsorship and deportation. A second ruling, Case T-H/1/2011 (constitutional review of the 2011 National Safety decree, including its measures on revoking nationality and removal; request rejected), was added after Pranoto agreed on 4 December, listed plainly like any other entry. About 20 older rulings (2003-2006 and a few 2010-2014) are scans with no text layer and were not screened.
- `../../gcc/incoming/laws-om-2026-12-04.csv`: 6 Oman decisions from the official portal mjla.gov.om (4 Royal Oman Police amendments to the Foreigners' Residence Law regulation, 2021-2024; 2 Social Protection Fund decisions on non-Omani workers' maternity and sick-leave insurance). Found by reading decision pages /decisions/ar/1095/show/1300-2320.
- Still unreachable on 4 December evening: cco.gov.jo (hangs in Chrome too), iraqld.hjc.iq (Cloudflare "you have been blocked" in Chrome too), sjp.moj.gov.sa (fails).

## 2026-12-04, round 6 (Iran)

- `laws-ir-2026-12-04.csv`: 16 Iranian laws, regulations and decisions on foreign nationals, refugees and foreign
  workers, from title searches on the National Laws and Regulations Portal (qavanin.ir, Vice-Presidency for Legal
  Affairs). Solar Hijri dates converted. Titles translated by us; texts not read in full. Merged by
  `build/merge-incoming/laws_ir_2026_12_04.py`.
- `court-decisions-ir-2026-12-04.csv`: 5 rulings of the Court of Administrative Justice whose texts are posted on
  qavanin.ir. Merged by `build/merge-incoming/decisions_me_round6_2026_12_04.py`. The court's own site
  (divan-edalat.ir) refused access from outside Iran.
- Retries the same evening: Jordan Constitutional Court (cco.gov.jo) hangs, Iraq HJC legal database blocked by
  Cloudflare, Saudi MoJ judgments portal does not load.

## Round 7 (4 December 2026): Bahrain, Kuwait and Qatar

Files are in `data/gcc/incoming/`; merged by `build/merge-incoming/decisions_gulf_2026_12_04.py`. All entries are status C (unverified): the holding paraphrases the court's own published principle, and the full judgment has not been read.

| File | Rows | What it holds |
|---|---|---|
| `../../gcc/incoming/court-decisions-qa-2026-12-04.csv` | 38 | Qatar Court of Cassation rulings found through the text search of the Supreme Judiciary Council's encyclopedia (encyclop.sjc.gov.qa). 34 added; 4 skipped because the same appeal number and date are already on the site (further principles of the same ruling). |
| `../../gcc/incoming/court-decisions-bh-cassation-2026-12-04.csv` | 101 | Bahrain Court of Cassation rulings, 1990-2025, from the Supreme Judicial Council's official collection of principles (ahkam.sjc.bh): work permits and void contracts, repatriation, domestic workers, recruitment fees, transfer between employers, residence and family visas, passports, LMRA offences, expulsion, trafficking, nationality. Rulings on nationality revocation under the terrorism law are listed in four grouped entries with descriptive wording only. |

**Kuwait.** Nothing new: the Ministry of Justice legislation pages hold only laws already on the site. The Constitutional Court (ccourt.gov.kw), the Public Authority for Manpower (pam.gov.kw) and the Fatwa and Legislation Department (fatwa.gov.kw) did not open. Bahrain legislation (lloc.gov.bh, labour category) and Qatar legislation (Al Meezan) are already current on the site. Qatar Court of Appeal (ct=2) holds two labour rulings only and was not taken.

## Round 8 (4 December 2026): Lebanon

`court-decisions-lb-2026-12-04.csv` (72 rows), merged by `build/merge-incoming/decisions_lb_2026_12_04.py`. Status C (unverified): the holding paraphrases the published principle, and the full judgment has not been read.

Source: legiliban.ul.edu.lb, the legal database of the Lebanese University's Centre for Research and Studies in Legal Informatics. It is a public-university database, not a court's own site, and each entry says so. Thirty search terms gave 2,519 hits; 381 carried migration subject tags, 317 were kept after screening and 72 were picked.

| Court | Rows | Topics |
|---|---|---|
| Labour Arbitration Councils | 31 | work permits and reciprocity for foreign workers, exclusion of domestic workers (Labour Code art. 7), dismissal |
| State Shura Council | 16 | expulsion and residence decisions, passports, social security for foreign and Palestinian workers, naturalisation |
| Court of Cassation (Civil) | 12 | nationality (mother's nationality, Alexandretta refugees, Decision 2825, unregistered persons) |
| Criminal Court of Appeal and Criminal Courts | 12 | illegal entry and residence (arts 32 and 36 of the 1962 law), removal after sentence, forged work permits, domestic workers |
| Civil Court of Appeal | 1 | nationality |

Rulings that print no decision number are cited by date. Not reachable this round: Saudi Board of Grievances (bog.gov.sa), Dubai Courts (dc.gov.ae), Jordan Judicial Council (jc.jo), Oman Administrative Court (ac.gov.om), Kuwait Constitutional Court (ccourt.gov.kw), UAE MOHRE. Lebanese laws seen on legiliban but not yet added: Decree 17561/1964 (work of foreigners), Laws 128 and 129/2010 (Palestinian workers), Decision 15/1925 (nationality), Law 3/2025 (Labour Code arts 1, 2, 12).

## Rounds 9 to 13 (4-5 December 2026)

Found with Chrome on Pranoto's MacBook, because the cloud container cannot reach most Middle East sites. All decisions are status C (unverified): the holding paraphrases the court's own published principle, and the full judgment has not been read. All laws are Unverified.

| Round | File | Rows | Merged by | What it holds |
|---|---|---|---|---|
| 9 | `court-decisions-lb-2026-12-05.csv` | 84 | `decisions_lb_2026_12_05.py` | More Lebanon rulings from legiliban.ul.edu.lb (Lebanese University; public-university database, not a court site), picked from the 317 screened in round 8: Court of Cassation (civil) 37, State Shura Council 20, Labour Arbitration Councils 8, Criminal Court 7, Civil Court of Appeal 6, Criminal Court of Appeal 4, Court of Cassation (criminal) 2. Mostly nationality, residence and expulsion, work permits and foreign workers' rights. |
| 10 | `laws-lb-2026-12-05.csv` | 33 | `laws_lb_2026_12_05.py` | Lebanese texts from the same database: Decree 17561/1964 on the work of foreigners and its amendments, work-permit documents, occupations reserved for Lebanese (Decision 38/2026), domestic-worker recruitment offices (Decisions 70/1 of 2003 and 74 of 2025), insurance and deposit certificates, regularisation decisions (2023, 2025), Palestinian refugees, trafficking (Law 682/2005, Decree 9082/2012), nationality. Titles are our English renderings; number, date and Gazette issue as the database shows them. The rows for the Law of 10 July 1962 and Order 319 of 1962 now point to their Arabic text there. |
| 11 | `../../gcc/incoming/court-decisions-bh-cassation-2026-12-05.csv` | 30 | `decisions_gulf_2026_12_05.py` | More Bahrain Court of Cassation rulings (ahkam.sjc.bh, official), from the candidates screened in round 7 and not picked then: repatriation costs, work without a permit (civil and criminal), expulsion, proof of employment, gratuity, nationality and pensions. Qatar: twelve new search terms gave nine unseen rulings, none on migration; scripted page requests to the Qatar encyclopedia then met a bot check, so we stopped there. |
| 12 | `court-decisions-2026-12-05.csv` | 5 | `decisions_me_round12_2026_12_05.py` | Egypt Supreme Constitutional Court (official): ban on foreigners owning agricultural land (1981, 1997, challenges rejected), tax on Egyptians working abroad (1993, held unconstitutional), two nationality cases not accepted (2010, 2021). |
| 13 | none | 0 | | Retry of sites blocked before, now from the MacBook: Dubai Courts (dc.gov.ae), Saudi Board of Grievances (bog.gov.sa), Jordan Judicial Council (jc.jo) and UAE MOHRE did not load; Oman Administrative Court (ac.gov.om) and Kuwait Constitutional Court (ccourt.gov.kw) returned nothing. |

## Rounds 14 to 19 (5 December 2026)

Same method and status rules as rounds 9 to 13.

| Round | File | Rows | Merged by | What it holds |
|---|---|---|---|---|
| 14 | `court-decisions-lb-2026-12-05b.csv` | 20 | `decisions_lb_2026_12_05b.py` | The last useful Lebanon rulings from the round-8 screen (nationality, travel bans, unlawful residence). |
| 15 | `laws-lb-2026-12-05b.csv` | 6 | `laws_lb_2026_12_05b.py` | Laws 128 and 129 of 2010 (art. 9 of the Social Security Code and art. 59 of the Labour Code; Palestinian refugee workers), Circular 29/2011 on Palestinians' personal status documents, Ministry of Labour Decision 6/2005 on the insurance policy for foreign employees and domestic workers, and two older amendments to art. 9 of the Social Security Code (1969, 1975). Source as round 10. |
| 16 | `../../gcc/incoming/laws-om-2026-12-05.csv` | 24 | `laws_om_2026_12_05.py` | Oman decisions of 2010 to 2020 from mjla.gov.om (official), scanned at entries 1 to 1299: the 2011 regulation on recruiting non-Omani workers and two amendments, recruitment fees (2016), camel-herder recruitment (2017), the three 2013 recruitment suspensions (later six-monthly renewals not listed), small enterprises and Omanisation (2015), the 2018 regulation on reporting workers who leave work, Duqm zone work licences (2017), recruitment rules for construction, cleaning and workshops (2020), the 2019 Nationality Law regulation and the 2018 oath decision, and eight Royal Oman Police amendments (2010 to 2019) to the Residence Law regulation. The portal lists most pre-2020 decisions without their number, so the number column gives the issue date. |
| 17 | `court-decisions-2026-12-05b.csv` | 4 | `decisions_me_round17_2026_12_05.py` | Iraq Federal Supreme Court (official), thirteen new search terms: art. 48 of the Residence of Foreigners Law (Director General's power to detain foreigners) unconstitutional, fines upheld (27/2018); passport-law limits on replacing a lost passport unconstitutional (65/2014, 3/2023); renunciation of foreign nationality by holders of high posts (166/2018). Dates are the court website's posting dates. |
| 18 | `laws-ir-2026-12-05.csv` | 12 | `laws_ir_2026_12_05.py` | More Iranian texts from qavanin.ir (official): health and accident insurance of foreign nationals (2020, 2024 amendment), 2014 circular on not employing foreign labour, biometric registration (2010), schools for foreign nationals (2007), service tariff for foreign nationals and refugees (2002), two Head of the Judiciary circulars (expulsion judgments 1999; sanctions on foreign nationals and employers 1998), work of foreign nationals (1959, 1974), the 1965 amendment to the Entry and Residence Law, free-zone visas (2016). |
| 19 | none | 0 | | Türkiye Constitutional Court: keyword searches in the decisions database hung or returned nothing ("mülteci", "sığınmacı"), and the legislation filter did not offer Law 6458. Nothing added; try again later. |

## Rounds 20 to 29 (5 December 2026)

Same method and status rules as rounds 9 to 13.

| Round | File | Rows | Merged by | What it holds |
|---|---|---|---|---|
| 20 | `court-decisions-2026-12-05b.csv` | 3 | `decisions_me_round17_2026_12_05.py` | Iraq Federal Supreme Court (official): Iraqi nationality by birth through an Iraqi father or mother (18/Federal/Cassation/2008), a second case on renouncing foreign nationality in high posts (195/2018), and a challenge to the failure to enact a dual-nationality law, outside the court's jurisdiction (87/2017). |
| 21 | `laws-ir-2026-12-05b.csv`, `court-decisions-ir-2026-12-05.csv` | 18 + 3 | `laws_ir_2026_12_05b.py`, `decisions_ir_2026_12_05.py` | Iran, qavanin.ir (official): work-visa and work-permit instructions under art. 129 of the Labour Law (2003, 2018), border zones closed to foreign nationals (2015 amendment), census and identification of foreign nationals and Iraqi refugees (2001, 2002), schooling of refugees (1983) and schools for foreign nationals (1999), the 1980 Revolutionary Council bill on refugee camps, judiciary advisory opinions (overstay, transport of foreigners without passports, personal status), the 2019 order not to stamp foreigners' passports, investor residence (2025), banking services to lawfully resident foreigners (2026). Court of Administrative Justice: two 2026 rulings on municipal service charges on foreign nationals and the 1999 General Board ruling on non-resident foreigners' immovable property; holdings from the portal's titles only. |
| 22 | `court-decisions-2026-12-05b.csv` | 15 | `decisions_me_round17_2026_12_05.py` | Egypt Supreme Constitutional Court (official): non-Egyptian tenants' leases (rent Law 136/1981 art. 17, five cases), dual nationals standing for parliament (24/37, held unconstitutional), marriage to foreigners and public posts (23/16 held unconstitutional; 151/27 rejected), Nationality Law arts. 2 and 4, Police Academy parentage rule, foreigners' land, sequestration compensation for emigrants, social insurance of Egyptians abroad. Outcome "unknown" where proceedings ended without a ruling on the merits. |
| 23 | none | 0 | | Oman mjla.gov.om: the decisions list ends around entry 2312 (mid-November 2026); one new Royal Oman Police fee decision (157/2026) is left for the Gulf rounds. |
| 24 | `laws-lb-2026-12-05c.csv` | 19 | `laws_lb_2026_12_05c.py` | Lebanon, legiliban (public-university database, not the Official Gazette): amendments to Decree 10188/1962 on entry and residence (1967, 2003), proof-of-presence cards for foreigners (1969), work permit decisions of 2005, nationality texts (1939, 1942 fee, 1946, 1949), foreigners' property (1941, 1948) and inheritance (1929), Palestinian refugee affairs department (1959), Anjar lands to refugees (1963), mandate-era residence and Nansen-certificate decisions. |
| 25 | `laws-jo-2026-12-05.csv` | 12 | `laws_jo_mol_2026_12_05.py` | Jordan Ministry of Labour (official): nine bilateral labour agreements and programmes posted by the ministry (Burundi 2026, Lebanon 2026, Türkiye 2017, Kuwait 2025, Bangladesh 2024, Ethiopia 2023, Saudi Arabia 2023, Egypt 2023, Algeria 2023), type "agreement"; instructions on non-Jordanian workers in the Qualifying Industrial Zones (2007), on garment companies (2010) and on inspecting factories under the Jordan-EU rules-of-origin decision (2019). |
| 26 | `../../gcc/incoming/laws-bh-2026-12-05.csv` | 36 | `laws_bh_2026_12_05.py` | Bahrain, lloc.gov.bh (official): decisions under the Labour Market Regulation Law 2007-2026 found by a title search for "سوق العمل": work permits (Decision 76/2008 and five amendments), worker mobility (79/2009), workers leaving work (77/2008), settlement of offences (75/2008, 3/2024), inspection, labour supply agencies, recruitment offices, foreign employers' professional permits, LMRA fees and the 2020 waivers, registration centres. |
| 27 | none | 0 | | Qatar: almeezan.qa and the Ministry of Labour site did not load from the MacBook today. |
| 28 | `../../gcc/incoming/laws-sa-2026-12-05.csv` | 13 | `laws_sa_2026_12_05.py` | Saudi Arabia, Ministry of Human Resources site (official guidance): Saudisation decisions of 2019-2020 (operation and maintenance contracts, markets, four regional restrictions), rules on domestic-worker disputes and contracts, the Ajeer outsourcing rules, recruitment advertising and penalties, the national equality policy. Kuwait Constitutional Court still returned nothing; the Saudi laws portal (laws.boe.gov.sa) did not load. |
| 29 | none | 0 | | Türkiye Constitutional Court: the decisions database opens, but keyword searches still hang ("Yükleniyor"). |

## Rounds 30 and 31 (5 December 2026)

| Round | File | Rows | Merged by | What it holds |
|---|---|---|---|---|
| 30 | `laws-ir-2026-12-05c.csv` | 9 | `laws_ir_2026_12_05c.py` | Iran, qavanin.ir (official), leftovers of the screened title list: Council of Ministers decisions on UNHCR-related funds and grants for refugee affairs (1403-1405), the 1400 regulation identifying Iranian and foreign national households, property of non-resident foreigners (1374 regulation, 1396 legal opinion), entry, residence and visas in the free trade-industrial zones (1372, 1373), the tariff for services to foreign nationals and refugees (1383 amendment). Further title searches returned a short block page after a few requests, so the rest of the list is left for later. |
| 31 | `laws-lb-2026-12-05d.csv` | 20 | `laws_lb_2026_12_05d.py` | Lebanon, legiliban (public-university database, not the Official Gazette): Ministry of Labour decisions on recruiting foreign domestic workers (1998), the recruitment offices' syndicate (2004) and the insurance policy for foreign domestic and other workers (2003, 2004); decisions on occupations reserved for Lebanese (1996-2008); registration of foreign guests in paid lodging (1962, 1999); mandate-era identity card, residence of foreign workers, music-hall artistes and visa texts. |

## GCC rounds G1 to G10 (5 December 2026)

Same method and status rules as rounds 20 to 29. All rows go into the Gulf laws table (`data/gcc/domestic-laws.csv` and
`site/gcc/gcc-data.js`) with checked = "no". Files are in `../../gcc/incoming/`.

| Round | File | Rows | Merged by | What it holds |
|---|---|---|---|---|
| G1 | `laws-bh-2026-12-05b.csv` | 29 | `laws_bh_2026_12_05b.py` | Bahrain, lloc.gov.bh (official), keyword searches: family visas and residence of foreign workers' families (2007 and amendments), work permit and family residence fees (2008 and amendments to 2025), the 2015 grace period to regularise status, worker transfer (2001, 2002), contracts with suppliers of foreign workers (1976, 1977), the 1970 work permit decision, foreign artists (1991), the 2005 model contract for domestic workers, medical fitness of foreign workers (2007), repatriation of a deceased worker (2007), amendments to the 1965 Aliens Act (1980, 1986), the 1963 Nationality Law with 2014 and 2019 amendments and a 2016 implementing decision, trafficking committees and shelters (2008, 2010, 2025). Pre-2006 decisions are noted as possibly replaced. |
| G2 | `laws-bh-2026-12-05c.csv` | 3 | `laws_bh_2026_12_05c.py` | Bahrain, treaties section of lloc.gov.bh: decrees and a law accepting ILO Conventions 105, 111 and 155. The keyword search in this section returned results for only a few terms; no bilateral labour agreement was found. |
| G3 | `laws-om-2026-12-05b.csv` | 4 | `laws_om_2026_12_05b.py` | Oman, mjla.gov.om (official): ROP Decision 157/2026 on Royal Oman Police service fees; Ministry of Labour decisions on model work rules (619/2024), model penalty rules (618/2024) and remote work (523/2025). |
| G4 | `laws-ae-2026-12-05.csv` | 9 | `laws_ae_2026_12_05.py` | UAE, uaelegislation.gov.ae (official): medical examination of arrivals (2008) and its fees (2025), ICP service fees and fines (2022), Federal Decree-Law 14/2021 establishing ICP, internal work permits (2010), the national committee on human trafficking (2025), the 2005 Supreme Council decision on stateless persons, penalties tied to Emirati Talent Competitiveness Council initiatives (2025). |
| G5 | none | 0 | | Kuwait: the Official Gazette site (kuwaitalyawm.media.gov.kw) loads, but its lists show only numbers and dates, and the title search returned nothing; the Public Authority for Manpower site did not load. |
| G6 | none | 0 | | Qatar: almeezan.qa still did not load. |
| G7 | none | 0 | | Saudi Arabia: laws.boe.gov.sa still did not load; the Ministry of Human Resources lists were covered in round 28. |
| G8 | none | 0 | | GCC Secretariat (gcc-sg.org): the unified laws and agreements pages list nothing on labour or migration; the Gulf legislation platform (legislations.gcc-sg.org) did not load. |
| G9-G10 | none | 0 | | Follow-ups: Bahrain duplicates checked against existing rows (Decision 4/2014, Aliens Act 1965 already in the table). |

Gulf laws on the branch: 239 -> 284.

## GCC rounds G11 to G25 (5 December 2026)

Gulf laws table 284 -> 313 (all `checked = "no"`, marked unverified, linked to the official portal).

- United Arab Emirates, 8 texts from uaelegislation.gov.ae (`data/gcc/incoming/laws-ae-2026-12-05b.csv`,
  `build/merge-incoming/laws_ae_2026_12_05b.py`): MOHRE fine collection, labour intermediary office fees,
  school admission of expatriate children, population register and ID card law and fees, insurance for
  GCC nationals, nationals in banks.
- Bahrain, 21 texts from lloc.gov.bh (`data/gcc/incoming/laws-bh-2026-12-05d.csv`,
  `build/merge-incoming/laws_bh_2026_12_05d.py`): medical examination of arriving residents (2017, amended
  2022), the Wage Protection System decisions (68/2019, 22/2021, 23/2021), equal pay (52/2020), working
  hours for guards and cleaners (26/2013), salary transfer to banks (4/2006), the 1976 Social Insurance Law,
  social insurance for Bahrainis working abroad (2005), Arab Labour Convention No. 15, the 1975 deduction
  from Palestinian workers' wages, Law 31/2014 amending the Labour Law, the 1976 Labour Law (historical),
  GCC nationals (1999), family, golden and platinum residence permits, the 1976 entry visa decision, and
  Decision 26/2025 on sums accruing to the Ministry of Labour.
- Oman: mjla.gov.om royal decree pages show the title only; number and date are only in scanned PDFs, which
  could not be read. Left for later: decrees amending the Foreigners' Residence Law (mjla decree pages 654
  and 1003), the Oman-Qatar labour MoU (705), accession to the Maritime Labour Convention 2006 (1007),
  work permits for spouses of officials with the USA, Switzerland, the UK and France (1049, 1234, 1391,
  1450), marriage of Omanis to foreigners (1147) and the Nationality Law (1302).
- Still not reachable: almeezan.qa, mol.gov.qa, laws.boe.gov.sa, pam.gov.kw, legislations.gcc-sg.org.

## GCC retry (5 December 2026)

Gulf laws table 313 -> 335 (unverified, linked to the official portals).

- Oman, 10 royal decrees (`data/gcc/incoming/laws-om-2026-12-05c.csv`, `laws_om_2026_12_05c.py`). Numbers and years
  come from mjla.gov.om's decree list by year (`/decrees/1/year/<YYYY>/page/<N>`), which the decree pages leave out:
  Nationality Laws (RD 38/2014, RD 17/2025), marriage of Omanis to foreigners (RD 23/2023), Residence Law amendment
  (RD 60/2021), Maritime Labour Convention accession (RD 62/2021), Ministry of Labour (RD 89/2020), and spouse
  work-permit agreements with the USA, Switzerland, the UK and France. Decree pages 654 and 705 were not in the list.
- UAE, 6 federal texts (`laws-ae-2026-12-05c.csv`, `laws_ae_2026_12_05c.py`): Decree-Law 25/2024 on GCC nationals,
  Cabinet Decisions 22/2020 (MOHRE guarantees), 5/2015 and 4/2010 (visa centres and offices), 8/2002, 11/1974.
  uaelegislation.gov.ae now shows a Cloudflare check on quick fetches; one normal page load clears it.
- Saudi Arabia, 6 HRSD decisions of 2017-2019 (`laws-sa-2026-12-05b.csv`, `laws_sa_2026_12_05b.py`) from pages 2-3
  of the ministerial decisions list (paging works only by clicking "Next page"). laws.boe.gov.sa still errors.
- Kuwait MoJ laws page: nothing new beyond rows already in the table. Qatar almeezan.qa still errors.

## Rounds 32 to 34 (5 December 2026)

Decisions 6,052 -> 6,058 (status C). National laws 538 -> 544.

| Round | File | Rows | Script | What |
|---|---|---|---|---|
| 32 | `laws-ir-2026-12-05e.csv` | 6 | `laws_ir_2026_12_05e.py` | Iran (qavanin.ir, official): 1983 ban on foreign nationals in key posts, 1990 Act extending the Labour Code to foreign staff of revolutionary institutions, 1988 rules on marriage of foreign nationals with Iranian women, 1957 amendment of art. 13 of the Entry and Residence Law, 2001 plan to organise foreign nationals, 2003 regulation on education of foreign nationals. Builder `/mnt/project-files/me-crawl-2026-12-04/ir/build_ir5.py`. qavanin's fetch search now meets a JS check; one normal page load clears it, then about 10 searches before the block page. |
| 33 | `court-decisions-2026-12-05e.csv` | 5 | `decisions_me_round33_2026_12_05.py` | Egypt Supreme Constitutional Court (official): tax on wages of Egyptians abroad, Law 208/1994 (1999, not accepted); property of non-Egyptians, Law 81/1976 (1983, rejected; 1983, not accepted); Nationality Law arts. 2 and 4 (2006, 2010, claims withdrawn). |
| 34 | same file | 1 | same script | Iraq Federal Supreme Court (official): 140/Federal/2017, renouncing an acquired foreign nationality to stand for parliament is for the legislature (outside the court's jurisdiction). Ten other new search terms gave nothing on migration. |

## Saudi rounds S1 and S2 (5 December 2026)

Gulf laws 335 -> 345. Ten Saudi texts from Umm al-Qura, the official gazette (`data/gcc/incoming/laws-sa-2026-12-05c.csv`,
`build/merge-incoming/laws_sa_2026_12_05c.py`): Nationality Law art. 8 amendment (CoM 393/1444) and deletion of art. 28 of
its regulation (MoI 15477/1444), Premium Residency Law amendment (RD M/84) and Premium Residency Centre (CoM 555/1443),
Labour Law amendment (RD M/44, 2024) and Executive Regulation amendment (HRSD 148302), Law on Real Estate Ownership by
Non-Saudis (RD M/14, 2025), Anti-Begging Law (RD M/20, 2021), Royal Order A/406 on facilitating infiltrators, and the
2014 Forced Labour Protocol text.

- uqn.gov.sa works from Chrome: search `/search?query=<term>&page=N`, items `/details?p=<id>`; strip style/script and
  read `.ummalqura-article-details`. Many hits are news items; keep only decrees, decisions and laws.
- Still not loading 5 Dec: laws.boe.gov.sa, moj.gov.sa, sjp.moj.gov.sa, bog.gov.sa, ncct.gov.sa, gdp.gov.sa (Jawazat).
  musaned.gov.sa loads but holds no legal texts beyond its own terms.

## Lower-level regulations round (5 December 2026)

Pranoto asked for the technical and procedural rules under the main laws (executive regulations, ministerial decisions,
circulars, procedural guides), GCC first. Gulf laws 345 -> 365, national laws 682 -> 686. All rows Unverified.

- SA +15 (`data/gcc/incoming/laws-sa-2026-12-05d.csv`, `laws_sa_2026_12_05d.py`): Umm al-Qura (CoM 591/1442 insurance of
  domestic worker contracts, HRSD 153307/1445 Executive Regulation amendment, temporary and Hajj/Umrah work visa
  regulation (CoM 271/1446), abolition of the levy for industrial establishments (Dec 2025), quarterly residence and work
  permit fees (2021)); HRSD pages (2026 table of Labour Law violations and settlement conditions, recruitment sector
  minimum requirements circular 2023, expat accountants registration 2019, maritime contract regulation, Anti-Begging
  executive regulation, Nitaqat procedural guide, rights awareness guide, documented contract as enforceable instrument,
  2025 Labour Law amendments guide). The 2021 Annex 4 violations amendment (uqn 17107) was left out as superseded by the
  2026 table; the yearly extensions of state payment of the industrial levy were left out as superseded by its abolition.
- OM +5 (`laws-om-2026-12-05d.csv`): MD 235/2022 and 501/2024 (occupations reserved for Omanis), MD 12/2021 and 129/2021
  (recruitment licence fees; status after MD 602/2025 to check), ROP 157/2020 (Residence Law regulation).
- TR +4 national laws (`data/middle-east/incoming/laws-tr-2026-12-05.csv`, `laws_tr_2026_12_05.py`): trafficking victims
  regulation 2016, reception and removal centres regulation 2014, Turquoise Card regulation 2017, foreign health
  professionals regulation 2012 (mevzuat.gov.tr title search: form `aramasonuc`, field `AranacakMetin`, exact phrase).
- No new rows: AE (mohre.gov.ae error page; uaelegislation sector list renders empty, keyword search gave only items
  already on the site), BH (lloc search gave appointments and items already on the site), IR (qavanin leftovers on
  work permits, residence and border zones already on the site). Not loading: almeezan.qa, mol.gov.qa, pam.gov.kw.
- HRSD regulation-and-procedures has five client-rendered lists (procedure, regulation, violations, evidence, system);
  read titles and dates from the rendered page, links are `/regulation-and-procedures/<slug>`.
- Round 2, same day (Jordan, Lebanon, Egypt, Iraq), done in the Claude app's built-in browser because Chrome was not
  connected: JO +2 national laws (`laws-jo-2026-12-05b.csv`, `laws_jo_2026_12_05b.py`): Ministry of Labour guides on
  specialised-skills work permits (29 March 2026) and on licensing domestic worker recruitment offices. Everything else on
  mol.gov.jo lists (instructions, regulations, decisions, principles) is already on the site. Blocked: labor.gov.lb
  (Cloudflare 403 page), manpower.gov.eg (certificate error), molsa.gov.iq (verification-code page, not attempted).
  National laws 686 -> 688.
- Round 2, continued (in Chrome): EG +2 national laws and IQ +2 (`laws-eg-iq-2026-12-05.csv`, `laws_eg_iq_2026_12_05.py`):
  Egyptian Ministerial Decisions 146/2019 (work permits for foreigners) and 150/2016 (permit committee) from labour.gov.eg
  (manpower.gov.eg now redirects there; decision links sit in a hidden list, read hrefs with the accessibility tree);
  Labour Law 14/2025 link moved from FAOLEX to labour.gov.eg. Iraqi Instructions 1/2018 on private employment offices and
  Regulation 7/2017 on shelters for trafficking victims, listed on molsa.gov.iq/?page=54 (verification page; Pranoto
  cleared it). SA +1 Gulf law (`laws-sa-2026-12-05e.csv`): HRSD guide to services for expatriates (2024; Indonesian
  edition shared by Pranoto). National laws 692, Gulf laws 366.
