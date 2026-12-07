# Southeast Asia: health care migrant workers, crawl of 6–7 Dec 2026

Incoming rows: `../../southeast-asia.csv` (85 rows: 32 laws, 34 regulations, 12 decisions, 6 agreements, 1 guidance).
Countries: ID 17, PH 21, TH 12, MY 10, VN 9, SG 8, BN 2, KH 1, LA 1, MM 1, TL 1, plus 2 ASEAN rows (`country_iso2` = `XA`).
Subnational rows (`subnational_unit` filled): Hà Nội (VN), Jawa Timur and Kota Parepare (ID).

The `rows_*.py` files are the hand-checked source lists; `build.py rows -> csv` rebuilds the CSV.

## Sources and methods (all in Pranoto's Chrome)
- **Indonesia**: peraturan.bpk.go.id. In-page `fetch('/Search?keywords=…')`, cards = `div.card-body.p-xl-10`; status from `/Details/<id>` ("Status", "STATUS PERATURAN": Dicabut dengan / Mencabut).
- **Philippines**: officialgazette.gov.ph (site search `/?s=`; WP REST API returns 401). Supreme Court E-Library dtSearch: POST to `/assets/dtSearch/dtSearch_system_files/dtisapi6.dll` with index `sc_decision`, `searchType=bool`; links are `cmd=getdoc&DocId=…&Index=%2a4aeb4dbdcceeda9b59b85ae3fb22cec0`. DMW issuances API `/api/cms/issuances` (only 88 current items).
- **Viet Nam**: vbpl.vn (React). Search via the UI (radio "Tiêu đề" or "Số ký hiệu"), then read the antd List `dataSource` from the React fiber. Detail URL `https://vbpl.vn/van-ban/chi-tiet/<id>`.
- **Thailand**: ratchakitcha.soc.go.th. POST `/search-result` with `search-keyword`, `search-field=title`.
- **Malaysia**: lom.agc.gov.my DataTables (principal Acts and P.U.(A)); decode the `token` (base64 of `url|hash`) to get the direct `ilims/upload/...pdf` path.
- **Singapore**: sso.agc.gov.sg `/Act/<CODE>?ViewType=Sl` for subsidiary legislation.
- **Agreements**: asean.org (MRA nursing), mofa.go.jp (Japan–Indonesia EPA Annex 10, Japan–Viet Nam exchange of notes), gov.uk (UK–PH MoU 2021), SC E-Library treaty collection (UK–PH MoU 2003).

## Gaps and dead ends
- **POEA issuances (2020–2022 health worker deployment ban and caps, GB Resolutions 09/17 s.2020 etc.)**: the old `dmw.gov.ph/archives/...` PDFs now return 404, and the DMW "POEA issuances" page says "being migrated". Retry later, or ask DMW.
- Philippine LGU ordinances: no official online collection found.
- Malaysia: health professional licensing is federal, so there are no state rules.
- Viet Nam: no title hits for Japan/Germany nurse programmes on vbpl; provincial rules other than Hà Nội not found.
- KH, LA, MM, TL rows use secondary copies (Open Development, ADB) because official texts could not be reached. Brunei Acts are linked to the MOH professional boards page because the Act PDFs are not linked there.
- Not yet read in full: outcome of Thai Constitutional Court 28/2547; outcome of PH Maitim v. Teknika (2025); Jawa Timur perda provisions on nurses abroad.
- Singapore court decisions: none clearly on migrant health workers found in eLitigation searches.
