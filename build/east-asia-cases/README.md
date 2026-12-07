# Migration cases and laws: East Asia

Court decisions on migration (immigration, refugees and non-refoulement, migrant workers, deportation, nationality, trafficking) from Hong Kong, Japan, South Korea and Macau, with the main migration statutes of the region. Collected for IMR's [Court Decisions database](https://theimr.org/court-decisions/) and the farmworker view of the [Migration Law Atlas](https://theimr.org/migration-law/?lens=farm) (Global Farmworker Law).

Collected 17 November 2026. The cases are search hits, not read judgments: every row still has to be checked against the judgment. The data waits in `data/east-asia/incoming/` for review; this folder holds the scripts.

## What is where

| File | What it holds |
|---|---|
| `data/east-asia/incoming/migration-cases-all-2026-11-17.csv` | Every migration case found, one row per case: 6,340 (HK 5,221, JP 587, KR 353, MO 179; 19 farm or fishing). Columns: `jurisdiction`, `source`, `court`, `case_no`, `date`, `title`, `url`, `lang`, `matched_terms`, `farm_terms`, `retrieved`. |
| `data/east-asia/incoming/migration-cases-top-courts-2026-11-17.csv` | The 287 cases proposed for the Court Decisions database as unchecked candidates (status C): the top courts (Supreme Courts and Constitutional Court of Japan and Korea, Courts of Final Appeal of Hong Kong and Macau) plus every farm or fishing case. Same columns as `data/court-decisions/decisions.csv`. English names are translations of the court's title, not the parties' names. Appeal-court rulings stay in the full list only. |
| `data/east-asia/incoming/migration-statutes-2026-11-17.csv` | 31 migration statutes for KR, JP, TW, HK, MO, MN and CN, with official sources. |
| `data/east-asia/incoming/raw/` | The search results as exported from each site, before filtering. |
| `keywords.json` | Search terms per jurisdiction in the court's own language. `farm` terms flag farm, livestock and fishing cases. |
| `build_candidates.py` | Builds the full case list from `raw/`. |
| `imr_candidates.py` | Builds the top-court list and `imr_candidates.json` (the site's own field names), using `sitefilter.py` and `names_en.py`. |
| `patch_imr_site.py` | For the editor: adds `imr_candidates.json` to `site/court-decisions/` (data, static pages, lists, sitemap; the home-page squares are not touched), skipping cases already listed. |
| `kr_lawgo.py` | Alternative for Korea through the law.go.kr Open API, if an API key is obtained later. |

Run `python3 build/east-asia-cases/build_candidates.py` and then `python3 build/east-asia-cases/imr_candidates.py` from the repository root to rebuild the lists.

## Sources and coverage

| Jurisdiction | Source | Searched | Notes |
|---|---|---|---|
| South Korea | law.go.kr: precedents and Constitutional Court decisions | 13 migration terms (출입국관리법, 난민, 강제퇴거, 고용허가, 국적법 …) plus targeted searches for foreign farm, livestock and fishing workers | The site searches full text, so hits were filtered by case title. Some Constitutional Court panel decisions have no date in the listing. |
| Japan | courts.go.jp judgment search | 9 terms (出入国管理及び難民認定法, 難民, 退去強制, 在留資格, 技能実習 …) | Intellectual property cases dropped. Farm flags come from titles only. |
| Hong Kong | HKLII | "non-refoulement", "foreign domestic helper", "deportation order", "removal order", "right of abode", "trafficking" | HKLII shows at most 2,500 results per search, so the non-refoulement list holds the most recent 2,500 (from 2021). Many "domestic helper" hits are non-refoulement claims by former helpers. |
| Macau | court.gov.mo | 11 subject terms (居留許可, 驅逐出境, 非本地勞工 …) in the Court of Final Appeal; residence and expulsion only in the Court of Second Instance | Partial: the site's search stopped answering during the Second Instance crawl. |
| Taiwan | Judicial Yuan (judgment.judicial.gov.tw) | 16 searches on 2 December 2026 (外籍漁工, 境外僱用, 人口販運&勞力剝削, 家庭看護工, 轉換雇主&就業服務法, 仲介費&外籍勞工, 移工&職業災害, 外國人&收容&驅逐出國, 難民 …), results sorted by court level, at most 20 pages each | The site has no robots.txt (the address returns an error page). Listing pages only, read in the Claude app's browser with pauses between pages. 2,235 hits were filtered by the court's cause line to 821; personal-injury suits where a caregiver appears only as a cost item were dropped. Script: `round2_2026_12_02.py`. |
| Mongolia | shuukh.mn | not crawled | |
| China | China Judgements Online | not crawled | Requires login and forbids scraping. |

robots.txt was checked for every site on 17 November 2026. The sites cannot be reached from the cloud sessions behind this repository, so the searches ran in the Claude app's browser on a personal computer, one results page at a time with pauses of three to five seconds. Only listing pages were read; no judgment texts were downloaded.

## Farmworker view

`farm_terms` marks cases whose title (or targeted search) involves farm, livestock or fishing work. Titles rarely say so, so this flag misses most farm cases; a full-text pass over the judgments is the next step.

## Korea, 2 December 2026 (law.go.kr retry)

law.go.kr refuses connections from the cloud, so the search was run in a browser on oto's computer. Precedent search: GET `/LSW/precSc.do?menuId=7&subMenuId=47&tabMenuId=213&outmax=50&pg=N&query=...`, paging until no new results; each decision's permanent link is `/LSW/precInfoP.do?precSeq=N`. The exported list is `data/east-asia/incoming/raw/kr_lawgokr_2026-12-02.txt`; `kr_lawgokr_2026-12-02.py` turns it into `court-decisions-kr-2026-12-02.csv`. Laws were looked up one by one at `/법령/<name>` and are linked by `lsInfoP.do?lsiSeq=N`.

## Japan, Hong Kong and Macau, 2 December 2026

Run in a browser on oto's computer (the sites refuse cloud connections).
- Macau courts: court.gov.mo judgment search, subject field, Court of Second Instance and Court of Final Appeal (the Administrative and First Instance Courts returned nothing for these subjects). 19 subject terms; results are paged in the session (`?court=tui&page=N`, 10 per page). Script: `mo_court_2026-12-02.py`.
- Macau laws: the Official Gazette at bo.dsaj.gov.mo (bo.io.gov.mo and io.gov.mo did not load). Stable links: `https://bo.dsaj.gov.mo/isapi/go.asp?d=lei-16-2021cn` (lei = law, rega = administrative regulation). Pages are Big5-encoded. The labour-law list on dsal.gov.mo gave the starting set.
- Japan: courts.go.jp `hanrei/search1/index.html?query1=...&offset=N` (30 per page); full text, so most hits for 研修生 or 家事使用人 are unrelated. Script: `jp_courts_2026-12-02.py`.
- Hong Kong: official Judiciary links (legalref.judiciary.hk) for the HKLII decisions are in `data/east-asia/incoming/hk-official-links-2026-12-02.csv`. Each decision was looked up in the legalref quick search by its first case number (e.g. "CACV 292/2020"), and the result row whose text contains the neutral citation was taken (match_method `c`); failing that, the neutral citation itself was searched (`n`). Blank official_link = no match found. Run in a browser on oto's computer. First batch: Court of Final Appeal and Court of Appeal (1,132 of 1,178 matched); lower courts to follow.
