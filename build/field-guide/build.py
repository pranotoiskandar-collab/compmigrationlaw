#!/usr/bin/env python3
"""Build the IMR field staff handbook (ID + EN): print HTML for A5 PDFs, and web pages for theimr.org.

Usage: python3 build.py OUTDIR [SITE_PAGES_DIR]
  OUTDIR gets print-id.html / print-en.html (rendered to PDF by render.js).
  SITE_PAGES_DIR (optional, e.g. <repo>/site/field-guide) gets index.html (EN) and id/index.html (ID).
Look: theimr.org magazine look (cream paper, Libre Caslon headlines, Figtree UI, outline buttons, boat icon).
"""
import os, re, sys, shutil, pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, '/mnt/project-files/outreach-look')
try:
    from magazine_print import BOAT, PALETTE as P
except Exception:  # fallback copy of the shared tokens
    P = dict(paper="#FBF6EC", panel="#F2EADB", panel2="#F7F0E3", rule="#DCCDB4", rule2="#C9B898",
             ink="#2E2116", soft="#3E463A", mute="#5B5446", green="#1E6B4A", terracotta="#A3502C")
    BOAT = '<svg class="boat" viewBox="0 0 64 64" aria-hidden="true"><clipPath id="boatr"><rect width="64" height="64" rx="14"/></clipPath><g clip-path="url(#boatr)"><rect width="64" height="64" fill="#F2EADB"/><path d="M10 41 Q32 50 54 41 L51 46 Q32 54 13 46 Z" fill="#2E2116"/><path d="M30 40 L24 12 L39 37 Z" fill="#2E2116"/><path d="M34 40 L42 18 L47 38 Z" fill="#2E2116"/><path d="M7 49 H57" stroke="#2E2116" stroke-width="1.6"/><path d="M4 56 Q12 52 20 56 T36 56 T52 56 T68 56" stroke="#1E6B4A" stroke-width="2.2" fill="none"/></g></svg>'
RUST = "#8F4422"  # site accent since PR #108

FONTS = """
@font-face{font-family:'Libre Caslon Display';src:url(FONTDIR/libre-caslon-display-latin.woff2) format('woff2')}
@font-face{font-family:'Libre Caslon Text';src:url(FONTDIR/libre-caslon-text-400-latin.woff2) format('woff2')}
@font-face{font-family:'Libre Caslon Text';font-style:italic;src:url(FONTDIR/libre-caslon-text-italic-latin.woff2) format('woff2')}
@font-face{font-family:'Figtree';font-weight:300 900;src:url(FONTDIR/figtree-latin.woff2) format('woff2')}
@font-face{font-family:'Figtree';font-weight:300 900;src:url(FONTDIR/figtree-latin-ext.woff2) format('woff2');unicode-range:U+0100-024F,U+1E00-1EFF}
@font-face{font-family:'Figtree';font-style:italic;font-weight:300 900;src:url(FONTDIR/figtree-italic-latin.woff2) format('woff2')}
"""

