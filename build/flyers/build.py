"""Sector flyers for the website (oto, 10 Dec 2026): six two-page A4 flyers, EN and ID, one per sector,
generic (no named agency or body, no personal contact line), in the site look with the brush-ink logo.

Run from the repository root:  python3 build/flyers/build.py          (HTML, PDFs, thumbnails, web pages)
                               python3 build/flyers/build.py --pages  (web pages only, no rendering)
                               python3 build/flyers/build.py --only=students  (render one sector's PDFs)
Needs Playwright (node) and pdftoppm for the PDFs.

Writes
  site/materials/flyers/files/imr-flyer-<sector>-<en|id>.pdf and .jpg (page 1 thumbnail)
  site/materials/flyers/index.html            all six flyers, download and read online
  site/materials/flyers/<sector>/index.html   the flyer to read online, EN and ID
At publish, build/flyers/publish.py puts a download box for the right flyer on related pages
(Legal Clinic, volunteer page, databases, and so on) and on /materials/.

Text: text_sectors.py (governments, international organisations, workers and families, universities)
and text_ngo_students.py (NGOs, students). The Chinese (zh-TW) flyers are not published: they wait
for a native check (Wallace). Figures from main 8df69de79 (10 Dec 2026)."""
import html
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SITE = ROOT / "site"
OUT = HERE / "out"
FILES = SITE / "materials" / "flyers" / "files"
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(ROOT / "build" / "growth-pages"))
from text_sectors import GOV_EN, GOV_ID, IO_EN, IO_ID, WORK_EN, WORK_ID, UNI_EN, UNI_ID  # noqa: E402
from text_ngo_students import NGO_EN, NGO_ID, STU_EN, STU_ID  # noqa: E402
from taglines import PRINT_CSS, SECTOR_TAGLINE, tagline_html  # noqa: E402
from next_links import HEAD as NEXT_HEAD, NEXT  # noqa: E402

# (slug, EN text, ID text, title EN, title ID, one line EN, one line ID)
SECTORS = [
    ("governments", GOV_EN, GOV_ID, "Governments", "Pemerintah",
     "For embassies, labour attachés, ministries and agencies that protect migrant workers.",
     "Untuk kedutaan besar, atase ketenagakerjaan, kementerian, dan lembaga yang melindungi pekerja migran."),
    ("international-organisations", IO_EN, IO_ID, "International organisations", "Organisasi internasional",
     "For UN and regional bodies, development banks and research teams.",
     "Untuk badan PBB dan badan kawasan, bank pembangunan, dan tim riset."),
    ("ngos", NGO_EN, NGO_ID, "NGOs and worker groups", "LSM dan organisasi pekerja",
     "For migrant worker unions, legal aid groups, shelters and advocacy networks.",
     "Untuk serikat buruh migran, lembaga bantuan hukum, rumah aman, dan jaringan advokasi."),
    ("workers-and-families", WORK_EN, WORK_ID, "Migrant workers and families", "Pekerja migran dan keluarga",
     "In plain words, for migrant workers, their families and anyone who helps them.",
     "Dengan bahasa sederhana, untuk pekerja migran, keluarganya, dan siapa saja yang membantu mereka."),
    ("students", STU_EN, STU_ID, "Students", "Mahasiswa",
     "Assistant roles, internships and open data for students.",
     "Peran asisten, magang, dan data terbuka untuk mahasiswa."),
    ("universities", UNI_EN, UNI_ID, "Universities", "Perguruan tinggi",
     "For law faculties and universities: clinical placements, research and teaching.",
     "Untuk fakultas hukum dan perguruan tinggi: penempatan klinis, penelitian, dan pengajaran."),
]

ORG = "Institute for Migrant Rights"
PROJ = {"en": "Migration Jurisprudence from the South", "id": "Pandangan Hukum Migrasi dari Dunia Berkembang"}
CAP = {"en": "Ship relief at Borobudur, 9th century. Print, 1899 · Rijksmuseum, CC0",
       "id": "Relief kapal di Borobudur, abad ke-9. Cetakan, 1899 · Rijksmuseum, CC0"}
FOOT = {"en": "Institute for Migrant Rights · Cianjur, West Java, Indonesia · Taipei, Taiwan · theimr.org · secretariat@theimr.org",
        "id": "Institute for Migrant Rights · Cianjur, Jawa Barat · Taipei, Taiwan · theimr.org · secretariat@theimr.org"}
