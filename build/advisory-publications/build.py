"""Advisory board publications on /publications.html#advisory-board.

Reads works.csv (one row per work) and members.csv (one line on why each
member's work matters to IMR, EN + ID), writes the section between the
advisory-works markers in site/publications.html, and adds the Indonesian
strings to site/assets/lang.js. Safe to rerun.

access: free = full text free online; free-author = free author's copy;
imr = IMR Press book; library = not free online.
Order inside each member: free first, then IMR Press, then library.
Members follow the order of the People page.

Run from the repository root: python3 build/advisory-publications/build.py
"""
import csv
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PAGE = os.path.join(ROOT, "site", "publications.html")
LANG = os.path.join(ROOT, "site", "assets", "lang.js")

MEMBERS = ["Abdullahi Ahmed An-Na’im", "Jagdish Bhagwati", "Hilary Charlesworth", "Tom Ginsburg",
           "Rhoda E. Howard-Hassmann", "Beth Lyon"]
# Nicola Piper left the board in Dec 2026 (now under former members on the People page);
# her rows stay in works.csv and members.csv but are not shown.
ORDER = {"free": 0, "free-author": 1, "imr": 2, "library": 3}
BADGE = {
    "free": ("Free to read", "background: #1E6B4A; color: #FFFFFF"),
    "free-author": ("Free to read (author’s copy)", "background: #1E6B4A; color: #FFFFFF"),
    "imr": ("IMR Press", "background: #EAE2D4; color: #172D24"),
    "library": ("Library or bookshop", "background: #FFFFFF; color: #2E493D; border: 1px solid #B2C7BC"),
}
INTRO = ("The members of IMR’s advisory board have spent their careers on the questions behind our databases: "
         "who holds rights after crossing a border, how the law protects migrant workers or leaves them out, "
         "and how legal ideas travel from one country to another. Below are works of theirs that bear on IMR’s work. "
         "Most are free to read online, so a field worker in Cianjur, a student in Manila or a lawyer in Kuala Lumpur "
         "can read them without a library subscription. We list those first.")
LEGEND = ("Free to read: the link opens the full text at no cost. Author’s copy: the author’s final manuscript, "
          "which may differ slightly from the printed version. Library or bookshop: not free online.")

ID = {
    "Advisory board": "Dewan Penasihat",
    "From our advisory board": "Dari Dewan Penasihat kami",
    "Read our advisory board": "Bacaan dari Dewan Penasihat kami",
    INTRO: ("Para anggota Dewan Penasihat IMR telah menekuni sepanjang kariernya persoalan-persoalan yang mendasari "
            "basis data kami: siapa yang memiliki hak setelah melintasi perbatasan, bagaimana hukum melindungi pekerja "
            "migran atau justru mengabaikan mereka, dan bagaimana gagasan hukum berpindah dari satu negara ke negara lain. "
            "Berikut karya-karya mereka yang berkaitan dengan kerja IMR. Sebagian besar dapat dibaca gratis secara daring, "
            "sehingga pendamping lapangan di Cianjur, mahasiswa di Manila, atau advokat di Kuala Lumpur dapat membacanya "
            "tanpa berlangganan perpustakaan. Karya-karya itu kami cantumkan lebih dahulu."),
    LEGEND: ("Gratis dibaca: tautan membuka teks lengkap tanpa biaya. Salinan penulis: naskah akhir dari penulis, "
             "yang mungkin sedikit berbeda dari versi cetaknya. Perpustakaan atau toko buku: tidak tersedia gratis secara daring."),
    "Free to read": "Gratis dibaca",
    "Free to read (author’s copy)": "Gratis dibaca (salinan penulis)",
    "Library or bookshop": "Perpustakaan atau toko buku",
    "IMR Press, in Indonesian": "IMR Press, dalam bahasa Indonesia",
    "Online database of the Comparative Constitutions Project, which he co-directs":
        "Basis data daring Comparative Constitutions Project, yang ikut ia pimpin",
    "Read their work, most of it free online": "Baca karya mereka, sebagian besar gratis secara daring",
}


def esc(s):
    return html.escape(s, quote=False)


def id_authors(a):
    for en, idn in (("co-edited with ", "disunting bersama "), ("translated by ", "diterjemahkan oleh "), ("with ", "bersama ")):
        if a.startswith(en):
            return idn + a[len(en):]
    return None


