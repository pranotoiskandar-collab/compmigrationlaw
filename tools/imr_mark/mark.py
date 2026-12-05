"""Put the IMR mark on files people download from theimr.org.

The mark (chosen by IMR, 3 Dec 2026) is a round seal plus a faint watermark:

* PDF   every page gets the watermark (boat, "Institute for Migrant Rights",
        THEIMR.ORG, drawn diagonally at 6.5% ink) and a round seal in one
        corner. The seal's ring reads "INSTITUTE FOR MIGRANT RIGHTS ·
        THEIMR.ORG · SCAN TO CHECK" and its centre is a QR code that opens the
        file's check page (theimr.org/v/<ID>/). Both are drawn into the page's
        own content stream, not added as a layer, comment or form field, so a
        PDF reader cannot switch them off. The seal is also a link. The file's
        properties name IMR as author, with licence, citation and check page.
* JPG   the same watermark and seal are painted into the picture; EXIF names IMR.
* DOCX  a closing line with IMR, licence and check link; properties name IMR.
* BibTeX  "%" comment lines at the top (BibTeX ignores them).
* JSON  a "provenance" object, only when the file is a JSON object.
* CSV   the data is NOT changed, because a line added inside a CSV breaks the
        spreadsheets, scripts and site pages that read it. Instead each CSV gets
        a W3C CSVW description next to it (<file>.csv-metadata.json) naming IMR.
* ZIP   an IMR-README.txt inside, and the same text as the zip comment.

Every marked file is listed, with its SHA-256 fingerprint, on its check page and
in /v/register.json, so anyone can confirm that a copy is exactly what IMR
published, even if someone has removed the mark.

Library use: mark_file(path, file_id, title) marks one file in place.
Command line (for documents made outside the site build, e.g. the annual report):
    python3 tools/imr_mark/mark.py FILE.pdf [FILE2.pdf ...]
Running it twice on the same file does nothing the second time.
"""
import datetime
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CITATION = json.loads((ROOT / "tools" / "citation.json").read_text(encoding="utf-8"))

ORG = "Institute for Migrant Rights (IMR)"
SITE_URL = "https://theimr.org"
LICENSE = "CC BY 4.0"
LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"
DOI = CITATION["doi"]
VERSION = CITATION["collection_version"]
MARK_KEY = "/IMRMark"          # PDF info entry that says the file is already marked
SEAL_SIZE = 62                 # points (about 22 mm), big enough for phones to read the QR code


def check_url(file_id):
    return f"{SITE_URL}/v/{file_id}/"


def file_id_for(relative_path):
    """Short, stable ID for a published path, e.g. 'rights-checklist/pdf/ae-prt-en.pdf' -> '3F9A2C'."""
    return hashlib.sha1(("/" + str(relative_path).lstrip("/")).encode()).hexdigest()[:6].upper()


def notice(file_id, title=""):
    lines = [
        f"{title}" if title else "",
        f"Published by the {ORG}, {SITE_URL}",
        f"Licence: {LICENSE} ({LICENSE_URL}). Credit IMR when you reuse it.",
        f"Cite: Institute for Migrant Rights ({VERSION[:4]}). {CITATION['collection_title']} (version {VERSION}). https://doi.org/{DOI}",
        f"Check that this copy is genuine: {check_url(file_id)}" if file_id else "",
    ]
    return [line for line in lines if line]


# ---------------------------------------------------------------- QR code

def qr_matrix(text):
    import qrcode
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=1)
    qr.add_data(text)
    qr.make(fit=True)
    return qr.get_matrix()


# ---------------------------------------------------------------- PDF

# Where the seal goes, by published path: the first pattern that matches wins.
# Each entry lists one place per page; the last place repeats for later pages.
# A place is (corner, margin) with corner br/bl/tr/tl, or ("at", x, y) with the
# seal's top-left corner x and y points from the page's top-left, optionally
# followed by a size. Every current file was checked (check_places.py) so the
# seal sits on empty paper or a plain band, never on text, pictures or QR codes.
# New files get the bottom-right corner; run check_places.py when adding a new kind.
PLACES = [
    (r"^country-sheets/", [("tr", 8)]),
    (r"^rights-checklist/", [("tr", 10), ("br", 10)]),
    (r"^materials/files/imr-(annual-report|laporan-tahunan)", [("tr", 10)]),
    (r"^materials/files/imr-flyer", [("at", 438, 4, 56), ("tr", 8, 56)]),
    (r"^materials/files/imr-volunteer-brief", [("at", 386, 4, 56), ("tr", 8, 56)]),
    (r"^materials/files/imr-relawan", [("at", 384, 4, 56), ("at", 540, 4, 50), ("tr", 8, 56)]),
    (r"", [("br", 10)]),
]


