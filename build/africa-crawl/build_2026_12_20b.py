"""Build the second part of the 20 December 2026 Africa batch: East and West African countries of origin.

Usage: python3 -I build/africa-crawl/build_2026_12_20b.py

Follow-up to build_2026_12_20.py (Sudan and North Africa). Pranoto asked for "other major sending african
countries"; this round covers Ethiopia, Kenya, Uganda, Nigeria and Ghana, run in Pranoto's Chrome (macOS):
  NATLEX       every record for ETH (172), UGA (158), KEN (430), NGA (246) and GHA (129), all subjects;
               migration, emigration, recruitment, trafficking, nationality and agreement titles screened by
               hand against the site; 6 not yet on the site kept (raw-2026-12-20b/natlex.tsv).
  Kenya Law    legislation search (Act, Legal Notice, Bill, Gazette Notice) for 8 emigration terms; 2 Acts kept
               and read for the parts quoted in the note (raw-2026-12-20b/alii_laws.tsv).
  Judgments    Kenya Law, ULII and GhaLII searches for recruitment for jobs abroad and Gulf countries: almost
               every relevant Kenyan, Ugandan and Ghanaian ruling was already on the site. The one Ghana
               Supreme Court ruling read (Ayensu v Boadi, worker sent to Liberia) is already there as
               c-l-gh-ayensu-2025, so the build skips it (raw-2026-12-20b/alii.tsv).
Not reachable on 20 December: the Uganda labour ministry (mglsd.go.ug did not load), Ghana's labour ministry
(melr.gov.gh, expired certificate), Nigeria's labour ministry (labour.gov.ng, 503) and Kenya's National
Employment Authority (nea.go.ke). Their labour migration policies and bilateral agreements with Gulf states
were not found as official texts.

Output:
  data/africa/incoming/court-decisions-2026-12-20b.csv
  data/africa/incoming/laws-2026-12-20b.csv
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_2026_12_04 as b  # noqa: E402
import build_2026_12_20 as a  # noqa: E402  (same readers and dedup; only the folders differ)

a.RAW = a.ROOT / "data/africa/incoming/raw-2026-12-20b"
a.OUT_DEC = b.OUT_DEC = a.ROOT / "data/africa/incoming/court-decisions-2026-12-20b.csv"
a.OUT_LAW = a.ROOT / "data/africa/incoming/laws-2026-12-20b.csv"

if __name__ == "__main__":
    a.decisions()
    a.laws()