def build():
    works = list(csv.DictReader(open(os.path.join(HERE, "works.csv"), encoding="utf-8")))
    why = {r["member"]: r for r in csv.DictReader(open(os.path.join(HERE, "members.csv"), encoding="utf-8"))}
    strings = dict(ID)
    cards = []
    for m in MEMBERS:
        rows = sorted([w for w in works if w["member"] == m], key=lambda w: ORDER[w["access"]])
        if not rows:
            continue
        strings[why[m]["why"]] = why[m]["why_id"]
        items = []
        for w in rows:
            label, style = BADGE[w["access"]]
            title = f"<i>{esc(w['title'])}</i>" if w["access"] in ("imr", "library") else f"“{esc(w['title'])}”"
            if w["url"]:
                ext = "" if w["url"].startswith("/") else ' rel="noopener"'
                title = f'<a href="{html.escape(w["url"])}"{ext} style="color: #172D24">{title}</a>'
            who = ""
            if w["authors"]:
                who = f'<span style="display: block; font-family: \'Figtree\', sans-serif; font-size: 14px; color: #2E493D">{esc(w["authors"])}</span>'
                t = id_authors(w["authors"])
                if t:
                    strings[w["authors"]] = t
            items.append(
                '<li style="margin: 14px 0 0; padding: 0; list-style: none">'
                f'<span style="display: inline-block; padding: 2px 8px; font-family: \'Figtree\', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; {style}">{label}</span>'
                f'<span style="display: block; margin-top: 6px; font-size: 17px; line-height: 1.35">{title}</span>{who}'
                f'<span style="display: block; font-family: \'Figtree\', sans-serif; font-size: 14px; color: #4A5E54">{esc(w["citation"])}</span></li>')
        cards.append(
            f'<div><h3 style="margin: 0; font-weight: 500; font-size: 22px">{esc(m)}</h3>'
            f'<p style="margin: 6px 0 0; font-size: 16px; color: #2E493D">{esc(why[m]["why"])}</p>'
            f'<ul style="margin: 0; padding: 0">{"".join(items)}</ul></div>')

    section = f"""<!-- advisory-works:start -->
<section id="advisory-board" style="padding: 0 0 80px; scroll-margin-top: 16px">
<div style="max-width: 1120px; margin: 0 auto; padding: 40px 24px 0; border-top: 1px solid #B2C7BC">
<div style="max-width: 760px">
<p style="margin: 0; font-family: 'Figtree', sans-serif; font-size: 13px; letter-spacing: 0.18em; text-transform: uppercase; color: #1E6B4A">From our advisory board</p>
<h2 style="margin: 12px 0 0; font-weight: 400; font-size: 36px; line-height: 1.2">Read our advisory board</h2>
<p style="margin: 16px 0 0; color: #2E493D">{esc(INTRO)}</p>
<p style="margin: 12px 0 0; font-family: 'Figtree', sans-serif; font-size: 14px; color: #4A5E54">{esc(LEGEND)}</p>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(320px,100%),1fr)); gap: 40px 48px; margin-top: 40px">
{chr(10).join(cards)}
</div>
</div>
</section>
<!-- advisory-works:end -->
"""
    page = open(PAGE, encoding="utf-8").read()
    if "<!-- advisory-works:start -->" in page:
        page = re.sub(r"<!-- advisory-works:start -->.*?<!-- advisory-works:end -->\n", lambda _: section, page, flags=re.S)
    else:
        anchor = '<section style="background: #DCE8E1; padding: 72px 0; border-top: 1px solid #B2C7BC">'
        assert page.count(anchor) == 1
        page = page.replace(anchor, section + "\n" + anchor)
    nav_old = 'Books</a></p>\n</div>\n</section>'
    if 'href="#advisory-board"' not in page:
        link = ('<a href="#advisory-board" style="color: #172D24; font-family: \'Figtree\', sans-serif; font-size: 15px; '
                'font-weight: 600; text-decoration: underline; text-underline-offset: 5px">Advisory board</a>')
        assert page.count(nav_old) == 1
        page = page.replace(nav_old, "Books</a>" + link + "</p>\n</div>\n</section>")
    open(PAGE, "w", encoding="utf-8").write(page)

    js = open(LANG, encoding="utf-8").read()
    head = "window.SITE_I18N="
    d, end = json.JSONDecoder().raw_decode(js, len(head))
    added = 0
    for k, v in strings.items():
        if d["id"].get(k) != v:
            d["id"][k] = v
            added += 1
    js = head + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + js[end:]
    open(LANG, "w", encoding="utf-8").write(js)
    print(f"{sum(1 for _ in cards)} members, {len(works)} works, {added} ID strings added/updated")


if __name__ == "__main__":
    build()
