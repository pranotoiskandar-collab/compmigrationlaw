"""Rows for data/migration-policies/policies.csv, crawl of 12 Dec 2026 afternoon (rounds 4-5:
bilateral labour schemes, diaspora and return/reintegration policies).

Each tuple: (s, region, title, title_original, issuer, kind, period, year, adopted_by,
status, topics, url, link, found_via, summary, note)
"""
ISA = "Immigration Services Agency list of Memoranda of Cooperation on Specified Skilled Workers (moj.go.jp/isa), checked in browser"
B = "https://www.moj.go.jp/isa/content/"
SSW_SUM = ("Memorandum of Cooperation with Japan on the Specified Skilled Worker (tokutei ginou) visa. The two governments share information so that "
           "workers are sent and received properly, exclude brokers who charge illegal fees or keep workers' passports and deposits, and consult on problems.")
SSW_NOTE = "Japan signs with the Ministry of Justice, Ministry of Foreign Affairs, Ministry of Health, Labour and Welfare and National Police Agency. Not a treaty; cooperation is within each country's laws. English text is on the Immigration Services Agency site, with a provisional Japanese translation."
T = "Memorandum of Cooperation with Japan on Specified Skilled Workers"
TOP = "Specified Skilled Worker visa; recruitment; brokers; fees; information sharing"
def ssw(s, region, year, pdf, partner, extra=""):
    return (s, region, f"{T} ({partner})", "特定技能に関する協力覚書", "Government of Japan and " + partner, "mou", "", year,
            "memorandum of cooperation", "current", TOP, B + pdf, "official", ISA, SSW_SUM, (extra + " " + SSW_NOTE).strip())
