# Text features (machine-made, not checked by a person)

Text features are numbers a computer program makes by reading the text of a judgment. They follow
IMR Codebook section 3.6: they are not codes, never change `data/court-decisions/`, are not a coder,
the operative part is removed before counting, IMR's own summaries are never read, and the judgment
texts themselves stay private.

## rights-v1.2.csv (current; rights-v1.1.csv kept)

One row per decision and feature, for the 554 decisions whose full text IMR fetched for earlier checks
(news pages left out). Not a random sample.

| feature | what is counted (number of matches) |
|---|---|
| `hr` | human rights, named as such |
| `fund` | fundamental, constitutional or basic rights |
| `any` | any noun use of "right(s)", including ordinary entitlements (broad) |
| `std_global` | UN and ILO instruments and bodies, the Refugee Convention, non-refoulement |
| `std_regional` | regional human rights systems (European, Inter-American, African, Arab, ASEAN) |
| `std_generic` | "international law", "international treaty" and similar, without a name |

Other columns: `version`, `text_language`, `words_counted` (Chinese and Japanese: characters / 2),
`operative_part_removed` (head = operative block at the start removed, tail = from the marker to the
end removed, none = no marker found), `source_url`, `fetched_utc`, `source_level` (Codebook 3.5),
`parts_read`. Word lists: `tools/rights_dashboard/lexicon_rights_v1_2.py`; v1.0 was fixed before any
result was seen, v1.1 made three precision fixes after reading matched passages (listed in the file),
v1.2 hides names of treaties and bodies that contain "human rights" (European Convention on Human Rights,
Universal Declaration, national human rights commissions...) before `hr` is counted; other features unchanged.

## country-context-rights.csv

`vdem_libdem_2025` (V-Dem liberal democracy index, from IMR's 16 December 2026 access-to-law study;
blank where that study had no score), `imr_law_access_score_0_3`, migrant-worker treaties binding now
(from `data/ratifications/`), `can_ratify_un_treaties`, and `religion_group` (IMR coding from each
constitution: confessional / religion-based order / no express confession (not "secular": every state order rests on some religious assumptions; this only says none is declared), with the basis in `religion_basis`;
to be checked against the Religion and State dataset). Describes states, never individuals.

Page: https://dashboard.theimr.org/rights/ (built by `tools/rights_dashboard/build.py`).
