"""Build site/alumni.html from site/people.html's shell and the list in alumni.csv.

Run from the repo root:  python3 build/alumni/build_alumni.py
alumni.csv columns: group (staff|students|volunteers), name, role, affiliation, years, link
Only names Pranoto has approved go in alumni.csv. Indonesian strings for the page
are added to site/assets/lang.js (roles and affiliations stay as written unless an
ID translation is given in ROLE_ID below).
"""
import csv, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(ROOT, "site")
HERE = os.path.dirname(os.path.abspath(__file__))

GROUPS = [
    ("staff", "Former staff", "Mantan staf"),
    ("students", "Interns and visiting students", "Peserta magang dan mahasiswa tamu"),
    ("volunteers", "Volunteers", "Relawan"),
]
ROLE_ID = {
    "Intern": "Peserta magang",
    "Legal intern": "Peserta magang hukum",
    "Research intern": "Peserta magang riset",
    "Visiting student": "Mahasiswa tamu",
    "Volunteer": "Relawan",
    "Research assistant": "Asisten peneliti",
    "Volunteer researcher": "Peneliti relawan",
    "Research and publications; Executive Assistant Editor, Indonesian Journal of International & Comparative Law": "Riset dan publikasi; Asisten Editor Eksekutif, Indonesian Journal of International & Comparative Law",
}
STRINGS = {
    "Alumni": "Alumni",
    "Alumni · Institute for Migrant Rights": "Alumni · Institute for Migrant Rights",
    "People who have worked with IMR since 2007: former staff, interns and visiting students from law schools, and volunteers. We thank them all.":
        "Mereka yang pernah bekerja bersama IMR sejak 2007: mantan staf, peserta magang dan mahasiswa tamu dari berbagai fakultas hukum, serta para relawan. Kami berterima kasih kepada mereka semua.",
    "Listed below are some of those who have worked or interned with us. Others include law students from Cornell, Columbia and Duke.":
        "Berikut sebagian dari mereka yang pernah bekerja atau magang bersama kami. Selain mereka, ada pula mahasiswa hukum dari Cornell, Columbia, dan Duke.",
    "Current people →": "Orang-orang kami saat ini →",
    "Did you work with IMR?": "Pernah bekerja bersama IMR?",
    "This list is not complete yet. If you worked, studied or volunteered with us and would like to be listed, or would like a correction, write to":
        "Daftar ini belum lengkap. Jika anda pernah bekerja, belajar, atau menjadi relawan bersama kami dan ingin dicantumkan, atau ingin mengusulkan koreksi, silakan tulis ke",
    "Alumni: people who have worked with IMR →": "Alumni: mereka yang pernah bekerja bersama IMR →",
}
for _, en, idn in GROUPS:
    STRINGS[en] = idn
STRINGS.update(ROLE_ID)

H2 = ('<h2 style="margin: 0; padding-bottom: 12px; border-bottom: 1px solid #B2C7BC; '
      "font-family: 'Figtree', sans-serif; font-size: 13px; font-weight: 600; letter-spacing: 0.14em; "
      'text-transform: uppercase; color: #1E6B4A">{}</h2>')
SMALL = "margin: 6px 0 0; font-family: 'Figtree', sans-serif; font-size: 15px"


def e(s):
    return html.escape(s, quote=False)


def card(r):
    out = ['<div>', f'<h3 style="margin: 0; font-weight: 500; font-size: 22px">{e(r["name"])}</h3>']
    if r.get("role"):
        out.append(f'<p style="margin: 2px 0 0; font-style: italic; color: #2E493D">{e(r["role"])}</p>')
    if r.get("affiliation"):
        out.append(f'<p style="margin: 8px 0 0">{e(r["affiliation"])}</p>')
    if r.get("years"):
        out.append(f'<p style="{SMALL}">{e(r["years"])}</p>')
    if r.get("link"):
        out.append(f'<p style="{SMALL}"><a href="{html.escape(r["link"])}" rel="noopener" style="color: #1E6B4A">Profile</a></p>')
    out.append('</div>')
    return "".join(out)


