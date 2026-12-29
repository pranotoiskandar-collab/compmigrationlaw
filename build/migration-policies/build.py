"""Build the migration policies database and its page.

Policies, strategies, action plans, regional frameworks and memoranda between
governments are kept apart from the law databases: they are context, not law,
and they are never added to the counts of laws or court decisions.

    python3 build/migration-policies/build.py

writes
    data/migration-policies/policies.csv   (from rows_*.py in this folder)
    site/migration-policies/index.html     (page shell copied from site/laws/)

The page also lists, without copying them, the rows that the law files already
mark as type "policy" or "agreement", so readers find them in one place.
"""
import csv
import glob
import html
import importlib.util
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
OUT_CSV = ROOT / "data" / "migration-policies" / "policies.csv"
OUT_PAGE = ROOT / "site" / "migration-policies" / "index.html"
TEMPLATE = ROOT / "site" / "laws" / "index.html"

COLUMNS = ["id", "s", "region", "title", "title_original", "issuer", "kind", "period", "year",
           "adopted_by", "legal_force", "status", "topics", "url", "link", "found_via",
           "summary", "note", "verification", "last_checked", "checked_by"]

REGIONS = [("international", "Regional bodies", "Badan kawasan"),
           ("africa", "Africa", "Afrika"),
           ("mideast", "Middle East and North Africa", "Timur Tengah dan Afrika Utara"),
           ("gcc", "Gulf States", "Negara-negara Teluk"),
           ("south-asia", "South Asia", "Asia Selatan"),
           ("southeast-asia", "Southeast Asia", "Asia Tenggara"),
           ("east-asia", "East Asia", "Asia Timur"),
           ("central-asia", "Central Asia", "Asia Tengah"),
           ("pacific", "Pacific", "Pasifik"),
           ("americas", "Americas", "Amerika")]

KINDS = {"policy": "Policy", "strategy": "Strategy", "action-plan": "Action plan", "roadmap": "Roadmap",
         "programme": "Programme", "mechanism": "Referral mechanism", "response-plan": "Response plan",
         "regional-framework": "Regional framework", "mou": "Memorandum between governments"}
STATUS = {"current": "Current", "ended": "Period ended", "superseded": "Replaced", "draft": "Draft",
          "unknown": "Not known"}
LINKS = {"official": "official site", "io": "copy held by an international organisation",
         "secondary": "secondary copy"}

with open(ROOT / "tools" / "publish" / "countries.json", encoding="utf-8") as fh:
    _c = __import__("json").load(fh)
COUNTRY = {c["iso2"]: c["en"] for c in _c}
COUNTRY.update({"XR": "Regional body"})


def slug(text, n=60):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:n].rstrip("-")


def legal_force(kind, adopted_by):
    a = adopted_by.lower()
    if kind == "mou":
        return "Arrangement between governments; legal force depends on its terms"
    if "decree" in a or "regulation" in a:
        return "Policy adopted by a legal act; binds state bodies, creates no rights by itself"
    return "Not binding (policy)"


