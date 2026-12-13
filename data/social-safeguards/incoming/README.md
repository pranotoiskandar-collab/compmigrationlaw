# Social safeguards and migrant labour (incoming, 2026-12-10)

`safeguards-labour-2026-12-10.csv` holds 31 rows from ten crawl rounds on where
development-finance safeguards meet labour and working conditions of migrant and
project workers. Scope (oto, 10 Dec 2026): Southeast Asia, South Asia, East Asia
and the GCC, plus the international standards that apply there.

## Why a new folder

The rows do not fit one existing database:

| Kind of row | Closest existing home | Why it is kept here for now |
|---|---|---|
| `standard`, `guidance`: lender standards (ADB ESF/ESS2, World Bank ESS2, IFC PS2, AIIB ESF, JICA) and their guidance notes | `international-standards/standards.csv` (ILO, ICRMW, GCM) | Those are treaties and UN instruments used to tag decisions and laws. Bank standards are policy that binds borrowers by contract, not law, so mixing them would blur the tags. |
| `accountability-case`: CAO, Inspection Panel cases | `court-decisions/decisions.csv` | They are findings of non-judicial complaint bodies about a lender, not court rulings; the codebook's court, tier and outcome fields do not fit. |
| `law`, `regulation`: national rules on labour in public works and construction (PH, ID, MY, JP, KR) | regional `domestic-laws.csv` files | They can move there at review. They sit here so the topic can be read as one set first. |

An editor can later (a) publish the cases and standards as a small
"Safeguards and migrant labour" page, and (b) copy the national rows into the
regional law files.

## Columns

| Column | Meaning |
|---|---|
| `id` | `ss-<body or country>-<year>-<short name>` |
| `round` | Crawl round (1-10) the row came from |
| `region` | `international`, `southeast-asia`, `south-asia`, `east-asia`, `gcc` |
| `country` | ISO 3166 code; `ZZ` = international standard with no single country |
| `subnational_unit` | Province, state or emirate where the project or rule sits |
| `kind` | `standard` (lender policy binding borrowers), `guidance` (official guidance or contract-level standard, **not legislation**), `accountability-case`, `law`, `regulation` |
| `title_original`, `title_en` | Title in the original language (when not English) and in English |
| `issuer` | Body that issued the standard, rule or case record |
| `mechanism` | For cases: the complaint body (CAO, Inspection Panel, ADB AM) |
| `project` | For cases: the financed project and client |
| `date` | Adoption date, or the date the complaint was filed |
| `status` | In force / current / open phase / closed, as the official page says |
| `official_link` | Official page or PDF |
| `source_tier` | A = law or regulation; B = official policy or guidance (cite as "official guidance", never as legislation); C = official case record of an accountability mechanism |
| `topics` | Semicolon list |
| `migrant_link` | `explicit` (the source names migrant or foreign workers), `implicit` (likely migrant workforce, not stated), `general` (all project workers), `unknown` |
| `summary_en` | Plain-language summary written from the official page |
| `note` | What was and was not read, gaps, secondary sources used for orientation only |
| `checked_on` | Day the official link was opened |

## How the rows were found

- ADB, World Bank, IFC, AIIB, JICA, MOJ Japan, MOM Singapore, Expo City Dubai,
  law.go.kr: official pages read in a browser. PDFs were not machine-read, so
  summaries of PDF-only documents come from the landing pages; notes say so.
- CAO: the "Export All Cases" CSV on cao-ombudsman.org, filtered to cases tagged
  Labor or Migrant Workers in the four regions, then each case page read. Three
  case pages (Bilt Paper-02, India Infrastructure Fund-01, Cambodia Airports-01)
  returned HTTP 503 on 10 Dec; their rows use the export only.
- Inspection Panel: all 63 cases in South, Southeast and East Asia screened for
  labour and worker terms; only Amaravati (Case 173) mentions construction
  workers' conditions.
- ADB Accountability Mechanism: the complaints registry is being unified and the
  post-2024 list loads dynamically; not yet crawled case by case.
- GCC: midday heat bans and workers' accommodation rules are already in
  `data/gcc/` (not repeated). Added project-level welfare standards instead.

## Gaps and next steps

- IsDB safeguards page not found; Qatar Foundation Mandatory Standards (2013) and
  NEOM Worker Welfare Minimum Standard (2022) were found only on third-party
  hosts, so they are not included.
- Supreme Committee (Qatar) Workers' Welfare Standards: sc.qa page now 404; row
  links FIFA's official bulletin to Edition 2.
- EBRD PR2, IDB ESPS 2 and AfDB OS5 left out as outside the four regions.
- Read the CAO Karot compliance investigation (Dec 2025) and the Amaravati Panel
  report before tagging them as cases about foreign or interstate migrant workers.