def place_for(relative_path, page_index=0, width=595.0, height=842.0):
    """Return (x, y_bottom, size) of the seal in PDF points, origin bottom-left."""
    for pattern, places in PLACES:
        if re.search(pattern, str(relative_path)):
            spec = places[min(page_index, len(places) - 1)]
            break
    if spec[0] == "at":
        size = spec[3] if len(spec) > 3 else SEAL_SIZE
        return spec[1], height - spec[2] - size, size
    corner, margin = spec[0], spec[1]
    size = spec[2] if len(spec) > 2 else SEAL_SIZE
    x = margin if corner in ("bl", "tl") else width - margin - size
    y = margin if corner in ("bl", "br") else height - margin - size
    return x, y, size


def _qr_page(url):
    """A 100 x 100 pt page with only the QR code, sized for the seal's white centre."""
    from pypdf import PageObject
    from pypdf.generic import DecodedStreamObject, NameObject
    matrix = qr_matrix(url)
    n = len(matrix)
    side = 45.0                      # inside the seal's inner circle (r = 34.5)
    cell = side / n
    x0 = y0 = 50 - side / 2
    ops = ["q 0.18 0.129 0.086 rg"]  # ink #2E2116
    for r, row in enumerate(matrix):
        for c, on in enumerate(row):
            if on:
                ops.append(f"{x0 + c * cell:.3f} {y0 + (n - 1 - r) * cell:.3f} {cell + 0.02:.3f} {cell + 0.02:.3f} re")
    ops.append("f Q")
    page = PageObject.create_blank_page(width=100, height=100)
    stream = DecodedStreamObject()
    stream.set_data(" ".join(ops).encode())
    page[NameObject("/Contents")] = stream
    return page


def mark_pdf(path, file_id, title="", relative_path=""):
    from pypdf import PdfReader, PdfWriter, Transformation
    from pypdf.annotations import Link
    from pypdf.generic import NameObject, TextStringObject

    reader = PdfReader(str(path))
    if MARK_KEY in (reader.metadata or {}):
        return False
    template = PdfReader(str(HERE / "template.pdf"))
    watermark, seal = template.pages[0], template.pages[1]
    url = check_url(file_id)
    qr = _qr_page(url)
    writer = PdfWriter(clone_from=reader)
    for index, page in enumerate(writer.pages):
        box = page.mediabox
        left, bottom = float(box.left), float(box.bottom)
        width, height = float(box.width), float(box.height)
        # Watermark: scaled to the page, centred.
        ww, wh = float(watermark.mediabox.width), float(watermark.mediabox.height)
        k = min(width / ww, height / wh)
        page.merge_transformed_page(watermark, Transformation().scale(k).translate(
            left + (width - ww * k) / 2, bottom + (height - wh * k) / 2))
        # Seal and its QR code in the chosen corner.
        x, y, size = place_for(relative_path, index, width, height)
        x, y = left + x, bottom + y
        place = Transformation().scale(size / 100).translate(x, y)
        page.merge_transformed_page(seal, place)
        page.merge_transformed_page(qr, place)
        # One content stream per page, so the mark is part of the page's own drawing.
        page.compress_content_streams()
        writer.add_annotation(index, Link(rect=(x, y, x + size, y + size), url=url))

    info = dict(reader.metadata or {})
    info.update({
        "/Title": info.get("/Title") or title or Path(path).stem,
        "/Author": ORG,
        "/Subject": f"Published by the {ORG}, {SITE_URL}. Licence {LICENSE}. Check this copy: {url}",
        "/Keywords": f"Institute for Migrant Rights; IMR; theimr.org; {LICENSE}; doi:{DOI}; IMR file {file_id}",
        "/Copyright": f"{ORG}, {LICENSE}",
        MARK_KEY: f"{file_id} {VERSION}",
    })
    writer.add_metadata({k: TextStringObject(str(v)) for k, v in info.items()})
    # Same input -> same bytes, so a file's fingerprint stays the same from one build to the next.
    digest = hashlib.md5(Path(path).read_bytes()).digest()
    from pypdf.generic import ArrayObject, ByteStringObject
    writer._ID = ArrayObject([ByteStringObject(digest), ByteStringObject(digest)])
    out = io.BytesIO()
    writer.write(out)
    Path(path).write_bytes(out.getvalue())
    return True


