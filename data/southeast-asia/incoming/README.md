# Southeast Asia destination states: incoming rows

## 2026-11-21

- `laws-2026-11-21.csv`: 13 Thai laws and 4 Malaysian rows (below), regulations and notifications on foreign workers from the Department of Employment law page (doe.go.th). 12 are new; 1 (the Royal Ordinance on Managing the Employment of Foreign Workers B.E. 2560) is already on the site and the row gives the Department's own copy as link.
- Columns follow `data/countries-of-origin/incoming/laws-2026-11-21.csv`. The Krisdika consolidated texts could not be reached (certificate error); see Part O of the follow-up doc.
- Malaysia, Singapore and Brunei: no new rows this round.
- Two Malaysian rows were checked against official prints that IMR supplied: the Employment (Amendment) Act 2022 (Act A1651), the reprint of Act 446 as at 1 February 2021, the updated text of Act 670 (anti-trafficking) as at 15 August 2016 and the reprint of the Immigration Act 1959/63 (Act 155) as at 1 January 2006. The Thai Royal Ordinance B.E. 2560 row was also checked against an unofficial English translation. Both laws are already on the site; the rows add dates and Gazette details. `official_link` is empty until lom.agc.gov.my can be reached.

## 2026-12-02

- `laws-my-2026-12-02.csv`: 47 Malaysian laws, amendments and subsidiary rules on immigration, foreign workers, anti-trafficking, labour and passports, from the Attorney General's Chambers Laws of Malaysia portal (lom.agc.gov.my). Each `official_link` is the portal's direct file link (`processFile.php?isDirect=1&token=...`), which opens without a login. New in 2026: Immigration (Amendment) Act 2026 (A1790) and Passports (Amendment) Act 2026 (A1791). Sabah and Sarawak Labour Ordinances and their 2025 amendments are included.
- `laws-th-2026-12-02.csv`: 51 Thai acts, royal ordinances, decrees, ministerial regulations and notifications, each linked to its PDF in the Royal Thai Government Gazette (ratchakitcha.soc.go.th). Years are converted to CE from the B.E. year in the title. Rows already on the site say so in `note`. New topics: Immigration Act B.E. 2522 and amendments, the 2019 Regulation of the Office of the Prime Minister on screening protected persons, the Prevention and Suppression of Torture and Enforced Disappearance Act B.E. 2565 (s. 13, non-refoulement), anti-trafficking amendments and procedure act, Nationality Act and Civil Registration Act amendments, and the Cambodia, Laos and Myanmar visa and work-permit regulations.
- Thai court decisions: none this round. The Supreme Court search (deka.supremecourt.or.th) did not load, Krisdika has a certificate error, and the Administrative Court search returned nothing; these are in the follow-up doc for research assistants.
- `court-decisions-my-2026-12-02.csv` (added later the same day): 530 candidate judgments from the Judiciary of Malaysia e-Judgment portal (ejudgment.kehakiman.gov.my), found with 32 searches in English and Malay (immigration, Akta Imigresen, pendatang asing, pembantu rumah, refugee, UNHCR, trafficking, pemerdagangan orang, smuggling of migrants, work permit, pas lawatan, stateless, Rohingya, passport and others). The search matches substrings, so it over-collects. `note` starts with a first machine screen: 346 rows whose case summary mentions a migration term, 178 search hits only, 6 drug cases. `official_link` opens the grounds of judgment on the Judiciary's document server. `date` is the decision date. All rows are unverified; the search for "Employment Act" failed on the portal and is not included.

## 2026-12-03 (Southeast Asia re-crawl)

- `court-decisions-bn-2026-12-03.csv`: 17 Brunei decisions from the Judiciary of Brunei Darussalam judgments page (judiciary.gov.bn), found with the site's search for immigration, trafficking, smuggling, passport, foreign worker, domestic helper and related terms and then screened by headnote (drug-trafficking cases dropped). Mostly Court of Appeal and High Court cases under the Trafficking and Smuggling of Persons Order 2004, the Anti-Trafficking in Persons Act (Cap. 230), the Immigration Act and the Passports Act. `note` gives the published headnote. Brunei had no decisions before.
- `laws-bn-2026-12-03.csv`: 22 Brunei laws and subsidiary rules from BRULAW (agc.gov.bn), the Attorney General's Chambers A-Z list: Immigration Act and regulations, the Sarawak border-area exemption order, Anti-Trafficking in Persons Act, the repealed 2004 Trafficking and Smuggling Order, Passports Act, Brunei Nationality Act, National Registration Act, Banishment Act, and the Employment (Domestic Workers) Regulations. Four rows are link upgrades for laws already on the site (`site_status` says so).
- Thai court decisions: still none. deka.supremecourt.or.th and www.supremecourt.or.th did not load from the built-in browser or Chrome on IMR's computer (they hang), as on 2026-12-02.

