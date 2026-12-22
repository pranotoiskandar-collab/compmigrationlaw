"""Build the 21 December 2026 Africa batch: full NATLEX country lists for 25 African countries.

Usage: python3 -I build/africa-crawl/build_2026_12_21.py

Pranoto asked on 21 December 2026 for 25 more Africa crawl rounds. Each round read every NATLEX record
(all subjects, not only migrant workers) for one country, in Pranoto's Chrome (macOS). Earlier rounds only
read NATLEX subject 17 (migrant workers) and the farm and domestic work subjects for these countries, so
labour codes, nationality laws, trafficking laws and placement rules were missing for many of them.
Countries, chosen because the site had the fewest laws for them:
  Zimbabwe, Equatorial Guinea, Guinea-Bissau, São Tomé and Príncipe, South Sudan, the Gambia, Comoros,
  Cabo Verde, Central African Republic, Burundi, Eritrea, Somalia, Niger, Chad, Togo, Liberia,
  Sierra Leone, Guinea, Lesotho, Mali, Benin, Senegal, DR Congo, Malawi and Mozambique
  (about 5,400 records). Titles were screened by keyword and then by hand; records already on the site
  (same NATLEX number or same title) were left out. 93 kept (raw-2026-12-21/natlex.tsv).
How the NATLEX list was paged: open results?p2_country_filter=ISO3, click "Reset Pagination" if NATLEX shows
"Invalid set of rows", then click the Previous and Next links of the records region until the ends.
Gaps: a few Mali pages (about 20 records) did not load; Eritrea, Liberia and Lesotho gave nothing new.
These are NATLEX records (UN-hosted copies or summaries, not the official gazette), status Unverified.

Output:
  data/africa/incoming/court-decisions-2026-12-21.csv (empty: this batch has no decisions)
  data/africa/incoming/laws-2026-12-21.csv
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_2026_12_04 as b  # noqa: E402
import build_2026_12_20 as a  # noqa: E402  (same readers and dedup; only the folders differ)

a.RAW = a.ROOT / "data/africa/incoming/raw-2026-12-21"
a.OUT_DEC = b.OUT_DEC = a.ROOT / "data/africa/incoming/court-decisions-2026-12-21.csv"
a.OUT_LAW = a.ROOT / "data/africa/incoming/laws-2026-12-21.csv"
a.TODAY = "2026-12-21"

if __name__ == "__main__":
    a.decisions()
    a.laws()
