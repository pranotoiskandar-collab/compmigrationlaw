# East Asia: incoming material

New East Asia material waits here for review before it is merged into the East Asia and Court Decisions databases.

- `judgments-jp-kr-2026-11-17.csv`: 36 judgments (20 Japan, 16 Korea) on migrant workers, found on the official court sites (courts.go.jp for Japan, law.go.kr for Korea). 33 are new to theimr.org; 3 are already listed and need their case numbers or lower-court instances added. Columns are described in [CONTRIBUTING.md](../../../CONTRIBUTING.md).
- `migration-cases-all-2026-11-17.csv`: 6,340 migration cases (immigration, refugees and non-refoulement, migrant workers, deportation, nationality, trafficking) from Hong Kong (HKLII), Japan (courts.go.jp), Korea (law.go.kr) and Macau (court.gov.mo), found by keyword search and not yet read.
- `migration-cases-top-courts-2026-11-17.csv`: the 287 of those proposed for the Court Decisions database as unchecked candidates (top courts plus farm and fishing cases), in the `decisions.csv` columns. Three of them (2010Du6496, 2018Du66869, 2018Do3690) are also in `judgments-jp-kr-2026-11-17.csv`.
- `migration-statutes-2026-11-17.csv`: 31 migration statutes for Korea, Japan, Taiwan, Hong Kong, Macau, Mongolia and China.
- `court-decisions-tw-2026-12-02.csv`: 821 Taiwan judgments (84 from the Supreme Court and Supreme Administrative Court; 151 on fishers or farm work) listed by the Judicial Yuan judgment system on migrant workers, fishers hired abroad, labour trafficking, broker fees, change of employer, work injuries, immigration detention and refugees. Listing only: the court's cause line (案由) is given with an English gloss; the 84 top-court judgments have an AI first pass (next file); the rest have not been read yet.
- `tw-apex-first-pass-2026-12-02.csv`: AI first pass on the 84 top-court judgments in the file above. For each one: the question, the holding, relevance (fishers, care, other) and scope (57 on migrant work, 25 context only, 2 out of scope). Drafted from the official text on 2 December 2026. Every row is marked `unverified` until a person checks it against the full judgment.
- `laws-2026-12-02.csv`: 61 implementing regulations and related statutes (Taiwan 33 from law.moj.gov.tw, Japan 18 from the e-Gov law API, Hong Kong 10 from elegislation.gov.hk), including Japan's Employment for Skill Development rules that take effect on 1 April 2027.
- `raw/`: the search results as exported from each court site (`tw_judicial_2026-12-02.tsv` for the Taiwan list).

How these were collected, and the scripts that rebuild them, are in [build/east-asia-cases/](../../../build/east-asia-cases/README.md).

Further East Asia laws, decisions and corrections from other projects go in this folder as new CSV files.