## 2026-12-03 (Thai leads from a secondary site)

- `court-decisions-th-leads-2026-12-03.csv`: 14 Thai Supreme Court (Dika) case numbers that involve foreigners, taken from the case list on thailandlawonline.com, a private law-firm website that IMR suggested. **Secondary source**: the summaries are the website's, not the court's, and there is no official link. They are family and property cases (foreign spouses and land, nominee companies, foreign fathers' child support), not migrant-worker or refugee cases. Leads only: not for the site until the official text is found on deka.supremecourt.or.th, which still does not load from IMR's Chrome.
- `court-decisions-th-thaideka-2026-12-03.csv`: 290 Thai Supreme Court (Dika) decisions in the "Nationality and aliens" category (สัญชาติและคนต่างด้าว) of ThaiDeka (deka.in.th), which IMR opened in Chrome. ThaiDeka is a private service that copies the court's decisions, so every row is **secondary** and a lead only. `topic_guess`, `laws_named` and `keywords` were read by machine from the Thai headnote (statutes named, nationalities, smuggling or harbouring, work permits, detention, nationality claims by children of Vietnamese refugees); nothing has been read by a person. Decisions run from B.E. 2478 (1935) to 2568 (2025). Match each to deka.supremecourt.or.th before publishing.

## 2026-12-04 (Southeast Asia retry)

- `court-decisions-my-2026-12-02-screen.csv`: the keep/drop decision for each of the 530 Malaysian e-Judgment candidates, made by `build/merge-incoming/decisions_sea_retry_2026_12_04.py` from the court's published summary and the party names. 298 kept (immigration offences, trafficking and smuggling, foreign workers' pay claims, refugees and immigration detention, citizenship of children born in Malaysia, passport offences, judicial review against the Director General of Immigration), 210 dropped (search term matched only a passport number or a word in the names), 22 dropped as drug cases. Five more were dropped by hand. Charges against the same accused decided on the same day were merged, giving 217 entries published as unverified (status C).
- `court-decisions-sg-2026-12-04.csv`: 5 Singapore judgments decided 1 October to 1 December 2026 from eLitigation (searches for the Employment of Foreign Manpower Act, foreign domestic worker, Employment Claims Act, work permit, Immigration Act and others); 3 were already on the site, 2 are new.
- Thai Supreme Court (deka.supremecourt.or.th) still does not load from IMR's Chrome; the ThaiDeka rows above stay leads only.
- `court-decisions-th-admincourt-2026-12-04.csv`: 130 Thai Administrative Court rulings (Supreme Administrative Court and the Central and regional administrative courts, 2007 to September 2026) from the court's official judgment search (admincourt.go.th/search/search-statements), searched for คนต่างด้าว (foreigners), แรงงานต่างด้าว (foreign workers), ใบอนุญาตทำงาน (work permits), ตรวจคนเข้าเมือง (immigration), ผู้ไม่มีสถานะทางทะเบียน (people without registration status) and การเพิกถอนสัญชาติ (revocation of nationality). 197 results were screened from the case listing (court, case numbers, parties and type of dispute): kept were claims against civil registration officials by people without Thai nationality or civil status, claims by foreign nationals against immigration officials or ministers, work permit and recruitment cases against the Department of Employment, one social security case and two nationality cases; dropped were procurement contracts, police staff discipline, information-disclosure and land cases, and repeats. Dates come from the judgment file number (Buddhist Era, minus 543 years). Party names are given only where the court printed them in Latin script. Published as unverified (status C) by `build/merge-incoming/decisions_th_admincourt_2026_12_04.py`; judgments not read.

## 2026-12-04 (Brunei, fourth round)

- `court-decisions-bn-2026-12-04.csv`: 8 more Brunei decisions from the Judiciary of Brunei Darussalam judgments page (judiciary.gov.bn), found with 40 search terms through the site's own search. 52 judgments not yet on the site were screened from their published headnotes: drug trafficking, road traffic, ordinary employment and name-only matches (for example "maid" inside a party's name) were dropped, and two smuggling appeals decided in one judgment with appeals already on the site were skipped. Kept: two Intermediate Court immigration sentences, a 2025 High Court trafficking sentence (six Bangladeshi workers recruited by deception), three Court of Appeal smuggling appeals, a domestic helper's unpaid salary and the rape of a maid. All unverified; headnotes are the Judiciary's.
- `court-decisions-th-admincourt-2026-12-04b.csv`: 4 more Thai Administrative Court rulings from a later round of the official judgment search with new terms (ผู้ลี้ภัย and ผู้หนีภัย for refugees, ค้ามนุษย์ trafficking, กักตัว detention, ส่งกลับ return or deportation, ประมง fishing). 147 results, 137 not yet on the site; most were fishing licences, animal quarantine or personnel cases. Kept: four claims by foreign nationals against immigration officials (2019-2021). A fifth (Phuket, Red Case No. 149/2566) was already on the site. The refugee and trafficking searches found nothing new.

