"""Build the open courses pages: /courses/ and the Understanding Law beyond the West series.

Reads:
  data/courses/understanding-law-beyond-the-west/syllabus.json  the first course (seven sessions), English and Indonesian
  data/courses/understanding-law-beyond-the-west/weeks.json     the sixteen weeks of all five courses (from make_weeks.py)
  data/courses/understanding-law-beyond-the-west/series.json    the four later courses of the series, English and Indonesian
  data/courses/coding-law-across-traditions/syllabus.json       title of the coding course, for its card on /courses/
  data/courses/coding-law-across-traditions/links.json          links for readings the two courses share
Writes:
  site/courses/index.html                                        Open courses: the series and the coding course
  site/courses/understanding-law-beyond-the-west/<course>/index.html   one page for each of the five courses
  site/assets/lang-courses.js                                    Indonesian for these pages

Usage from the repository root: python3 build/course-pages/build_series.py
"""
import json
import shutil
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "growth-pages"))
import common  # noqa: E402
from common import esc, tr  # noqa: E402

SRC = ROOT / "data" / "courses" / "understanding-law-beyond-the-west"
FIRST = json.loads((SRC / "syllabus.json").read_text(encoding="utf-8"))
SERIES = json.loads((SRC / "series.json").read_text(encoding="utf-8"))
CODING = json.loads((ROOT / "data" / "courses" / "coding-law-across-traditions" / "syllabus.json").read_text(encoding="utf-8"))
LINKS = json.loads((ROOT / "data" / "courses" / "coding-law-across-traditions" / "links.json").read_text(encoding="utf-8"))
BASE = "courses/understanding-law-beyond-the-west"
LANG = '<script src="/assets/lang-courses.js" defer></script>'
KIND = {"pub": ("Published version", "Versi terbit"), "free": ("Free copy", "Salinan gratis"),
        "oa": ("Open access", "Akses terbuka"), "pd": ("Public domain copy", "Salinan domain publik")}

CSS = """
<style>
.oc-card h3 a{color:#172D24}
.oc-tag{display:inline-block;margin:0 0 6px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#1E6B4A;font-weight:600}
.oc-s{padding:26px 0;border-top:1px solid #D5E2DA}
.oc-s h3{margin:0 0 4px;font-size:21px;font-weight:600}
.oc-n{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#1E6B4A;font-weight:600}
.oc-s p{line-height:1.6}
.oc-q{margin-top:12px!important;padding:10px 12px;background:#F6FAF7;border-left:4px solid #1E6B4A;border-radius:4px}
.oc-r{margin:14px 0 0}
.oc-r h4{margin:12px 0 4px;font-size:15px}
.oc-r ul{margin:0;padding-left:20px}
.oc-r li{margin:6px 0;line-height:1.5}
.oc-lk{font-size:14px;margin-left:6px}
.oc-toc{columns:2;column-gap:28px;padding-left:20px}
.oc-toc li{margin:4px 0;break-inside:avoid}
.cr-small{font-size:14.5px;color:#3D5A4D}
.oc-part{margin:34px 0 4px;font-size:24px}
.oc-w{margin:16px 0 0;padding:4px 0 0 14px;border-left:3px solid #D5E2DA}
.oc-w h4{margin:6px 0 4px;font-size:16px;color:#1E6B4A}
.oc-rl{margin:8px 0 2px!important;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#3D5A4D;font-weight:600}
.oc-w ul{margin:0;padding-left:20px}
.oc-w li{margin:6px 0;line-height:1.5}
.oc-wk{font-size:13px;color:#3D5A4D;white-space:nowrap}
@media (max-width:640px){.oc-toc{columns:1}}
</style>
"""


def links_for(cite, own=None):
    out = []
    for kind, label in (own or []):
        out.append((label, kind))
    if not own:
        for kind, label, url in LINKS.get(cite, []):
            out.append((KIND.get(kind, (label, label))[0] + " (" + label + ")", url))
    return out


def reading(cite, links=()):
    lk = "".join(f' <a class="oc-lk" href="{esc(u)}" rel="noopener">{esc(tr(lab, lab.replace("Published version", "Versi terbit").replace("Free copy", "Salinan gratis")))}</a>'
                 for lab, u in links)
    return f'<li><span data-noi18n>{esc(cite)}</span>{lk}</li>'


def titled(en, idn):
    for tail in (" · Institute for Migrant Rights", " · IMR"):
        tr(en + tail, idn + tail)
    return en


