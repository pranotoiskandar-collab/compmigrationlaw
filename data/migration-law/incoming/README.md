# Migration law: incoming

## Jordan (2026-11-18)

`jordan-laws-2026-11-18.csv`: 8 Jordanian laws and regulations on migrant, domestic and farm workers. Before this, the site had almost nothing on Jordan. Every link goes to the official text on the Legislation and Opinion Bureau (lob.gov.jo). The status shown is the status the Bureau gives. Titles are my English translations, with the Arabic title in `title_original`.

These feed several databases: the domestic workers database (Regulations 90/2009 and 63/2020, the 2021 insurance instructions), the farmworker view of the Atlas (Regulations 19/2021 and 4/2003) and the migration law framework (Labour Law, residence, trafficking). All rows are Unverified until an editor places them.

## Regional instruments outside Europe (2026-11-18)

`regional-instruments-2026-11-18.csv` lists 13 regional instruments that were missing from the migration law framework. The framework already had the EU, Council of Europe, ECOWAS, ASEAN, MERCOSUR and Inter-American texts.

| Body | Count | Instruments |
| --- | --- | --- |
| African Union | 5 | African Charter (Art. 12); Children's Charter; Maputo Protocol; 2024 Protocol on nationality and statelessness; 2022 Protocol on social protection |
| East African Community | 1 | Common Market Protocol |
| SADC | 2 | 2005 Movement of Persons Protocol; 2014 Employment and Labour Protocol |
| Andean Community | 4 | Decisions 545, 548, 583 and 878 (Andean Migration Statute, amended by Decision 967 in 2026) |
| Eurasian Economic Union | 1 | 2014 Treaty, labour migration section (the main text for Central Asia) |

Every link goes to the body's own site. Some dates and article numbers come from background knowledge rather than the page; the `note` column says which ones to check. The OAS treaty pages and the League of Arab States sit behind a bot check. They are in the follow-up doc.

## Austria and Belgium (2026-12-03)

`europe-laws-2026-12-03.csv`: 7 laws opened by the assistant in Pranoto's Chrome on 2026-12-03, all on the official portals (RIS for Austria, Justel for Belgium). The main farmworker point: Austria's Equal Treatment Act (GlBG) excludes farm and forestry workers, who are covered instead by the Landarbeitsgesetz 2021; the Foreign Nationals Employment Act s. 5 sets the seasonal and harvest worker quotas. Region `europe` is new in this table; the national-laws page lists only states without a regional page, so an editor should decide where these rows are shown. All rows Unverified.

## Subnational rules (2026-12-07)

`laws-subnational-2026-12-07.csv`: 42 rules made below the national level, merged into `national-laws.csv` by `build/merge-incoming/laws_subnational_2026_12_07.py`. All Unverified; texts not read.

- China (25): provincial, regional and city regulations from the National Database of Laws and Regulations (flk.npc.gov.cn), local regulations shown as in force only: services for and administration of the floating (internal migrant) population (13), wage payment (6), wage arrears of rural migrant workers (1), domestic services (5). Rules already in the East Asia crawl (PR #152: Hebei, Shanxi, Inner Mongolia rural migrant worker rules, Guangdong/Shanghai/Zhejiang domestic services, Yanbian foreigners, border rules) are not repeated. Titles translated by IMR.
- Mexico (9): state laws on migrants and their families (Chihuahua, Tlaxcala, Mexico City law and regulation, Guerrero, Baja California, Estado de México, Jalisco, Durango), from state congress, state government or state judiciary sites. Jalisco: the Supreme Court held parts invalid in 2019 (local legislating on migration). Durango: filed by the Congress under abrogated laws, status to check.
- Brazil (8): São Paulo state law 14,946/2013 and decree 59,171/2013 (slave-like labour, ICMS registration), São Paulo city law 16,478/2016 and decree 57,533/2016 (municipal immigrant policy), Minas Gerais law 24,619/2023, Pará law 9,662/2022 and decree 5,045/2025, Paraná law 18,465/2015 (CERMA council).
- Links found with each portal's own search (flk) or by web search; the Mexican and Brazilian pages were not opened from here, so each row's note says so.
- Nothing official found: Argentine provinces, Nigerian states (Edo State trafficking law 2018 known only from news), Kenyan counties, South African provinces (Gauteng Township Economic Development Act 2022 known only from news).

### Round 2 (2026-12-07)

`laws-subnational-2026-12-07b.csv`: 12 more subnational rules, merged into `national-laws.csv` by `build/merge-incoming/laws_subnational_2026_12_07b.py`. All Unverified; texts not read.

- Mexico (8): Michoacán law (2017) and regulation (2018), Zacatecas law (2018, Legislature site), Oaxaca law (2015, Legislature site) and regulation (2022), Hidalgo law (2020), Veracruz Law 680 (2018), Guanajuato law (2017). Five link to the CNDH normative database (an official federal compilation, copies current to about 2021); the note says where a later reform exists.
- Canada (2): Saskatchewan Immigration Services Act (2024) and Quebec regulation on placement and TFW recruitment agencies (CQLR c. N-1.1, r. 0.1). Australia (2): Queensland and Victoria Labour Hire Licensing Acts. Destination context only.
- Not added: Sonora's new Law 157 on migrants (May 2026); the Boletín Oficial sits behind a bot check. Puebla, Chiapas and other states: no official text found.

### Round 3 (2026-12-07)

`laws-subnational-2026-12-07c.csv`: 54 rules (53 new; one Kizilsu row was already in), merged into `national-laws.csv` by `build/merge-incoming/laws_subnational_2026_12_07c.py`. All Unverified; texts not read. Global South first.

- China (48): local regulations in force from flk.npc.gov.cn on labour security inspection (21), the human resources market, that is job placement and recruitment agencies (20), labour dispute mediation and arbitration (4), Qianxinan relief for injured rural migrant workers, Kizilsu wage arrears and Anhui platform workers. Titles translated by IMR; dates are those of the version in force.
- Brazil (4): Paraíba Law 13,257/2024 and Rio Grande do Norte LC 729/2023 (state migrant policies), Ceará Decree 36,824/2025 and Florianópolis Law 10,735/2020. The last two link to secondary compilations (Legisweb, Leis Municipais) and say so.
- Colombia (1): Bogotá Decree 600 of 2023, city migration policy 2023-2035 (SISJUR, official).
- South Africa (1): Gauteng Township Economic Development Act 2022, secondary copy (LawLibrary); commencement to check.
- Not found officially: Argentine provinces, Nigerian states, Kenyan counties.

### Round 4 (2026-12-07)

`laws-subnational-2026-12-07d.csv`: 3 rows, merged by `build/merge-incoming/laws_subnational_2026_12_07d.py`. Medellín Acuerdo 012 de 2024 (migration management policy, Gaceta Oficial 5478) and two Ecuadorian cantonal human mobility ordinances (Gualaquiza 2025, Santa Rosa 2022). Texts not opened from here. Not found with official text: Peruvian regional ordinances, Nigerian state laws, Kenyan counties. China skipped: flk.npc.gov.cn did not respond all session.