## 2026-12-04 (evening rounds)

- `laws-bn-2026-12-04.csv`: 11 Brunei laws and subsidiary rules from BRULAW (agc.gov.bn), found through the site's own document search and checked against the page: Prevention of People Smuggling Act (Chapter 229, originally the 2019 Order), Labour Act (Chapter 93) and the Labour (Immigrant Workers' Employment Licences) Rules, Births and Deaths Registration Act (Chapter 79), Employment (Amendment) Orders 2020 and 2024, Employment (Composition of Offences) Regulations 2017 (amended 2024), Employment (Domestic Workers) (Amendment) Regulations 2014, the 2025 and 2026 amendments of the Passports (Visa) (Exemption) Order and the 2013 Sarawak border passport exemption. The Department of Labour site (labour.gov.bn) showed a certificate error and was not opened. The Immigration Department's site lists nine press notices on prosecutions; they are not court judgments and were not added.

- `court-decisions-th-admincourt-2026-12-04c.csv`: 69 more Thai Administrative Court rulings (third evening round), found
  through the court's official judgment search (admincourt.go.th) with seven further terms (stateless persons, migrant
  workers, ID card for persons without registration status, personal status, minorities, work permit, foreigners).
  212 results, 121 not yet on the site; dropped contracts, land, personnel and other non-migration disputes, repeated
  listings, and 6 already on the site. Mostly claims by people without Thai registration status against district
  registrars in the northern border provinces, plus five Interior Ministry cases on Vietnamese-descended residents and
  the 2005 Supreme Administrative Court case of 866 plaintiffs against the Department of Provincial Administration.
  Party names left out. Listing only (status C). Script `build/merge-incoming/decisions_th_admincourt_2026_12_04c.py`.
- `court-decisions-th-admincourt-2026-12-04d.csv`: 124 more Thai Administrative Court rulings (fourth evening round),
  official judgment search with twelve further terms (foreign workers, revocation of nationality, alien identity
  certificate, immigration, deportation, without Thai nationality, foreign employees, recruitment, determination of
  status, hill peoples, application for Thai nationality, naturalisation). 382 results, 233 not yet on the site; dropped
  public contracts and bank guarantees, police and civil service personnel cases, fisheries and land disputes, and
  listings whose subject could not be told from the parties. Kept: 36 immigration cases (mostly foreign nationals
  against the Immigration Bureau, 2019-2025), 47 registration and nationality-application cases, 5 naturalisation,
  6 revocation of nationality, 5 work, 2 social security, 23 recruitment agency licence cases. Party names left out.
  Listing only (status C). Script `build/merge-incoming/decisions_th_admincourt_2026_12_04d.py`.
- `court-decisions-th-admincourt-2026-12-04e.csv`: 17 more Thai Administrative Court rulings (fifth evening round),
  official judgment search with further terms (หลบหนีเข้าเมือง illegal entry, ทะเบียนราษฎร civil registration, เมียนมา
  Myanmar, กัมพูชา Cambodia; วีซ่า visa found nothing). 275 results, 129 not yet on the site; most were contracts,
  personnel, land and other non-migration disputes. All 17 kept are civil registration and status claims, mostly by
  people without Thai nationality or registration status against district registrars. Party names left out. Listing
  only (status C). Script `build/merge-incoming/decisions_th_admincourt_2026_12_04e.py`.
- `court-decisions-th-admincourt-2026-12-04f.csv`: 6 more Thai Administrative Court rulings (sixth round, night of 4-5
  December), found through the court's official judgment search with six further terms (Lao, Vietnamese, displaced
  persons, birth certificate, unlawful entry, pink card). 139 distinct results; 36 concerned civil registration, status
  or immigration and 30 of those were already on the site. Kept: four registration claims (two for children) and two
  claims by foreign nationals against the Commissioner-General of the Royal Thai Police. Published as unverified
  (status C) by `build/merge-incoming/decisions_th_admincourt_2026_12_04f.py`; judgments not read.
