# Country sheets

One-page sheets for people going abroad to work, made from the repository's own data,
in the site look (cream paper, Libre Caslon headlines, Figtree text, brush-ink logo B).
Output goes to `site/country-sheets/` (served at theimr.org/country-sheets/):

- `<cc>-en.pdf`, `<cc>-id.pdf`: A4, for printing
- `<cc>-en.jpg`, `<cc>-id.jpg`: one-column phone image, for WhatsApp
- `<cc>-en.html`, `<cc>-id.html`: the same sheet to read online, in the site's frame
- `index.html`: the download page

Rebuild after the data changes:

```
pip install qrcode            # once
python3 build/country-sheets/build.py          # all eight countries
python3 build/country-sheets/build.py ID       # one country
NO_RENDER=1 python3 build/country-sheets/build.py   # pages only, no PDF/JPG
```

The build also adds or refreshes, between `<!-- country-sheet-box -->` markers, a box with the
sheets on /countries-of-origin/, /materials/, /countries/<country>/ and /id/negara/<negara>/,
and lists the pages in the sitemap and llms.txt.

Where each part comes from:

| Part of the sheet | Source |
|---|---|
| Figures under the title (rounded) | `laws-policies.csv` (all rows, and rows from 2024 on), `instruments.csv` (bilateral agreements and MOUs), `court-decisions/decisions.csv` (decisions of the country's courts) |
| "What the law says" (8 rows) | `data/countries-of-origin/codings.csv` and `protection.csv`; wording in `text.py` restates the codebook levels |
| Main laws | `MAIN_LAWS` in build.py, else the first three statutes in `laws-policies.csv` not marked repealed |
| Newest rules | the two newest rows about work abroad in `laws-policies.csv` (national, regional or agency rules) |
| Free help | `site/legal-help/places.js`; phone numbers only as listed there (checked) |
| Court decision | `data/court-decisions/decisions.csv`, picks in `CASE_PICKS` (outcome won, status S or P, both summaries) |
| QR codes | theimr.org/legal-help, /countries-of-origin, /updates |

No personal names: the footer gives the plain IMR description and secretariat@theimr.org only.
The A4 sheet shows one court decision; the phone image and web page show up to two. `render.js` warns
when a sheet runs past one A4 page. Keep the top-right corner of the A4 page empty: the IMR seal is
stamped there at publish (tools/imr_mark).

A new country needs a row set in `codings.csv`/`protection.csv` first (the 8 "what the law says" rows).