# ---------------------------------------------------------------- JPG

def mark_jpg(path, file_id, title="", relative_path=""):
    from PIL import Image
    im = Image.open(path)
    exif = im.getexif()
    if str(exif.get(0x8298, "")).startswith(ORG):
        return False
    im = im.convert("RGBA")
    w, h = im.size
    wm = Image.open(HERE / "watermark.png").convert("RGBA")
    k = min(w / wm.width, h / wm.height)
    wm = wm.resize((max(1, int(wm.width * k)), max(1, int(wm.height * k))), Image.LANCZOS)
    # Tall phone images get the watermark repeated down the picture, one per screen.
    copies = max(1, round(h / wm.height))
    for i in range(copies):
        top = int((i + 0.5) * h / copies - wm.height / 2)
        im.alpha_composite(wm, ((w - wm.width) // 2, max(0, min(h - wm.height, top))))
    # Seal: at least a fifth of the width, so the QR code still reads after JPEG compression.
    px, py, pt = place_for(relative_path, 0, 595.0, 595.0 * h / w)
    k = w / 595.0
    size = max(int(w * 0.2), int(pt * k))
    seal = Image.open(HERE / "seal.png").convert("RGBA").resize((size, size), Image.LANCZOS)
    matrix = qr_matrix(check_url(file_id))
    n = len(matrix)
    qr = Image.new("RGBA", (n, n), (255, 255, 255, 255))
    for r, row in enumerate(matrix):
        for c, on in enumerate(row):
            if on:
                qr.putpixel((c, r), (46, 33, 22, 255))
    side = n * max(2, int(size * 0.46) // n)          # whole pixels per module keep the code sharp
    qr = qr.resize((side, side), Image.NEAREST)
    seal.alpha_composite(qr, ((size - side) // 2, (size - side) // 2))
    if str(relative_path).startswith("country-sheets/"):
        # Phone sheets: on the dark band at the foot, right of the QR codes and above the small print.
        x, y = w - size - int(w * 0.03), h - size - int(h * 0.025)
    else:
        x = max(0, min(w - size - int(4 * k), int(px * k)))
        y = max(int(4 * k), min(h - size, int(h - (py + pt) * k)))
    im.alpha_composite(seal, (x, y))
    exif[0x013B] = ORG                                   # Artist
    exif[0x8298] = f"{ORG}, {LICENSE}"                   # Copyright
    exif[0x010E] = f"{title or Path(path).stem}. {SITE_URL}. Check this copy: {check_url(file_id)}"  # ImageDescription
    im.convert("RGB").save(path, "JPEG", quality=88, optimize=True, exif=exif.tobytes())
    return True


# ---------------------------------------------------------------- DOCX

def _xml_escape(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def mark_docx(path, file_id, title="", relative_path=""):
    data = Path(path).read_bytes()
    zin = zipfile.ZipFile(io.BytesIO(data))
    document = zin.read("word/document.xml").decode("utf-8")
    if "theimr.org/v/" in document:
        return False
    text = " · ".join([ORG, "theimr.org", LICENSE, f"Check this copy: {check_url(file_id)}"])
    para = ('<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:sz w:val="16"/>'
            f'<w:color w:val="2E2116"/></w:rPr><w:t xml:space="preserve">{_xml_escape(text)}</w:t></w:r></w:p>')
    # Before the final section properties, i.e. at the very end of the text.
    idx = document.rfind("<w:sectPr")
    if idx == -1:
        idx = document.rfind("</w:body>")
    document = document[:idx] + para + document[idx:]
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            body = zin.read(item.filename)
            if item.filename == "word/document.xml":
                body = document.encode("utf-8")
            elif item.filename == "docProps/core.xml":
                core = body.decode("utf-8")
                core = re.sub(r"<dc:creator>.*?</dc:creator>|<dc:creator/>", f"<dc:creator>{_xml_escape(ORG)}</dc:creator>", core, flags=re.S)
                core = re.sub(r"<cp:lastModifiedBy>.*?</cp:lastModifiedBy>|<cp:lastModifiedBy/>", f"<cp:lastModifiedBy>{_xml_escape(ORG)}</cp:lastModifiedBy>", core, flags=re.S)
                if "<dc:creator>" not in core:
                    core = core.replace("</cp:coreProperties>", f"<dc:creator>{_xml_escape(ORG)}</dc:creator></cp:coreProperties>")
                if "<dc:description>" not in core:
                    core = core.replace("</cp:coreProperties>", f"<dc:description>{_xml_escape(text)}</dc:description></cp:coreProperties>")
                body = core.encode("utf-8")
            zout.writestr(item, body)
    Path(path).write_bytes(out.getvalue())
    return True


# ---------------------------------------------------------------- text and data formats

def mark_bib(path, file_id, title="", relative_path=""):
    text = Path(path).read_text(encoding="utf-8")
    if text.startswith("% Institute for Migrant Rights"):
        return False
    head = "".join(f"% {line}\n" for line in [f"Institute for Migrant Rights (IMR), {SITE_URL}"] + notice(file_id)[1:])
    Path(path).write_text(head + "\n" + text, encoding="utf-8")
    return True


def provenance(file_id, title=""):
    p = {
        "publisher": ORG,
        "url": SITE_URL,
        "license": LICENSE_URL,
        "cite": f"Institute for Migrant Rights ({VERSION[:4]}). {CITATION['collection_title']} (version {VERSION}). https://doi.org/{DOI}",
        "version": VERSION,
    }
    if title:
        p["title"] = title
    if file_id:
        p["check"] = check_url(file_id)
    return p


def mark_json(path, file_id, title="", relative_path=""):
    raw = Path(path).read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except ValueError:
        return False
    if not isinstance(data, dict) or "provenance" in data:
        return False   # a JSON list can't take an extra field without changing its shape
    data = {"provenance": provenance(file_id, title), **data}
    compact = "\n" not in raw.strip()
    Path(path).write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":") if compact else None,
                                     indent=None if compact else 1), encoding="utf-8")
    return True


def mark_csv(path, file_id, title="", relative_path=""):
    """Write the W3C CSVW description next to the CSV; the CSV itself is left exactly as it is."""
    side = Path(str(path) + "-metadata.json")
    if side.exists():
        return False
    meta = {
        "@context": "http://www.w3.org/ns/csvw",
        "url": Path(path).name,
        "dc:title": title or Path(path).stem,
        "dc:creator": ORG,
        "dc:publisher": {"schema:name": ORG, "schema:url": SITE_URL},
        "dc:license": {"@id": LICENSE_URL},
        "dc:bibliographicCitation": provenance(file_id)["cite"],
        "schema:version": VERSION,
        "rdfs:seeAlso": {"@id": check_url(file_id)} if file_id else {"@id": SITE_URL},
    }
    side.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return True


def mark_zip(path, file_id, title="", relative_path=""):
    data = Path(path).read_bytes()
    zin = zipfile.ZipFile(io.BytesIO(data))
    if "IMR-README.txt" in zin.namelist():
        return False
    readme = "\n".join(["Institute for Migrant Rights (IMR)", "=" * 34, ""] + notice(file_id, title) + [
        "", "The data files in this archive are unchanged so that spreadsheets and scripts can read them.", ""])
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        info = zipfile.ZipInfo("IMR-README.txt", date_time=(2026, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        zout.writestr(info, readme)
        for item in zin.infolist():
            zout.writestr(item, zin.read(item.filename))
        zout.comment = (f"{ORG} · {SITE_URL} · {LICENSE}" + (f" · {check_url(file_id)}" if file_id else "")).encode()[:65535]
    Path(path).write_bytes(out.getvalue())
    return True


MARKERS = {".pdf": mark_pdf, ".jpg": mark_jpg, ".jpeg": mark_jpg, ".docx": mark_docx, ".bib": mark_bib,
           ".json": mark_json, ".csv": mark_csv, ".zip": mark_zip}


def mark_file(path, file_id="", title="", relative_path=""):
    marker = MARKERS.get(Path(path).suffix.lower())
    if not marker:
        return False
    file_id = file_id or file_id_for(relative_path or Path(path).name)
    return marker(path, file_id, title, relative_path or Path(path).name)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        p = Path(arg)
        rel = p.name
        try:
            rel = p.resolve().relative_to(ROOT / "site")
        except ValueError:
            pass
        changed = mark_file(p, relative_path=str(rel))
        print(f"{'marked' if changed else 'already marked or not markable'}: {p}  (check page {check_url(file_id_for(rel))})")
