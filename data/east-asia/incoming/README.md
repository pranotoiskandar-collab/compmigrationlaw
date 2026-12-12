# East Asia: incoming material

New East Asia material waits here for review before it is merged into the East Asia and Court Decisions databases.

- `judgments-jp-kr-2026-11-17.csv`: 36 judgments (20 Japan, 16 Korea) on migrant workers, found on the official court sites (courts.go.jp for Japan, law.go.kr for Korea). 33 are new to theimr.org; 3 are already listed and need their case numbers or lower-court instances added. Columns are described in [CONTRIBUTING.md](../../../CONTRIBUTING.md).
- `migration-cases-all-2026-11-17.csv`: 6,340 migration cases (immigration, refugees and non-refoulement, migrant workers, deportation, nationality, trafficking) from Hong Kong (HKLII), Japan (courts.go.jp), Korea (law.go.kr) and Macau (court.gov.mo), found by keyword search and not yet read.
- `migration-cases-top-courts-2026-11-17.csv`: the 287 of those proposed for the Court Decisions database as unchecked candidates (top courts plus farm and fishing cases), in the `decisions.csv` columns. Three of them (2010Du6496, 2018Du66869, 2018Do3690) are also in `judgments-jp-kr-2026-11-17.csv`.
- `migration-statutes-2026-11-17.csv`: 31 migration statutes for Korea, Japan, Taiwan, Hong Kong, Macau, Mongolia and China.
- `court-decisions-tw-2026-12-02.csv`: 821 Taiwan judgments (84 from the Supreme Court and Supreme Administrative Court; 151 on fishers or farm work) listed by the Judicial Yuan judgment system on migrant workers, fishers hired abroad, labour trafficking, broker fees, change of employer, work injuries, immigration detention and refugees. Listing only: the court's cause line (案由) is given with an English gloss; the 84 top-court judgments have an AI first pass (next file); the rest have not been read yet.
- `tw-apex-first-pass-2026-12-02.csv`: AI first pass on the 84 top-court judgments in the file above. For each one: the question, the holding, relevance (fishers, care, other) and scope (57 on migrant work, 25 context only, 2 out of scope). Drafted from the official text on 2 December 2026. Every row is marked `unverified` until a person checks it against the full judgment.
- `laws-2026-12-02.csv`: 61 implementing regulations and related statutes (Taiwan 33 from law.moj.gov.tw, Japan 18 from the e-Gov law API, Hong Kong 10 from elegislation.gov.hk), including Japan's Employment for Skill Development rules that take effect on 1 April 2027.
- `court-decisions-kr-2026-12-02.csv`: 179 more Korean decisions found on law.go.kr on 2 December 2026 (7 Supreme Court, 37 high court, 135 first instance), not already in the 17 November files. Most (135) are work-injury and survivors' benefit claims by foreign workers against the Korea Workers' Compensation and Welfare Service; the rest cover wages and dismissal (21), stay and visas, fishers and seafarers, refugees and trafficking. Listing only, not read. Case names are glossed in English; some decisions show no date in the search list, so only the year of filing is noted.
- `laws-kr-2026-12-02.csv`: 24 Korean statutes, decrees and rules not yet on the site (for example the enforcement decree and rule of the Foreign Workers Act, the Immigration Act decree and rule, the Domestic Workers Act, industrial accident and employment insurance, the fishing-vessel crew accident insurance act and the immigration detention rules), with the version in force on law.go.kr on 2 December 2026. English titles are our working translations.
- `laws-mo-2026-12-02.csv`: 22 Macau laws and regulations with links to the Official Gazette (bo.dsaj.gov.mo): the entry, stay and residence regime (Law 16/2021 and Administrative Regulation 38/2021), the Non-resident Workers Law (21/2009) and its regulations, the Labour Relations Law, minimum wage, work accidents, social security, employment agencies, trade unions, refugees and trafficking, plus three repealed immigration laws that many decisions still apply. English titles are our working translations.
- `court-decisions-mo-2026-12-02.csv`: 93 more Macau decisions (87 Court of Second Instance, 6 Court of Final Appeal) found by subject search on court.gov.mo, completing the Second Instance search that stopped on 17 November. Topics: illegal immigration (37), hiring of non-resident workers (24), illegal work (12), entry bans (10), stay and residence (7), harbouring (3). Listing only, with the court's own subject keywords.
- `laws-hk-2026-12-02.csv`: 4 Hong Kong ordinances not yet on the site (Sex, Disability and Family Status Discrimination Ordinances; Crimes Ordinance s. 129).
- `court-decisions-jp-2026-12-02.csv`: 28 Japanese candidates from 12 extra search terms on courts.go.jp (trainees, supervising organisations, foreign seafarers, domestic workers, illegal work). Picked from case titles only; relevance not yet checked. The court database showed no migration decisions published after 17 November.
- `hk-official-links-2026-12-02.csv`: official Hong Kong Judiciary links (legalref.judiciary.hk) for the Hong Kong decisions that `migration-cases-all-2026-11-17.csv` links to HKLII, a secondary source. Columns: ncn, case_no, court, date, hklii_url, official_link, match_method (`c` matched by case number, `n` by neutral citation, blank = not found). Now covers all 5,221 Hong Kong rows (all courts): 5,102 have an official link (5,027 matched by case number, 75 by neutral citation); 119 were not found on legalref.judiciary.hk, including 6 where the site returned an error. Run from the Judiciary search in Pranoto's Chrome, 2026-12-02.
- `codings-care-workers-2026-12-07.csv`: 30 coding rows for three new groups of migrant care workers, in the `codings.csv` columns and codebook: Taiwan household migrant caregivers (TW-CARE), Japan specified skilled workers in nursing care (JP-CARE) and Korean foreign caregivers on E-7 (KR-CARE), on the same ten features as the existing groups. Coded from news reports, ministry pages and the existing checked rows for related groups (evidence S): every cell still needs checking against the official text before it goes into `codings.csv`. One cell (KR-CARE fees) is left blank. Taiwan's `lab` cell is a judgement call between 0 and 1, explained in its note.
- `raw/`: the search results as exported from each court site (`tw_judicial_2026-12-02.tsv` for the Taiwan list, `kr_lawgokr_2026-12-02.txt` for the Korean list).