def finish(slug, head_extra=""):
    p = ROOT / "site" / slug / "index.html"
    h = p.read_text(encoding="utf-8")
    h = h.replace('<script src="/assets/lang-growth.js" defer></script>',
                  '<script src="/assets/lang-growth.js" defer></script>\n' + LANG, 1)
    p.write_text(h, encoding="utf-8")


def credit():
    return (f'<p class="cr-small">{tr("Syllabus by", "Silabus oleh")} <span data-noi18n>{esc(FIRST["author"])}.</span> '
            f'<span>{tr("Published by the Institute for Migrant Rights.", "Diterbitkan oleh Institute for Migrant Rights.")}</span> '
            f'<span>{tr("Free to teach, translate and adapt under CC BY 4.0.", "Bebas diajarkan, diterjemahkan, dan disesuaikan dengan lisensi CC BY 4.0.")}</span></p>')


SERIES_EN = "Understanding Law beyond the West"
SERIES_ID = "Memahami Hukum di Luar Barat"
tr(SERIES_EN, SERIES_ID)
FIRST_SLUG = BASE + "/first-course"


def brochure(name):
    """Links to the course's two-page brochure, English and Indonesian (copied from data/.../files/)."""
    return (f'<p><a class="gp-btn ghost" href="/courses/understanding-law-beyond-the-west/files/{name}-brochure-en.pdf">'
            f'{tr("Brochure (PDF, English)", "Brosur (PDF, bahasa Inggris)")}</a> '
            f'<a class="gp-btn ghost" href="/courses/understanding-law-beyond-the-west/files/{name}-brochure-id.pdf">'
            f'{tr("Brochure (PDF, Indonesian)", "Brosur (PDF, bahasa Indonesia)")}</a></p>')


_out = ROOT / "site" / "courses" / "understanding-law-beyond-the-west" / "files"
_out.mkdir(parents=True, exist_ok=True)
for _f in (SRC / "files").glob("*.pdf"):
    shutil.copyfile(_f, _out / _f.name)

# ---------------------------------------------------------------- sixteen weeks for each course
WEEKS = json.loads((SRC / "weeks.json").read_text(encoding="utf-8"))
COMMON = WEEKS["common"]
HERO_BG = ("One of five background courses, for anyone curious about where Coding Law across Traditions comes from: IMR's course on coding the decisions in its Court Decisions database.",
           "Salah satu dari lima mata kuliah latar belakang, bagi siapa pun yang ingin tahu dari mana Mengodekan Hukum Lintas Tradisi berasal, yaitu mata kuliah IMR tentang pengodean putusan dalam basis data Putusan Pengadilan.")


def cites(items):
    """Readings as (cite, [(label, url)]). The first course keeps its links with each reading; the others use links.json."""
    out = []
    for r in items:
        if isinstance(r, dict):
            out.append((r["cite"], [(lab, u) for lab, u in r.get("links", [])]))
        else:
            out.append((r, links_for(r)))
    return out


def reading_list(main, supporting):
    h = []
    if main:
        h.append(f'<p class="oc-rl">{tr("Main reading", "Bacaan utama")}</p><ul>' + "".join(reading(c, lk) for c, lk in main) + "</ul>")
    if supporting:
        label = tr("Supporting reading", "Bacaan pendukung") if len(supporting) == 1 else tr("Supporting readings", "Bacaan pendukung")
        h.append(f'<p class="oc-rl">{label}</p><ul>' + "".join(reading(c, lk) for c, lk in supporting) + "</ul>")
    return "".join(h)


def toc(sessions, wk):
    h = [f'<ol class="oc-toc">']
    for i, s in enumerate(sessions, 1):
        h.append(f'<li><a href="#s{i}">{esc(tr(s["title_en"], s["title_id"]))}</a> <span class="oc-wk"><span>{tr("Weeks", "Minggu")}</span> {2 * i - 1}–{2 * i}</span></li>')
    for n, key in ((15, "w15"), (16, "w16")):
        t = COMMON[key][0]
        h.append(f'<li><a href="#w{n}">{esc(tr(t[0], t[1]))}</a> <span class="oc-wk"><span>{tr("Week", "Minggu")}</span> {n}</span></li>')
    h.append("</ol>")
    return "".join(h)