ROWS = [
# ---------------- Round 4: Japan's Specified Skilled Worker memoranda (17, in order of publication) ----------------
ssw("PH","southeast-asia","2019","930004025.pdf","Department of Labor and Employment, Philippines","Signed at Tokyo on 19 March 2019."),
ssw("KH","southeast-asia","2019","930004214.pdf","Ministry of Labour and Vocational Training, Cambodia","Signed at Tokyo on 25 March 2019."),
ssw("NP","south-asia","2019","930004221.pdf","Ministry of Labour, Employment and Social Security, Nepal","Signed at Tokyo on 20 March 2019 and at Kathmandu on 25 March 2019; renewed for five years from 1 April 2024."),
ssw("MM","southeast-asia","2019","930004217.pdf","Ministry of Labour, Immigration and Population, Myanmar","Published in 2019 (between the Nepal and Bangladesh memoranda); renewed for five years from 1 April 2024."),
ssw("MN","east-asia","2019","930004254.pdf","Ministry of Labour and Social Protection, Mongolia","Published in 2019 (between the Nepal and Bangladesh memoranda); exact date to be checked."),
ssw("LK","south-asia","2019","930004293.pdf","Sri Lanka","Signed at Tokyo on 19 June 2019."),
ssw("ID","southeast-asia","2019","930004301.pdf","Ministry of Manpower, Indonesia","Published in 2019; English, Japanese and Indonesian texts. Renewed for six months from 25 June 2026."),
ssw("VN","southeast-asia","2019","930004304.pdf","Ministry of Labour, Invalids and Social Affairs, Viet Nam","Published in 2019; annex 1 (the form listing workers) was changed by agreement on 25 March 2024."),
ssw("BD","south-asia","2019","930004388.pdf","Ministry of Expatriates' Welfare and Overseas Employment, Bangladesh","Signed at Tokyo on 27 August 2019; a separate list of commitments between the Bangladeshi ministry and Japan is on the same page."),
ssw("UZ","central-asia","","930004575.pdf","Uzbekistan","Published after August 2019; date to be checked."),
ssw("PK","south-asia","","930004988.pdf","Ministry of Overseas Pakistanis and Human Resource Development, Pakistan","Date to be checked; a separate list of commitments between the Pakistani ministry and Japan is on the same page."),
ssw("TH","southeast-asia","2020","930004990.pdf","Ministry of Labour, Thailand","Signed by early February 2020 (MHLW list as of 4 February 2020)."),
ssw("IN","south-asia","","001338903.pdf","Government of India","Date to be checked (published between the Thai and Malaysian memoranda)."),
ssw("MY","southeast-asia","2022","001373337.pdf","Ministry of Human Resources, Malaysia","Exchanged on 27 May 2022 (Immigration Services Agency press release)."),
ssw("LA","southeast-asia","","001377520.pdf","Lao PDR","Published after May 2022; date to be checked."),
ssw("KG","central-asia","","001399175.pdf","Kyrgyz Republic","Published after May 2022; date to be checked."),
ssw("TJ","central-asia","","001423074.pdf","Ministry of Labour, Migration and Employment of Population, Tajikistan","Latest on the list as of 12 Dec 2026; date to be checked."),
# ---------------- Round 5: diaspora and return/reintegration policies ----------------
("KE","africa","Kenya Diaspora Policy 2024","","Office of the Prime Cabinet Secretary and Ministry of Foreign and Diaspora Affairs (State Department for Diaspora Affairs)","policy","","2024","ministry policy","current",
 "diaspora; remittances; investment; labour mobility; protection of Kenyans abroad","https://knowledgehub.ksg.ac.ke/images/2024/Kenya-Diaspora-Policy-2024.pdf","official","web search, official domain",
 "Revised diaspora policy, validated with diaspora members in 2024. Aims to protect, engage and empower Kenyans abroad: more diaspora savings, investment, remittances and technology transfer, and help for Kenyans to find work in international labour markets.",
 "Copy held by the Kenya School of Government knowledge hub. Cabinet approval not confirmed. Replaces the Kenya Diaspora Policy of June 2014."),
("KE","africa","Kenya Diaspora Policy (2014)","","Ministry of Foreign Affairs and International Trade","policy","","2014","government","superseded",
 "diaspora; consular services; remittances; voting from abroad","https://www.embassyofkenya.it/Kenya%20Diaspora%20Policy.pdf","official","web search, official domain",
 "First diaspora policy, June 2014, linked to Vision 2030. Strategies include better consular services, cheaper remittances and diaspora participation in democratic processes.",
 "Copy on the website of the Kenyan Embassy in Rome. Replaced by the 2024 policy."),
("ZM","africa","Zambia Diaspora Policy","","Ministry of Foreign Affairs","policy","","2019","government","current",
 "diaspora; investment; skills transfer; diaspora database","https://zambiaembassy.se/wp-content/uploads/2021/04/Zambia-Diaspora-Policy-2019.pdf","official","web search, official domain",
 "Framework for relations between the government and Zambians abroad, dated April 2019, with 13 priority areas including trade and investment, skills transfer and a diaspora database.",
 "Copy on the website of the Zambian Embassy in Stockholm."),
("MW","africa","Malawi Diaspora Engagement Policy","","Ministry of Foreign Affairs and International Cooperation","policy","","2017","government","current",
 "diaspora; development; investment","https://www.malawiembassy.de/National-Diaspora-Engagement-Policy-Final.pdf","official","web search, official domain",
 "Malawi's first diaspora policy, dated August 2017, to build a relationship of mutual benefit with Malawians abroad and draw on them for development.",
 "Copy on the website of the Malawian Embassy in Berlin."),
("LK","south-asia","Sub-Policy and National Action Plan on Return and Reintegration of Migrant Workers","","Ministry of Foreign Employment","policy","2015-2018","2015","ministry policy","ended",
 "return; reintegration; returnees' families; psychosocial support","https://www.ilo.org/publications/sub-policy-and-national-action-plan-return-and-reintegration-migrant","io","web search, checked in browser",
 "Sub-policy that completes the National Labour Migration Policy, with five strategies and an action plan for each: social and economic reintegration, physical and psychological well-being of returnees and their families, organising returnees, and managing return and reintegration.",
 "Published by the ILO on 10 December 2015 in English, Sinhala and Tamil. It says work beyond 2018 would be planned through national consultation; no successor found."),
# ---------------- Round 6: national plans for the Global Compact for Migration ----------------
("SL","africa","National Implementation Plan for the Global Compact for Safe, Orderly and Regular Migration","","Government of Sierra Leone (Ministry of Planning and Economic Development and partners)","action-plan","","2025","government","current",
 "Global Compact for Migration; migration governance; coordination","https://moice.gov.sl/sierra-leone-unveils-national-implementation-plan-for-global-compact-on-migration/","official","web search, checked in browser",
 "Sierra Leone's framework for carrying out the Global Compact for Migration, launched in Freetown on 21 October 2025, with an emphasis on cooperation between government bodies, civil society and international partners.",
 "Link is the Ministry of Information and Civic Education's launch report; the plan text was not found online."),
("BD","south-asia","National Action Plan 2026-2030 for the Global Compact for Safe, Orderly and Regular Migration","","Ministry of Foreign Affairs and Ministry of Expatriates' Welfare and Overseas Employment","action-plan","2026-2030","2026","cabinet","current",
 "Global Compact for Migration; coordination; protection of migrant workers","https://www.bssnews.net/news/410986","secondary","web search",
 "Five-year plan to turn Bangladesh's commitments under the Global Compact for Migration into national policies and actions, with stronger coordination between institutions and better protection. Approved by the Cabinet on 21 May 2026 and launched in Dhaka on 2 August 2026, prepared with IOM support.",
 "Link is the report of Bangladesh Sangbad Sangstha, the state news agency (not opened: the site showed a security check). Plan text not found online."),
]