How these were collected, and the scripts that rebuild them, are in [build/east-asia-cases/](../../../build/east-asia-cases/README.md).

Further East Asia laws, decisions and corrections from other projects go in this folder as new CSV files.

## Published 2 December 2026

On Pranoto's decision (2 December 2026), the Taiwan, Korea, Macau and Japan decision files above were published to Court Decisions as unchecked candidates (status C) by `build/merge-incoming/decisions_east_asia_2026_12_02.py`: 1,111 new entries (Taiwan 813, Korea 179, Macau 92, Japan 27). Eight rows were already on the site, and two Taiwan apex judgments that the AI first pass found to be about something other than migrant workers were left out. The files stay here as the record of what was crawled; checking each judgment is still to do (follow-up items 281, 282 and 287).

## Crawled and published 4 December 2026

Five rounds on the official court and law sites, run from Pranoto's computer (the sites cannot be reached from the cloud). Raw listings are in `raw/`; `build/merge-incoming/decisions_east_asia_2026_12_04.py` turns them into Court Decisions entries (status C, unchecked, listing only) and `build/merge-incoming/laws_east_asia_2026_12_04.py` adds the laws. Court Decisions went from 5,888 to 7,328 entries.

- Japan (`raw/jp_courts_2026-12-04.tsv`): 20 search terms on courts.go.jp (refugee, deportation, special permission to stay, technical intern training, provisional release, nationality and others) gave 874 hits. 253 were kept from their titles (administrative immigration and nationality cases, labour cases of foreign workers, a few criminal cases on illegal-work brokering); 249 were new to the site.
- Korea (`raw/kr_lawgokr_2026-12-04.tsv`): 11 search terms on law.go.kr precedents gave 1,248 hits; 79 kept from their titles, 78 new.
- Taiwan (`raw/tw_judicial_2026-12-04.tsv`): new searches on the Judicial Yuan system for nationality, residence, permanent residence, immigration detention and Employment Service Act causes; 307 rows not already on the site, 301 published (the rest repeat a citation).
- Hong Kong: from `migration-cases-all-2026-11-17.csv`, the Court of Appeal and District Court rows whose title names the Director of Immigration, the Torture Claims Appeal Board or another immigration body, each with its official Judiciary link from `hk-official-links-2026-12-02.csv`: 812 published (nearly all non-refoulement appeals). The 3,627 Court of First Instance rows (mostly leave refusals in non-refoulement judicial reviews) are not published.
- China and Mongolia laws (`data/migration-law/national-laws.csv`): 14 China rows from the National Database of Laws and Regulations (flk.npc.gov.cn) and 2 Mongolia rows from legalinfo.mn; the 7 existing rows now link to the act instead of the database front page. Mongolia's 2001 law on sending and receiving labour was replaced by the Law on Labour Force Migration (revised) of 24 December 2021; the old row says so.