BASE = f"""
:root{{--paper:{P['paper']};--panel:{P['panel']};--panel2:{P['panel2']};--rule:{P['rule']};--rule2:{P['rule2']};--ink:{P['ink']};--mute:{P['mute']};--rust:{RUST};--green:{P['green']}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--paper);color:var(--ink);font:400 10pt/1.45 'Figtree',system-ui,sans-serif}}
h1,h2,.cv-title{{font-family:'Libre Caslon Display',Georgia,serif;font-weight:400;letter-spacing:-.01em;line-height:1.08}}
h2{{font-size:20pt;margin:0 0 3mm}}
h3{{font:700 10.5pt/1.3 'Figtree',sans-serif;margin:4mm 0 1.5mm}}
p{{margin:0 0 2.2mm}}
.lead{{font:400 11.5pt/1.45 'Libre Caslon Text',Georgia,serif}}
a{{color:var(--rust);text-decoration:none}}
.num{{font:400 30pt/1 'Libre Caslon Display',serif;color:var(--rust);margin:0 0 1mm}}
.small{{font-size:8.6pt;color:var(--mute)}}
.url{{font:600 .86em/1 'Figtree',sans-serif;color:var(--rust);white-space:nowrap}}
.url-line .url{{white-space:normal}}
.ui{{display:inline-block;font:600 .84em/1.25 'Figtree',sans-serif;border:1px solid var(--ink);border-radius:3px;padding:0 1.3mm;background:#fff}}
ul,ol{{margin:0 0 2.5mm;padding-left:5mm}} li{{margin:0 0 1.2mm}}
ol.steps{{counter-reset:s;list-style:none;padding-left:0}}
ol.steps>li{{counter-increment:s;position:relative;padding-left:7mm}}
ol.steps>li::before{{content:counter(s);position:absolute;left:0;top:.1mm;width:4.6mm;height:4.6mm;border:1px solid var(--rust);color:var(--rust);border-radius:50%;font:700 7.5pt/4.4mm 'Figtree';text-align:center}}
ol.rules{{padding-left:0;list-style:none;counter-reset:r}}
ol.rules>li{{counter-increment:r;position:relative;padding:0 0 2mm 11mm;border-bottom:1px solid var(--rule);margin-bottom:2.5mm}}
ol.rules>li::before{{content:counter(r);position:absolute;left:0;top:-1.5mm;font:400 20pt/1 'Libre Caslon Display';color:var(--rust)}}
ol.qs li{{margin-bottom:1.6mm}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:2mm 0}}
.col{{border-top:2px solid var(--ink);padding-top:1mm}} .col.no{{border-top-color:var(--rust)}}
.col h3{{margin-top:1mm}} .col ul{{padding-left:4mm;font-size:9.2pt}}
.box{{background:var(--panel);border-left:3px solid var(--green);padding:2.5mm 3.5mm;margin:3mm 0}}
.box.warn{{border-left-color:#C49A2C}} .box.red{{border-left-color:var(--rust);background:#F6E3D6}}
.box h3{{margin-top:0}} .box p:last-child{{margin-bottom:0}}
table{{border-collapse:collapse;width:100%}}
table.map td,table.map th{{border-bottom:1px solid var(--rule);padding:1.6mm 1.5mm;vertical-align:top;text-align:left;font-size:9pt}}
table.map th{{font:700 8pt 'Figtree';text-transform:uppercase;letter-spacing:.06em;color:var(--mute);border-bottom:1.5px solid var(--ink)}}
table.map td:first-child{{font-family:'Libre Caslon Text',serif;font-style:italic;width:44%}}
table.stages td{{border-bottom:1px solid var(--rule);padding:1.4mm;font-size:9.4pt}}
table.stages td.n{{width:8mm;font:400 15pt/1 'Libre Caslon Display';color:var(--rust);text-align:center}}
.withshot{{display:grid;grid-template-columns:1fr 36mm;gap:4mm;align-items:start}}
figure{{margin:0}}
.shot img{{width:100%;display:block;border:1px solid var(--rule2);border-radius:3.5mm}}
.shot figcaption,.cv-fig figcaption{{font-size:7.4pt;line-height:1.3;color:var(--mute);margin-top:1.2mm}}
h3.tool{{font:400 14pt/1.15 'Libre Caslon Display',serif;margin:2mm 0 2mm;border-top:1px solid var(--ink);padding-top:2mm}}
h3.tool .url{{display:block;font-size:8.6pt;margin-top:1mm}}
.case{{margin-bottom:4mm}}
.case h3{{font:400 14pt/1.15 'Libre Caslon Display',serif;margin:0 0 2mm;display:flex;gap:2.5mm;align-items:baseline}}
.cn{{flex:none;display:inline-block;width:7mm;height:7mm;border:1px solid var(--rust);color:var(--rust);border-radius:50%;text-align:center;font:700 9pt/6.6mm 'Figtree'}}
.who{{font:italic 400 10pt/1.45 'Libre Caslon Text',serif;background:var(--panel2);padding:2mm 3mm;border-radius:2mm}}
ul.ticks{{list-style:none;padding-left:0}} ul.ticks li{{padding-left:5mm;position:relative}} ul.ticks li::before{{content:'→';position:absolute;left:0;color:var(--rust)}}
table.form{{table-layout:fixed}} table.form td{{border:1px solid var(--rule2);padding:1.6mm 2mm;font-size:8.6pt;height:9mm;vertical-align:top;background:#fff}}
table.form td:nth-child(odd){{background:var(--panel2);font-weight:600}} table.form tr:first-child td:nth-child(1){{width:27%}} table.form tr:first-child td:nth-child(3){{width:20%}}
table.form tr.tall td{{height:34mm}} table.form tr.mid td{{height:14mm}}
dl.gloss{{margin:0}} dl.gloss dt{{font-weight:700;margin-top:2mm}} dl.gloss dd{{margin:0 0 0 0;color:var(--ink)}}
.toc{{font:400 10.5pt/1.5 'Libre Caslon Text',serif;padding-left:6mm}} .toc a{{color:var(--ink)}}
.cv-top{{display:flex;align-items:center;gap:3mm}} .cv-top svg{{width:11mm;height:11mm}}
.cv-org{{font:400 13pt 'Libre Caslon Display',serif}}
.cv-eb{{font:700 8pt 'Figtree';letter-spacing:.14em;text-transform:uppercase;color:var(--rust);margin-top:10mm}}
.cv-title{{font-size:27pt;margin:2mm 0 3mm}}
.cv-tagline{{font:italic 400 15pt/1.2 'Libre Caslon Display',Georgia,serif;border-left:1.6pt solid #8F4422;padding:.3mm 0 .5mm 3mm;margin:0 0 3mm;color:var(--ink)}}
.cv-sub{{font:italic 400 11.5pt/1.4 'Libre Caslon Text',serif;color:var(--mute)}}
.cv-fig img{{width:100%;display:block}}
.cv-foot{{font:600 8.5pt 'Figtree';color:var(--mute);border-top:1px solid var(--ink);padding-top:2mm}}
.back h2{{margin-top:8mm}} .eng{{margin-top:6mm;font:600 9pt 'Figtree';color:var(--rust)}}
"""