def main():
    rows = []
    path = os.path.join(HERE, "alumni.csv")
    with open(path, encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("name") or "").strip()]

    people = open(os.path.join(SITE, "people.html"), encoding="utf-8").read()
    start = people.index('<section style="padding: 88px 0 56px">')
    end = people.index('<div class="imr-ridge"')
    head, tail = people[:start], people[end:]

    head = head.replace("<title>People · Institute for Migrant Rights</title>",
                        "<title>Alumni · Institute for Migrant Rights</title>")
    head = head.replace('content="People · Institute for Migrant Rights"', 'content="Alumni · Institute for Migrant Rights"')
    desc_old = "The people of the Institute for Migrant Rights: leadership, Legal Clinic volunteers, researchers and advisory board."
    desc_new = "People who have worked with the Institute for Migrant Rights: former staff, interns, visiting law students and volunteers."
    head = head.replace(desc_old, desc_new)
    head = head.replace("https://theimr.org/people.html", "https://theimr.org/alumni.html")
    # People stays highlighted in the menu, as this is a sub-page of People.

    body = ['<section style="padding: 88px 0 56px">',
            '<div style="max-width: 760px; margin: 0 auto; padding: 0 24px; text-align: center">',
            "<p style=\"margin: 0; font-family: 'Figtree', sans-serif; font-size: 13px; letter-spacing: 0.18em; text-transform: uppercase; color: #1E6B4A\"><a href=\"people.html\" style=\"color: #1E6B4A; text-decoration: none\">People</a></p>",
            '<h1 style="margin: 16px 0 0; font-weight: 400; font-size: 54px; line-height: 1.1">Alumni</h1>',
            '<p style="margin: 18px 0 0; font-size: 19px; color: #2E493D">People who have worked with IMR since 2007: former staff, interns and visiting students from law schools, and volunteers. We thank them all.</p>',
            '<p style="margin: 12px 0 0; font-size: 17px; color: #2E493D">Listed below are some of those who have worked or interned with us. Others include law students from Cornell, Columbia and Duke.</p>',
            "<p style=\"margin: 14px 0 0; font-family: 'Figtree', sans-serif; font-size: 16px; font-weight: 600\"><a href=\"people.html\">Current people →</a></p>",
            '</div>', '</section>', '']
    for key, label, _ in GROUPS:
        group = [r for r in rows if r["group"].strip() == key]
        if not group:
            continue
        group.sort(key=lambda r: (r.get("sort") or r["name"]).lower())
        body += ['<section style="padding: 0 0 72px">',
                 '<div style="max-width: 1120px; margin: 0 auto; padding: 0 24px">',
                 H2.format(e(label)),
                 '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(240px,100%),1fr)); gap: 28px 40px; margin-top: 24px; font-size: 17px">']
        body += [card(r) for r in group]
        body += ['</div>', '</div>', '</section>', '']
    body += ['<section style="background: #EAE2D4; padding: 56px 0">',
             '<div style="max-width: 760px; margin: 0 auto; padding: 0 24px; text-align: center">',
             '<h2 style="margin: 0; font-weight: 400; font-size: 32px">Did you work with IMR?</h2>',
             '<p style="margin: 14px 0 0; font-size: 18px">This list is not complete yet. If you worked, studied or volunteered with us and would like to be listed, or would like a correction, write to <a href="mailto:secretariat@theimr.org">secretariat@theimr.org</a>.</p>',
             '</div>', '</section>', '']
    open(os.path.join(SITE, "alumni.html"), "w", encoding="utf-8").write(head + "\n".join(body) + "\n" + tail)

    # Indonesian strings
    lj = os.path.join(SITE, "assets", "lang.js")
    src = open(lj, encoding="utf-8").read()
    prefix = 'window.SITE_I18N={"id":{'
    assert src.startswith(prefix)
    add = {k: v for k, v in STRINGS.items() if json.dumps(k, ensure_ascii=False) + ":" not in src}
    if add:
        ins = ",".join(json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) for k, v in add.items())
        src = prefix + ins + "," + src[len(prefix):]
        open(lj, "w", encoding="utf-8").write(src)
    print(f"alumni.html: {len(rows)} names; {len(add)} new ID strings")


if __name__ == "__main__":
    main()