CSS = (HERE / "flyer.css").read_text(encoding="utf-8")
CSS_ID = (HERE / "flyer-id.css").read_text(encoding="utf-8")
LOGO = '<img class="boat" src="../assets/logo-b.png" alt="IMR">'


def pdf_name(slug, lang):
    return f"imr-flyer-{slug}-{lang}.pdf"


def site_href(path, lang, ref=None):
    """Link to a site page. The Indonesian flyer opens pages in Indonesian (?lang=id; there are no /id/
    copies of most pages). With ref (PDF only) the link is absolute and says which flyer sent the reader."""
    path = path or "/"
    if path.startswith("/id/"):
        path, lang = path[3:], "id"
    if not path.endswith("/") and "." not in path.rsplit("/", 1)[-1]:
        path += "/"
    q = (["lang=id"] if lang == "id" else []) + ([f"ref={ref}"] if ref else [])
    return ("https://theimr.org" if ref else "") + path + ("?" + "&".join(q) if q else "")


def link_urls(s, lang="en", ref=None):
    """Make theimr.org/... and the e-mail address in the text into links."""
    s = re.sub(r"(?<!@)\btheimr\.org(/[a-z0-9\-/]*)?",
               lambda m: f'<a href="{site_href(m.group(1), lang, ref)}">theimr.org{m.group(1) or ""}</a>', s)
    return s.replace("secretariat@theimr.org", '<a href="mailto:secretariat@theimr.org">secretariat@theimr.org</a>')


def next_print(slug, lang, ref):
    items = NEXT.get(slug)
    if not items:
        return ""
    cells = "".join(
        f'<a href="{site_href(p, lang, ref)}"><b>{te if lang == "en" else ti} →</b><span>{de if lang == "en" else di}</span>'
        f'<i>theimr.org{p.rstrip("/")}</i></a>' for te, ti, de, di, p in items)
    return f'<div class="next"><h2>{NEXT_HEAD[lang]}</h2><div class="row">{cells}</div></div>'


# ---------------------------------------------------------------- the printed flyer (A4, two pages)
# Bottom of the footer on a page that fits (px at 96 dpi); and the shrink steps for page 1
# when the tagline pushes a page past it.
FOOT_BOTTOM = 1083
FIT = [".page:first-of-type .steps,.page:first-of-type .mid{zoom:.96}",
       ".page:first-of-type .steps,.page:first-of-type .mid{zoom:.92}.lead{line-height:1.34!important}",
       ".page:first-of-type .steps,.page:first-of-type .mid{zoom:.88}.lead{line-height:1.3!important}"]
# Page 2: first drop the one-line descriptions in Keep exploring (titles and addresses stay), then shrink.
_P2 = ".p2 .help,.p2 .dest,.p2 .wide,.p2 .two,.p2 .cta"
FIT2 = [".next a span{display:none}",
        ".next a span{display:none}" + _P2 + "{zoom:.96}",
        ".next a span{display:none}" + _P2 + "{zoom:.92}",
        ".next a span{display:none}" + _P2 + "{zoom:.88}"]


