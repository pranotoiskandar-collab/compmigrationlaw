"""Build the open course page /courses/coding-law-across-traditions/.

Reads:
  data/courses/coding-law-across-traditions/syllabus.json   the syllabus, English and Indonesian
  data/courses/coding-law-across-traditions/resources.json  readings from the Law beyond the West course
                                                             series, by session and by legal tradition
  data/court-decisions/decisions.csv, data/domestic-workers/codings.csv, reliability/ai-pilot/sample.csv
Writes:
  site/courses/coding-law-across-traditions/index.html       the page (frame of /ai-use/, like the growth pages)
  site/courses/coding-law-across-traditions/course-data.js   decisions suggested for each country, readings
  site/courses/coding-law-across-traditions/course.js        the controls (copied from this folder)
  site/courses/coding-law-across-traditions/files/*.pdf      the syllabus to download
  site/courses/coding-law-across-traditions/thanks/index.html
  site/assets/lang-course.js                                  Indonesian for the page

It does not call common.write_lang(), so /assets/lang-growth.js is left as it is.
Usage from the repository root: python3 build/course-pages/build_course.py
"""
import collections
import csv
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "growth-pages"))
sys.path.insert(0, str(ROOT / "tools" / "features"))
import common  # noqa: E402
from common import esc, tr  # noqa: E402
import countries  # noqa: E402

