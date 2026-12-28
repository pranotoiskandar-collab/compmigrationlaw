# Country profiles

Context figures for the "Country profile at a glance" box on the country pages of the major countries of
origin and destination, and for the comparison page `/countries/profiles/` (Indonesian `/id/negara/profil/`).
Built by `build/country-profiles/fetch.py` (24 Dec 2026); shown by `tools/publish/97_country_profiles.py`.

| File | What it holds |
|---|---|
| `countries.csv` | The 33 profiled countries: ISO code, page slug, role (origin, destination, both), UN DESA 2024 emigrants and immigrants, why chosen |
| `context.csv` | One row per country and indicator: latest year, value, source, link |
| `institutions.csv` | The main national government bodies that deal with migration in each country (ministries, placement, immigration and work-permit agencies, welfare funds): name EN + ID, what it does for migrants, official site, how the link was checked (24 Dec 2026) |
| `corridors.csv` | The five largest groups of migrants in each country (`from`) and the five countries where most of its emigrants live (`to`), mid-2024 |

How countries were chosen: the 30 largest countries of origin and the 40 largest destinations in UN DESA
International Migrant Stock 2024, outside Europe and North America and with an IMR country page, plus Bahrain,
South Korea, Taiwan and Sri Lanka. Role: origin when emigrants are more than twice the immigrants, destination
in the opposite case, both otherwise.

Indicators: `immigrants`, `emigrants` (+ `_women`) from UN DESA 2024; World Bank WDI codes as published
(`SP.POP.TOTL`, `BX.TRF.PWKR.CD.DT`, `BX.TRF.PWKR.DT.GD.ZS`, `BM.TRF.PWKR.CD.DT`, `NY.GDP.PCAP.PP.KD`,
`SL.AGR.EMPL.ZS`, `SI.POV.DDAY`, `SL.UEM.TOTL.ZS`, `SL.TLF.CACT.FE.ZS`), latest non-empty year from 2010;
`income_group` (World Bank classification); `hdi`, `hdi_rank` (UNDP HDR 2026 data). The World Bank and UNDP
publish no figures for Taiwan. Values are stored as published; nothing is estimated.

Each profile ends with a suggestion box (Netlify form `profile-suggestion`, Netlify dashboard > Forms): what it is about, the suggestion, an optional official source, an optional name to credit, an optional email; thanks pages `/countries/profiles/thanks/` and `/id/negara/profil/terima-kasih/`.

The legal facts in the box are not stored here: they are read at build time from IMR's coding in
`site/gcc/gcc-data.js`, `data/southeast-asia`, `data/east-asia`, `data/countries-of-origin` and `data/domestic-workers`.

Refresh: `python3 build/country-profiles/fetch.py /tmp/cp-cache` (needs api.worldbank.org, www.un.org, hdr.undp.org).
