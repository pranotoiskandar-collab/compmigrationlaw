# East Asia: health care migrant workers, crawl notes (6-7 Dec 2026)

Rebuild `../../east-asia.csv` with `python3 data/health-care-workers/incoming/raw/east-asia/build_east_asia.py`.

161 rows: JP 52, TW 62 (44 reused caregiver rulings), KR 18, HK 16, CN 8, MO 3, MN 2. 13 subnational rows (JP prefectures, Seoul, Kaohsiung, Guangzhou Nansha, Hainan).

## Sources used
- Japan: e-Gov API v2 (`/api/2/laws?law_title=`), MHLW EPA pages (0000025091, 0000025247, 0000049737), MHLW care SSW page (newpage_000117702), courts.go.jp search.
- Korea: law.go.kr (`/법령/<name>`, admRulSc, precSc, detcSc), MOJ press releases.
- Taiwan: law.moj.gov.tw search + LawAll; laws.gov.taipei (search needs `&SearchType=1`).
- Hong Kong: elegislation.gov.hk caps, SWD Special Scheme page, LegCo papers.
- Macao: Boletim Oficial PDFs (images.io.gov.mo).
- China: flk.npc.gov.cn (searchRange 1 = laws, 2 = administrative regulations), NHC, gz.gov.cn.
- Reused: data/east-asia/domestic-laws.csv, data/court-decisions/decisions.csv, data/migration-law/national-laws.csv.

## Gaps / to check
- Mongolia: legalinfo.mn gave a TLS error in Chrome and was unreachable from the cloud; 2016 Law on Medical Care and Services not opened.
- Korea: Medical Service Act Enforcement Rule Art. 18 crisis-stage amendment (May 2024 notice) adoption not verified; no Seoul ordinance for the foreign domestic worker pilot.
- China: no Guangdong provincial rule on HK/Macao doctors found; Hainan Boao Lecheng regulation only via a secondary copy; Regulations on Nurses has no foreign-nurse rule.
- Japan court search is full-text and noisy; only 2 decisions kept. Several prefectural pages and HK LegCo/HA/ImmD pages taken from web search without opening (marked in notes).
- Taiwan: Kaohsiung PDF would not open; Taipei laws database had no care-worker-specific rule.
