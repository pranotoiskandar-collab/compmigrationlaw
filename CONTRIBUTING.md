# Contributing

**New volunteer?** Start with the [volunteer starter kit](volunteers/README.md) ([Bahasa Indonesia](volunteers/README.id.md)) and sign up at [theimr.org/support/volunteer/](https://theimr.org/support/volunteer/). It explains the four task packs, the ground rules and where to send your work. This page covers the technical rules for pull requests.

# Adding data

Other IMR projects and researchers add data through **pull requests**. Nothing reaches theimr.org until an editor has looked at it and merged it.

## The short version

1. Put new rows in a CSV file in `data/<database>/incoming/`, named `<what>-<YYYY-MM-DD>.csv` (for example `data/east-asia/incoming/judgments-jp-kr-2026-11-17.csv`).
2. Open a pull request that says where the rows came from and how they were checked.
3. Automatic checks look at the CSV (columns, dates, country codes, links) and at the site the pull request would publish (broken links, missing Indonesian text, script errors). They report only problems the pull request adds; see [tools/checks/README.md](tools/checks/README.md). An editor reviews the content, then merges it into the database files and rebuilds the page.

Corrections to a published file (`data/<database>/*.csv`) are welcome too. Edit the file directly in the pull request and give the source for each change. Note that these files go live as soon as the pull request is merged.

## File rules

- **CSV, UTF-8, comma separated**, with one header row. Every row has the same number of columns as the header.
- **Column names** in lowercase with underscores (`case_no`, `official_link`).
- **Dates** as `YYYY-MM-DD`. If only the year is known, write `YYYY`.
- **When a row is accepted** into a published file it gets an `id` and a `last_checked` date (the day someone confirmed it against the official link; `checked_on` in incoming files). See `data/README.md`.
- **Countries** as two-letter ISO 3166 codes (`JP`, `KR`, `AE`).
- **One source link per row**, pointing to the official text (court, legislature, ministry, ILO, UN). Secondary sources are allowed only when no official one exists; say so in a `note` column.
- Use the column names and codes in that database's `codebook.csv` wherever they fit. New columns are fine in `incoming/`; explain them in the pull request.
- No personal data about workers or litigants beyond what the official source already publishes, and no passwords, keys or private contact details.

## Columns for incoming court decisions

These match the East Asia starting file and suit any country:

| Column | Meaning |
|---|---|
| `country` | ISO code of the state whose court decided |
| `court` | Court name in English, with branch |
| `date` | Date of judgment, `YYYY-MM-DD` |
| `case_no` | Case number as the court writes it |
| `topic_from_official_summary` | One line, taken from the court's own summary |
| `official_link` | Link to the judgment on the court's site |
| `site_status` | `new`, or `ON SITE` with a note if theimr.org already lists it |

## Columns for incoming laws and regulations

| Column | Meaning |
|---|---|
| `country` | ISO code |
| `title` | Official English title, or a translation in brackets |
| `number` | Official number (for example `Federal Decree-Law No. 33 of 2021`) |
| `adopted` | `YYYY-MM-DD` |
| `in_force` | `YYYY-MM-DD`, or blank if unknown |
| `amended` | Latest amendment date, if any |
| `covers_farm_or_domestic_work` | `yes`, `no`, or `excluded` (the law names them as outside its scope) |
| `official_link` | Link to the official text |
| `checked_on` | Date someone opened the official link and confirmed the details |
| `note` | Anything an editor should know |

## Working with git

You can do all of this in the browser: open the folder on GitHub, choose **Add file → Upload files**, and select **Create a new branch and start a pull request**.

## Translations

- Website text in Indonesian lives in `site/assets/lang.js` (a dictionary keyed by the English text). The Legal Clinic has its own `site/legal-clinic/i18n.js`.
- Use the fixed terms in `volunteers/glossary-en-id.csv`. For a new language, start from `volunteers/translation-memory-en-id.csv`; refresh it with `python3 tools/export_tm.py` after `lang.js` changes.
- A second speaker reviews every translation before it is merged. Say in the pull request who checked it.
- Legal data (treaty names, case summaries) stays in English.

## Code

- Keep scripts small, with a docstring that says how to run them. Build scripts live in `build/<name>-build/`.
- Scrapers must respect `robots.txt` and wait a few seconds between requests. Fetch official portals only.
- Run `python3 tools/check_csv.py` before you open a pull request. The same check runs automatically on every pull request.

## What never goes in this repository

This repository is public. Never commit:

- anything from the Legal Clinic or the hate speech report form (submissions, names, contact details, drafts);
- second-coding answer keys, verification worksheets with reviewers' names, or other internal working files;
- passwords, API keys or private contact details.

If you find such material here, do not copy it. Write to secretariat@theimr.org.