SLUG = "courses/coding-law-across-traditions"
SRC = ROOT / "data" / "courses" / "coding-law-across-traditions"
OUT = ROOT / "site" / SLUG
SYL = json.loads((SRC / "syllabus.json").read_text(encoding="utf-8"))
RES = json.loads((SRC / "resources.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- decisions for each country

DEC = common.rows("court-decisions/decisions.csv")
BY_ID = {d["id"]: d for d in DEC}
NAMES = {c[0]: (c[2], c[3]) for c in countries.C}
for code, (en, idn) in {"AS": ("American Samoa", "Samoa Amerika"), "FM": ("Micronesia", "Mikronesia")}.items():
    NAMES.setdefault(code, (en, idn))
STATUS_RANK = {"P": 0, "S": 1, "C": 2}
LEVEL_RANK = {"apex": 0, "international": 0, "regional": 1, "appeal": 1, "first": 2, "advisory": 3}


def cname(code):
    if code in NAMES:
        return NAMES[code]
    # regional and international bodies: name them by their most common court
    court = collections.Counter(d["court"] for d in DEC if d["country"] == code).most_common(1)[0][0]
    return (court, court)


def key(d):
    return (STATUS_RANK.get(d["status"], 3), LEVEL_RANK.get(d["level"], 4), "" if not d["date"] else "~" + d["date"])


def best(ds):
    # best first: checked against the judgment, then coded from secondary sources; apex courts; most recent
    return sorted(ds, key=lambda d: (STATUS_RANK.get(d["status"], 3), LEVEL_RANK.get(d["level"], 4), -int((d["date"] or "0000")[:4] or 0), d["id"]))


BY_COUNTRY = collections.defaultdict(list)
BY_REGION = collections.defaultdict(list)
for d in DEC:
    BY_COUNTRY[d["country"]].append(d)
    BY_REGION[d["region"]].append(d)

PILOT = {}
with open(ROOT / "reliability" / "ai-pilot" / "sample.csv", encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        if r["id"] in BY_ID:
            PILOT[r["id"]] = r["country"]

DW = collections.defaultdict(list)
DW_ROLE = {}
for r in common.rows("domestic-workers/codings.csv"):
    DW[r["country"]].append([r["feature_name"], r["value"]])
    DW_ROLE[r["country"]] = r["role"]


def spread(ds, n):
    """Up to n decisions spread across the four branches, best first within each."""
    groups = collections.defaultdict(list)
    for d in best(ds):
        groups[d["branch"]].append(d)
    out = []
    while len(out) < n and any(groups.values()):
        for b in sorted(groups):
            if groups[b] and len(out) < n:
                out.append(groups[b].pop(0))
    return out


def suggest(code):
    own = BY_COUNTRY[code]
    region = own[0]["region"]
    others = [d for d in BY_REGION[region] if d["country"] != code]
    s = {}
    fill = {}

    def take(pool_own, pool_region, n, k):
        got = pool_own[:n]
        if len(got) < n:
            extra = pool_region[: n - len(got)]
            if extra:
                fill[k] = len(extra)
            got += extra
        return [d["id"] for d in got]

    s["1"] = take(best(own), best(others), 1, "1")
    won = best([d for d in own if d["outcome"] == "won"])
    lost = best([d for d in own if d["outcome"] == "lost"])
    s["2w"] = take(won, best([d for d in others if d["outcome"] == "won"]), 3, "2w")
    s["2l"] = take(lost, best([d for d in others if d["outcome"] == "lost"]), 3, "2l")
    s["3"] = [d["id"] for d in spread(own, 10)]
    if len(s["3"]) < 10:
        extra = [d["id"] for d in spread(others, 10 - len(s["3"]))]
        if extra:
            fill["3"] = len(extra)
        s["3"] += extra
    checked = [d for d in best(own) if d["status"] in "SP"] + [d for d in best(own) if d["status"] not in "SP"]
    s["4"] = take(checked, [d for d in best(others) if d["status"] in "SP"], 8, "4")
    mob = best([d for d in own if "mobility" in d["arguments"].split(";")])
    anyarg = best([d for d in own if d["arguments"].strip() and d not in mob])
    s["5"] = [d["id"] for d in (mob + anyarg)[:4]]
    s["t"] = [d["id"] for d in best([d for d in own if d["outcome"] in ("won", "lost")] or own)[:3]]
    pilot = best([BY_ID[i] for i, c in PILOT.items() if c == code])
    s["7"] = take(pilot, best([BY_ID[i] for i, c in PILOT.items() if BY_ID[i]["region"] == region and c != code]), 3, "7")
    if fill:
        s["fill"] = fill
    return s


# Order the selector by number of decisions, Indonesia first.
CODES = sorted(BY_COUNTRY, key=lambda c: (c != "ID", cname(c)[0]))
SUG = {c: suggest(c) for c in CODES}
USED = sorted({i for s in SUG.values() for k, v in s.items() if k != "fill" for i in v}
              | {i for sess in SYL["sessions"] for i in re.findall(r"\b[a-z][a-z0-9]*(?:-[a-z0-9]+)*-\d{4}\b", sess["ex_en"]) if i in BY_ID})
COURTS = sorted({BY_ID[i]["court"] for i in USED})
CI = {c: n for n, c in enumerate(COURTS)}


def short(name, n=110):
    name = re.sub(r"\s+", " ", name).strip()
    return name if len(name) <= n else name[: n - 1].rstrip() + "…"


DECS = {i: [short(BY_ID[i]["name"]), CI[BY_ID[i]["court"]], BY_ID[i]["date"][:4], BY_ID[i]["outcome"], BY_ID[i]["status"], BY_ID[i]["country"]] for i in USED}

# ---------------------------------------------------------------- readings

SESS = SYL["sessions"]
URL_RE = re.compile(r"https?://[^\s,;]+[^\s,;.]")
SOURCE_COURSE = RES["courses"]


LINKS = json.loads((SRC / "links.json").read_text(encoding="utf-8"))
LINK_LABEL = {"pub": ("Published version", "Versi terbit"), "oa": ("Open access", "Akses terbuka"),
              "free": ("Free copy", "Salinan gratis"), "pd": ("Full text, free of copyright", "Teks lengkap, bebas hak cipta")}


def cite_html(c):
    """A citation with any web address in it made into a link."""
    out, last = [], 0
    for m in URL_RE.finditer(c):
        out.append(esc(c[last:m.start()]))
        out.append(f'<a href="{esc(m.group(0))}">{esc(m.group(0))}</a>')
        last = m.end()
    out.append(esc(c[last:]))
    return "".join(out)


def links_html(c):
    """Where to read it: the published version, and a free copy where one exists."""
    ls = LINKS.get(c) or []
    if not ls:
        return ""
    items = "".join(
        f'<li><a href="{esc(u)}" class="cr-lk cr-lk-{k}" rel="noopener">{esc(tr(*LINK_LABEL[k]))}</a>'
        f' <span class="cr-host" data-noi18n>{esc(h)}</span></li>' for k, h, u in ls)
    return f'<ul class="cr-links">{items}</ul>'


def reading_li(c, kind, sid, rid):
    return (f'<li class="cr-r" data-rid="{rid}" data-kind="{kind}"><span class="cr-body"><span class="cr-cite" data-noi18n>{cite_html(c)}</span>{links_html(c)}</span>'
            f' <button type="button" class="cr-x gp-noprint" data-act="drop" aria-pressed="false">{tr("Leave out", "Lewati")}</button></li>')


# ---------------------------------------------------------------- page

tr("Open course", "Mata kuliah terbuka")
INTRO_EN = [p[0] for p in SYL["intro"]]
for en, idn in SYL["intro"]:
    tr(en, idn)

main = []
main.append(f"""<div class="gp cr">
<section class="gp-hero"><p class="gp-eb">{tr("Open course · Draft open for comment", "Mata kuliah terbuka · Draf terbuka untuk masukan")}</p>
<h1 data-noi18n>{esc(SYL["title_en"])}</h1>
<p class="cr-sub" lang="id" data-noi18n>{esc(SYL["title_id"])}</p>
<p>{tr("A one-semester course on coding court decisions as a question of comparative law, built on IMR's open data. Free to teach, adapt and share.", "Mata kuliah satu semester tentang pengodean putusan pengadilan sebagai persoalan perbandingan hukum, yang dibangun di atas data terbuka IMR. Bebas diajarkan, diubah, dan dibagikan.")}</p>
<p class="cr-by">{tr("Syllabus by", "Silabus oleh")} <span data-noi18n>{esc(SYL["author"])}.</span> <span>{tr("Published by the Institute for Migrant Rights.", "Diterbitkan oleh Institute for Migrant Rights.")}</span></p>
<p class="cr-small">{tr("Each decision in IMR's Court Decisions database has to be read and coded by a person, and most are still waiting. This course teaches that work. It grew out of Understanding Law beyond the West, five background courses by the same author for anyone curious about where it comes from.", "Setiap putusan dalam basis data Putusan Pengadilan IMR harus dibaca dan dikodekan oleh seseorang, dan sebagian besar masih menunggu. Kerja itulah yang diajarkan mata kuliah ini. Mata kuliah ini tumbuh dari Memahami Hukum di Luar Barat, lima mata kuliah latar belakang dari penulis yang sama, bagi siapa pun yang ingin tahu dari mana mata kuliah ini berasal.")} <a href="#background">{tr("The background courses", "Mata kuliah latar belakang")}</a></p>
<p class="cr-small">{tr("With thanks to Beth Lyon, whose comments on an early version gave the course its learning outcomes and its sixteen weekly sessions, to Thomas Skouteris, whose suggestions shaped the exercises in Weeks 4, 7, 10 and 11, and to René Provost, whose comments brought in the use of AI, the line from Bentham to law and economics, and the decolonial critique.", "Terima kasih kepada Beth Lyon, yang masukannya atas versi awal memberi mata kuliah ini capaian pembelajaran dan enam belas pertemuan mingguannya, kepada Thomas Skouteris, yang usulannya membentuk latihan pada Minggu 4, 7, 10, dan 11, serta kepada René Provost, yang masukannya menambahkan pembahasan tentang pemakaian AI, garis dari Bentham ke law and economics, dan kritik dekolonial.")}</p>
<p><a class="gp-btn" href="files/coding-law-across-traditions-en.pdf" download>{tr("Download the syllabus (PDF, English)", "Unduh silabus (PDF, bahasa Inggris)")}</a></p>
<p><a class="gp-btn ghost" href="files/coding-law-across-traditions-brochure-en.pdf">{tr("Brochure (PDF, English)", "Brosur (PDF, bahasa Inggris)")}</a> <a class="gp-btn ghost" href="files/coding-law-across-traditions-brochure-id.pdf">{tr("Brochure (PDF, Indonesian)", "Brosur (PDF, bahasa Indonesia)")}</a></p>
<p class="gp-note cr-draft">{tr("This is a draft. We are still collecting comments from colleagues, and the readings and exercises may change before the first semester it is taught.", "Ini masih draf. Kami masih mengumpulkan masukan dari rekan-rekan, dan bacaan serta latihannya masih dapat berubah sebelum mata kuliah ini pertama kali diajarkan.")} <a href="#comments">{tr("Send a comment", "Kirim masukan")}</a></p>
</section>
""")

main.append(f"""<section class="gp-sec" id="about"><p class="gp-num">{tr("About the course", "Tentang mata kuliah")}</p><h2>{tr("Why code law, and how", "Mengapa mengodekan hukum, dan bagaimana caranya")}</h2>
{"".join(f"<p>{esc(p)}</p>" for p in INTRO_EN)}
</section>""")

OUTCOMES = SYL["outcomes"]
main.append(f"""<section class="gp-sec" id="outcomes"><p class="gp-num">{tr("Learning outcomes", "Capaian pembelajaran")}</p><h2>{tr("What students will be able to do", "Yang akan dapat dilakukan mahasiswa")}</h2>
<p>{tr("By the end of the course, students should be able to:", "Pada akhir mata kuliah, mahasiswa diharapkan dapat:")}</p>
<ol class="cr-outcomes">{"".join(f"<li>{esc(tr(en, idn))}</li>" for en, idn in OUTCOMES)}</ol>
</section>""")

TRADS = RES["traditions"]
# resources.json is keyed by the sessions of the first draft; map them to the current sessions.
# new week -> (session of the Law beyond the West pool, which readings; None = all)
POOL_FROM = {"1": [("1", None)], "2": [("3", [1, 2])], "3": [("3", [0, 3, 4])], "4": [("4", [0, 1])], "5": [("7", None)],
             "6": [("4", [2])], "7": [("4", [3])], "8": [("2", [1, 2, 3])], "9": [("2", [0, 4])],
             "10": [("5", [2, 5, 1])], "11": [("5", [0, 3, 4])], "12": [("6", [2, 3, 4])], "13": [("6", [0, 1])]}
POOL = {k: [p for old, idx in v for i, p in enumerate(RES["pool"].get(old, [])) if idx is None or i in idx] for k, v in POOL_FROM.items()}
TRAD_DATA = [{**{k: v for k, v in t.items() if k not in ("s2", "s5")}, "s8": t.get("s2", []), "s11": t.get("s5", [])} for t in TRADS]
main.append(f"""<section class="gp-sec gp-noprint" id="adjust"><p class="gp-num">{tr("Make it yours", "Sesuaikan")}</p><h2>{tr("Adjust the course to where you teach", "Sesuaikan mata kuliah dengan tempat anda mengajar")}</h2>
<p>{tr("The syllabus was written for Indonesian students. Choose another country and each coding exercise suggests decisions from its courts in the IMR data. Choose a legal tradition and Weeks 8 and 11 offer readings on it. You can also leave out readings, add readings from the Law beyond the West course series or your own, and print the result.", "Silabus ini ditulis untuk mahasiswa Indonesia. Pilih negara lain, dan setiap latihan pengodean akan menyarankan putusan dari pengadilan negara itu dalam data IMR. Pilih sebuah tradisi hukum, dan Minggu 8 serta Minggu 11 akan menawarkan bacaan tentang tradisi itu. Anda juga dapat melewati bacaan, menambah bacaan dari rangkaian mata kuliah Law beyond the West atau bacaan anda sendiri, lalu mencetak hasilnya.")}</p>
<div class="gp-form">
<label>{tr("Decisions from", "Putusan dari")}<select id="cr-country"><option value="">{tr("Indonesia, as written", "Indonesia, sesuai silabus")}</option></select></label>
<label>{tr("Legal tradition", "Tradisi hukum")}<select id="cr-trad"><option value="">{tr("No added readings", "Tanpa bacaan tambahan")}</option>{"".join(f'<option value="{esc(t["key"])}">{esc(tr(t["en"], t["id"]))}</option>' for t in TRADS)}</select></label>
<label>{tr("Your course and school (for printing)", "Nama mata kuliah dan kampus anda (untuk dicetak)")}<input id="cr-school" type="text" maxlength="160" placeholder="{tr("For example: Hukum dan Data, Universitas …", "Contoh: Hukum dan Data, Universitas …")}"></label>
</div>
<p><button type="button" class="gp-copy" id="cr-print">{tr("Print or save as PDF", "Cetak atau simpan sebagai PDF")}</button> <button type="button" class="gp-copy cr-ghost" id="cr-save">{tr("Download as a file", "Unduh sebagai berkas")}</button> <button type="button" class="gp-copy cr-ghost" id="cr-reset">{tr("Back to the original syllabus", "Kembali ke silabus asli")}</button></p>
<p class="gp-note">{tr("Your choices stay in this browser only. Nothing is sent to IMR.", "Pilihan anda hanya tersimpan di peramban ini. Tidak ada yang dikirim ke IMR.")}</p>
</section>
<p class="cr-small" id="cr-printnote" role="status" hidden data-noi18n></p>
<div class="cr-printhead" id="cr-printhead" data-noi18n></div>""")

AB = SYL["abroad"]
main.append(f"""<section class="gp-sec" id="abroad"><p class="gp-num">{tr("Outside Indonesia", "Di luar Indonesia")}</p><h2>{tr("Teaching it outside Indonesia", "Mengajarkannya di luar Indonesia")}</h2>
<p>{esc(tr(*AB["lead"]))}</p>
<ol class="cr-steps">{"".join(f"<li><b>{esc(tr(*h))}</b>: <span>{esc(tr(*b))}</span></li>" for h, b in AB["steps"])}</ol>
<p>{esc(tr(*AB["close"]))}</p>
</section>""")

for s in SESS:
    n = s["n"]
    tr(s["title_en"], s["title_id"])
    gist_en, gist_id = s["gist_en"].strip().strip("[]").strip(), s["gist_id"].strip().strip("[]").strip()
    tr(gist_en, gist_id)
    tr(s["ex_en"], s["ex_id"])
    sup = "".join(reading_li(r, "sup", n, f"s{n}-r{i + 1}") for i, r in enumerate(s["supporting"]))
    pool = POOL.get(str(n), [])
    pool_html = "".join(
        f'<li data-pid="s{n}-p{i + 1}"><span class="cr-cite" data-noi18n>{esc(p["cite"])}</span>{links_html(p["cite"])}'
        f' <span class="cr-from">{esc(tr("From " + SOURCE_COURSE[p["course"]]["en"], "Dari " + SOURCE_COURSE[p["course"]]["id"]))}</span>'
        f' <button type="button" class="cr-add" data-act="add">{tr("Add", "Tambahkan")}</button></li>'
        for i, p in enumerate(pool))
    readings = "" if not s["main"] else f"""<h3>{tr("Main reading", "Bacaan utama")}</h3>
<ul class="cr-list cr-main">{reading_li(s["main"], "main", n, f"s{n}-r0")}</ul>
<h3>{tr("Supporting readings", "Bacaan pendukung")}</h3>
<ul class="cr-list cr-sup">{sup}</ul>
<details class="cr-more gp-noprint"><summary>{tr("Add a reading", "Tambah bacaan")}</summary>
<p class="cr-small">{tr("From the Law beyond the West course series, which shares this course's interest in legal thinking outside the West:", "Dari rangkaian mata kuliah Law beyond the West, yang sama-sama menaruh perhatian pada pemikiran hukum di luar Barat:")}</p>
<ul class="cr-pool">{pool_html}</ul>
<form class="cr-own" data-act="own"><label>{tr("Or add your own", "Atau tambahkan bacaan anda sendiri")}<input type="text" maxlength="400" placeholder="{tr("Author, title, publisher, year, pages", "Penulis, judul, penerbit, tahun, halaman")}"></label><button type="submit" class="cr-add">{tr("Add", "Tambahkan")}</button></form>
</details>"""
    if s.get("part"):
        main.append(f'<div class="cr-part"><p>{tr(s["part"][0], s["part"][1])}</p></div>')
    main.append(f"""<section class="gp-sec cr-s" id="session-{n}" data-s="{n}">
<p class="gp-num">{tr(s['weeks'][0], s['weeks'][1])}</p><h2>{esc(s["title_en"])}</h2>
<p class="cr-gist">{esc(gist_en)}</p>
{readings}
<ul class="cr-list cr-added" aria-live="polite"></ul>
<h3>{tr("Coding exercise", "Latihan pengodean") if s["main"] else tr("In class", "Di kelas")}</h3>
<p class="cr-ex">{esc(s["ex_en"])}</p>
{f'<div class="cr-dec" data-ex="{s["dec"]}"></div>' if s["dec"] else ""}
</section>""")

_UL = json.loads((ROOT / "data" / "courses" / "understanding-law-beyond-the-west" / "syllabus.json").read_text(encoding="utf-8"))
_SE = json.loads((ROOT / "data" / "courses" / "understanding-law-beyond-the-west" / "series.json").read_text(encoding="utf-8"))
_bg = [("/courses/understanding-law-beyond-the-west/first-course/", _UL["title_en"], _UL["title_id"])] + \
      [(f"/courses/understanding-law-beyond-the-west/{c['slug']}/", c["title_en"], c["title_id"]) for c in _SE["courses"]]
main.append(f"""<section class="gp-sec" id="background"><p class="gp-num">{tr("Background", "Latar belakang")}</p><h2>{tr("Where the course comes from", "Dari mana mata kuliah ini berasal")}</h2>
<p>{tr("For anyone curious, five open courses give the background to this one. They ask how law is made, reasoned with, lived and remembered beyond the West, and each can also be taught on its own.", "Bagi siapa pun yang ingin tahu, lima mata kuliah terbuka memberi latar belakang bagi mata kuliah ini. Kelimanya bertanya bagaimana hukum dibuat, dinalar, dijalani, dan diingat di luar Barat, dan masing-masing juga dapat diajarkan secara tersendiri.")}</p>
<ol>{"".join(f'<li><a href="{h}">{esc(tr(e, i))}</a></li>' for h, e, i in _bg)}</ol>
</section>""")

main.append(f"""<section class="gp-sec" id="reuse"><p class="gp-num">{tr("Reuse", "Penggunaan ulang")}</p><h2>{tr("Teach it, change it, share it", "Ajarkan, ubah, dan bagikan")}</h2>
<p>{tr("You may teach this course, translate it, cut it or add to it, and share your version, as long as you credit the syllabus and IMR (Creative Commons Attribution 4.0). The decisions and codes come from IMR's open data, under the same terms.", "Anda boleh mengajarkan mata kuliah ini, menerjemahkannya, memangkas atau menambahkannya, dan membagikan versi anda, asalkan menyebut silabus ini dan IMR sebagai sumbernya (Creative Commons Attribution 4.0). Putusan dan kode berasal dari data terbuka IMR, dengan ketentuan yang sama.")}</p>
<p class="cr-cite-as"><b>{tr("Cite as", "Kutip sebagai")}:</b> <span data-noi18n>{esc(SYL["author"])}, <i>{esc(SYL["title_en"])}</i>, draft syllabus (Institute for Migrant Rights, 2026), https://theimr.org/{SLUG}/.</span></p>
<p class="cr-small">{tr("The readings themselves belong to their authors and publishers. Use them as your library allows.", "Bacaan-bacaan itu sendiri milik penulis dan penerbitnya. Gunakan sesuai izin perpustakaan anda.")}</p>
<p><a class="gp-btn ghost" href="/codebook/">{tr("The IMR codebook", "Codebook IMR")}</a><a class="gp-btn ghost" href="/court-decisions/">{tr("The court decisions", "Data putusan pengadilan")}</a><a class="gp-btn ghost" href="/domestic-workers/">{tr("Domestic work scores", "Nilai aturan pekerjaan rumah tangga")}</a><a class="gp-btn ghost" href="/ai-use/">{tr("The AI pilot", "Uji coba AI")}</a></p>
</section>""")

main.append(f"""<section class="gp-sec gp-noprint" id="comments"><p class="gp-num">{tr("Comments", "Masukan")}</p><h2>{tr("Tell us what to change", "Sampaikan apa yang perlu diubah")}</h2>
<p>{tr("We would be glad to hear from anyone who teaches or studies this material: a reading that works better, an exercise that did not work, or a court whose decisions we are missing.", "Kami akan senang mendengar dari siapa pun yang mengajar atau mempelajari bahan ini: bacaan yang lebih cocok, latihan yang tidak berjalan baik, atau pengadilan yang putusannya belum ada dalam data kami.")}</p>
<form name="course-comments" method="POST" action="/{SLUG}/thanks/" data-netlify="true" netlify-honeypot="website" class="cr-form">
<input type="hidden" name="form-name" value="course-comments">
<p hidden><label data-noi18n>Website <input name="website"></label></p>
<label>{tr("Week or part (optional)", "Minggu atau bagian (tidak wajib)")}<select name="session"><option value="">{tr("The whole course", "Seluruh mata kuliah")}</option>{"".join(f'<option value="{s["n"]}">{tr(f"Week {s['n']}", f"Minggu {s['n']}")}</option>' for s in SESS)}</select></label>
<label>{tr("Your comment", "Masukan anda")}<textarea name="comment" required maxlength="5000" rows="6"></textarea></label>
<label>{tr("Name (optional)", "Nama (tidak wajib)")}<input name="name" type="text" maxlength="120"></label>
<label>{tr("Email, if you would like a reply (optional)", "Email, jika anda ingin dibalas (tidak wajib)")}<input name="email" type="email" maxlength="160"></label>
<p class="cr-small">{tr("Please do not write the personal details of anyone in a case. We read every comment; we do not publish them.", "Mohon jangan menuliskan data pribadi siapa pun yang terlibat dalam sebuah perkara. Kami membaca setiap masukan, tetapi tidak menerbitkannya.")}</p>
<p><button type="submit" class="gp-copy">{tr("Send", "Kirim")}</button></p>
</form>
</section>
</div>""")

CSS = """
<style>
.cr-sub{margin:6px 0 0!important;font-size:20px;color:#3D5A4D}
.cr-by{font-size:16px;color:#3D5A4D}
.cr-draft{max-width:720px;margin-left:auto!important;margin-right:auto!important;text-align:left}
.cr-list{list-style:none;margin:6px 0 0;padding:0}
.cr-r{display:flex;gap:10px;align-items:flex-start;justify-content:space-between;padding:8px 0;border-bottom:1px dotted #B2C7BC;line-height:1.5}
.cr-r .cr-body{flex:1;min-width:0}
.cr-cite{overflow-wrap:anywhere}
.cr-r.off .cr-cite{text-decoration:line-through;color:#7F9A8C}
.cr-r.off .cr-links{display:none}
.cr-links{list-style:none;display:flex;flex-wrap:wrap;gap:2px 16px;margin:5px 0 0;padding:0;font-size:13.5px;line-height:1.4}
.cr-links li{margin:0;padding:0}
.cr-lk{font-weight:600;color:#1E6B4A;text-decoration:none;border-bottom:1px solid #B2C7BC}
.cr-lk:hover,.cr-lk:focus{border-bottom-color:#1E6B4A}
.cr-lk-oa::before{content:"";display:inline-block;width:7px;height:7px;margin-right:6px;border-radius:50%;background:#1E6B4A;vertical-align:1px}
.cr-host{color:#3D5A4D;font-size:12.5px}
.cr-pool .cr-links{margin-bottom:2px}
.cr-r .cr-tag{display:inline-block;margin-left:6px;padding:1px 7px;border-radius:999px;background:#E5EEE8;color:#1E6B4A;font-size:12.5px;font-weight:600;text-decoration:none}
.cr-x,.cr-add{font:inherit;font-size:13.5px;font-weight:600;padding:4px 10px;border:1px solid #1E6B4A;border-radius:6px;background:#FFFFFF;color:#1E6B4A;cursor:pointer;white-space:nowrap}
.cr-x[aria-pressed="true"]{background:#1E6B4A;color:#FFFFFF}
.cr-more{margin:12px 0 0;padding:10px 12px;background:#F6FAF7;border:1px solid #D5E2DA;border-radius:6px}
.cr-more summary{cursor:pointer;font-weight:600;color:#1E6B4A}
.cr-part{margin:40px 0 0;padding:14px 0 0;border-top:2px solid #172D24}
.cr-part p{margin:0;font-weight:700;font-size:1.05rem;letter-spacing:.02em}
.cr-pool{list-style:none;margin:8px 0 0;padding:0}
.cr-pool li{padding:6px 0;border-bottom:1px dotted #D5E2DA;line-height:1.45}
.cr-pool li.used{opacity:.5}
.cr-from{display:block;font-size:13.5px;color:#3D5A4D}
.cr-own{display:flex;gap:8px;align-items:end;flex-wrap:wrap;margin-top:10px}
.cr-own label{display:flex;flex-direction:column;gap:4px;font-size:14.5px;color:#3D5A4D;flex:1;min-width:220px}
.cr-own input,.gp-form input[type=text],.cr-form input,.cr-form textarea,.cr-form select{font:inherit;font-size:16px;padding:8px 10px;border:1px solid #7F9A8C;border-radius:6px;background:#FFFFFF;color:#172D24;box-sizing:border-box;width:100%}
.gp-form label{min-width:220px}
.cr-ghost{background:#FFFFFF!important;color:#1E6B4A!important;border:1px solid #1E6B4A!important}
.cr-small{font-size:14.5px;color:#3D5A4D}
.cr-gist{font-size:17.5px}
.cr-dec{margin-top:10px}
.cr-dec .cr-box{padding:12px 14px;background:#FFFFFF;border:1px solid #B2C7BC;border-left:4px solid #1E6B4A;border-radius:4px}
.cr-dec h4{margin:0 0 6px;font-size:16px}
.cr-dec ul{margin:6px 0 0;padding-left:20px}
.cr-dec li{margin:4px 0;line-height:1.45}
.cr-dec .cr-meta{color:#3D5A4D;font-size:14px}
.cr-form{display:grid;gap:12px;max-width:640px;margin-top:12px}
.cr-form label{display:flex;flex-direction:column;gap:4px;font-size:14.5px;color:#3D5A4D}
.cr-cite-as{overflow-wrap:anywhere}
.cr-outcomes,.cr-steps{padding-left:22px}
.cr-outcomes li,.cr-steps li{margin:6px 0;line-height:1.5}
.cr-printhead{display:none}
@media print{
 .cr-r.off,.cr-x,.cr-more,.cr-draft .gp-btn,.gp-hero .gp-btn,#comments{display:none!important}
 .cr-printhead:not(:empty){display:block;margin:0 0 12px;font-size:15px}
 .cr-s{break-inside:auto}
 a{color:#172D24;text-decoration:none}
 .cr-lk{border:0}
 .cr-lk::after{content:" " attr(href);font-weight:400;font-size:11px;overflow-wrap:anywhere}
}
</style>
"""

DATA = {
    "courts": COURTS,
    "dec": DECS,
    "countries": [[c, cname(c)[0], cname(c)[1], len(BY_COUNTRY[c]), 0 if c in NAMES else 1] for c in CODES],
    "sug": SUG,
    "dw": {c: {"role": DW_ROLE[c], "f": v} for c, v in DW.items()},
    "pool": POOL,
    "trad": TRAD_DATA,
    "srcCourse": SOURCE_COURSE,
    "links": {c: v for c, v in LINKS.items()
              if any(c == p["cite"] for ps in POOL.values() for p in ps)
              or any(c == t.get("glenn") or any(c == r["cite"] for k in ("s2", "s5") for r in t.get(k, [])) for t in TRADS)},
}

head = '\n<script src="/assets/lang-course.js" defer></script>'
OUT.mkdir(parents=True, exist_ok=True)
tr("Coding Law across Traditions: an open course · IMR", "Coding Law across Traditions: mata kuliah terbuka · IMR")
tr("Coding Law across Traditions: an open course · Institute for Migrant Rights", "Coding Law across Traditions: mata kuliah terbuka · Institute for Migrant Rights")
common.page(SLUG, "Coding Law across Traditions: an open course",
            "A draft open course on coding court decisions as a question of comparative law, built on IMR’s Court Decisions database, with readings and exercises lecturers can adjust to their own country and legal tradition. In English and in Indonesian as " + SYL["title_id"] + ".",
            "\n".join(main), extra_head=CSS, ld_type="Course")
p = OUT / "index.html"
html = p.read_text(encoding="utf-8")
html = html.replace('<script src="/assets/lang-growth.js" defer></script>',
                    '<script src="/assets/lang-growth.js" defer></script>' + head, 1)
html = html.replace("</body>", '<script src="course-data.js" defer></script>\n<script src="course.js" defer></script>\n</body>', 1)
# Structured data for search engines. The /ai-use/ frame now keeps its own JSON-LD after the point where
# common.page() cuts the head, so replace it here with this page's.
LD = {"@context": "https://schema.org", "@type": "Course", "name": SYL["title_en"],
      "url": f"https://theimr.org/{SLUG}/", "inLanguage": ["en", "id"],
      "description": "A draft open course on coding court decisions as a question of comparative law.",
      "author": {"@type": "Person", "name": SYL["author"]},
      "license": "https://creativecommons.org/licenses/by/4.0/",
      "provider": {"@type": "Organization", "name": "Institute for Migrant Rights", "url": "https://theimr.org/"}}
html = re.sub(r'<script type="application/ld\+json">.*?</script>',
              lambda m: '<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + "</script>", html, count=1, flags=re.S)
p.write_text(html, encoding="utf-8")

(OUT / "course-data.js").write_text("/* Built by build/course-pages/build_course.py from the IMR data. */\nwindow.COURSE_DATA=" + json.dumps(DATA, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
shutil.copyfile(pathlib.Path(__file__).with_name("course.js"), OUT / "course.js")
(OUT / "files").mkdir(exist_ok=True)
for f in (SRC / "files").glob("*.pdf"):
    shutil.copyfile(f, OUT / "files" / f.name)

# Thank-you page after a comment
thanks = f"""<div class="gp"><section class="gp-hero"><p class="gp-eb">{tr("Comments", "Masukan")}</p><h1>{tr("Thank you", "Terima kasih")}</h1>
<p>{tr("Your comment on the course has reached us. We read every comment when we revise the syllabus.", "Masukan anda tentang mata kuliah ini sudah kami terima. Kami membaca setiap masukan saat merevisi silabus.")}</p>
<p><a class="gp-btn" href="/{SLUG}/">{tr("Back to the course", "Kembali ke mata kuliah")}</a></p></section></div>"""
common.page(SLUG + "/thanks", "Thank you", "Your comment on the open course has reached IMR.", thanks)
t = OUT / "thanks" / "index.html"
th = t.read_text(encoding="utf-8").replace('<script src="/assets/lang-growth.js" defer></script>',
                                           '<script src="/assets/lang-growth.js" defer></script>' + head, 1)
th = th.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
th = re.sub(r'<script type="application/ld\+json">.*?</script>', "", th, count=1, flags=re.S)
t.write_text(th, encoding="utf-8")

# Indonesian for this page only (same loading pattern as lang-growth.js)
for tt in TRADS:
    tr(tt["en"], tt["id"])
js = ("/* Indonesian for /courses/coding-law-across-traditions/. Built by build/course-pages/build_course.py.\n"
      "   Loaded just before /assets/lang.js. */\n"
      "(function () {\n  var A = " + json.dumps(common.ID, ensure_ascii=False, sort_keys=True, indent=0) + ";\n"
      "  function merge(D) { D.id = D.id || {}; for (var k in A) if (!Object.prototype.hasOwnProperty.call(D.id, k)) D.id[k] = A[k]; return D; }\n"
      "  if (window.SITE_I18N) { merge(window.SITE_I18N); return; }\n"
      "  var d = Object.getOwnPropertyDescriptor(window, \"SITE_I18N\");\n"
      "  if (d && d.set && d.get) {\n"
      "    try { Object.defineProperty(window, \"SITE_I18N\", {configurable: true, enumerable: true, get: d.get, set: function (v) { d.set.call(window, v); merge(d.get.call(window)); }}); return; } catch (e) {}\n"
      "  }\n"
      "  var cur;\n"
      "  try { Object.defineProperty(window, \"SITE_I18N\", {configurable: true, enumerable: true, get: function () { return cur; }, set: function (v) { cur = merge(v || {}); }}); }\n"
      "  catch (e) { window.SITE_I18N = merge({}); }\n"
      "})();\n")
(ROOT / "site" / "assets" / "lang-course.js").write_text(js, encoding="utf-8")
print("wrote site/assets/lang-course.js with", len(common.ID), "strings;", len(DECS), "decisions in course-data.js")
