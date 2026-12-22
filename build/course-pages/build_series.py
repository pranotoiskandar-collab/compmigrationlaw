"""Build the open courses pages: /courses/ and the Understanding Law beyond the West series.

Reads:
  data/courses/understanding-law-beyond-the-west/syllabus.json  the first course (seven sessions), English and Indonesian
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

# ---------------------------------------------------------------- the first course
m = [f"""<div class="gp"><section class="gp-hero"><p class="gp-eb">{tr("Background course · Coding Law across Traditions", "Mata kuliah latar belakang · Mengodekan Hukum Lintas Tradisi")}</p>
<h1>{esc(FIRST["title_en"])}</h1>
<p>{tr("The course that started the series: seven sessions of about two weeks each, on how law is engaged beyond the West, written for Indonesian law schools.", "Mata kuliah yang mengawali seri ini: tujuh sesi yang masing-masing berlangsung kira-kira dua minggu, tentang cara berhukum di luar Barat, yang ditulis untuk fakultas hukum di Indonesia.")}</p>
{credit()}
<p>{tr("One of five background courses, for anyone curious about where Coding Law across Traditions comes from: IMR's course on coding the decisions in its Court Decisions database.", "Salah satu dari lima mata kuliah latar belakang, bagi siapa pun yang ingin tahu dari mana Mengodekan Hukum Lintas Tradisi berasal, yaitu mata kuliah IMR tentang pengodean putusan dalam basis data Putusan Pengadilan.")} <a href="/courses/coding-law-across-traditions/">{tr("Go to the coding course", "Buka mata kuliah pengodean")}</a></p>
{brochure("understanding-law-beyond-the-west")}
<p><a class="gp-btn ghost" href="/courses/">{tr("All open courses", "Semua mata kuliah terbuka")}</a></p>
</section>
<section class="gp-sec"><p class="gp-num">{tr("About the course", "Tentang mata kuliah")}</p>"""]
for en, idn in FIRST["intro"]:
    m.append(f"<p>{esc(tr(en, idn))}</p>")
m.append("</section>")
for i, s in enumerate(FIRST["sessions"], 1):
    m.append(f'<section class="oc-s" id="s{i}"><p class="oc-n"><span>{tr("Session", "Sesi")}</span> {i}</p><h3>{esc(tr(s["title_en"], s["title_id"]))}</h3>'
             f'<p>{esc(tr(s["gist_en"], s["gist_id"]))}</p><div class="oc-r"><h4>{tr("Main reading", "Bacaan utama")}</h4><ul>')
    for r in s["main"]:
        m.append(reading(r["cite"], [(lab, u) for lab, u in r.get("links", [])]))
    m.append(f'</ul><h4>{tr("Supporting readings", "Bacaan pendukung")}</h4><ul>')
    for r in s["supporting"]:
        m.append(reading(r["cite"], [(lab, u) for lab, u in r.get("links", [])]))
    m.append("</ul></div></section>")
m.append("</div>")
common.page(FIRST_SLUG, titled(FIRST["title_en"] + ": the first course in the series", SERIES_ID + ": mata kuliah pertama dalam seri"),
            "An open course in seven sessions on how law is engaged beyond the West, written for Indonesian law schools and free to adapt, in English and in Indonesian as " + SERIES_ID + ".",
            "\n".join(m), extra_head=CSS, ld_type="Course")
finish(FIRST_SLUG)

# ---------------------------------------------------------------- the four later courses
for c in SERIES["courses"]:
    slug = BASE + "/" + c["slug"]
    tr(c["title_en"], c["title_id"])
    m = [f"""<div class="gp"><section class="gp-hero"><p class="gp-eb">{tr("Background course · Coding Law across Traditions", "Mata kuliah latar belakang · Mengodekan Hukum Lintas Tradisi")}</p>
<h1>{esc(c["title_en"])}</h1>
<p>{esc(tr(c["asks_en"], c["asks_id"]))}</p>
{credit()}
<p>{tr("One of five background courses, for anyone curious about where Coding Law across Traditions comes from: IMR's course on coding the decisions in its Court Decisions database.", "Salah satu dari lima mata kuliah latar belakang, bagi siapa pun yang ingin tahu dari mana Mengodekan Hukum Lintas Tradisi berasal, yaitu mata kuliah IMR tentang pengodean putusan dalam basis data Putusan Pengadilan.")} <a href="/courses/coding-law-across-traditions/">{tr("Go to the coding course", "Buka mata kuliah pengodean")}</a></p>
{brochure(c["slug"])}
<p><a class="gp-btn ghost" href="/courses/">{tr("All open courses", "Semua mata kuliah terbuka")}</a></p>
</section>
<section class="gp-sec"><p class="gp-num">{tr("Sessions", "Sesi")}</p><ol class="oc-toc">"""]
    for i, s in enumerate(c["sessions"], 1):
        m.append(f'<li><a href="#s{i}">{esc(tr(s["title_en"], s["title_id"]))}</a></li>')
    m.append("</ol>")
    if c["paper_en"]:
        m.append(f'<p class="gp-num" style="margin-top:18px">{tr("Assessment", "Penilaian")}</p><p>{esc(tr(c["paper_en"], c["paper_id"]))}</p>')
    m.append("</section>")
    for i, s in enumerate(c["sessions"], 1):
        m.append(f'<section class="oc-s" id="s{i}"><p class="oc-n"><span>{tr("Session", "Sesi")}</span> {i}</p><h3>{esc(tr(s["title_en"], s["title_id"]))}</h3>'
                 f'<p>{esc(tr(s["gist_en"], s["gist_id"]))}</p>')
        if s["q_en"]:
            m.append(f'<p class="oc-q"><b>{tr("A question to work on:", "Pertanyaan untuk dikerjakan:")}</b> {esc(tr(s["q_en"], s["q_id"]))}</p>')
        m.append(f'<div class="oc-r"><h4>{tr("Main reading", "Bacaan utama")}</h4><ul>{reading(s["main"], links_for(s["main"]))}</ul>')
        if s["supporting"]:
            m.append(f'<h4>{tr("Supporting readings", "Bacaan pendukung")}</h4><ul>')
            for r in s["supporting"]:
                m.append(reading(r, links_for(r)))
            m.append("</ul>")
        m.append("</div></section>")
    m.append("</div>")
    sep = ", " if ":" in c["title_en"] else ": "
    common.page(slug, titled(c["title_en"] + sep + "an open course", c["title_id"] + (", " if ":" in c["title_id"] else ": ") + "mata kuliah terbuka"),
                c["asks_en"].replace("'", "’") + " An open course for law schools, in English and in Indonesian as " + c["title_id"] + ".", "\n".join(m), extra_head=CSS, ld_type="Course")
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
<p>{tr("For anyone curious about where the coding course comes from, these five courses are its background. They ask how law is made, reasoned with, lived and remembered beyond the West, and the coding course grew out of them. They were written for Indonesian law schools, each runs for seven sessions with its own question, and each can also be taught on its own.", "Bagi siapa pun yang ingin tahu dari mana mata kuliah pengodean berasal, kelima mata kuliah ini adalah latar belakangnya. Kelimanya bertanya bagaimana hukum dibuat, dinalar, dijalani, dan diingat di luar Barat, dan mata kuliah pengodean tumbuh dari kelimanya. Mata kuliah ini ditulis untuk fakultas hukum di Indonesia, masing-masing berlangsung tujuh sesi dengan pertanyaannya sendiri, dan masing-masing juga dapat diajarkan secara tersendiri.")}</p>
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
