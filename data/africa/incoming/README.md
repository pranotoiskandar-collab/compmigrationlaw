# Africa: incoming rows (2026-11-17)

Kept separate from the Gulf (`data/gcc/`) files at Pranoto's request.

- `laws-2026-11-17.csv`: 62 laws, regulations, ministerial directives, bills and policies (South Africa, Kenya, Uganda, Ghana, Zimbabwe, Nigeria; SADC, AU, EAC). Columns follow CONTRIBUTING.md plus `regional_body`, `source_tier` and `site_status`.
- `court-decisions-2026-11-17.csv`: 87 decisions, with the columns of `data/court-decisions/decisions.csv` plus `official_link`, `source_tier`, `site_status`, `checked_on`, `note`. All rows are `status` C and marked Unverified. `tier` is national or regional. 25 rows are already on the site: for those, the new value is the Constitutional Court's own archive link (CCspace), which can replace a LII link.

`source_tier` says where each row comes from. "official" means the court, the law reporter or the ministry (Constitutional Court archive, Kenya Law, ULII, Home Affairs, NIS, SADC, AU). "LII" means a legal information institute (lawlibrary.org.za, GhaLII, ZimLII, NigeriaLII): free and reliable, but not the court's own site, so these rows need an official link later.

## 2026-11-19: South Africa Gazette check

14 South African rows in `laws-2026-11-17.csv` were checked against Government Gazette copies (and signed directives) that the research assistant saved in the shared Drive folder (ZA). For those rows `checked_on` is 2026-11-19 and the `note` gives the Gazette number, notice number and date. Five titles or dates were corrected to match the official text (Directive 9 of 2024, Directive 11 of 2026, Directive 2 of 2022, the 2025 draft Revised White Paper, and the Employment Services Amendment Bill, now B 16-2026). Still open: the Third Amendment of the Immigration Regulations, the 2017 White Paper Gazette copy, the Lesotho Exemption Permit notice, the quota work permit notice and the date of the Operation Vulindlela report.

## 2026-11-20: Kenya, Uganda, Ghana, Zimbabwe, Nigeria and regional check

The research assistant saved copies for lines 22 to 63 of `laws-2026-11-17.csv` in the shared Drive folders (KE, UG, GH, ZW, NG, XR), numbered by CSV line. 37 rows were checked against those copies: `checked_on` is 2026-11-20 and the `note` gives the Gazette supplement, number and date where the copy shows them, and the Drive file name.

Two rows are new, because the saved copy was a different instrument from the one on that line:

- Kenya Citizenship and Immigration (Amendment) Regulations, 2025 (LN 93 of 2025, eTA exemptions), saved as file 24.
- Kenya Refugees Act, 2006 (No. 13 of 2006, repealed by the Refugees Act, 2021), saved as file 42 in the Uganda folder. Its `official_link` is empty: Kenya Law no longer has a page for the repealed Act.

Still open: no copy yet for lines 24 (Kenya LN 1 of 2024), 28 (Kenya LN 143 of 2023), 42 (Uganda Refugees Act 2006), 57 (Nigeria Trafficking in Persons Act 2015) and 59 (Nigeria National Diaspora Policy); scans without text for lines 30, 40 and 54; the Zimbabwe Refugees Act year (1978 or 1983, line 52); and the signed text of the EAC Common Market Protocol (the saved copy is headed "Draft").

## 2026-11-21: Tanzania, Zambia, Malawi, Namibia, Lesotho and Eswatini

A new round for six southern and eastern African states that had no laws in the data yet.

| File | Rows | What it holds |
| --- | --- | --- |
| `laws-2026-11-21.csv` | 85 | Immigration, refugee, trafficking, citizenship, passport and labour laws and regulations: Tanzania 25, Zambia 20, Namibia 18, Eswatini 9, Lesotho 7, Malawi 6. Includes Zambia's new Immigration Control Act 2026, Tanzania's Non-Citizens (Employment Regulation) Act 2015, Namibia's Regularisation of Status Act 2024, domestic-worker wage orders, and the 1975 Swaziland and South Africa agreement on a labour representative office. 3 rows are already in the Domestic Workers data (marked `ON SITE`). |
| `court-decisions-2026-11-21.csv` | 116 | Decisions on deportation, immigration detention, work permits of foreign workers, refugees and trafficking: Zambia 39, Tanzania 36, Namibia 29, Malawi 10, Lesotho 2. 11 decisions found in the same searches were already on the site or in earlier incoming files and are left out. |