def load_rows():
    rows = []
    for path in sorted(HERE.glob("rows_*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        day = re.search(r"(\d{4})_(\d{2})_(\d{2})", path.stem).groups()
        checked = "-".join(day)
        for t in mod.ROWS:
            (s, region, title, orig, issuer, kind, period, year, adopted_by, status, topics,
             url, link, found_via, summary, note) = t
            if s.startswith("X"):
                s, region = "XR", "international"
            rows.append({
                "id": f"pol-{s.lower()}-{year or 'nd'}-{slug(title)}", "s": s, "region": region,
                "title": title, "title_original": orig, "issuer": issuer, "kind": kind,
                "period": period, "year": year, "adopted_by": adopted_by,
                "legal_force": legal_force(kind, adopted_by), "status": status, "topics": topics,
                "url": url, "link": link, "found_via": found_via, "summary": summary, "note": note,
                "verification": "Unverified", "last_checked": checked, "checked_by": ""})
    apply_checks(rows)
    return rows


def apply_checks(rows):
    """Mark the rows a named person has checked (checks.py) and add what they found."""
    spec = importlib.util.spec_from_file_location("checks", HERE / "checks.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    by_id = {r["id"]: r for r in rows}
    for rid, c in mod.CHECKS.items():
        r = by_id[rid]  # a KeyError here means an id in checks.py is wrong
        r["verification"] = "Checked by a person"
        r["checked_by"] = c["by"]
        r["last_checked"] = c["date"]
        if c.get("year"):
            r["year"] = c["year"]
        if c.get("url"):
            r["url"], r["link"] = c["url"], c.get("link", r["link"])
        if c.get("note"):
            r["note"] = (r["note"] + " " if r["note"] else "") + "Person's check: " + c["note"]


def existing_policy_rows():
    """Policy-type rows already in published law files (listed on the page, not copied)."""
    out = []
    files = [("migration-law/national-laws.csv", "/migration-law/"),
             ("countries-of-origin/laws-policies.csv", "/countries-of-origin/"),
             ("gcc/domestic-laws.csv", "/gcc/")]
    seen = set()
    for rel, page in files:
        with open(ROOT / "data" / rel, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if r.get("type", "").lower() not in ("policy",):
                    continue
                key = (r["s"], r["title"].strip().lower())
                if key in seen:
                    continue
                seen.add(key)
                out.append({"s": r["s"], "title": r["title"], "year": r.get("year", ""),
                            "url": r.get("url", ""), "file": rel, "page": page})
    return sorted(out, key=lambda r: (COUNTRY.get(r["s"], r["s"]), r["title"]))


def script_lang(text):
    """lang (and dir) for a title in the original language, guessed from its script."""
    for lo, hi, code in ((0x0600, 0x06FF, "ar"), (0x0E00, 0x0E7F, "th"), (0xAC00, 0xD7AF, "ko"),
                         (0x3040, 0x30FF, "ja"), (0x4E00, 0x9FFF, "zh")):
        if any(lo <= ord(ch) <= hi for ch in text):
            if code == "zh" and any(0x3040 <= ord(ch) <= 0x30FF for ch in text):
                code = "ja"
            return f' lang="{code}" dir="rtl"' if code == "ar" else f' lang="{code}"'
    return ""


def e(x):
    return html.escape(x or "", quote=True)


def main_html(rows, older):
    n_c = len({r["s"] for r in rows if r["s"] != "XR"})
    parts = ['<main id="main" class="ft">',
             '<div class="ft-wrap ft-intro"><p class="ft-eye" data-id="Yurisprudensi Migrasi dari Selatan">Migration Jurisprudence from the South</p>'
             '<h1 data-id="Kebijakan migrasi (bukan hukum)">Migration policies (not law)</h1>'
             f'<p class="ft-lede" data-id="Kebijakan, strategi, rencana aksi, kerangka kawasan dan nota kesepahaman antarpemerintah tentang migrasi dan pekerja migran. Semuanya diambil dari situs resmi atau dari salinan yang disimpan organisasi internasional.">National policies, strategies, action plans, regional frameworks and memoranda between governments on migration and migrant workers. All are taken from official sites or from copies kept by international organisations.</p></div>',
             '<div class="ft-wrap">',
             '<p class="ft-flag"><span data-id="Ini bukan hukum. Kebijakan menjelaskan apa yang ingin dilakukan pemerintah; kebijakan tidak memberi hak yang dapat dibawa ke pengadilan, kecuali jika hukum mengaturnya. Dokumen ini tidak dihitung dalam jumlah undang-undang atau putusan pengadilan kami.">These are not law. A policy says what a government means to do; it does not give rights that can be taken to court unless a law does. These documents are not counted in our figures for laws or court decisions.</span> '
             '<span data-id="Baris-baris ini ditemukan dengan bantuan AI. Baris yang bertanda &quot;Diperiksa oleh&quot; sudah dibandingkan dengan sumbernya oleh orang yang disebut namanya; baris lain belum diperiksa oleh seseorang.">The rows were found with the help of AI. Rows marked &quot;Checked by&quot; have been compared with their source by the person named; the others have not yet been checked by a person.</span> <a href="/ai-use/"><span data-id="Cara kami memakai AI">How we use AI</span></a></p>',
             f'<p class="ft-note"><span data-id="Jumlah dokumen">Documents</span>: {len(rows)} · <span data-id="Negara">Countries</span>: {n_c} · <span data-id="Diperbarui">Updated</span>: {max(r["last_checked"] for r in rows)}</p>']
    for code, en, idn in REGIONS:
        rs = [r for r in rows if r["region"] == code]
        if not rs:
            continue
        rs.sort(key=lambda r: (COUNTRY.get(r["s"], r["s"]), r["kind"] == "mou", r["title"]))
        parts.append(f'<h2 id="{code}" data-id="{e(idn)}">{e(en)}</h2>')
        parts.append('<div style="overflow-x:auto"><table class="ft-table" style="width:100%;border-collapse:collapse;font-size:16px">'
                     '<thead><tr><th scope="col" data-id="Negara">Country</th><th scope="col" data-id="Dokumen">Document</th>'
                     '<th scope="col" data-id="Jenis">Kind</th><th scope="col" data-id="Periode">Period</th>'
                     '<th scope="col" data-id="Status">Status</th><th scope="col" data-id="Kekuatan hukum">Legal force</th></tr></thead><tbody>')
        for r in rs:
            who = "Regional body" if r["s"] == "XR" else COUNTRY.get(r["s"], r["s"])
            orig = f'<br><span{script_lang(r["title_original"])} style="color:#3D5A4D">{e(r["title_original"])}</span>' if r["title_original"] else ""
            src = LINKS.get(r["link"], r["link"])
            parts.append(
                f'<tr id="{e(r["id"])}" style="border-top:1px solid #B2C7BC;vertical-align:top">'
                f'<td style="padding:8px 8px 8px 0">{e(who)}</td>'
                f'<td style="padding:8px"><a href="{e(r["url"])}" rel="noopener">{e(r["title"])}</a>{orig}'
                f'<br><small>{e(r["issuer"])} · {e(src)}</small>'
                f'<details><summary style="cursor:pointer;font-size:15px">Summary</summary><p style="margin:6px 0">{e(r["summary"])}</p>'
                + (f'<p style="margin:6px 0;font-size:15px;color:#3D5A4D">{e(r["note"])}</p>' if r["note"] else "")
                + '</details>'
                + (f'<p class="imr-checked-by" style="margin:4px 0 0;font-size:15px;color:#1E6B4A"><span data-id="Diperiksa oleh">Checked by</span>: {e(r["checked_by"])}, IMR · {e(r["last_checked"])}</p>' if r["checked_by"] else "")
                + '</td>'
                f'<td style="padding:8px">{e(KINDS.get(r["kind"], r["kind"]))}</td>'
                f'<td style="padding:8px">{e(r["period"] or r["year"])}</td>'
                f'<td style="padding:8px">{e(STATUS.get(r["status"], r["status"]))}</td>'
                f'<td style="padding:8px;font-size:15px">{e(r["legal_force"])}</td></tr>')
        parts.append('</tbody></table></div>')
    parts.append('<h2 id="in-law-files" data-id="Kebijakan yang sudah ada di berkas hukum kami">Policies already listed in our law files</h2>'
                 '<p data-id="Basis data hukum kami sudah memuat beberapa dokumen kebijakan, ditandai sebagai kebijakan. Dokumen-dokumen itu tetap di sana; daftar ini hanya membantu menemukannya.">Our law databases already hold some policy documents, marked as policy. They stay where they are; this list only helps you find them.</p><ul>')
    for r in older:
        who = COUNTRY.get(r["s"], r["s"])
        link = f'<a href="{e(r["url"])}" rel="noopener">{e(r["title"])}</a>' if r["url"] else e(r["title"])
        parts.append(f'<li>{e(who)}: {link}{" (" + e(r["year"]) + ")" if r["year"] else ""} · <a href="{r["page"]}"><small>{e(r["file"])}</small></a></li>')
    parts.append('</ul>')
    parts.append('<p class="ft-note"><a href="/migration-policies/data/policies.csv" download><span data-id="Unduh semua (CSV)">Download all (CSV)</span></a> · '
                 '<a href="/migration-policies/data/codebook.csv" download><span data-id="Buku kode">Codebook</span></a></p></div>\n</main>')
    return "\n".join(parts)


def build_page(rows, older):
    s = TEMPLATE.read_text(encoding="utf-8")
    title = "Migration policies (not law)"
    desc = ("National migration and labour migration policies, strategies, action plans, regional frameworks and "
            "memoranda between governments, from official sources, some checked by a named person. "
            "Context for the law; not law.")
    s = s.replace("Laws in plain words (Indonesian summaries)", title)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, s)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, s)
    s = s.replace("https://theimr.org/laws/", "https://theimr.org/migration-policies/")
    i, j = s.index('<main id="main"'), s.index("</main>") + len("</main>")
    s = s[:i] + main_html(rows, older) + s[j:]
    s = s.replace('<script src="/features/laws.js" defer></script>\n', "")
    OUT_PAGE.parent.mkdir(parents=True, exist_ok=True)
    OUT_PAGE.write_text(s, encoding="utf-8")


def main():
    rows = load_rows()
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids)), "duplicate ids"
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: (r["region"], r["s"], r["id"])))
    older = existing_policy_rows()
    build_page(rows, older)
    print(f"{len(rows)} policy rows; {len(older)} policy rows already in law files listed on the page")


if __name__ == "__main__":
    main()
