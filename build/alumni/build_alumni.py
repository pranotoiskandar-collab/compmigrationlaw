"""Build the Alumni section at the bottom of site/people.html (#alumni) from alumni.csv.
Re-runnable: replaces the block between the alumni:start/end comments.

Run from the repo root:  python3 build/alumni/build_alumni.py
alumni.csv columns: group (board|staff|students|volunteers), name, role, affiliation, years, link, bio, bio_id, photo
(bio_id = the Indonesian text of bio; photo = file name in site/images/people/; all optional)
Only names Pranoto has approved go in alumni.csv. Indonesian strings for the page
are added to site/assets/lang.js (roles and affiliations stay as written unless an
ID translation is given in ROLE_ID below).
"""
import csv, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(ROOT, "site")
HERE = os.path.dirname(os.path.abspath(__file__))

GROUPS = [
    ("board", "Former advisory board members", "Mantan anggota Dewan Penasihat"),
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
    "People who have worked with IMR since 2007: former advisory board members, former staff, interns and visiting students from law schools, and volunteers. We thank them all.":
        "Mereka yang pernah bekerja bersama IMR sejak 2007: mantan anggota Dewan Penasihat, mantan staf, peserta magang dan mahasiswa tamu dari berbagai fakultas hukum, serta para relawan. Kami berterima kasih kepada mereka semua.",
    "Listed below are some of those who have worked or interned with us. Others include law students from Cornell, Duke and Oxford.":
        "Berikut sebagian dari mereka yang pernah bekerja atau magang bersama kami. Selain mereka, ada pula mahasiswa hukum dari Cornell, Duke, dan Oxford.",
    "This list is not complete yet. If you worked, studied or volunteered with us and would like to be listed, or would like a correction, write to":
        "Daftar ini belum lengkap. Jika anda pernah bekerja, belajar, atau menjadi relawan bersama kami dan ingin dicantumkan, atau ingin mengusulkan koreksi, silakan tulis ke",
    "We have hosted law students from Cornell, Duke and Oxford, among others, as well as students from universities in Australia and Indonesia.":
        "Kami pernah menerima mahasiswa hukum dari, antara lain, Cornell, Duke, dan Oxford, serta mahasiswa dari berbagai universitas di Australia dan Indonesia.",
    "Meet our alumni →": "Kenali alumni kami →",
    "Alumni: people who have worked with IMR ↓": "Alumni: mereka yang pernah bekerja bersama IMR ↓",
}
for _, en, idn in GROUPS:
    STRINGS[en] = idn
STRINGS.update(ROLE_ID)

H2 = ('<h2 style="margin: 0; padding-bottom: 12px; border-bottom: 1px solid #B2C7BC; '
      "font-family: 'Figtree', sans-serif; font-size: 19px; font-weight: 600; letter-spacing: 0.1em; "
      'text-transform: uppercase; color: #1E6B4A">{}</h2>')
SMALL = "margin: 6px 0 0; font-family: 'Figtree', sans-serif; font-size: 15px"


def e(s):
    return html.escape(s, quote=False)


def card(r):
    out = ['<div>']
    if r.get("photo"):
        out.append(f'<img src="/images/people/{html.escape(r["photo"])}" alt="{html.escape(r["name"])}" title="{html.escape(r["name"])}" width="96" height="96" loading="lazy" decoding="async" style="display: block; width: 96px; height: 96px; border-radius: 50%; object-fit: cover; margin: 0 0 14px; background: #E8E1D3">')
    out += [f'<h3 style="margin: 0; font-weight: 500; font-size: 22px">{e(r["name"])}</h3>']
    if r.get("role"):
        out.append(f'<p style="margin: 2px 0 0; font-style: italic; color: #2E493D">{e(r["role"])}</p>')
    if r.get("affiliation"):
        out.append(f'<p style="margin: 8px 0 0">{e(r["affiliation"])}</p>')
    if r.get("years"):
        out.append(f'<p style="{SMALL}">{e(r["years"])}</p>')
    if r.get("bio"):
        out.append(f'<p style="margin: 8px 0 0; font-size: 16px">{e(r["bio"])}</p>')
    if r.get("link"):
        out.append(f'<p style="{SMALL}"><a href="{html.escape(r["link"])}" rel="noopener" style="color: #1E6B4A">Profile</a></p>')
    out.append('</div>')
    return "".join(out)


def main():
    path = os.path.join(HERE, "alumni.csv")
    with open(path, encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("name") or "").strip()]

    for r in rows:
        if r.get("bio") and r.get("bio_id"):
            STRINGS[r["bio"]] = r["bio_id"]

    pp = os.path.join(SITE, "people.html")
    people = open(pp, encoding="utf-8").read()
    people = re.sub(r"\n?<!-- alumni:start -->.*?<!-- alumni:end -->\n?", "\n", people, flags=re.S)

    body = ['<!-- alumni:start -->',
            '<section id="alumni" style="padding: 72px 0 24px">',
            '<div style="max-width: 1120px; margin: 0 auto; padding: 0 24px">',
            H2.format("Alumni"),
            '<p style="margin: 20px 0 0; max-width: 760px; font-size: 18px; color: #2E493D">People who have worked with IMR since 2007: former advisory board members, former staff, interns and visiting students from law schools, and volunteers. We thank them all.</p>',
            '<p style="margin: 10px 0 0; max-width: 760px; font-size: 17px; color: #2E493D">Listed below are some of those who have worked or interned with us. Others include law students from Cornell, Duke and Oxford.</p>']
    for key, label, _ in GROUPS:
        group = [r for r in rows if r["group"].strip() == key]
        if not group:
            continue
        group.sort(key=lambda r: (r.get("sort") or r["name"]).lower())
        body += [f"<p style=\"margin: 32px 0 0; font-family: 'Figtree', sans-serif; font-size: 15px; font-weight: 600; color: #1E6B4A\">{e(label)}</p>",
                 '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(240px,100%),1fr)); gap: 24px 40px; margin-top: 14px; font-size: 17px">']
        body += [card(r) for r in group]
        body += ['</div>']
    body += ["<p style=\"margin: 36px 0 0; font-family: 'Figtree', sans-serif; font-size: 15px; color: #2E493D\">This list is not complete yet. If you worked, studied or volunteered with us and would like to be listed, or would like a correction, write to <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>.</p>",
             '</div>', '</section>', '<!-- alumni:end -->']
    anchor = '<div class="imr-ridge"'
    assert people.count(anchor) == 1
    people = people.replace(anchor, "\n".join(body) + "\n" + anchor)
    open(pp, "w", encoding="utf-8").write(people)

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
    print(f"people.html alumni section: {len(rows)} names; {len(add)} new ID strings")


if __name__ == "__main__":
    main()