PRINT = """
@page{size:A5;margin:13mm 13mm 27mm 13mm;
 @bottom-left{content:counter(page) "  ·  IMR · FOOTTEXT · theimr.org";white-space:pre;font:600 7pt 'Figtree',sans-serif;color:#5B5446;vertical-align:top;padding-top:6mm}}
@page:first{margin:0;@bottom-left{content:none}}
html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#fff}
body{font-size:9.4pt;line-height:1.4}
.lead{font-size:10.8pt}
h2{font-size:18pt}
table.form td{height:7.6mm;padding:1.2mm 2mm}
table.form td{height:6.6mm;padding:1mm 2mm;font-size:8.2pt}
table.form tr.tall td{height:20mm} table.form tr.mid td{height:9mm}
table.map td,table.map th{padding:1.1mm 1.2mm;font-size:8.5pt}
table.stages td{padding:.9mm 1.2mm;font-size:8.8pt} table.stages td.n{font-size:12pt}
ol.qs li{margin-bottom:.9mm}
dl.gloss dt{margin-top:1.3mm} dl.gloss{font-size:8.8pt}
.col ul{font-size:8.7pt} .col li{margin-bottom:.8mm}
.cover{height:210mm;padding:12mm 13mm 10mm;display:flex;flex-direction:column;break-after:page;background:var(--paper)}
.cover .cv-fig{margin:auto 0 5mm}
.pg{break-before:page}

.back{break-before:page}
.case,.box,table.form,.withshot,ol.rules>li,h3{break-inside:avoid}
h2,h3{break-after:avoid}
"""

