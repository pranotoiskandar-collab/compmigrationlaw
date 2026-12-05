"""Every download in the built site carries the IMR mark (see tools/imr_mark/).

    python3 tools/checks/download_marks.py --site site

Fails if a PDF has no IMR seal, a JPG sheet has no IMR EXIF, a CSV has no
.csv-metadata.json description, or /v/register.json is missing a file.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools" / "imr_mark"))
import mark  # noqa: E402
import run  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--site", default="site")
site = Path(ap.parse_args().site).resolve()
run.SITE = site
problems = []
register = site / "v" / "register.json"
listed = {f["url"] for f in json.loads(register.read_text(encoding="utf-8"))["files"]} if register.exists() else set()
if not register.exists():
    problems.append("v/register.json is missing")
for path, rel, _ in run.downloads():
    ext = path.suffix.lower()
    if "/" + str(rel) not in listed:
        problems.append(f"{rel}: not in v/register.json")
    if ext == ".pdf":
        from pypdf import PdfReader
        if mark.MARK_KEY not in (PdfReader(str(path)).metadata or {}):
            problems.append(f"{rel}: PDF without the IMR seal")
    elif ext in (".jpg", ".jpeg"):
        from PIL import Image
        if not str(Image.open(path).getexif().get(0x8298, "")).startswith(mark.ORG):
            problems.append(f"{rel}: image without the IMR mark")
    elif ext == ".csv" and not Path(str(path) + "-metadata.json").exists():
        problems.append(f"{rel}: CSV without its IMR description file")
for p in problems[:50]:
    print("MISSING MARK:", p)
print(f"IMR download marks: {len(problems)} problem(s)")
sys.exit(1 if problems else 0)
