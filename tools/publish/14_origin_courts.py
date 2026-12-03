"""Recount "Courts at home" on the Countries of Origin page (section XII) from the published decisions.

The page says how many decisions national courts of the origin states have given, with one card per
country. build/origin-courts/origin_courts.py writes it from court-decisions/cd-data.js; running it on
every publish keeps those numbers in step with each data update. Idempotent.
"""
import subprocess
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import ROOT, SITE  # noqa: E402

if (SITE / "countries-of-origin" / "index.html").exists():
    subprocess.run([sys.executable, str(ROOT / "build" / "origin-courts" / "origin_courts.py"), str(SITE)], check=True)