WEB = """
a{text-decoration:underline;text-underline-offset:.15em}
body{font-size:17px;line-height:1.55;max-width:44rem;margin:0 auto;padding:1.2rem 1.1rem 4rem}
h2{font-size:2rem;margin-top:2.4rem} .num{font-size:2.6rem;margin-top:2.6rem}
.withshot{grid-template-columns:1fr 12rem}
@media (max-width:560px){.withshot,.two{grid-template-columns:1fr}.shot{max-width:15rem}}
.cover{padding-bottom:1rem}
.cv-title{font-size:2.4rem}
.dl{display:flex;flex-wrap:wrap;gap:.6rem;margin:1.2rem 0}
.btn{display:inline-block;border:1.5px solid var(--ink);color:var(--ink);border-radius:999px;padding:.45rem 1rem;font:600 .95rem 'Figtree'}
.btn.ghost{border-color:var(--rule2)}
.topbar{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--rule);padding-bottom:.6rem;margin-bottom:1rem;font:600 .95rem 'Figtree'}
.topbar a{color:var(--ink)}
table.form td{height:2.2rem} table.form tr.tall td{height:7rem}
.ui{font-size:.82em}
"""

META = {
    'id': dict(title='Buku Saku Pendamping Lapangan IMR', pdf='imr-buku-saku-pendamping-lapangan.pdf',
               desc='Panduan langkah demi langkah bagi pendamping lapangan IMR yang bukan ahli hukum: cara memakai basis data theimr.org untuk membantu pekerja migran dan keluarganya, dengan lima contoh kasus.',
               other='en', other_label='English', dl='Unduh PDF (A5, bisa dicetak)', print_tip='Untuk mencetak sebagai buklet, pilih "Buklet" di pengaturan printer.',
               home='Beranda IMR', foot='Buku saku pendamping lapangan', mat='Semua bahan unduhan'),
    'en': dict(title='IMR Field Staff Handbook', pdf='imr-field-staff-handbook.pdf',
               desc='A step-by-step handbook for IMR field staff who are not lawyers: how to use the theimr.org databases to help migrant workers and their families, with five worked cases.',
               other='id', other_label='Bahasa Indonesia', dl='Download PDF (A5, printable)', print_tip='To print as a booklet, choose "Booklet" in your printer settings.',
               home='IMR home', foot='Field staff handbook', mat='All materials'),
}


def content(lang):
    html = (HERE / f'content_{lang}.html').read_text(encoding='utf-8')
    boat = BOAT.replace('class="boat"', 'class="boat" width="42" height="42"')
    return html.replace('{BOAT}', boat)


def print_html(lang):
    m = META[lang]
    css = FONTS.replace('FONTDIR', 'fonts') + BASE + PRINT.replace('FOOTTEXT', m['foot'])
    return (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{m["title"]}</title>'
            f'<meta name="author" content="Institute for Migrant Rights"><meta name="description" content="{m["desc"]}">'
            f'<style>{css}</style></head><body>{content(lang)}</body></html>')


