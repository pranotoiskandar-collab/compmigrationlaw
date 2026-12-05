# Publish-time steps

`tools/copy_data.py` (the Netlify build command) runs every `NN_*.py` file in this
folder, in number order, after copying `data/` into `site/`. Each step edits only
the build copy that Netlify publishes; nothing is committed. That keeps the source
pages free of generated additions, so page rebuilds never clash with them.

| Step | What it adds to the published site |
|---|---|
| `10_duplicates.py` | Removes pages of merged duplicate decisions (`data/court-decisions/duplicates.csv`) and redirects their addresses to the kept record |
| `14_origin_courts.py` | Recounts "Courts at home" (section XII of /countries-of-origin/) from the published decisions |
| `15_live_counts.py` | Rewrites every count stated in page text (decisions, candidates, coded, countries, laws, Atlas norms and instruments, rules, legal help contacts) on /databases/, /court-decisions/, /data-quality/, /impact/, /domestic-workers/ and llms.txt, EN and ID together; the build log lists any sentence it no longer finds |
| `20_open_api.py` | `/api/v1/` static JSON + CSV per database and per country, and the `/open-data/` page (EN/ID) |
| `30_structured_data.py` | schema.org markup for Google Dataset Search (Dataset, DataCatalog, DataDownload), `Legislation` lists on country pages, richer markup and a "Last checked" line on each decision page, and Google Scholar `citation_*` tags on the working-paper pages, and one Organization block for IMR with its founding year (2007) and `sameAs` links to Wikidata, ROR, Zenodo and GitHub |
| `35_founded_footer.py` | Adds "Founded in Cianjur in 2007" under "and IMR Press" in every page footer |
| `40_indonesian.py` | Merges `id-extra.json` into `/assets/lang.js` (more Indonesian for decision pages and other gaps) |
| `50_analytics.py` | Makes sure every page, including new ones, carries the GoatCounter counter |
| `60_home_cases.py` | Redraws the homepage map of court decisions by country (and the split by court level and outcome) from `data/court-decisions/decisions.csv`, so the homepage numbers always match the data |
| `95_dataset_fields.py` | Gives every schema.org Dataset, including the short ones nested in decision pages (`isPartOf`) and the catalogue on /databases/, the `description`, `license` (CC BY 4.0) and `creator` (IMR) that Google Search Console asks for; `tools/checks/dataset_markup.py` checks this in CI |
| `96_dataset_search.py` | Completes the top-level Dataset of each database page with Google's recommended fields: temporal and spatial coverage computed from the data, variableMeasured from the codebook, measurementTechnique, version, dateModified from the latest `last_checked`, every data file as a DataDownload, a distinct identifier per database (the shared Zenodo DOI moves to `isPartOf` and `citation`); adds Dataset markup to /international-standards/ and /ratifications/ and lists all databases in the /databases/ catalogue |
| `90_sitemap.py` | Adds the new pages to `sitemap.xml` and drops redirected ones |

Run locally to preview:  `python3 tools/copy_data.py && python3 -m http.server -d site`
(then `git checkout site && git clean -fd site` to undo the build changes).

`common.py` holds shared helpers; `countries.json` is the ISO 3166 table
(English and Indonesian names) generated once from the `pycountry` package.
