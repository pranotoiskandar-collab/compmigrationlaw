"""Publish-time step (netlify.toml, after build/growth-pages/publish.py): put a download box for the
right sector flyer on related pages, and a "Flyers for each sector" section on /materials/.
Only the published copy changes; the HTML in the repository stays as it is. Idempotent.
The box carries both languages; CSS shows the one that matches <html lang> (set by /assets/lang.js).
Usage from the repository root: python3 build/flyers/publish.py [site]"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SITE = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site"
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import SECTORS  # noqa: E402

# page -> flyers that fit it (sector slugs, most relevant first)
PAGES = {
    "databases/index.html": ["governments", "international-organisations", "ngos"],
    "compare/index.html": ["governments", "international-organisations"],
    "international-standards/index.html": ["international-organisations", "governments"],
    "legal-help/index.html": ["workers-and-families", "ngos"],
    "legal-clinic/index.html": ["workers-and-families", "ngos"],
    "rights-checklist/index.html": ["workers-and-families"],
    "field-guide/index.html": ["ngos", "workers-and-families"],
    "field-guide/id/index.html": ["ngos", "workers-and-families"],
    "support/volunteer/index.html": ["students", "universities"],
    "partners/index.html": ["universities", "ngos", "international-organisations"],
}
MARK = "<!-- imr-sector-flyers -->"
STYLE = ("<style>.imrfl-id{display:none!important}html[lang=\"id\"] .imrfl-id{display:revert!important}html[lang=\"id\"] .imrfl-en{display:none!important}"
         ".imrfl{max-width:1040px;margin:28px auto;padding:0 24px;box-sizing:border-box;font-family:'Figtree',system-ui,sans-serif;color:#172D24}"
         ".imrfl-in{border:1px solid #B2C7BC;border-radius:6px;background:#FFFFFF;padding:16px 18px}"
         ".imrfl h2{margin:0 0 6px;font-weight:500;font-size:22px;line-height:1.25}.imrfl p{margin:6px 0 0;font-size:16px;line-height:1.5}"
         ".imrfl-row{display:flex;flex-wrap:wrap;gap:14px;margin-top:12px}"
         ".imrfl-card{display:flex;gap:12px;align-items:flex-start;flex:1 1 300px}"
         ".imrfl-card img{width:72px;height:auto;border:1px solid #B2C7BC;border-radius:3px}"
         ".imrfl-card b{display:block;font-size:16.5px}.imrfl-card small{display:block;color:#3D5A4D;font-size:14.5px;line-height:1.4;margin-top:2px}"
         ".imrfl a.b{display:inline-block;margin:6px 8px 0 0;padding:5px 11px;border-radius:6px;font-size:14.5px;font-weight:600;text-decoration:none;border:1px solid #1E6B4A;color:#1E6B4A}"
         ".imrfl a.b.p{background:#1E6B4A;color:#FFFFFF}</style>")
INFO = {s[0]: s for s in SECTORS}


def card(slug):
    _, en, idn, t_en, t_id, d_en, d_id = INFO[slug]
    pdf = f"/materials/flyers/files/imr-flyer-{slug}-"
    return (f'<div class="imrfl-card"><a href="/materials/flyers/{slug}/"><img class="imrfl-en" src="{pdf}en.jpg" alt="Flyer: {t_en}" width="72" height="102" loading="lazy">'
            f'<img class="imrfl-id" src="{pdf}id.jpg" alt="Selebaran: {t_id}" width="72" height="102" loading="lazy"></a><div>'
            f'<b><span class="imrfl-en">Flyer for {t_en.lower() if slug != "ngos" else "NGOs and worker groups"}</span><span class="imrfl-id">Selebaran untuk {t_id[0].lower() + t_id[1:] if slug != "ngos" else "LSM dan organisasi pekerja"}</span></b>'
            f'<small><span class="imrfl-en">{d_en}</span><span class="imrfl-id">{d_id}</span></small>'
            f'<a class="b p" href="/materials/flyers/{slug}/"><span class="imrfl-en">Read online</span><span class="imrfl-id">Baca daring</span></a>'
            f'<a class="b" href="{pdf}en.pdf" download>PDF English</a><a class="b" href="{pdf}id.pdf" download>PDF Indonesia</a></div></div>')


def box(slugs, heading_en="Flyer to share", heading_id="Selebaran untuk dibagikan"):
    many = len(slugs) > 1
    h_en = "Flyers to share" if many and heading_en == "Flyer to share" else heading_en
    h_id = heading_id
    return (f'{MARK}{STYLE}<section class="imrfl" data-noi18n data-pn-skip><div class="imrfl-in">'
            f'<h2><span class="imrfl-en">{h_en}</span><span class="imrfl-id">{h_id}</span></h2>'
            '<p><span class="imrfl-en">Two A4 pages, in English and Indonesian. Read online, or download to print and pass on.</span>'
            '<span class="imrfl-id">Dua halaman A4, dalam bahasa Inggris dan Indonesia. Baca daring, atau unduh untuk dicetak dan dibagikan.</span></p>'
            '<div class="imrfl-row">' + "".join(card(s) for s in slugs) + '</div>'
            '<p><a href="/materials/flyers/"><span class="imrfl-en">All flyers, for every sector</span><span class="imrfl-id">Semua selebaran, untuk setiap sektor</span></a></p>'
            '</div></section>')


def insert(path, html, before=None):
    f = SITE / path
    if not f.exists():
        print("flyers: no", path)
        return False
    t = f.read_text(encoding="utf-8")
    if MARK in t:
        return False
    for anchor in ([before] if before else []) + ["</main>", '<div class="imr-ridge"', '<footer style="background: #172D24']:
        if anchor and anchor in t:
            t = t.replace(anchor, html + "\n" + anchor, 1)
            f.write_text(t, encoding="utf-8")
            return True
    print("flyers: no place for the box on", path)
    return False


n = 0
for path, slugs in PAGES.items():
    n += insert(path, box(slugs))
# /materials/: a section with all six, before the country sheets
n += insert("materials/index.html", box([s[0] for s in SECTORS], "Flyers for each sector", "Selebaran untuk setiap sektor"),
            before='<section class="gp-sec" id="country-sheets">')
print(f"flyers: download boxes added to {n} pages")
