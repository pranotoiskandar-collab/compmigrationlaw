# Americas (Latin America, the Caribbean and Canada): incoming material

New material for the Americas, gathered on 2 December 2026, waits here for review. The United States is left out on purpose. Nothing in this folder is published; every row is **Unverified** until a person checks it against the official link.

## Court decisions

| File | Rows | What it is |
|---|---|---|
| `court-decisions-ca-2026-12-02.csv` | 155 | 151 Federal Court, Federal Court of Appeal and Tax Court decisions found by full-text search on the Federal Courts database (Seasonal Agricultural Worker Program, agricultural stream, farm worker work permits, live-in caregivers, TFWP employer compliance), plus 4 Supreme Court judgments that give context to *Dunmore* and *Fraser*. Listing only; not read. The `scope` column is a guess from the search terms that matched. |
| `court-decisions-br-2026-12-02.csv` | 54 | 37 Supreme Federal Court (STF) rulings on migrants' rights and on slave-like labour (Penal Code art. 149), and 17 Superior Labour Court (TST) rulings on migrant workers (Venezuelan, Haitian, Paraguayan and other workers; recruitment of internal migrants for rural work). Topics are our English summaries of the official headnote. Two STF rows (RE 587970 and ADPF 509) are already on the site and marked `ON SITE`. |
| `court-decisions-ec-2026-12-02.csv` | 11 | Constitutional Court of Ecuador rulings on the Organic Law on Human Mobility, deportation, detention at airports and binding precedents on persons in human mobility. Listing only. |
| `court-decisions-iacthr-2026-12-02.csv` | 11 | Inter-American Court judgments not yet on the site: *Habbal v. Argentina* (migration), *Fireworks Factory v. Brazil* and *Miskito Divers v. Honduras* (labour exploitation), and eight labour-rights judgments (art. 26) for context. |

## Laws and instruments

| File | Rows | What it is |
|---|---|---|
| `laws-2026-12-02.csv` | 32 | Migration and labour laws for Canada (federal and Ontario, British Columbia, Manitoba), Mexico, Chile, Argentina, Brazil, Uruguay and Colombia, including the farm-work and domestic-work regimes (Argentina's Ley 26.727, Brazil's Lei 5.889, Uruguay's Ley 18.441). `checked_on` is filled only where the official link was opened on 2 December 2026. |
| `laws-to-locate-2026-12-02.csv` | 24 | Laws we know should be listed (Peru's agrarian labour regime, Costa Rica, Ecuador, Paraguay, Bolivia, Venezuela, Central America, the Dominican Republic, Jamaica, Trinidad and Tobago, Haiti) but whose official text could not be opened from here. A research assistant should add the official link. |
| `regional-instruments-2026-12-02.csv` | 12 | IACHR resolutions (4/19 Inter-American Principles on migrants, 2/18 Venezuelans, 2/21 Haitians, 2/24 climate mobility, 3/08) and the 2015 Human Mobility report; MERCOSUR social security agreement, Socio-Labour Declaration and Citizenship Statute; Andean Decision 503; CARICOM free movement; OAS Convention against Racism. Same columns as `data/migration-law/incoming/regional-instruments-2026-11-18.csv`. |

## Not duplicated

The 162 Chilean Supreme Court decisions and the Andean regional instruments added on 18 November 2026 are in `data/court-decisions/incoming/latin-america/` and `data/migration-law/incoming/`. Rows already on theimr.org are marked in `site_status` or `note`.

## Sources that could not be reached

Colombia's Constitutional Court (403), Mexico's Supreme Court (Imperva block) and Chamber of Deputies (did not load), Argentina's CSJN search (reCAPTCHA), Peru's gob.pe (HTTP 418), the Dominican Constitutional Tribunal (406) and Costa Rica's Nexus did not open from our browser on 2 December 2026. These are listed for a person in the IMR follow-up document.

`raw/` holds the search results as copied from each official site. The script that turns them into the CSV files is [build/americas-crawl/build_2026_12_02.py](../../../build/americas-crawl/build_2026_12_02.py).
