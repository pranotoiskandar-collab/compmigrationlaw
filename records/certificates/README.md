# IMR certificates (internships and other programmes)

Each row of `certificates.csv` is one certificate IMR has given. The site build
(`tools/certificates/publish.py`) turns every **signed** row into a check page at
`https://theimr.org/v/<id>/`, which the QR code on the printed certificate opens.

## Columns

| column | what to write |
|---|---|
| id | the certificate ID printed under the QR code, e.g. `C1-001-7K4Q` (cohort, number, 4 random letters/digits so IDs cannot be guessed) |
| status | `valid`, `withdrawn` (the page then says so) or `demo` (sample only) |
| name | the holder's full name, exactly as on the certificate |
| study | faculty and university, as on the certificate (may be empty) |
| programme | `internship` (others can be added in `tools/certificates/common.py`) |
| cohort | cohort number, e.g. `1` |
| start, end, issued | dates as YYYY-MM-DD |
| track / track_id | the track in English / Indonesian |
| work / work_id | what the holder did, one sentence, English / Indonesian |
| hours | total hours, a number |
| skills / skills_id | skills separated by `;`, English / Indonesian |
| number | IMR's letter number, e.g. `001/IMR/MAG/IV/2027` |
| place | where it was signed, e.g. `Cianjur` |
| withdrawn_on | date, only when status is `withdrawn` |
| note | internal note, never shown |
| grade | the supervisor's overall assessment: `satisfactory`, `good`, `very good` or `excellent` (from the evaluation form) |
| supervisor | who supervised the work, as "Name (Role)"; shown on the check page |
| work_links | links to the items the holder gathered or checked, separated by `;` (only items that credit them, with their consent) |
| cosigner | optional partner-faculty co-signer, as "Name; Role; Institution" (only when that faculty has agreed) |
| honour | optional special recognition: empty, `distinction` (With Distinction / Dengan Pujian, needs grade `excellent`) or `outstanding` (Outstanding Contributor / Kontributor Terbaik, chosen by the supervisors, at most one or two per cohort) |

Only put a person here once they have agreed that the check page may show what
their certificate says. The page is hidden from search engines and not listed.

## Signing (Open Badges 3.0)

Each certificate is also a signed digital badge. After adding rows, run on your own machine:

    python3 tools/certificates/issue.py --key /path/to/PRIVATE-imr-badge-signing-key.pem

This writes `issued/<id>.json` and `issued/<id>.jwt`. Commit those files. The private
key never goes into this repository; its public half is `issuer-public-key.jwk.json`.
Rows without a signed file get no check page.

`pdf/<id>.pdf` (optional): the printed certificate, offered for download on the check page.