All rows come from the national legal information institutes (TanzLII, ZambiaLII, MalawiLII, NamibLII, LesLII, EswatiniLII). These are free law portals run with each judiciary, so `source_tier` says "LII", not "official". Decision rows are `status` C and Unverified: the `note` repeats the portal's own one-line summary, and the judgments have not been read yet. Some Namibian rows say "issue to be read" because the search showed only a text snippet. Law rows give the year from the citation; exact dates and Gazette numbers still need checking. EswatiniLII's version date 1998-12-01 is the revised edition, not the date of the law.

What a person still has to do is in the follow-up Google Doc, Part N (items 244 onward), and in `unreachable-portals-2026-11-21.md`.

## 2026-12-03: retry of blocked portals, and new countries

Built by `build/africa-crawl/build_2026_12_03.py` from the raw lists in `raw-2026-12-03/`. Rows already on the site or in earlier incoming files (same neutral citation or same link) were left out.

| File | Rows | What it holds |
| --- | --- | --- |
| `court-decisions-2026-12-03.csv` | 251 | South Africa 183 (LawLibrary full-text search: immigration detention and deportation, asylum and refugee status, ZEP termination, critical-skills and spousal visas, s 29 prohibitions, dismissal of foreign workers without permits, RAF claims by undocumented workers, trafficking and xenophobic violence), Seychelles 47 (SeyLII: prohibited-immigrant notices, Gainful Occupation Permits, trafficking of Bangladeshi workers, Employment Tribunal appeals by foreign workers), Mauritius 16 (Supreme Court of Mauritius website: work permits, unlicensed recruitment, illegal stay, trafficking, foreign workers' lodging), Sierra Leone 2, African Court 3. |
| `laws-2026-12-03.csv` | 27 | Rwanda 9, Mauritius 7 (incl. Workers' Rights (Labour Contractor) (Agricultural Sector) Regulations 2026 and Private Recruitment Agencies Regulations 2025), Sierra Leone 5 (incl. Overseas Employment and Migrant Workers Act 2023), Liberia 5, Ethiopia 1 (Labour Proclamation 1156/2019). |

All decision rows are `status` C and Unverified: the `note` repeats the portal's one-line summary and the judgments have not been read. `source_tier` is "official" for the Supreme Court of Mauritius site, SierraLII (a .gov.sl portal), AJUDATA (the African Court's own database) and the Ethiopian Ministry of Labour; "LII" for LawLibrary, SeyLII, RwandaLII and LiberLII.

Portals on this retry:

| Portal | Result |
| --- | --- |
| saflii.org | Opens in Pranoto's Chrome now, but its search page is gone (410) and year listings rate-limit after a few hundred pages. Labour Court title lists were checked: the "Home Affairs" cases are about the Department as employer, not migration. lawlibrary.org.za has the same judgments with summaries and was used instead. |
| courtecowas.org | Decisions list (201 rows) read; titles do not show the subject and the PDFs could not be read from the browser. Candidates listed for a person in the follow-up doc. |
| ajudata.african-court.org | Works; the Court's own "Migrants and refugees" and "Nationality and statelessness" tags were used. |
| eacj.org | Works; migration cases found (deportation, non-citizen business ban) show no judgment yet. Listed for a person. |
| mols.gov.et | Works; only the Labour Proclamation is posted. Overseas Employment Proclamations are not on the site. |
| labour.gov.ng | 502 Bad Gateway. |
| nidcom.gov.ng | The "Diaspora Act" link is still empty. |
| adala.justice.gov.ma | Still does not finish loading. |
| rwandalii.org | Legislation only; no judgments. |

## 2026-12-03 (later): GhaLII

Pranoto sent ghalii.org. `court-decisions-ghalii-2026-12-03.csv` (25 Ghanaian decisions on deportation, aliens, nationality, trafficking, immigration offences and migrant workers) was built with `build/africa-crawl/build_ghalii_2026_12_03.py` from `raw-2026-12-03/ghalii_raw.tsv`, after screening about 900 search hits by hand. Regional decisions hosted on GhaLII were left out. Published the same day (status C), with three laws (Citizenship Act 2000, Immigration Service Act 2016, Labour (Domestic Workers) Regulations 2020) added to `data/migration-law/national-laws.csv`. GhaLII document pages showed a Cloudflare check to scripted fetches; the search listing worked.
