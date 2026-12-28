# Renamed from rows_2026_12_20.py on 21 Dec 2026: the Middle East crawl (PR 283) uses that name.
"""Rows for data/migration-policies/policies.csv, Africa crawl of 20 Dec 2026 (Sudan first, then other
African countries of origin).

Each tuple: (s, region, title, title_original, issuer, kind, period, year, adopted_by,
status, topics, url, link, found_via, summary, note)
"""
F = "Africa crawl 20 Dec 2026, ESCWA 'Migration Policies in the Arab Region' database (migrationpolicy.unescwa.org, read in the browser)"
E = "https://migrationpolicy.unescwa.org"
ROWS = [
("SD", "africa", "National Action Plan to Combat Human Trafficking (2021)", "",
 "National Committee for Combating Human Trafficking", "action-plan", "", "2021", "",
 "unknown", "trafficking; smuggling of migrants; women and children; victim protection",
 E + "/index.php/policy/national-action-plan-nap-combat-human-trafficking",
 "io", F,
 "Sudan's plan to prevent and respond to human trafficking and migrant smuggling, with attention to women and children, who face the highest risk. Launched in August 2021, before the war that began in April 2023.",
 "The plan text itself is not online; the ESCWA entry summarises it. Its legal basis is the Combating of Human Trafficking Act 2014 (amended 2021). Whether it is still applied since the 2023 war is not known."),
("MA", "africa", "National Strategy for Moroccans of the World (2014)", "Stratégie nationale en faveur des Marocains du Monde",
 "Ministry in charge of Moroccans Resident Abroad", "strategy", "", "2014", "",
 "unknown", "diaspora; emigrants; protection abroad; return; investment",
 E + "/index.php/policy/national-strategy-moroccans-living-abroad-morocco",
 "io", F,
 "Morocco's strategy for its citizens abroad, launched in 2014 alongside the national immigration and asylum strategy: protecting their rights abroad, keeping cultural ties, and supporting their contribution to development at home.",
 "Official text not found online; the ministry's site was not checked from the browser this time."),
("MR", "africa", "National Strategy for Better Management of Migration (2010)", "Stratégie nationale de gestion de la migration",
 "Government of Mauritania (seven ministries)", "strategy", "", "2010", "Drafted in 2010, adopted in 2012",
 "unknown", "migration governance; migration and development; vulnerable migrants; border management",
 E + "/index.php/node/3597",
 "io", F,
 "Mauritania's strategy, drafted in 2010 and adopted in 2012 with seven ministries, on three areas: migration and development, migration and vulnerable groups, and migration management.",
 "Official text not found online."),
("SO", "africa", "National Policy on Refugee-Returnees and Internally Displaced Persons (2019)", "",
 "Federal Government of Somalia", "policy", "", "2019", "Cabinet of the Federal Government",
 "current", "displacement; refugee returnees; internally displaced persons; durable solutions",
 E + "/index.php/node/3715",
 "io", F,
 "First Somali policy to set out the federal and state governments' duty to find lasting solutions for internally displaced people and refugees who return, adopted in November 2019 together with the interim land protocol and the national eviction guidelines.",
 "Somalia is a major country of origin for Gulf and East African labour migration and for refugees; the policy concerns people displaced inside Somalia and returnees."),
]
