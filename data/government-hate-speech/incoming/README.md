# Government hate speech: incoming official links (2026-11-18)

`official-links-2026-11-18.csv` gives 59 official links covering 53 of the 170 coded cells (some cells cite two laws) in `elections/codings.csv` (34 countries; features `adl`, `hsl`, `mig`, `const`). Before this, no cell linked to an official text.

- `iso3` + `feature` match `elections/codings.csv`. `law` is the instrument the cell cites.
- Every link was opened on 2026-11-18 in an ordinary browser on Pranoto's computer, and the page title matched the law. `page_title_seen` is what the page showed.
- Sources are the state's own legislation portal (legislation.gov.uk, gesetze-im-internet.de, wetten.overheid.nl, boe.es, normattiva.it, riksdagen.se, retsinformation.dk, diariodarepublica.pt, irishstatutebook.ie, laws-lois.justice.gc.ca, govinfo.gov, legislation.gov.au, legislation.govt.nz, laws.e-gov.go.jp, law.go.kr, law.moj.gov.tw, gov.za, kenyalaw.org, infoleg.gob.ar, bcn.cl, secretariasenado.gov.co) or the court's own site (scc-csc.lexum.com).
- Only the page was opened. The section-level wording behind each coding was not re-read, so `checked_official_text` in `codings.csv` should stay `no` until an editor does that.
- 32 cells could not be linked yet (Cloudflare or security checks on legifrance, RIS Austria, peraturan.bpk.go.id, planalto; slow pages on fedlex, indiacode, diputados.gob.mx; two wrong guesses). They are on the assistant's follow-up list.

## Official links, second round (2026-12-03)

`official-links-2026-12-03.csv` adds 22 official links for 19 cells in `elections/codings.csv` (Austria, Belgium, Brazil, Canada, Denmark, France, Indonesia, Italy, Portugal, Switzerland). These are sites that blocked the first round (RIS, Legifrance, Planalto); Pranoto opened them in Chrome and the assistant read each page there on 2026-12-03.

This time the cited provision was also read. `section_check` says what was found: `matches` (the wording supports the coding), `not re-read` (only the title was checked) or `CHANGED`.

- **Belgium, hate speech (`hsl`): CHANGED.** Arts. 20-25 of the Law of 30 July 1981 were repealed by the Law of 3 March 2026 from 1 September 2026, when the new Criminal Code took effect. The cell must cite the new Criminal Code article. Not yet recoded.
- Austria `adl`: the Equal Treatment Act excludes farm and forestry workers (ss. 1(2), 16(2)).
- Denmark: the link sent (eli/lta/2024/1079) is an unrelated Finance Ministry order; the two laws the cell cites were found on Retsinformation instead.
- Still without an official link: India (India Code returned an error page in Chrome on 2026-12-03), Greece (kodiko.gr is a private database; the official Government Gazette text at et.gr is still to be located), and the remaining cells listed in the first round.

`checked_official_text` in `codings.csv` is left at `no` until an editor confirms these rows.
- Indonesia: UU 40/2008 art. 17 raises the maximum penalty by one third for violent crimes motivated by racial or ethnic discrimination, but the `hca` cell is coded 0. An editor should review it.

### Applied on 2026-12-03 (Pranoto approved)

- BEL `hsl`: now cites the new Criminal Code (Law of 29 February 2024, Book II, art. 250; confirmed by Pranoto on 3 Dec 2026), and the note records that art. 20 of the 1981 law was repealed from 1 September 2026. Value unchanged (2).
- IDN `hca`: 0 -> 1 (general), citing UU 40/2008 art. 17 (race and ethnicity only). Not part of the index, so no scores change.
- AUT `adl`: now cites the Landarbeitsgesetz 2021 for farmworkers and AuslBG s. 5 (seasonal and harvest quotas), and notes that the GlBG excludes agriculture. Value unchanged (1).
- IDN `mig`: official link added for UU 6/2011 (BPK).
- PRT `mig` (added 2026-12-03, after #100): the Foreigners Act (Lei 23/2007) has equal-treatment clauses, art. 83(2) for residence-permit holders and art. 56-D(2) for seasonal workers, so the coding 'none' looks wrong. Pranoto chose to recode to 1 (general); applied 2026-12-03 (index 5 -> 6).
