# IMR mark on downloads

Every file people download from theimr.org carries the IMR mark (chosen 3 Dec 2026:
round seal + faint watermark). It is added in the Netlify build by `run.py`, after
every step that makes files, so new files are marked without anyone remembering to.

| Kind | Mark | Data changed? |
|---|---|---|
| PDF | watermark on every page + round seal with a QR code to `theimr.org/v/<ID>/`, drawn into the page itself; seal is a link; properties name IMR | page drawing only |
| JPG sheets | same watermark and seal painted in; EXIF names IMR | picture only |
| DOCX | closing line with IMR, licence, check link; properties name IMR | one line added |
| BibTeX | `%` comment lines at the top | no (BibTeX ignores them) |
| JSON object | `"provenance": {...}` first key | one key added |
| CSV | **unchanged**; W3C CSVW description `<file>.csv-metadata.json` next to it | no |
| ZIP | `IMR-README.txt` inside + zip comment | no |

`/v/` lists every file and checks a copy in the browser; `/v/register.json` has the
SHA-256 fingerprint of each published file. A visible mark can be cut out; the
fingerprint still shows whether a copy is exactly what IMR published.

Files:

* `mark.py` marks one file (library and command line: `python3 tools/imr_mark/mark.py FILE.pdf`).
  `PLACES` says where the seal goes in each kind of PDF.
* `run.py` the build step: marks `site/`, writes `/v/`.
* `check_places.py` (local, needs `pdftoppm`) checks that the seal lands on empty paper
  in every PDF. Run it when a new kind of PDF is added and add a place to `PLACES` if needed.
* `make_template.js` draws `template.pdf`, `seal.png`, `watermark.png` from the site fonts
  (run locally with Playwright only when the design changes).
* `tools/checks/download_marks.py` (CI) fails if any download is unmarked.

Packages: `requirements.txt` at the repository root (Netlify installs it).
Documents made outside the site (annual report, outreach PDFs) can be marked with
`mark.py` before they are sent; the build skips files that are already marked.
