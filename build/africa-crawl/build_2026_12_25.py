"""Build the 25 December 2026 Africa batch: rulings and laws for the African countries the site covers least.

Usage: python3 -I build/africa-crawl/build_2026_12_25.py

Pranoto asked on 25 December 2026 for more crawls of "Africa's thinnest" countries. Counts on main that day
showed the fewest laws and decisions for Equatorial Guinea, São Tomé and Príncipe, South Sudan, Eritrea, the
Gambia, Guinea-Bissau, Libya, Comoros, the Central African Republic, Liberia, Somalia, Chad, Sierra Leone,
Burundi, Cabo Verde, Togo, Djibouti, Algeria, Congo and others; most of them had no court decision at all.

Round A (raw-2026-12-25/alii.tsv): rulings of regional courts and bodies on AfricanLII (ECOWAS Court, East
African Court of Justice, African Committee of Experts on the Rights and Welfare of the Child, African
Commission, African Court, SADC Tribunal), searched court by court with 32 migration terms (two result pages
each), in Pranoto's Chrome. 221 hits were not yet on the site; each was checked by hand against the search
snippets (most judgments are scanned PDFs) and kept only when it is about migrants, expulsion, exile, free
movement, foreigners' rights, nationality, trafficking or slavery. 13 kept.

Round B (raw-2026-12-25/natlex.tsv): full NATLEX lists (all subjects) for thin countries whose full list had
not been read before, paged as in build_2026_12_21.py. Titles screened by keyword, then by hand.

These are AfricanLII copies and NATLEX records, not the official texts; status Unverified.

Output:
  data/africa/incoming/court-decisions-2026-12-25.csv
  data/africa/incoming/laws-2026-12-25.csv
"""

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_2026_12_04 as b  # noqa: E402
import build_2026_12_20 as a  # noqa: E402  (same readers and dedup; only the folders differ)

a.RAW = a.ROOT / "data/africa/incoming/raw-2026-12-25"
a.OUT_DEC = b.OUT_DEC = a.ROOT / "data/africa/incoming/court-decisions-2026-12-25.csv"
a.OUT_LAW = a.ROOT / "data/africa/incoming/laws-2026-12-25.csv"
a.TODAY = "2026-12-25"


def fix_regional():
    """AfricanLII files some regional rulings under /akn/aa/ instead of /akn/aa-au/.

    build_2026_12_20.decisions() treats only aa-au paths as regional, so set the regional fields here.
    """
    rows = list(csv.DictReader(open(a.OUT_DEC, encoding="utf-8")))
    for r in rows:
        if "/akn/aa/judgment/" in r["sources"]:
            r.update(tier="regional", level="regional", branch="constitutional",
                     source_tier=a.REGIONAL_PORTAL[2], official_link="")
    with open(a.OUT_DEC, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, b.DEC_COLS); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    a.decisions()
    fix_regional()
    a.laws()