## Hong Kong Court of First Instance rulings published 5 December 2026

On 4 December the 3,627 Court of First Instance rows in the 17 November backlog were held back. On 5 December
oto chose to publish them. `build/merge-incoming/decisions_east_asia_2026_12_04.py SITE OUT.json --with-cfi`
added 3,577 of them (the rest had no official legalref link) to Court Decisions as status C, listing only,
nobody has read them. About nine in ten are non-refoulement judicial reviews, most of them leave refusals.
## Lower-level rules crawled and published 5 December 2026

Pranoto asked for the technical and procedural rules under the main laws. `build/merge-incoming/laws_east_asia_regs_2026_12_05.py`
added 101 rows to /east-asia/ (data/east-asia/domestic-laws.csv): Taiwan 51 (36 subsidiary rules from the
law.moj.gov.tw lists of delegated rules, 15 Ministry of Labor administrative rules from laws.mol.gov.tw), Korea 39
(18 enforcement decrees and rules, 21 notices and directives from law.go.kr), Japan 8 (7 ordinances from e-Gov, the
MHLW guideline on employing foreign workers) and Hong Kong 3 (elegislation.gov.hk). Five Macau administrative
regulations from laws-mo-2026-12-02.csv went to data/migration-law/national-laws.csv. Repealed rules were left out.
Notices, directives and guidelines have type "guidance": they are not legislation. All rows are unverified.
China and Mongolia were not covered in this round.

## Crawled and published 6 December 2026 (five rounds, Pranoto's Chrome)

Run in Pranoto's own Chrome. `build/merge-incoming/decisions_east_asia_2026_12_06.py` adds the decisions (status C,
listing only, nobody has read them) and `build/merge-incoming/laws_east_asia_2026_12_06.py` adds the laws and rules.
Court Decisions went from 8,868 to 9,021 entries.

- China lower-level rules (`raw/cn_mn_lower_rules_2026-12-06.tsv` -> national-laws.csv): 42 rows. 19 from the National
  Database of Laws and Regulations (State Council regulations, provincial border, domestic-service and rural migrant
  worker regulations, one judicial interpretation) and 23 from the National Rules Database on gov.cn (ministry rules on
  foreign workers' social insurance, permanent residence, labour dispatch, agencies sending workers abroad, wage
  payment, seafarers sent abroad, cross-border marriage; Yunnan, Guangdong, Hainan, Shenzhen and Sichuan government
  rules). The 1996 rules on employing foreigners now link to the gov.cn text (amended 2010 and 2017).
- Mongolia (same file): 3 government and ministerial rules under the Law on Labour Force Migration (legalinfo.mn).
- Japan rules (`raw/ea_lower_rules_2026-12-06.tsv` -> /east-asia/): 5 ordinances (e-Gov), the Ministry of Justice
  notices on Designated Activities and Long-Term Residents, the EPA nurse and care worker guidelines, the SSW, TITP and
  Employment for Skill Development operating manuals and the 2026 basic policy (ISA site).
- Hong Kong: the Labour Department Code of Practice for Employment Agencies and the FDH practical guide.
- Taiwan rules for foreign students who work: 3 Ministry of Education regulations (law.moj.gov.tw) and 3 Ministry of
  Education administrative rules on industry-academia international programmes (edu.law.moe.gov.tw). The 1999
  foreign student work-permit rules (H0110006) were repealed in 2004 and are not listed.
