#!/usr/bin/env python3
"""Give report.html and report-id.html the magazine look of theimr.org (2 Dec 2026): cream paper, Libre Caslon
Display headlines, Figtree text, outline buttons, Borobudur boat icon, Borobudur ship relief (Rijksmuseum, CC0)
instead of the drawn tea hills. Idempotent; rerun after refresh_counts.py. Font files and ship-relief-1899.jpg
must sit next to the HTML. Shared tokens: /mnt/project-files/outreach-look/magazine_print.py (copied below)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SERIF = "'Libre Caslon Display',Georgia,'Times New Roman',serif"
BOAT = ('<svg class="boat" viewBox="0 0 64 64" aria-hidden="true"><clipPath id="boatr"><rect width="64" height="64" rx="14"/></clipPath>'
        '<g clip-path="url(#boatr)"><rect width="64" height="64" fill="#F2EADB"/><path d="M10 41 Q32 50 54 41 L51 46 Q32 54 13 46 Z" fill="#2E2116"/>'
        '<path d="M30 40 L24 12 L39 37 Z" fill="#2E2116"/><path d="M34 40 L42 18 L47 38 Z" fill="#2E2116"/><path d="M7 49 H57" stroke="#2E2116" stroke-width="1.6"/>'
        '<path d="M4 56 Q12 52 20 56 T36 56 T52 56 T68 56" stroke="#1E6B4A" stroke-width="2.2" fill="none"/></g></svg>')
CSS = """<style id="imr-mag">
@font-face{font-family:'Libre Caslon Display';src:url(libre-caslon-display-latin.woff2) format('woff2');font-weight:400}
@font-face{font-family:'Libre Caslon Text';src:url(libre-caslon-text-italic-latin.woff2) format('woff2');font-weight:400;font-style:italic}
:root{--ink:#2E2116;--mut:#5B5446;--acc:#1E6B4A;--dark:#134A33;--rule:#DCCDB4;--pan:#F2EADB;--bg:#F7F0E3;--lt:#EADFCB}
.page{background:#FBF6EC}
h1,h2,.tile b{font-family:SERIF;font-weight:400!important;letter-spacing:-.005em!important}
h3{color:var(--ink)}
.cover{background:#FBF6EC;color:#2E2116}
.cover .top{padding-top:20mm}
.cover .brand{font-family:SERIF;font-weight:400;font-size:16pt;border-bottom:.5pt solid #DCCDB4;padding-bottom:4mm}
.cover .brand i{display:none}.cover .brand .boat{width:12mm;height:12mm}
.cover h1{font-size:54pt;margin-top:22mm}
.cover h1 span{color:#1E6B4A;font-style:italic}
.cover .sub{color:#3E463A}
.cover .quote{color:#2E2116;border-left-color:#1E6B4A;font-family:'Libre Caslon Text',Georgia,serif}
.cover .art{left:22mm;right:22mm;bottom:22mm;height:96mm}
.cover .art img{object-fit:cover;object-position:center 55%}
.cover .addr{color:#2E2116;bottom:10mm}
.cover .cap{position:absolute;right:22mm;bottom:16mm;font-size:7.5pt;color:#5B5446}
.tile{background:none;border-left:.6pt solid #C9B898;border-radius:0}
.tile b{color:#2E2116;font-size:28pt}
.box{background:#F2EADB;border-radius:0}
.cite{background:none;border:0;border-top:.8pt solid #2E2116;border-radius:0;padding-left:0}
.back{background:#FBF6EC}
.back .art{display:none}
.foot{border-top-color:#2E2116}
</style>""".replace("SERIF", SERIF)
CAP = {"en": "Ship relief at Borobudur, 9th century. Print, 1899 · Rijksmuseum, CC0",
       "id": "Relief kapal di Borobudur, abad ke-9. Cetakan, 1899 · Rijksmuseum, CC0"}
for name, lang in (("report.html", "en"), ("report-id.html", "id")):
    p = os.path.join(HERE, name); t = open(p, encoding="utf-8").read()
    if 'id="imr-mag"' not in t:
        t = t.replace("</head>", CSS + "\n</head>", 1)
        t = t.replace('<div class="brand"><i>IMR</i>', '<div class="brand"><i>IMR</i>' + BOAT, 1)
        t = t.replace('<div class="art"><img src="hills-1.svg" alt=""></div>',
                      '<div class="art"><img src="ship-relief-1899.jpg" alt=""></div><p class="cap">' + CAP[lang] + '</p>', 1)
    open(p, "w", encoding="utf-8").write(t)
    print(name, "ok")