def course_body(sessions, wk, main_of, question_of):
    """Sessions with their two weeks, the part headings, the two paper weeks, AI use and teaching abroad."""
    parts = {p[0]: (p[1], p[2]) for p in wk["parts"]}
    h = []
    for i, s in enumerate(sessions, 1):
        if i in parts:
            h.append(f'<h2 class="oc-part">{esc(tr(*parts[i]))}</h2>')
        sup = cites(s["supporting"])
        w = wk["sessions"][i - 1]
        a, b = 2 * i - 1, 2 * i
        h.append(f'<section class="oc-s" id="s{i}"><p class="oc-n"><span>{tr("Session", "Sesi")}</span> {i} · <span>{tr("Weeks", "Minggu")}</span> {a}–{b}</p>'
                 f'<h3>{esc(tr(s["title_en"], s["title_id"]))}</h3><p>{esc(tr(s["gist_en"], s["gist_id"]))}</p>')
        h.append(f'<div class="oc-w" id="w{a}"><h4><span>{tr("Week", "Minggu")}</span> {a}</h4>'
                 + reading_list(main_of(s), [sup[j] for j in w["a"]["read"]])
                 + f'<p><b>{tr("In class:", "Di kelas:")}</b> {esc(tr(w["a"]["en"], w["a"]["id"]))}</p></div>')
        h.append(f'<div class="oc-w" id="w{b}"><h4><span>{tr("Week", "Minggu")}</span> {b}</h4>'
                 + reading_list([], [sup[j] for j in w["b"]["read"]])
                 + f'<p><b>{tr("In class:", "Di kelas:")}</b> {esc(tr(w["b"]["en"], w["b"]["id"]))}</p>')
        q = question_of(s)
        if q:
            h.append(f'<p class="oc-q"><b>{tr("A question to work on:", "Pertanyaan untuk dikerjakan:")}</b> {esc(tr(*q))}</p>')
        h.append("</div></section>")
    h.append(f'<h2 class="oc-part">{tr("The Final Paper", "Makalah Akhir")}</h2>')
    theme_en, theme_id = wk["theme"]
    for n, key in ((15, "w15"), (16, "w16")):
        (t_en, t_id), (x_en, x_id) = COMMON[key]
        x_en, x_id = x_en.replace("{theme}", theme_en), x_id.replace("{theme}", theme_id)
        h.append(f'<section class="oc-s" id="w{n}"><p class="oc-n"><span>{tr("Week", "Minggu")}</span> {n}</p><h3>{esc(tr(t_en, t_id))}</h3>'
                 f'<p>{esc(tr(x_en, x_id))}</p></section>')
    h.append(f'<section class="gp-sec" id="ai"><p class="gp-num">{tr("AI tools", "Perangkat AI")}</p><h2>{tr("Using AI tools", "Memakai perangkat AI")}</h2>'
             f'<p>{esc(tr(*COMMON["ai"]))}</p></section>')
    h.append(f'<section class="gp-sec" id="abroad"><p class="gp-num">{tr("Outside Indonesia", "Di luar Indonesia")}</p><h2>{tr("Teaching it outside Indonesia", "Mengajarkannya di luar Indonesia")}</h2>'
             f'<p>{esc(tr(*COMMON["abroad"]))}</p></section>')
    return "".join(h)


def course_frame(sessions, wk, paper):
    """How the course runs, the list of sessions and weeks, outcomes and assessment."""
    h = [f'<section class="gp-sec" id="weeks"><p class="gp-num">{tr("Sixteen weeks", "Enam belas minggu")}</p><h2>{tr("How the course runs", "Cara mata kuliah ini berjalan")}</h2>'
         f'<p>{esc(tr(*COMMON["how"]))}</p>{toc(sessions, wk)}</section>']
    h.append(f'<section class="gp-sec" id="outcomes"><p class="gp-num">{tr("Learning outcomes", "Capaian pembelajaran")}</p><h2>{tr("What students will be able to do", "Yang akan dapat dilakukan mahasiswa")}</h2>'
             f'<p>{tr("By the end of the course, students should be able to:", "Pada akhir mata kuliah, mahasiswa diharapkan dapat:")}</p><ol>'
             + "".join(f"<li>{esc(tr(en, idn))}</li>" for en, idn in wk["outcomes"]) + "</ol></section>")
    h.append(f'<section class="gp-sec" id="assessment"><p class="gp-num">{tr("Assessment", "Penilaian")}</p><h2>{tr("The work students do", "Tugas mahasiswa")}</h2>'
             f'<p>{esc(tr(*paper))}</p><p>{esc(tr(*wk["journal"]))}</p></section>')
    return "".join(h)