- Korea: 10 notices and directives from law.go.kr (seasonal workers' insurance, EPS training and agencies, domestic
  workers' insurance support, marriage-migrant visas, F-4 work limits, fishing crew safety, detention meals).
- Taiwan decisions on foreign students who work (`raw/tw_students_2026-12-06.tsv`): searches for 產學合作專班,
  僑外生, 外國留學生 with work permits and similar terms gave 154 rulings; each judgment text was scored for student
  and work terms, and 31 where students appear only in passing (traffic, drugs, theft and similar) were left out.
  117 published.
- Japan decisions (`raw/jp_courts_2026-12-06.tsv`): a second pass over the courts.go.jp hits found 46 immigration
  rulings the 4 December title filter had missed; 21 were new to the site.
- Macau decisions (`raw/mo_court_2026-12-06.txt`): the court.gov.mo latest-judgments lists for June to October 2026,
  each summary page checked for stay, residence, entry and non-resident worker terms; 15 new.

## Crawled and published 7 December 2026 (three more rounds, Pranoto's Chrome)

`build/merge-incoming/decisions_east_asia_2026_12_07.py` and `build/merge-incoming/laws_east_asia_2026_12_07.py`
(both rerunnable). Court Decisions went from 9,021 to 10,537 entries (status C, listing only).

- Korea (`raw/kr_lawgokr_2026-12-07.tsv`): 15 searches on law.go.kr precedents (foreign workers, employment permits,
  workplace change, seasonal work, stay status, deportation, protection orders, marriage migrants and others) gave
  2,185 hits; 26 kept from the case name and headnote, 21 new.
- Japan (`raw/jp_courts_2026-12-07.tsv`): 20 more searches on courts.go.jp (trainees, illegal work, supervising
  organisations, specified skilled workers, nationality, naturalisation, provisional release and others); 25 kept,
  19 new.
- Taiwan (`raw/tw_judicial_2026-12-07.tsv`): 13 full-text searches on the Judicial Yuan system (broker fees, change
  of employer, foreign fishers and seafarers, trafficking, foreign caregivers, absconding workers, revocation of
  employment permission, private employment agencies, sexual offences against migrant workers, occupational injuries).
  4,652 hits; 1,484 kept by the court's cause line and not already on the site; 1,476 published. Sexual-offence and
  workplace-accident rows were kept because the judgment text mentions a migrant worker; nobody has read them yet.
- Rules (`raw/ea_lower_rules_2026-12-07.tsv` -> /east-asia/): Korea 10 (law.go.kr administrative rules: justice,
  labour, health and industry ministry notices and directives), Japan 1 (Immigration Services Agency guide on
  determining refugee status, revised December 2023).
- Hong Kong: nothing new found; the Labour Department's Supplementary Labour Scheme pages have moved and the new
  address was not found.

## Crawled and published 7 December 2026 (ten more rounds, Pranoto's Chrome)

`build/merge-incoming/decisions_east_asia_2026_12_07b.py` and `build/merge-incoming/laws_east_asia_2026_12_07b.py`
(both rerunnable). Court Decisions went from 10,537 to 11,570 entries (status C, listing only).

- Taiwan (`raw/tw_judicial_2026-12-07b.tsv`): more full-text searches on the Judicial Yuan system (Cross-Strait Act,
  residence, nationality, detention objections and release, visas, Immigration Act and Employment Service Act).
  842 rows kept by cause line; routine detention extensions (續予收容, 延長收容) left out; 813 published.
- Macau (`raw/mo_court_2026-12-07.txt`): subject searches on court.gov.mo (residence, entry bans, non-resident
  workers, stay, illegal entry, expulsion, illegal work, immigration). The search mixes the two courts, so each
  ruling's court was read from its own page (heading, judges' sign-off and page footer). General labour-relations
  cases without a migration angle were left out. 127 published (Second Instance 118, Final Appeal 9).
- Japan (`raw/jp_courts_2026-12-07b.tsv`): older Supreme Court and High Court cases on immigration, alien registration,
  nationality and passports; 118 kept, 90 new.
- Korea (`raw/kr_lawgokr_2026-12-07b.tsv`): law.go.kr precedents are nearly exhausted; 5 kept, 3 new.
- Rules (`raw/ea_lower_rules_2026-12-07b.tsv` -> /east-asia/): Taiwan 23 (law.moj.gov.tw delegated rules under the
  Employment Service Act, Immigration Act and Cross-Strait Act; laws.mol.gov.tw administrative rules), Korea 9
  (justice ministry notices and directives on visas, refugee interpreters, D-3 trainees, F-2 residence), Japan 6
  (e-Gov: special permanent residents act and rules, technical intern transition ordinance, detention centre
  organisation, specified residence cards, fishing crew hours), Hong Kong 2 (FDH guidebook ID(E) 969, Security
  Bureau action plan on trafficking and FDH protection).
- Mongolia (`raw/cn_mn_lower_rules_2026-12-07.tsv` -> national-laws.csv): 4 government resolutions and orders on
  residence, deportation, residence cards and naturalisation; legalinfo.mn does not show whether they are in force,
  so each row says the status is still to be checked.
- China: flk.npc.gov.cn gave nothing beyond the rows already listed. Hong Kong decisions: HKLII search now runs
  behind reCAPTCHA, so no new HK rulings were collected.