def web_html(lang, asset='/field-guide/assets'):
    """Stand-alone page on theimr.org: the same text, readable on phones, with the PDF download."""
    m = META[lang]
    o = META[m['other']]
    css = FONTS.replace('FONTDIR', '/assets/fonts') + BASE + WEB
    body = content(lang).replace('src="shots/', f'src="{asset}/').replace('src="ship-relief-1899.jpg"', f'src="{asset}/ship-relief-1899.jpg"')
    body = body.replace('<img ', '<img loading="lazy" ')
    self_url = '/field-guide/' if lang == 'en' else '/field-guide/id/'
    other_url = '/field-guide/id/' if lang == 'en' else '/field-guide/'
    pdf = f'/materials/files/{m["pdf"]}'
    dl = (f'<div class="dl"><a class="btn" href="{pdf}" download>{m["dl"]}</a>'
          f'<a class="btn ghost" href="{other_url}" hreflang="{m["other"]}" lang="{m["other"]}">{m["other_label"]}</a>'
          f'<a class="btn ghost" href="/materials/">{m["mat"]}</a></div><p class="small">{m["print_tip"]}</p>')
    body = body.replace('<p class="cv-foot">', dl + '<p class="cv-foot">', 1)
    top = (f'<div class="topbar" data-noi18n><a href="/">{m["home"]}</a>'
           f'<a href="{other_url}" hreflang="{m["other"]}" lang="{m["other"]}">{m["other_label"]}</a></div>')
    head = (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{m["title"]}</title><meta name="description" content="{m["desc"]}">'
            f'<link rel="canonical" href="https://theimr.org{self_url}">'
            f'<link rel="alternate" hreflang="en" href="https://theimr.org/field-guide/">'
            f'<link rel="alternate" hreflang="id" href="https://theimr.org/field-guide/id/">'
            f'<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
            f'<meta property="og:title" content="{m["title"]}"><meta property="og:description" content="{m["desc"]}">'
            f'<style>{css}</style></head>')
    # The handbook has its own page for each language, so the site's EN | ID choice opens the other page
    # instead of translating this one: ?lang= or a saved Indonesian choice on the English page, a tap on
    # the site's language switch, or a tap on this page's own link (which also saves the choice).
    swap = ('<script>(function(){var L="%s",O="%s",K="imr-lang";'
            'function go(l){try{localStorage.setItem(K,l)}catch(e){}if(l!==L)location.replace(l==="id"?"/field-guide/id/":"/field-guide/")}'
            'var q=new URLSearchParams(location.search).get("lang"),s=null;try{s=localStorage.getItem(K)}catch(e){}'
            'if(q==="en"||q==="id"){if(q!==L)go(q)}else if(L==="en"&&s==="id")location.replace("/field-guide/id/");'
            'document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-sl]");'
            'if(b&&(b.dataset.sl==="en"||b.dataset.sl==="id")){e.preventDefault();e.stopPropagation();go(b.dataset.sl);return}'
            'var a=e.target.closest&&e.target.closest("a[hreflang]");if(a&&a.getAttribute("hreflang")===O){try{localStorage.setItem(K,O)}catch(x){}}},true)'
            '})();</script>') % (lang, m['other'])
    head = head.replace('</head>', swap + '</head>', 1)
    return f'{head}<body data-noi18n data-imr-lang-fixed="{lang}"><main data-pagefind-body lang="{lang}">{top}{body}</main></body></html>'


def main():
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for lang in ('id', 'en'):
        (out / f'print-{lang}.html').write_text(print_html(lang), encoding='utf-8')
    root = HERE.parents[1]
    fonts = HERE / 'fonts' if (HERE / 'fonts').exists() else root / 'site' / 'assets' / 'fonts'
    ship = HERE / 'ship-relief-1899.jpg' if (HERE / 'ship-relief-1899.jpg').exists() else root / 'site' / 'images' / 'borobudur' / 'ship-relief-1899.jpg'
    if out.resolve() != HERE.resolve():
        shutil.copytree(HERE / 'shots', out / 'shots', dirs_exist_ok=True)
        shutil.copytree(fonts, out / 'fonts', dirs_exist_ok=True)
        shutil.copy2(ship, out / 'ship-relief-1899.jpg')
    if len(sys.argv) > 2:
        site = pathlib.Path(sys.argv[2])
        (site / 'id').mkdir(parents=True, exist_ok=True)
        (site / 'index.html').write_text(web_html('en'), encoding='utf-8')
        (site / 'id' / 'index.html').write_text(web_html('id'), encoding='utf-8')
        a = site / 'assets'; a.mkdir(exist_ok=True)
        for f in (HERE / 'shots').glob('*.jpg'):
            # web copies as small JPEGs
            from PIL import Image
            im = Image.open(f).convert('RGB'); im.thumbnail((390, 700)); im.save(a / f.name, quality=80, optimize=True)
        from PIL import Image
        im = Image.open(ship).convert('RGB'); im.thumbnail((900, 900)); im.save(a / 'ship-relief-1899.jpg', quality=80, optimize=True)
        for p in (site / 'index.html', site / 'id' / 'index.html'):
            pass
    print('built', out)


if __name__ == '__main__':
    main()
