# Sector flyers (EN + ID)

Six two-page A4 flyers, one per sector: governments, international organisations, NGOs and worker
groups, migrant workers and families, students, universities. Generic by sector: no named agency,
no personal contact line (oto, 10 Dec 2026).

- Text: `text_sectors.py`, `text_ngo_students.py`. Look: `flyer.css` (site theme), `assets/` (logo B, fonts, Borobudur ship).
- Build: `python3 build/flyers/build.py` (needs node Playwright and pdftoppm) writes the PDFs and
  thumbnails to `site/materials/flyers/files/`, the list page `/materials/flyers/` and one
  read-online page per sector `/materials/flyers/<sector>/`. `--pages` rebuilds the web pages only.
- Publish: `publish.py` (netlify.toml) adds a download box with the right flyers to related pages
  (Legal Clinic, legal assistance, rights checklist, field guide, volunteer, partners, databases, compare,
  international standards) and to `/materials/`. Mapping in `PAGES`.
- Web pages carry both languages; CSS shows the one matching `<html lang>`, which the site switch sets.
- Chinese (zh-TW) flyers are not published here: they wait for Wallace's check.
- Update the figures in the text files when the counts move (rounded "12,000+" style).
