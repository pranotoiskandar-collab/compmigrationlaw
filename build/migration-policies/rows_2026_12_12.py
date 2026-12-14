"""Rows for data/migration-policies/policies.csv, crawl of 12 Dec 2026 (rounds 2-3: gaps, then new countries).

Each tuple: (s, region, title, title_original, issuer, kind, period, year, adopted_by,
status, topics, url, link, found_via, summary, note)
"""
W = "web search, official domain"
C = "web search, checked in browser"
ROWS = [
# ---------------- Round 2: gaps from round 1 ----------------
("NG","africa","National Policy on Labour Migration 2020 (revised)","","Federal Ministry of Labour and Employment","policy","","2022","Federal Executive Council","current",
 "labour migration; rights of migrant workers; gender; irregular migration; forced labour; trafficking","https://von.gov.ng/nigeria-unveils-revised-national-policy-on-migration-2020/","secondary",C,
 "Revision of the 2014 policy, reviewed from 2019, validated by stakeholders in 2021 and approved by the Federal Executive Council in October 2022. A 95-page document unveiled in Abuja on 27 April 2023. It covers the rights of migrant workers and labour standards, a gender-responsive approach, young and vulnerable people, and the fight against irregular migration, forced labour, smuggling and trafficking.",
 "Text not found online. Link is the report of the launch by Voice of Nigeria, the federal government's international broadcaster, quoting the Permanent Secretary of the Ministry."),
("GH","africa","Ghana National Implementation Plan for the Global Compact for Safe, Orderly and Regular Migration","","Government of Ghana with the UN Network on Migration in Ghana","action-plan","","2024","government","current",
 "Global Compact for Migration; migration governance; labour migration; return","https://ghana.un.org/sites/default/files/2025-03/GCM%20National%20Implementation%20Plan%2C%20Ghana.pdf","io",W,
 "Ghana's plan for carrying out the Global Compact for Safe, Orderly and Regular Migration at national level. The file was produced in November 2024 and posted by the UN in Ghana in March 2025.",
 "Not yet read in full; period and adopting body to be checked. The National Labour Migration Policy 2020-2024 is still not online; an ILO-supported evaluation and a revised policy (2025-2029 or 2026-2030) are under way."),
("KH","southeast-asia","Strategic Development Plan for the Labour, Social Security and Vocational Training Sector 2024-2028","ផែនការយុទ្ធសាស្ត្រអភិវឌ្ឍន៍ វិស័យការងារ សន្តិសុខសង្គម និងបណ្តុះបណ្តាលវិជ្ជាជីវៈ ២០២៤-២០២៨","Ministry of Labour and Vocational Training","strategy","2024-2028","2024","ministry plan","current",
 "labour; social security; vocational training; workers abroad","https://mlvt.gov.kh/index.php/en/policies-and-plan/58-2025-03-24-11-28-36/3601.html","official",C,
 "The ministry's five-year plan for its whole sector, posted on the ministry's site in March 2026. It includes measures to manage and protect Cambodian workers abroad.",
 "Khmer only; not yet read in full. No separate labour migration policy after the 2019-2023 policy was found on the ministry's site on 12 Dec 2026."),
("PG","pacific","National Labour Mobility Policy (draft)","","Labour Mobility Unit, Department of Treasury","policy","","2021","not adopted (draft)","draft",
 "labour mobility; PALM scheme; RSE scheme; seasonal work","https://www.treasury.gov.pg/special-projects/labour-mobility-unit/","official",W,
 "Draft policy put to public consultation in 2021. Its stated aim was decent temporary overseas work for at least 8,000 young people and other citizens a year by 2025, mainly through Australia's PALM scheme and New Zealand's RSE scheme. The Labour Mobility Unit sits in the Treasury, set up by the National Executive Council in 2019.",
 "Not confirmed whether the draft was adopted. A National Labour Mobility Coordination Committee with Australia and New Zealand first met on 29 April 2026."),
# ---------------- Round 3: new countries ----------------
("SZ","africa","National Labour Migration Policy and Implementation Plan","","Ministry of Labour and Social Security","policy","","2025","government","current",
 "labour migration; information systems; welfare of migrant workers; diaspora; SADC","https://www.ilo.org/resource/article/eswatini-launches-national-labour-migration-policy","io",C,
 "Launched on 6 March 2025 with ILO and IOM support. Objectives include better labour migration data, welfare of migrant workers and their families, work with the diaspora, and cooperation across ministries and with employers and unions. A tripartite steering committee oversees implementation. Aligned with the SADC Labour Migration Action Plan.",
 "Link is the ILO's launch notice; the policy text was not found on a government site."),
("ZM","africa","National Labour Migration Strategy 2024-2028","","Ministry of Labour and Social Security","strategy","2024-2028","2024","government","current",
 "labour migration governance; fair recruitment; migration data; coordination","https://www.ilo.org/publications/national-labour-migration-strategy-2024-%E2%80%93-2028","io",C,
 "Strategy to improve the governance and benefits of labour migration, the coordination of the bodies involved, and labour migration data. Names unfair recruitment, exploitation of low-skilled migrant workers and harassment of women migrant workers as problems. Aligned with the Global Compact for Migration, Vision 2030 and the Eighth National Development Plan.",
 "Published by the ILO on 15 July 2025 (PDF on that page). Zambia's first National Migration Policy (Ministry of Home Affairs and Internal Security) was launched on 2 December 2022; its text was not located."),
("MX","americas","Special Migration Programme 2014-2018","Programa Especial de Migración 2014-2018","Ministry of the Interior (Secretaría de Gobernación)","programme","2014-2018","2014","programme published in the Official Gazette","ended",
 "migration governance; rights of migrants; development; return; transit; border management","https://www.dof.gob.mx/nota_detalle.php?codigo=5343074&fecha=30/04/2014","official",C,
 "Mexico's first programme setting general lines for migration policy, published in the Diario Oficial de la Federación on 30 April 2014 under the National Development Plan 2013-2018. Covers emigrants, return, transit and immigration with a stated focus on the rights and well-being of migrants.",
 "Period ended; no successor programme of the same kind was found on the Official Gazette site."),
("VU","pacific","Vanuatu National Labour Mobility Policy and Action Plan 2024-2027","","Ministry of Foreign Affairs, International Cooperation and External Trade","policy","2024-2027","2024","government","current",
 "labour mobility; PALM scheme; RSE scheme; recruitment; worker protection; women","https://mfaicet.gov.vu/images/documents/Vanuatu%20National%20Labour%20Mobility%20Policy.pdf","official",C,
 "Updates Vanuatu's first labour mobility policy, launched in December 2019. The policy covers recruitment for the seasonal and longer-term schemes in Australia and New Zealand, protection of workers, and wider access for women and rural workers.",
 "Not yet read in full (file dated October 2024). The Department of Labour's Labour Mobility Reintegration Strategy builds on it."),
("VU","pacific","Vanuatu Labour Mobility Reintegration Strategy","","Department of Labour and Employment Services","strategy","","","department","current",
 "return; reintegration; labour mobility","https://dol.gov.vu/images/documents/Vanuatu_Labour_Mobility_Reintegration_Strategy_WEB.pdf","official",W,
 "Strategy for workers coming home from labour mobility schemes; takes the national labour mobility policy as its framework.",
 "Not yet read in full; year to be checked."),
]
