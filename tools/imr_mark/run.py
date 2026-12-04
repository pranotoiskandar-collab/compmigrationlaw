"""Publish step: put the IMR mark on every downloadable file and write the check pages.

Runs in the Netlify build (netlify.toml) after every step that makes files and
before the site search index. It changes only the published copy in site/.

    python3 tools/imr_mark/run.py            mark site/ and write /v/
    python3 tools/imr_mark/run.py --list     only print what would be marked

What counts as a download (everything else, e.g. page images, fonts and the
JSON the pages read themselves, is left alone):
  * PDF and DOCX anywhere in site/
  * JPG sheets in country-sheets/ (not the small -thumb previews)
  * data files in site/<database>/data/ (CSV, JSON, BibTeX)
  * the open-data API in site/api/ (dataset JSON and per-country ZIP)

Check pages: /v/<ID>/ for each file people open or print (documents, images,
data files), plus /v/ with a checker for any copy and /v/register.json with
the SHA-256 fingerprint of every marked file.
"""
import datetime
import hashlib
import html as H
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SITE = ROOT / "site"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tools" / "publish"))
import mark  # noqa: E402

SKIP_PARTS = {"assets", "images", "v", "pagefind", "node_modules"}


def downloads():
    for path in sorted(SITE.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(SITE)
        parts = rel.parts
        ext = path.suffix.lower()
        if parts[0] in SKIP_PARTS or path.name.endswith("-metadata.json"):
            continue
        if ext in (".pdf", ".docx"):
            yield path, rel, True
        elif ext in (".jpg", ".jpeg") and parts[0] == "country-sheets" and not path.stem.endswith("-thumb"):
            yield path, rel, True
        elif "data" in parts[:-1] and ext in (".csv", ".json", ".bib") and parts[0] != "api":
            yield path, rel, True
        elif parts[0] == "api" and ext in (".json", ".zip"):
            # Index files list what exists; they are marked too but get no page of their own.
            yield path, rel, False


def pdf_title(path):
    try:
        from pypdf import PdfReader
        meta = PdfReader(str(path)).metadata or {}
        return str(meta.get("/Title") or ""), str(meta.get(mark.MARK_KEY) or "").split(" ")[0]
    except Exception:
        return "", ""


def nice_title(path, rel):
    if path.suffix.lower() in (".jpg", ".jpeg") and path.with_suffix(".pdf").exists():
        t = nice_title(path.with_suffix(".pdf"), rel)
        return f"{t} (phone image)"
    if path.suffix.lower() == ".pdf":
        t, _ = pdf_title(path)
        if t and t.lower() not in ("untitled", "document"):
            t = re.sub(r"\s*·\s*IMR$", "", t)
            return t
    words = re.sub(r"[-_]+", " ", path.stem).strip()
    section = rel.parts[0].replace("-", " ")
    return f"{words} ({section})"


KIND = {".pdf": "PDF document", ".docx": "Word document", ".jpg": "Image", ".jpeg": "Image", ".csv": "Data (CSV)",
        ".json": "Data (JSON)", ".bib": "References (BibTeX)", ".zip": "ZIP archive"}


def size_text(n):
    return f"{n / 1048576:.1f} MB" if n >= 1048576 else f"{max(1, round(n / 1024))} KB"


CHECKER_JS = """
<script>
(function () {
  var box = document.getElementById('imr-check'); if (!box) return;
  var input = box.querySelector('input'), out = box.querySelector('.imr-check-out');
  var want = box.getAttribute('data-sha256');
  function hex(buf) { return Array.prototype.map.call(new Uint8Array(buf), function (b) { return ('0' + b.toString(16)).slice(-2); }).join(''); }
  function say(ok, html) { out.className = 'imr-check-out ' + (ok ? 'ok' : 'no'); out.innerHTML = html; }
  input.addEventListener('change', function () {
    var f = input.files && input.files[0]; if (!f) return;
    if (!(window.crypto && crypto.subtle)) { say(false, 'This browser cannot check files. Try another browser.'); return; }
    f.arrayBuffer().then(function (b) { return crypto.subtle.digest('SHA-256', b); }).then(function (d) {
      var h = hex(d);
      if (want) {
        if (h === want) say(true, '<strong>Genuine.</strong> This copy is exactly the file IMR publishes.');
        else say(false, '<strong>Not the same file.</strong> This copy is different from the one IMR publishes now. It may be an older edition, or it may have been changed. Download the current file above.');
        return;
      }
      fetch('/v/register.json').then(function (r) { return r.json(); }).then(function (reg) {
        var hit = (reg.files || []).filter(function (x) { return x.sha256 === h; })[0];
        if (hit) say(true, '<strong>Genuine.</strong> This copy is exactly the IMR file <a href="' + hit.url + '">' + hit.title.replace(/</g, '&lt;') + '</a>.');
        else say(false, '<strong>Not found.</strong> This copy does not match any file IMR publishes now. It may be an older edition, or it may have been changed.');
      });
    });
  });
})();
</script>"""

CSS = """<style>
.imr-v-head{display:flex;gap:18px;align-items:center;margin-bottom:8px}
.imr-v-head img{width:72px;height:72px;flex:none}
.imr-v-table{border-collapse:collapse;width:100%;margin:18px 0;font-family:Figtree,system-ui,sans-serif;font-size:15px}
.imr-v-table th,.imr-v-table td{text-align:left;padding:8px 10px;border-top:1px solid #E2D6C2;vertical-align:top}
.imr-v-table th{width:11em;font-weight:600}
.imr-v-table code{font-size:12.5px;word-break:break-all}
#imr-check{border:1px solid #2E2116;border-radius:10px;padding:16px 18px;margin:22px 0;background:#FBF7F0}
#imr-check label{font-weight:600;display:block;margin-bottom:8px}
.imr-check-out{margin-top:10px}.imr-check-out.ok{color:#1E6B4A}.imr-check-out.no{color:#8F4422}
.imr-v-list{columns:2 320px;padding-left:1.2em;font-size:15px}
</style>"""


def seal_img():
    return ('<span style="position:relative;display:block;width:72px;height:72px;flex:none">'
            '<img src="/v/seal.png" alt="IMR seal" width="72" height="72">'
            '<img src="/favicon.svg" alt="IMR boat emblem" width="34" height="34" style="position:absolute;left:19px;top:19px;border-radius:8px"></span>')


def checker(sha=""):
    attr = f' data-sha256="{sha}"' if sha else ""
    return (f'<div id="imr-check"{attr}><label for="imr-check-file">Check a copy you have</label>'
            '<input type="file" id="imr-check-file">'
            '<p class="imr-check-out" style="margin:10px 0 0">Choose the file on your phone or computer. '
            'It is checked inside your browser and is not uploaded.</p></div>')


def write_pages(entries, today):
    from pagekit import make_page
    (SITE / "v").mkdir(exist_ok=True)
    (SITE / "v" / "seal.png").write_bytes((HERE / "seal.png").read_bytes())
    for e in entries:
        if not e["page"]:
            continue
        # File names, titles, numbers and the citation stay as published (data-noi18n);
        # the labels and sentences have Indonesian in tools/publish/id-extra.json.
        rows = [("File", f'<a href="{H.escape(e["url"])}" data-noi18n>{H.escape(e["name"])}</a>'),
                ("Type", f'<span>{KIND.get(e["ext"], "File")}</span> <span data-noi18n>({size_text(e["bytes"])})</span>'),
                ("Published by", '<span data-noi18n>Institute for Migrant Rights (IMR)</span>'),
                ("Licence", f'<a href="{mark.LICENSE_URL}" data-noi18n>{mark.LICENSE}</a> <span>You may share and adapt it if you credit IMR.</span>'),
                ("Cite", f'<span data-noi18n>{H.escape(mark.provenance("")["cite"])}</span>'),
                ("Fingerprint taken", f'<span data-noi18n>{today}</span> <span>A new edition gets a new fingerprint.</span>'),
                ("Fingerprint (SHA-256)", f'<code data-noi18n>{e["sha256"]}</code>')]
        body = (CSS + f'<div class="imr-v-head">{seal_img()}<div><p style="margin:0"><span>IMR file</span> <span data-noi18n>{e["id"]}</span></p>'
                f'<h1 style="margin:4px 0 0" data-noi18n>{H.escape(e["title"])}</h1></div></div>'
                '<p>This file is published by the Institute for Migrant Rights (IMR). Its seal and QR code lead here, '
                'so you can see where it comes from and get the current version.</p>'
                '<table class="imr-v-table">' + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</table>"
                + checker(e["sha256"]) +
                '<p><a href="/v/">All IMR files and how the mark works</a></p>' + CHECKER_JS)
        make_page(f"v/{e['id']}", mark.check_url(e["id"]), f"IMR file {e['id']}: {e['title']}",
                  f"Check that a copy of \"{e['title']}\" is the genuine file published by the Institute for Migrant Rights.",
                  body, extra_head='<meta name="robots" content="noindex">\n')
    listed = [e for e in entries if e["page"]]
    groups = {}
    for e in listed:
        groups.setdefault(e["url"].split("/")[1], []).append(e)
    items = "".join(
        f'<h3 data-noi18n>{H.escape(section.replace("-", " ").capitalize())}</h3><ul class="imr-v-list">'
        + "".join(f'<li data-noi18n><a href="/v/{e["id"]}/">{H.escape(e["title"])}</a> <small>({e["id"]})</small></li>'
                  for e in sorted(group, key=lambda x: x["title"].lower())) + "</ul>"
        for section, group in sorted(groups.items()))
    body = (CSS + f'<div class="imr-v-head">{seal_img()}<h1 style="margin:0">Check an IMR file</h1></div>'
            '<p>Every file you download from theimr.org carries the IMR mark: a round seal and a faint watermark '
            'on documents and images, and a note naming IMR, the licence and how to cite it on data files. '
            'The QR code in the seal opens the file\'s own check page.</p>'
            '<p>A mark can be copied or cut out, so we also publish the fingerprint (SHA-256) of every file. '
            'If your copy has the same fingerprint, it is exactly the file IMR published.</p>'
            + checker() +
            '<h2>Data files</h2><p>Spreadsheets and data files (CSV) are not changed, so that programs can still read them. '
            'Each one has a description file next to it, in a W3C standard format, that names IMR, the licence and the citation. '
            'ZIP downloads include a read-me file from IMR.</p>'
            '<p><span>All fingerprints in one file</span>: <a href="/v/register.json" data-noi18n>register.json</a></p>'
            f'<h2><span>Files</span> <span data-noi18n>({len(listed)})</span></h2>{items}' + CHECKER_JS)
    make_page("v", f"{mark.SITE_URL}/v/", "Check an IMR file",
              "Check that a file is genuine: every download from theimr.org carries the IMR seal, and its fingerprint is published here.", body)
    register = {"provenance": mark.provenance(""), "generated": today,
                "files": [{"id": e["id"], "title": e["title"], "url": e["url"], "sha256": e["sha256"], "bytes": e["bytes"]}
                          for e in entries]}
    (SITE / "v" / "register.json").write_text(json.dumps(register, ensure_ascii=False, indent=0), encoding="utf-8")


TAG = '<script src="/assets/imr-download-mark.js" defer></script>'


def add_download_script():
    """Mark tables that pages build in the browser (download-mark.js) on every page."""
    (SITE / "assets" / "imr-download-mark.js").write_text((HERE / "download-mark.js").read_text(encoding="utf-8"), encoding="utf-8")
    n = 0
    for page in SITE.rglob("*.html"):
        rel = page.relative_to(SITE).parts
        if rel[0] in ("press", "pagefind") or rel[0].startswith("google"):
            continue
        html = page.read_text(encoding="utf-8", errors="surrogateescape")
        if "imr-download-mark.js" in html or "</head>" not in html:
            continue
        page.write_text(html.replace("</head>", TAG + "\n</head>", 1), encoding="utf-8", errors="surrogateescape")
        n += 1
    return n


def main():
    only_list = "--list" in sys.argv
    today = datetime.date.today().isoformat()
    entries, seen, counts = [], {}, {}
    for path, rel, page in downloads():
        ext = path.suffix.lower()
        fid = mark.file_id_for(rel)
        if ext == ".pdf":
            _, existing = pdf_title(path)
            fid = existing or fid      # a PDF marked before it reached the site keeps its own ID
        if fid in seen and seen[fid] != rel:
            sys.exit(f"IMR mark: two files share the ID {fid}: {seen[fid]} and {rel}")
        seen[fid] = rel
        title = nice_title(path, rel)
        if only_list:
            print(f"{fid}  {rel}")
            continue
        mark.mark_file(path, fid, title, str(rel))
        data = path.read_bytes()
        entries.append({"id": fid, "title": title, "name": path.name, "url": "/" + str(rel), "ext": ext,
                        "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), "page": page})
        counts[ext] = counts.get(ext, 0) + 1
    if only_list:
        return
    write_pages(entries, today)
    pages = add_download_script()
    summary = ", ".join(f"{n} {ext[1:].upper()}" for ext, n in sorted(counts.items()))
    print(f"IMR mark: {len(entries)} downloads marked ({summary}); check pages at /v/; browser downloads marked on {pages} pages")


if __name__ == "__main__":
    main()