def flyer(L, fit=0, fit2=0):
    lang = L["lang"]
    ref = f"flyer-{L.get('slug', 'x')}-{lang}"  # GoatCounter shows this as the referrer
    lk = lambda t: link_urls(t, lang, ref)  # noqa: E731
    stats = "".join(f"<div><b>{n}</b><span>{t}</span></div>" for n, t in L["stats"])
    steps = "".join(f"<li><b>{h}</b>{p}</li>" for h, p in L["steps"])
    who = "".join((f"<li><a class='h' href='{site_href(u[10:], lang, ref)}'><b>{h}</b></a>{p}<span class='u'>{lk(u)}</span>" if u
                   else f"<li><b>{h}</b>{p}") + "</li>" for h, p, u in L["who"])
    offers = "".join(f"<div><b>{h}</b>{p}</div>" for h, p in L["offers"])
    how = "".join(f"<li>{lk(x)}</li>" for x in L["how"])
    know = "".join(f"<li>{x}</li>" for x in L["know"])
    extra = (CSS_ID if lang == "id" else "") + PRINT_CSS + L.get("css", "") + (FIT[fit - 1] if fit else "") + (FIT2[fit2 - 1] if fit2 else "")
    tag = tagline_html(L.get("tagline"), lang)  # one tagline per material, see taglines.py
    pg = {"en": "Page", "id": "Halaman"}[lang]
    mast = f"""<header class="mast">{LOGO}<div><b>{ORG}</b><small>{PROJ[lang]}</small></div><div class="r"><strong>{L['tag']}</strong>{lk(L['site'])}</div></header>"""
    foot = lk(FOOT[lang])
    wide = f"""<div class="wide" style="border-left-color:var(--amber)"><div class="kick">{L['wide_h']}</div><p>{lk(L['wide'])}</p></div>""" if L.get("wide") else ""
    dest = ""
    if L.get("dest"):
        row = "".join(f"<div><b>{n}</b><span>{t}</span></div>" for n, t in L["dest"])
        dest = f"""<div class="dest"><h2>{L['dest_h']}</h2><div class="row">{row}</div><p>{L['dest_note']}</p></div>"""
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{L['tag']} · IMR</title><style>{CSS}{extra}</style></head><body>
<section class="page">
{mast}
<div class="top"><div><div class="kick" style="margin-top:5mm">{L['kicker']}</div>
<h1 class="hl">{L['headline']}</h1>{tag}<p class="lead">{L['lead']}</p></div><figure><img src="../assets/ship-relief-1899.jpg" alt=""><figcaption>{CAP[lang]}</figcaption></figure></div>
<div class="stats">{stats}</div>
<div class="steps"><h2>{L['steps_h']}</h2><ol>{steps}</ol></div>
<div class="mid"><div><h2>{L['who_h']}</h2><ul class="who">{who}</ul></div>
<div><div class="box"><div class="kick">{L['ex_h']}</div><p>{L['ex']}</p></div><div class="box g"><div class="kick">{L['b2_h']}</div><p>{L['b2']}</p></div></div></div>
<div class="foot"><span>{foot}</span><span class="pg">{pg} 1/2</span></div>
</section>
<section class="page p2">
{mast}
<div class="help" style="margin-top:3mm"><h2>{L['offers_h']}</h2><div class="offers">{offers}</div></div>
<div class="sp"></div>{dest}
<div class="sp"></div>{wide}
<div class="sp"></div><div class="two"><div class="how"><h2>{L['how_h']}</h2><ol>{how}</ol></div>
<div class="know"><h2>{L['know_h']}</h2><ul>{know}</ul></div></div>
{next_print(L.get('slug'), lang, ref)}
<div class="sp"></div><div class="cta" style="margin-top:auto"><h2>{L['cta_h']}</h2><p>{lk(L['cta'])}</p></div>
<p class="note">{L['note']}</p>
<div class="foot"><span>{foot}</span><span class="pg">{pg} 2/2</span></div>
</section></body></html>"""


def render():
    OUT.mkdir(exist_ok=True)
    FILES.mkdir(parents=True, exist_ok=True)
    texts = {}
    only = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--only=")]  # e.g. --only=students
    for slug, en, idn, *_ in SECTORS:
        if only and slug not in only:
            continue
        for L in (en, idn):
            name = f"imr-flyer-{slug}-{L['lang']}"
            texts[name] = {"tagline": SECTOR_TAGLINE.get(slug), "slug": slug, **L}
    names = list(texts)
    # Render; a page that runs past its footer line gets its body shrunk a little, and again
    # (page 1 and page 2 each have their own steps, FIT and FIT2).
    lv = {n: [0, 0] for n in names}
    todo = names
    while todo:
        for name in todo:
            (OUT / f"{name}.html").write_text(flyer(texts[name], *lv[name]), encoding="utf-8")
        res = subprocess.run(["node", str(HERE / "render.js"), *todo], cwd=HERE, check=True,
                             capture_output=True, text=True).stdout
        print(res, end="")
        nxt, stuck = [], []
        for ln in res.splitlines():
            parts = ln.split()
            if not parts:
                continue
            name = parts[0]
            for x in parts[1:]:
                pg, used = int(x.split(":")[0]), int(x.split(":")[1].split("/")[0])
                steps = FIT if pg == 1 else FIT2
                if used > FOOT_BOTTOM and pg <= 2:
                    if lv[name][pg - 1] < len(steps):
                        lv[name][pg - 1] += 1
                        nxt.append(name)
                    else:
                        stuck.append(name)
        todo = sorted(set(nxt))
        if stuck:
            print("STILL TOO LONG:", " ".join(sorted(set(stuck))))
    from PIL import Image
    for name in names:
        pdf = OUT / f"{name}.pdf"
        # Smaller files for phones: recompress with Ghostscript when it is there.
        dst = FILES / f"{name}.pdf"
        try:
            subprocess.run(["gs", "-q", "-sDEVICE=pdfwrite", "-dPDFSETTINGS=/printer", "-dNOPAUSE", "-dBATCH",
                            "-dCompatibilityLevel=1.6", f"-sOutputFile={dst}", str(pdf)], check=True)
        except (OSError, subprocess.CalledProcessError):
            dst.write_bytes(pdf.read_bytes())
        if dst.stat().st_size > pdf.stat().st_size:
            dst.write_bytes(pdf.read_bytes())
        subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "70", "-png", str(dst), str(OUT / f"{name}-thumb")], check=True)
        im = Image.open(next(OUT.glob(f"{name}-thumb*.png"))).convert("RGB")
        im.thumbnail((480, 680))
        im.save(FILES / f"{name}.jpg", quality=82, optimize=True)
        for p in OUT.glob(f"{name}-thumb*.png"):
            p.unlink()
        print("wrote", dst.relative_to(ROOT), f"{dst.stat().st_size / 1e6:.1f} MB")


# ---------------------------------------------------------------- web pages
# Both languages are in the page; CSS shows the one that matches <html lang>, which the site's
# language switch (/assets/lang.js) sets. data-noi18n keeps lang.js from touching the text.
WEB_CSS = """<style>
.fl-id{display:none!important}html[lang="id"] .fl-id{display:revert!important}html[lang="id"] .fl-en{display:none!important}
.fl{max-width:860px;margin:0 auto;padding:0 24px 40px;box-sizing:border-box;font-family:'Figtree',system-ui,sans-serif;color:#172D24;font-size:17px;line-height:1.6}
.fl-top{display:grid;grid-template-columns:minmax(0,1fr) 200px;gap:24px;align-items:start}
@media (max-width:640px){.fl-top{grid-template-columns:1fr}.fl-top .gp-thumb{max-width:220px}}
.fl h1{font-weight:500;font-size:clamp(28px,4.4vw,42px);line-height:1.15;margin:10px 0 0}
.fl h2{font-weight:500;font-size:25px;line-height:1.25;margin:34px 0 10px;padding-top:22px;border-top:1px solid #B2C7BC}
.fl .fl-kick{margin:0;font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:#1E6B4A;font-weight:600}
.fl .fl-lead{font-size:18.5px;margin:16px 0 0}
.fl .fl-tagline{margin:14px 0 0;padding:3px 0 3px 16px;border-left:4px solid #8F4422}
.fl .fl-tagline b{display:block;font-family:'Libre Caslon Display',Georgia,serif;font-style:italic;font-weight:400;font-size:clamp(21px,2.6vw,27px);line-height:1.25;color:#2E2116}
.fl .fl-tagline span{display:block;font-family:'Libre Caslon Text','Libre Caslon Display',Georgia,serif;font-size:17px;line-height:1.5;color:#2E2116}
.fl-stats{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px;margin-top:22px}
.fl-stats div{background:#FFFFFF;border:1px solid #B2C7BC;border-radius:6px;padding:12px 14px}
.fl-stats b{display:block;font-size:28px;line-height:1.1;font-weight:600;color:#1E6B4A}
.fl-stats span{display:block;margin-top:4px;font-size:15px;line-height:1.4}
.fl ol,.fl ul{margin:8px 0 0;padding-left:22px}.fl li{margin:7px 0}
.fl-cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(250px,100%),1fr));gap:12px;margin-top:10px}
.fl-cards div{background:#FFFFFF;border:1px solid #B2C7BC;border-radius:6px;padding:12px 14px;font-size:15.5px;line-height:1.5}
.fl-cards b{display:block;font-size:16.5px;margin-bottom:3px}
.fl-box{margin-top:16px;padding:14px 16px;border-left:4px solid #1E6B4A;background:#EEF4F0;border-radius:0 6px 6px 0}
.fl-box.amber{border-left-color:#B7791F;background:#FBF3E4}
.fl-box p{margin:4px 0 0}
.fl-note{color:#3D5A4D;font-size:14.5px;margin-top:22px}
.fl-dl{margin-top:16px}
.fl-u{display:block;color:#1E6B4A;font-size:14.5px;font-weight:600}
.fl-cards a.fl-h{color:inherit;text-decoration:none}.fl-cards a.fl-h:hover b{text-decoration:underline}
.fl-cards.fl-next{grid-template-columns:repeat(auto-fill,minmax(min(185px,100%),1fr))}
.fl-next a{display:block;background:#FFFFFF;border:1px solid #1E6B4A;border-radius:6px;padding:12px 14px;font-size:15.5px;line-height:1.5;color:#172D24;text-decoration:none}
.fl-next a b{display:block;font-size:16.5px;margin-bottom:3px;color:#1E6B4A}.fl-next a:hover{background:#EEF4F0}
</style>"""


def strip(s):
    return re.sub(r"<[^>]+>", "", s)


def web_body(L, slug):
    lang = L["lang"]
    T = {"en": dict(pdf="Download the PDF (2 pages, A4)", all="All flyers", ex="Example"),
         "id": dict(pdf="Unduh PDF (2 halaman, A4)", all="Semua selebaran", ex="Contoh")}[lang]
    stats = "".join(f"<div><b>{n}</b><span>{t}</span></div>" for n, t in L["stats"])
    steps = "".join(f"<li><b>{h}.</b> {p}</li>" for h, p in L["steps"])
    lk = lambda t: link_urls(t, lang)  # noqa: E731
    who = "".join((f'<div><a class="fl-h" href="{site_href(u[10:], lang)}"><b>{h}</b></a>{p}<span class="fl-u">{lk(u)}</span>' if u
                   else f"<div><b>{h}</b>{p}") + "</div>" for h, p, u in L["who"])
    nxt = ""
    if NEXT.get(slug):
        nxt = f"<h2>{NEXT_HEAD[lang]}</h2><div class='fl-cards fl-next'>" + "".join(
            f'<a href="{site_href(pa, lang)}"><b>{te if lang == "en" else ti} →</b>{de if lang == "en" else di}</a>'
            for te, ti, de, di, pa in NEXT[slug]) + "</div>"
    offers = "".join(f"<div><b>{h}</b>{p}</div>" for h, p in L["offers"])
    dest = ""
    if L.get("dest"):
        dest = (f"<h2>{L['dest_h']}</h2><div class='fl-stats'>" + "".join(f"<div><b>{n}</b><span>{t}</span></div>" for n, t in L["dest"])
                + f"</div><p class='fl-note'>{L['dest_note']}</p>")
    wide = f"<div class='fl-box amber'><b>{L['wide_h']}</b><p>{lk(L['wide'])}</p></div>" if L.get("wide") else ""
    pdf = pdf_name(slug, lang)
    return f"""<div class="fl-{lang}" lang="{lang}" data-noi18n data-pn-skip>
<div class="fl-top"><div><p class="fl-kick">{L['tag']}</p><h1>{L['headline']}</h1>{tagline_html(SECTOR_TAGLINE.get(slug), lang, "fl-tagline")}</div>
<a href="/materials/flyers/files/{pdf}"><img class="gp-thumb" src="/materials/flyers/files/{pdf.replace('.pdf', '.jpg')}" alt="{html.escape(L['tag'])}: PDF" width="480" height="679" loading="lazy"></a></div>
<p class="fl-dl"><a class="gp-btn" href="/materials/flyers/files/{pdf}" download>{T['pdf']}</a><a class="gp-btn ghost" href="/materials/flyers/">{T['all']}</a></p>
<p class="fl-lead">{L['lead']}</p>
<div class="fl-stats">{stats}</div>
<h2>{L['steps_h']}</h2><ol>{steps}</ol>
<h2>{L['who_h']}</h2><div class="fl-cards">{who}</div>
<div class="fl-box"><b>{L['ex_h']}</b><p>{L['ex']}</p></div>
<div class="fl-box"><b>{L['b2_h']}</b><p>{L['b2']}</p></div>
<h2>{L['offers_h']}</h2><div class="fl-cards">{offers}</div>
{dest}{wide}
<h2>{L['how_h']}</h2><ol>{''.join(f'<li>{lk(x)}</li>' for x in L['how'])}</ol>
<h2>{L['know_h']}</h2><ul>{''.join(f'<li>{x}</li>' for x in L['know'])}</ul>
{nxt}
<h2>{L['cta_h']}</h2><p>{lk(L['cta'])}</p>
<p class="fl-note">{L['note']}</p>
</div>"""


def pages():
    from common import page  # build/growth-pages/common.py: same frame as /materials/
    cards = []
    for slug, en, idn, t_en, t_id, d_en, d_id in SECTORS:
        page(f"materials/flyers/{slug}", f"Flyer for {t_en.lower() if slug != 'ngos' else 'NGOs and worker groups'}",
             strip(en["lead"])[:300], WEB_CSS + '<div class="fl" style="padding-top:56px">' + web_body(en, slug) + web_body(idn, slug) + "</div>")
        cards.append(f"""<div class="gp-card" data-pn-skip>
<a href="/materials/flyers/{slug}/"><img class="gp-thumb fl-en" src="/materials/flyers/files/{pdf_name(slug, 'en').replace('.pdf', '.jpg')}" alt="Flyer: {t_en}" width="480" height="679" loading="lazy"><img class="gp-thumb fl-id" src="/materials/flyers/files/{pdf_name(slug, 'id').replace('.pdf', '.jpg')}" alt="Selebaran: {t_id}" width="480" height="679" loading="lazy"></a>
<h3 data-noi18n><span class="fl-en">{t_en}</span><span class="fl-id">{t_id}</span></h3>
<p data-noi18n><span class="fl-en">{d_en}</span><span class="fl-id">{d_id}</span></p>
<p data-noi18n><a class="gp-btn" href="/materials/flyers/{slug}/"><span class="fl-en">Read online</span><span class="fl-id">Baca daring</span></a></p>
<p class="gp-meta" data-noi18n>PDF: <a href="/materials/flyers/files/{pdf_name(slug, 'en')}" download>English</a> · <a href="/materials/flyers/files/{pdf_name(slug, 'id')}" download>Bahasa Indonesia</a></p></div>""")
    main = f"""{WEB_CSS}
<section class="gp gp-hero" data-noi18n data-pn-skip><p class="gp-eb"><span class="fl-en">Materials</span><span class="fl-id">Bahan</span></p>
<h1><span class="fl-en">Flyers for each sector</span><span class="fl-id">Selebaran untuk setiap sektor</span></h1>
<p><span class="fl-en">Six two-page flyers, in English and Indonesian: for governments, international organisations, NGOs, migrant workers and their families, students and universities. Read them here or download the PDF to print and share. Free to share under CC BY 4.0.</span><span class="fl-id">Enam selebaran dua halaman, dalam bahasa Inggris dan Indonesia: untuk pemerintah, organisasi internasional, LSM, pekerja migran dan keluarganya, mahasiswa, serta perguruan tinggi. Baca di sini atau unduh PDF untuk dicetak dan dibagikan. Bebas dibagikan dengan lisensi CC BY 4.0.</span></p></section>
<div class="gp"><section class="gp-sec"><div class="fl-box" data-noi18n data-pn-skip style="margin:0 0 22px"><b><span class="fl-en">New: make your own flyer</span><span class="fl-id">Baru: buat selebaran anda sendiri</span></b><p><span class="fl-en">Pick a country and a problem, and get a one-page flyer with the rules there, two court decisions in plain words and where to get free help.</span><span class="fl-id">Pilih negara dan masalahnya, lalu dapatkan selebaran satu halaman berisi aturan di negara itu, dua putusan pengadilan dengan bahasa sederhana, dan tempat meminta bantuan gratis.</span></p><p><a class="gp-btn" href="/materials/flyers/make/"><span class="fl-en">Make a flyer</span><span class="fl-id">Buat selebaran</span></a></p></div><div class="gp-grid">{''.join(cards)}</div>
<p class="gp-note" data-noi18n data-pn-skip><span class="fl-en">More to download: the general IMR flyer, country sheets, briefs for assistants and interns, and teaching packs are on <a href="/materials/">Materials</a>.</span><span class="fl-id">Bahan lain untuk diunduh: selebaran umum IMR, lembar negara, panduan bagi asisten dan peserta magang, serta bahan ajar ada di halaman <a href="/materials/">Bahan</a>.</span></p></section></div>"""
    page("materials/flyers", "Flyers for each sector",
         "Free two-page IMR flyers in English and Indonesian for governments, international organisations, NGOs, migrant workers and families, students and universities: read online or download as PDF.", main)


if __name__ == "__main__":
    if "--pages" not in sys.argv:
        render()
    pages()
