# Publish-time steps

`tools/copy_data.py` (the Netlify build command) runs every `NN_*.py` file in this
folder, in number order, after copying `data/` into `site/`. Each step edits only
the build copy that Netlify publishes; nothing is committed. That keeps the source
pages free of generated additions, so page rebuilds never clash with them.

| Step | What it adds to the published site |
|---|---|
| `10_duplicates.py` | Removes pages of merged duplicate decisions (`data/court-decisions/duplicates.csv`) and redirects their addresses to the kept record |
| `14_origin_courts.py` | Recounts "Courts at home" (section XII of /countries-of-origin/) from the published decisions |
| `15_live_counts.py` | Rewrites every count stated in page text (decisions, candidates, coded, countries, laws, Atlas norms and instruments, rules, legal assistance contacts) on /databases/, /court-decisions/, /data-quality/, /impact/, /domestic-workers/ and llms.txt, EN and ID together; the build log lists any sentence it no longer finds |
| `18_support_page.py` | Rebuilds the "Why we need you" page (`/support/`) and its homepage band from the decisions table (`build/support-page/support.py`, Indonesian in `lang-support.js`), adds "Support us" to the main menu, sitemap and llms.txt |
| `19_next_steps.py` | Adds a "Where next?" band (Ask IMR / Legal Clinic, the databases, volunteering) before the footer on /people.html, the homepage, every /corridors/ page and every /id/koridor/ page (Indonesian there; elsewhere via `id-extra.json`) |
| `20_open_api.py` | `/api/v1/` static JSON + CSV per database and per country, and the `/open-data/` page (EN/ID) |
| `30_structured_data.py` | schema.org markup for Google Dataset Search (Dataset, DataCatalog, DataDownload), `Legislation` lists on country pages, richer markup and a "Last checked" line on each decision page, and Google Scholar `citation_*` tags on the working-paper pages, and one Organization block for IMR with its founding year (2007) and `sameAs` links to Wikidata, ROR, Zenodo and GitHub |
| `35_founded_footer.py` | Adds "Founded in Cianjur in 2007" under "and IMR Press" in every page footer |
| `40_indonesian.py` | Merges `id-extra.json` into `/assets/lang.js` (more Indonesian for decision pages and other gaps) |
| `41_held_indonesian.py` | Indonesian for "What the court decided" (from `held-id.json`, keyed by the English text): adds `held_id` to `/court-decisions/cd-data.js` for the collection, and the Indonesian holding on each decision page; also the Indonesian plain-language summary in the decision lists on country, corridor and topic pages. The build log lists any holding still in English only (new crawls): add it to `held-id.json` |
| `42_search_pages_id.py` | Country, corridor and topic pages: in Indonesian view the English page (`/countries/`, `/corridors/`, `/topics/`) goes to its Indonesian page (`/id/negara/`, `/id/koridor/`, `/id/topik/`), and EN on the Indonesian page goes back; on the Indonesian pages, translates the law titles (Indonesian, English in brackets), types, subjects and worker groups still in English, from `/assets/titles-id.js` and `search-pages-id.json`. The build log lists text still in English |
| `45_afterlife.py` | "The story behind it, and what came after" on each decision page that has an entry in `data/court-decisions/afterlife.json` (written by `build/court-decisions-build/afterlife_entries.py`): why it is in the collection, the story, an illustrated afterlife path, where it sits in the wider debate with a small web of linked decisions, IMR's 1–5 importance rating, "Did you know?", linked references, and a reader form (Netlify form `decision-rating`) to rate, correct or offer another reading, with credit if wanted; on every other decision page, a box of what we do not know yet about what came after, related decisions and the same form; also the interactive `/court-decisions/web/`: the web of decisions for the whole collection, every decision linked to at least one other (layout and links in `web_full.py`, data in `/court-decisions/web-data.json`), with side-by-side compare and `al-index.js` for the collection's detail panel |
| `50_analytics.py` | Makes sure every page, including new ones, carries the GoatCounter counter |
| `60_home_cases.py` | Redraws the homepage map of court decisions by country (and the split by court level and outcome) from `data/court-decisions/decisions.csv`, so the homepage numbers always match the data |
| `95_dataset_fields.py` | Gives every schema.org Dataset, including the short ones nested in decision pages (`isPartOf`) and the catalogue on /databases/, the `description`, `license` (CC BY 4.0) and `creator` (IMR) that Google Search Console asks for; `tools/checks/dataset_markup.py` checks this in CI |
| `96_dataset_search.py` | Completes the top-level Dataset of each database page with Google's recommended fields: temporal and spatial coverage computed from the data, variableMeasured from the codebook, measurementTechnique, version, dateModified from the latest `last_checked`, every data file as a DataDownload, a distinct identifier per database (the shared Zenodo DOI moves to `isPartOf` and `citation`); adds Dataset markup to /international-standards/ and /ratifications/ and lists all databases in the /databases/ catalogue |
| `93_afterlife_descriptions.py` | Puts the story's one-line hook in front of the description (and og/twitter descriptions) of each decision page with a story, after `92_search_snippets.py` has written them |
| `97_country_profiles.py` | "Country profile at a glance" box (people and migration, economy and work, key legal facts from IMR's coding) on the EN and ID pages of the 33 countries in `data/country-profiles/countries.csv`, a lead on their descriptions, the comparison pages `/countries/profiles/` and `/id/negara/profil/` (added to the sitemap) and a link from both country indexes |
| `98_next_step.py` | A box right under the title of a court decision page: "In short" (two plain lines), "Need help with this?" (free legal help in that country with tap-to-call, the corridor page, the Legal Clinic, emergency numbers) and "See similar cases" (three decisions and the topic pages), EN and ID; on phones the photo band is hidden and the title smaller there. Sample stage: one page (`th-thammakaset-2019`), written by hand in `PAGES`. Clicks count as `event/next/...` in GoatCounter |
| `90_sitemap.py` | Adds the new pages to `sitemap.xml` and drops redirected ones |

Run locally to preview:  `python3 tools/copy_data.py && python3 -m http.server -d site`
(then `git checkout site && git clean -fd site` to undo the build changes).

`common.py` holds shared helpers; `countries.json` is the ISO 3166 table
(English and Indonesian names) generated once from the `pycountry` package.
