# International standards tags

Every court decision (`court-decisions/decisions.csv`) and every national law in the Migration Law Atlas,
Gulf States, East Asia, Southeast Asia and Countries of Origin databases is tagged to the international
standards that address its subject:

- 16 ILO conventions and protocols (C19, C29 and P29, C87, C95, C97, C111, C129, C143, C158, C181, C184, MLC 2006, C188, C189, C190);
- 30 articles of the UN Migrant Workers Convention (1990), plus a tag for the Convention as a whole;
- the 23 objectives of the Global Compact for Safe, Orderly and Regular Migration (2018);
- the Refugee Convention (1951) and the Trafficking and Smuggling Protocols (2000).

A tag says that the standard speaks to the subject of the record. It does not say that a court cited it,
that the state is bound by it, or whether the law meets it.

## How the tags are made

    python3 tools/standards/tag_standards.py

The rules are in `tools/standards/rules.py` (published as `rules.csv`) and the standards in
`tools/standards/codes.py` (published as `standards.csv`). Corrections made by hand go in `review.csv`
(add or remove codes for one record); every rerun keeps them. Rerun after new decisions or laws are added.
The script also writes the Indonesian labels into `tools/publish/id-extra.json`.

Exclusions the rules follow: seafarers and fishers are not tagged to the ICRMW, C97 or C143 (ICRMW Art. 3(f);
C97 and C143 Art. 11(2)); decisions only about asylum are tagged to the Refugee Convention, not to the ICRMW
or the Global Compact; decisions about internal migrants are not tagged to the migration instruments.

Review (2026-12-04): the rules were drafted with AI assistance, then checked against all 257 fully coded
decisions and samples of candidates and laws. Tags on unchecked candidates (status C) are provisional.

## On the site

`tools/publish/38_standards.py` adds an "International standards" section to every decision page (with
ratification status from `ratifications/` and `atlas/ratifications.csv` where recorded), a filter in
/court-decisions/, a filter on /laws/, and the data for /international-standards/ (page built by
`tools/standards/build_page.py`, script `site/international-standards/std.js`).