# ---------------------------------------------------------------- the first course
FW = WEEKS["first"]
m = [f"""<div class="gp"><section class="gp-hero"><p class="gp-eb">{tr("Background course · Coding Law across Traditions", "Mata kuliah latar belakang · Mengodekan Hukum Lintas Tradisi")}</p>
<h1>{esc(FIRST["title_en"])}</h1>
<p>{tr("The course that started the series, on how law is engaged beyond the West, written for Indonesian law schools: sixteen weeks, in seven sessions of two weeks each and two weeks for the students' own papers.", "Mata kuliah yang mengawali seri ini, tentang cara berhukum di luar Barat, yang ditulis untuk fakultas hukum di Indonesia: enam belas minggu, terdiri atas tujuh sesi yang masing-masing berlangsung dua minggu dan dua minggu untuk makalah mahasiswa sendiri.")}</p>
{credit()}
<p>{tr(*HERO_BG)} <a href="/courses/coding-law-across-traditions/">{tr("Go to the coding course", "Buka mata kuliah pengodean")}</a></p>
{brochure("understanding-law-beyond-the-west")}
<p><a class="gp-btn ghost" href="/courses/">{tr("All open courses", "Semua mata kuliah terbuka")}</a></p>
</section>
<section class="gp-sec"><p class="gp-num">{tr("About the course", "Tentang mata kuliah")}</p>"""]
for en, idn in FIRST["intro"]:
    m.append(f"<p>{esc(tr(en, idn))}</p>")
m.append("</section>")
m.append(course_frame(FIRST["sessions"], FW, FW["paper"]))
m.append(course_body(FIRST["sessions"], FW, lambda s: cites(s["main"]), lambda s: None))
m.append("</div>")
common.page(FIRST_SLUG, titled(FIRST["title_en"] + ": the first course in the series", SERIES_ID + ": mata kuliah pertama dalam seri"),
            "An open course of sixteen weeks on how law is engaged beyond the West: seven two-week sessions, each week with a seminar and a short exercise, and a final paper. Written for Indonesian law schools and free to adapt, in English and in Indonesian as " + SERIES_ID + ".",
            "\n".join(m), extra_head=CSS, ld_type="Course")
finish(FIRST_SLUG)

# ---------------------------------------------------------------- the four later courses
for c in SERIES["courses"]:
    slug = BASE + "/" + c["slug"]
    tr(c["title_en"], c["title_id"])
    wk = WEEKS[c["id"]]
    m = [f"""<div class="gp"><section class="gp-hero"><p class="gp-eb">{tr("Background course · Coding Law across Traditions", "Mata kuliah latar belakang · Mengodekan Hukum Lintas Tradisi")}</p>
<h1>{esc(c["title_en"])}</h1>
<p>{esc(tr(c["asks_en"], c["asks_id"]))}</p>
{credit()}
<p>{tr(*HERO_BG)} <a href="/courses/coding-law-across-traditions/">{tr("Go to the coding course", "Buka mata kuliah pengodean")}</a></p>
{brochure(c["slug"])}
<p><a class="gp-btn ghost" href="/courses/">{tr("All open courses", "Semua mata kuliah terbuka")}</a></p>
</section>"""]
    m.append(course_frame(c["sessions"], wk, (c["paper_en"], c["paper_id"])))
    m.append(course_body(c["sessions"], wk, lambda s: cites([s["main"]]),
                         lambda s: (s["q_en"], s["q_id"]) if s.get("q_en") else None))
    m.append("</div>")
    sep = ", " if ":" in c["title_en"] else ": "
    common.page(slug, titled(c["title_en"] + sep + "an open course", c["title_id"] + (", " if ":" in c["title_id"] else ": ") + "mata kuliah terbuka"),
                c["asks_en"].replace("'", "’") + " Sixteen weeks: seven two-week sessions, each week with a seminar and a short exercise, and a final paper. An open course for law schools, in English and in Indonesian as " + c["title_id"] + ".",
                "\n".join(m), extra_head=CSS, ld_type="Course")
    finish(slug)

# ---------------------------------------------------------------- /courses/
def card(href, title_en, title_id, text_en, text_id, tag_en="", tag_id=""):
    tag = f'<p class="oc-tag">{tr(tag_en, tag_id)}</p>' if tag_en else ""
    return (f'<div class="gp-card oc-card">{tag}<h3><a href="{href}">{esc(tr(title_en, title_id))}</a></h3>'
            f'<p>{esc(tr(text_en, text_id))}</p></div>')


