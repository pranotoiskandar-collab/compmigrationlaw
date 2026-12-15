"""A "Where next?" band with three clear next clicks, on the pages visitors land on most.

GoatCounter (Dec 2026) shows People, the homepage and the corridor pages as top landing pages, with
little onward clicking. This step places one band just before the footer ridge on:
  /people.html, the homepage, every /corridors/<o>-to-<d>/ page and every /id/koridor/<o>-ke-<d>/ page.
Cards: get help (Ask IMR / Legal Clinic), use the data (databases), join us (volunteer).
The order fits the page: help first on corridor pages and the homepage, volunteering first on People.
English pages are translated by lang.js (strings in id-extra.json); /id/koridor/ pages get Indonesian
directly. Safe to run more than once. The HTML in the repository is not changed.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import SITE  # noqa: E402

MARK = 'class="imr-next"'
CARDS = {
    "help": {
        "en": ("Need help with a problem at work abroad?",
               "Ask IMR in your own language, or let our free Legal Clinic help you take it further.",
               "/legal-clinic/", "Ask IMR"),
        "id": ("Butuh bantuan untuk masalah kerja di luar negeri?",
               "Tanyakan kepada IMR dalam bahasa anda, atau minta bantuan Klinik Hukum kami yang gratis.",
               "/legal-clinic/?lang=id", "Tanya IMR"),
    },
    "data": {
        "en": ("Look up the law and the court decisions",
               "Search thousands of court decisions and the laws of each country, with links to official sources.",
               "/databases/", "Explore the databases"),
        "id": ("Cari hukum dan putusan pengadilan",
               "Telusuri ribuan putusan pengadilan dan hukum setiap negara, dengan tautan ke sumber resmi.",
               "/databases/?lang=id", "Buka basis data"),
    },
    "join": {
        "en": ("Help us read the cases",
               "Students, lawyers and translators can volunteer with IMR, even for an hour a week.",
               "/support/volunteer/", "Volunteer with IMR"),
        "id": ("Bantu kami membaca putusan",
               "Mahasiswa, advokat dan penerjemah dapat menjadi relawan IMR, walau hanya satu jam seminggu.",
               "/support/volunteer/?lang=id", "Jadi relawan IMR"),
    },
}
TITLE = {"en": "Where next?", "id": "Langkah berikutnya"}


def band(order, lang):
    cards = []
    for key in order:
        h, p, href, label = CARDS[key][lang]
        cards.append(
            f'<div style="border-top:2px solid #1E6B4A;padding-top:14px;display:flex;flex-direction:column">'
            f'<h3 style="margin:0;font-weight:500;font-size:21px;line-height:1.3">{h}</h3>'
            f'<p style="margin:8px 0 14px;font-size:16px;line-height:1.5;flex:1">{p}</p>'
            f'<a href="{href}" style="align-self:flex-start;display:inline-block;padding:10px 16px;border:1.5px solid #1E6B4A;'
            f'color:#1E6B4A;text-decoration:none;font-family:\'Figtree\',sans-serif;font-weight:600;font-size:15px">'
            f'{label} →</a></div>')
    return (f'<section {MARK} aria-labelledby="imr-next-h" style="padding:56px 0 8px">'
            f'<div style="max-width:1120px;margin:0 auto;padding:0 24px">'
            f'<h2 id="imr-next-h" style="margin:0;padding-bottom:12px;border-bottom:1px solid #B2C7BC;'
            f'font-family:\'Figtree\',sans-serif;font-size:13px;font-weight:600;letter-spacing:0.14em;'
            f'text-transform:uppercase;color:#1E6B4A">{TITLE[lang]}</h2>'
            f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));'
            f'gap:28px 40px;margin-top:24px">{"".join(cards)}</div></div></section>\n')


def place(path, order, lang):
    s = path.read_text(encoding="utf-8")
    if MARK in s:
        return False
    i = s.find('<div class="imr-ridge"')
    if i < 0:
        i = s.find("<footer")
    if i < 0:
        return False
    path.write_text(s[:i] + band(order, lang) + s[i:], encoding="utf-8")
    return True


done = 0
targets = [(SITE / "people.html", ("join", "data", "help"), "en"),
           (SITE / "index.html", ("help", "data", "join"), "en")]
targets += [(p, ("help", "data", "join"), "en") for p in sorted((SITE / "corridors").glob("*/index.html"))]
targets += [(p, ("help", "data", "join"), "id") for p in sorted((SITE / "id" / "koridor").glob("*/index.html"))]
for path, order, lang in targets:
    if path.exists() and place(path, order, lang):
        done += 1
print(f"  next steps: band added to {done} pages")
