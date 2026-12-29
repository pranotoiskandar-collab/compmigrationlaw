# Migration policies (not law)

`policies.csv` lists national migration and labour migration policies, strategies,
action plans, regional frameworks and memoranda between governments. Published at
<https://theimr.org/migration-policies/>.

## Why a separate database

Policies say what a government means to do. They are not law, they give no rights
that can be taken to court by themselves, and courts do not apply them as law. They
are kept here, apart from the law files and the court decisions, so that:

- the counts of laws and decisions on the site do not change;
- each row says plainly what legal force the document has (`legal_force`);
- readers can still see the policy context of the law.

The law files already hold some documents marked `type = policy` (for example
national migration policies in `migration-law/national-laws.csv`,
`countries-of-origin/laws-policies.csv` and `gcc/domestic-laws.csv`). They are not
moved or copied; the page lists them in a second section and links to them.
Lower-level regulations, circulars and ministerial rules stay in the law files
(other crawls collect them); they are not policy.

## Sources

Official government sites, or copies and notices kept by international
organisations (UN ESCWA, ILO, IOM, AU, ASEAN, SADC, IGAD, Pacific Islands Forum,
EU). The `link` column says which. Secondary copies are labelled `secondary`.
Round 1 (11 Dec 2026) used the UN ESCWA database *Migration Policies in the Arab
Region* (migrationpolicy.unescwa.org) for the Arab states, and web searches limited
to official domains elsewhere. Rounds 2 and 3 (12 Dec 2026) went back to the gaps
from round 1 and added Eswatini, Zambia, Mexico, Vanuatu, Papua New Guinea and a
newer Cambodian plan; each link was opened in a browser. Rounds 4 and 5 (12 Dec 2026, afternoon) added
Japan's 17 Memoranda of Cooperation on Specified Skilled Workers (from the
Immigration Services Agency list) and diaspora and reintegration policies (Kenya,
Zambia, Malawi, Sri Lanka). Gulf rows are described
neutrally.

## How to add rows

Add a `rows_YYYY_MM_DD.py` file in `build/migration-policies/` (same tuple order as
the existing one) and run `python3 build/migration-policies/build.py`. It rewrites
`policies.csv` and `site/migration-policies/index.html`. Columns are explained in
`codebook.csv`.

## Rows checked by a person

`build/migration-policies/checks.py` lists the rows a named person has compared with
the source (link, official full text, title, year, issuer, status, and what the
document says about migrant workers, farm work or domestic work). The build marks
those rows `verification = Checked by a person`, fills `checked_by` and
`last_checked`, swaps in the official full-text link where the person found one,
and adds the person's findings to `note`. Ids never change: a corrected title goes
in the note. Year changes that need an IMR decision also stay in the note. Names
are shown only with the person's agreement. First checks: 27 December 2026.