m = [f"""<div class="gp"><section class="gp-hero"><p class="gp-eb">{tr("Open courses", "Mata kuliah terbuka")}</p>
<h1>{esc(CODING["title_en"])}</h1>
<p>{tr("IMR offers open courses because of its coding work. Each decision in IMR's Court Decisions database has to be read and coded by a person, and each code is a judgment about what a court decided and why. Most of the decisions are still waiting for that reading. Coding Law across Traditions teaches that work as an act of interpretation: students read and code the decisions themselves, test what the codes can show, and ask what no code can hold. The course runs for sixteen weeks and can be adjusted to any country or legal tradition.", "IMR menawarkan mata kuliah terbuka karena kerja pengodeannya. Setiap putusan dalam basis data Putusan Pengadilan IMR harus dibaca dan dikodekan oleh seseorang, dan setiap kode adalah penilaian tentang apa yang diputus pengadilan dan mengapa. Sebagian besar putusan itu masih menunggu untuk dibaca. Mengodekan Hukum Lintas Tradisi mengajarkan kerja itu sebagai kerja penafsiran: mahasiswa membaca dan mengodekan sendiri putusan-putusan itu, menguji apa yang dapat ditunjukkan oleh kode-kode itu, dan bertanya apa yang tidak dapat ditampung oleh kode mana pun. Mata kuliah ini berlangsung enam belas minggu dan dapat disesuaikan dengan negara atau tradisi hukum mana pun.")}</p>
<p>{tr("All of the courses are free to teach, translate and adapt under CC BY 4.0. They are drafts, and we welcome comments from anyone who teaches them.", "Semua mata kuliah ini bebas diajarkan, diterjemahkan, dan disesuaikan dengan lisensi CC BY 4.0. Semuanya masih draf, dan kami menyambut masukan dari siapa pun yang mengajarkannya.")}</p>
<p><a class="gp-btn" href="/courses/coding-law-across-traditions/">{tr("Go to the course", "Buka mata kuliah")}</a> <a class="gp-btn ghost" href="/court-decisions/">{tr("Open the Court Decisions database", "Buka basis data Putusan Pengadilan")}</a></p>
</section>
<section class="gp-sec" id="beyond-the-west"><p class="gp-num">{tr("Background", "Latar belakang")}</p><h2>{tr("Five background courses: " + SERIES_EN, "Lima mata kuliah latar belakang: " + SERIES_ID)}</h2>
<p>{tr("For anyone curious about where the coding course comes from, these five courses are its background. They ask how law is made, reasoned with, lived and remembered beyond the West, and the coding course grew out of them. They were written for Indonesian law schools, each runs for sixteen weeks, in seven two-week sessions with a short exercise every week and a final paper, and each can also be taught on its own.", "Bagi siapa pun yang ingin tahu dari mana mata kuliah pengodean berasal, kelima mata kuliah ini adalah latar belakangnya. Kelimanya bertanya bagaimana hukum dibuat, dinalar, dijalani, dan diingat di luar Barat, dan mata kuliah pengodean tumbuh dari kelimanya. Mata kuliah ini ditulis untuk fakultas hukum di Indonesia, masing-masing berlangsung enam belas minggu, terdiri atas tujuh sesi dua mingguan dengan latihan singkat setiap minggu dan sebuah makalah akhir, dan masing-masing juga dapat diajarkan secara tersendiri.")}</p>
<div class="gp-grid">"""]
m.append(card(f"/{FIRST_SLUG}/", FIRST["title_en"] + ": the first course", SERIES_ID + ": mata kuliah pertama",
              "How law is engaged beyond the West, from legal origins and transplants to the humanities and the social sciences.",
              "Cara berhukum di luar Barat, dari asal-usul hukum dan pencangkokan hukum hingga ilmu humaniora dan ilmu-ilmu sosial.",
              "The first course", "Mata kuliah pertama"))
for c in SERIES["courses"]:
    m.append(card(f"/{BASE}/{c['slug']}/", c["title_en"], c["title_id"], c["asks_en"], c["asks_id"]))
m.append("</div></section></div>")
common.page("courses", titled("Open courses", "Mata kuliah terbuka"),
            "IMR's open courses for law schools: Coding Law across Traditions, on coding the decisions in IMR's Court Decisions database, and its five background courses, Understanding Law beyond the West. Free to teach and adapt, in English and Indonesian (mata kuliah terbuka).",
            "\n".join(m), extra_head=CSS, ld_type="CollectionPage")
finish("courses")

# ---------------------------------------------------------------- Indonesian
js = ("/* Indonesian for /courses/ and the Understanding Law beyond the West pages. Built by build/course-pages/build_series.py.\n"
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
(ROOT / "site" / "assets" / "lang-courses.js").write_text(js, encoding="utf-8")
print("wrote site/assets/lang-courses.js with", len(common.ID), "strings")
