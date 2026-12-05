"""Check that the IMR seal lands on empty paper in every PDF (run locally, needs pdftoppm and Pillow).

    python3 tools/imr_mark/check_places.py [site]

Renders each page of each unmarked PDF in site/ and looks at the patch where the
seal would go. A plain patch (empty paper or a solid colour band) is fine; a busy
one (text, a picture, a QR code) is listed so you can add a better place to
PLACES in mark.py. Exit code 1 if any page is busy.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageStat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mark  # noqa: E402
from pypdf import PdfReader  # noqa: E402

DPI = 72
site = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent.parent / "site"
busy = 0
for pdf in sorted(site.rglob("*.pdf")):
    rel = pdf.relative_to(site)
    reader = PdfReader(str(pdf))
    if mark.MARK_KEY in (reader.metadata or {}):
        continue
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", str(DPI), "-png", str(pdf), f"{tmp}/p"], check=True)
        pages = sorted(Path(tmp).glob("p-*.png"))
        for i, png in enumerate(pages):
            box = reader.pages[i].mediabox
            w, h = float(box.width), float(box.height)
            x, y, size = mark.place_for(rel, i, w, h)
            im = Image.open(png).convert("L")
            k = im.width / w
            patch = im.crop((int(x * k), int((h - y - size) * k), int((x + size) * k), int((h - y) * k)))
            spread = ImageStat.Stat(patch).stddev[0]
            if spread > 6:
                busy += 1
                print(f"BUSY  {rel} page {i + 1}: seal at x={x:.0f} y={y:.0f} covers content (spread {spread:.0f})")
print(f"{busy} busy page(s)")
sys.exit(1 if busy else 0)
