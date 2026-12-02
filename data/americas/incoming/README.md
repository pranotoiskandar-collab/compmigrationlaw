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

## Published on theimr.org (2 December 2026)

Pranoto's standing rule is to publish new data right away, marked unchecked (same method as the East Asia batch). On 2 December 2026:

- **170 court decisions** went to Court Decisions with status C ("Unverified: unchecked candidate"): Canada 105, Brazil 52, Ecuador 11, and 2 Inter-American Court cases (Habbal v. Argentina; Miskito Divers v. Honduras; the Fireworks Factory case is counted under Brazil). The count went from 3,689 to 3,859. The script is [build/merge-incoming/decisions_americas_2026_12_02.py](../../../build/merge-incoming/decisions_americas_2026_12_02.py), and it lists what was left out and why. In short: 50 Canadian hits were left out (routine work-permit refusals to applicants abroad, passing mentions, provision quotes, Tax Court rows other than Godoy Enriquez, and three Supreme Court cases that are context only), along with Brazil's RE 161243 (not migration), the 2 Brazilian rows already on the site, and the 8 general labour cases from the Inter-American Court.
- **32 laws** went to [National laws: other regions](https://theimr.org/migration-law/national-laws/) under a new "Americas (outside the United States)" heading. Script: [build/merge-incoming/laws_americas_2026_12_02.py](../../../build/merge-incoming/laws_americas_2026_12_02.py).
- **11 regional instruments** went to the Migration Law Atlas regional tier: the IACHR resolutions and report, the MERCOSUR instruments, Andean Decision 503 and the OAS Convention against Racism. The CARICOM row was already there. Script: [build/merge-incoming/regional_americas_2026_12_02.py](../../../build/merge-incoming/regional_americas_2026_12_02.py).

## Round 2 (2 December 2026): Latin America beyond the first batch

Pranoto asked us to look beyond North America, because most of the first batch was Canadian. We went back through a browser to the official court portals:

| File | Rows | What it is |
|---|---|---|
| `court-decisions-pe-2026-12-02.csv` | 62 | Peru's Constitutional Tribunal. The searches were: migrants, the Migration Superintendency, the agrarian labour regime, forced labour and labour exploitation, refugees, and migration status. Rows were picked from 224 hits by looking at the parties and the matching terms. |
| `court-decisions-gt-2026-12-02.csv` | 21 | Guatemala's Constitutional Court: cases that cite the Migration Code (Decree 44-2016). 14 hits whose case sheet shows another subject were left out. |
| `court-decisions-bo-2026-12-02.csv` | 19 | Bolivia's Plurinational Constitutional Tribunal: decisions on migrant workers, foreigners, refugees and one sugar-cane harvest worker. The topic comes from the excerpt that the search returned. |

The raw search results are in `raw/{pe_tc,gt_cc,bo_tcp}_raw.txt`. The build script is [build/americas-crawl/build_round2_2026_12_02.py](../../../build/americas-crawl/build_round2_2026_12_02.py). All 102 rows were published the same day as unchecked (status C) by [build/merge-incoming/decisions_latam_round2_2026_12_02.py](../../../build/merge-incoming/decisions_latam_round2_2026_12_02.py), which brought the site total to 3,961.

These sources could still not be used on 2 December 2026, and they are listed for a person in the follow-up document:

- Colombia's Constitutional Court returned 403, even through a browser in Taipei.
- Mexico's SCJN (bj and sjf2) blocked us with Imperva.
- El Salvador's jurisprudencia.gob.sv blocked us with Cloudflare.
- Argentina's SAIJ search returned 502, so its backend appears to be down.
- Uruguay's BJN says a new database is coming.
- The Dominican Constitutional Tribunal's certificate was invalid.
- Costa Rica's Nexus did not load.
- Paraguay's CSJ search works, but "Migraciones" gives 369 hits that are mostly habeas corpus and need a person to screen them.
