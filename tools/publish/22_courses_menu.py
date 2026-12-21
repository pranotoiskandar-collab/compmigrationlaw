"""Open courses (/courses/): link them from the main menu, the homepage, the sitemap and llms.txt.

The pages are built by build/course-pages/build_course.py and build/course-pages/build_series.py.
Coding Law across Traditions is the centre of the open courses, and the five courses of
Understanding Law beyond the West are its background. In the "Migration Jurisprudence from the South"
menu of every page, a "Teaching" section is added at the end: the coding course, then the background
courses and all open courses under it. On the homepage, a Teaching section follows that section, with the coding
course at its centre and the background courses beside it, and the Court Decisions page links the coding course. Indonesian for
the menu and the card is in id-extra.json. Safe to run more than once. The HTML in the repository is
not changed.
"""
import json
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, SITE  # noqa: E402
ROOT = SITE.parent

HEAD = re.compile(r"(<span style=\"display:block;padding:12px 16px 2px;font:500 11px 'Figtree',monospace;"
                  r"letter-spacing:\.12em;text-transform:uppercase;color:#[0-9A-Fa-f]{6}\">)Courts</span>")
# the end of the "Migration Jurisprudence from the South" dropdown, just before the Publications link
END = re.compile(r'\n</div>\n</details>\n(?=<a href="/?publications\.html")')


def links(span):
    return ("\n" + span + "Teaching</span>\n"
            '<a href="/courses/coding-law-across-traditions/">Coding Law across Traditions</a>\n'
            '<a href="/courses/#beyond-the-west" style="padding-left:28px">Background courses</a>\n'
            '<a href="/courses/" style="padding-left:28px">All open courses</a>')

n = 0
for p in SITE.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    m = s.find('<nav aria-label="Main"')
    if m < 0:
        continue
    nav_end = s.find("</nav>", m)
    nav = s[:nav_end]
    if 'Coding Law across Traditions</a>\n<a href="/courses/#beyond-the-west"' in nav:
        continue
    h = HEAD.search(nav)
    e = END.search(nav)
    if not h or not e:
        continue
    s = s[:e.start()] + links(h.group(1)) + s[e.start():]
    p.write_text(s, encoding="utf-8")
    n += 1
print(f"  open courses: menu section added to {n} pages")

home = SITE / "index.html"
UL = json.loads((ROOT / "data" / "courses" / "understanding-law-beyond-the-west" / "syllabus.json").read_text(encoding="utf-8"))
SE = json.loads((ROOT / "data" / "courses" / "understanding-law-beyond-the-west" / "series.json").read_text(encoding="utf-8"))
BG = [("/courses/understanding-law-beyond-the-west/first-course/", UL["title_en"])] + \
     [(f"/courses/understanding-law-beyond-the-west/{c['slug']}/", c["title_en"]) for c in SE["courses"]]
TEACH_CSS = ("<style>.imr-teach-g{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:0 28px}"
             ".imr-teach-main{display:block;padding:18px 22px 20px;color:var(--ink);text-decoration:none;"
             "border-left:3px solid var(--acc);background:rgba(61,90,77,.06)}"
             ".imr-teach-main:hover b{color:var(--acc)}"
             ".imr-teach-k{display:block;margin:0 0 8px;font:500 12px/1.3 var(--mono);letter-spacing:.05em;text-transform:uppercase;color:var(--acc)}"
             ".imr-teach-main b{display:block;font-size:26px;line-height:1.15;letter-spacing:-.01em}"
             ".imr-teach-main .t{display:block;margin-top:8px;font-size:15.5px;line-height:1.5;color:var(--soft);max-width:620px}"
             ".imr-teach-main .go{display:inline-block;margin-top:12px;font:500 13px var(--mono);color:var(--acc)}"
             ".imr-teach-bg{padding-top:4px}.imr-teach-bg ol{margin:0;padding-left:20px;font-size:15px;line-height:1.45}"
             ".imr-teach-bg li{margin:0 0 6px}.imr-teach-bg a{color:var(--ink)}.imr-teach-bg a:hover{color:var(--acc)}"
             ".imr-teach-bg p{margin:0 0 10px;font-size:14px;line-height:1.45;color:var(--soft)}"
             "@media (max-width:760px){.imr-teach-g{grid-template-columns:1fr}.imr-teach-bg{padding-top:18px}}</style>")
BAND = ('<section class="band" id="teaching">' + TEACH_CSS +
        '<div class="shead"><h2>Teaching</h2><a href="/courses/">All open courses</a></div><div class="imr-teach-g">'
        '<a class="imr-teach-main" href="/courses/coding-law-across-traditions/"><span class="imr-teach-k">Open course</span>'
        '<b>Coding Law across Traditions</b><span class="t">Each decision in our Court Decisions database has to be read and coded by a person, and most are still waiting. '
        'This course teaches that work as an act of interpretation, over sixteen weeks, and it can be adjusted to any country or legal tradition.</span>'
        '<span class="go">Go to the course</span></a>'
        '<div class="imr-teach-bg"><span class="imr-teach-k">Background, for the curious</span>'
        '<p>Five courses on law beyond the West, from which the coding course grew.</p><ol>'
        + "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in BG) + '</ol></div></div></section>')
if home.exists():
    s = home.read_text(encoding="utf-8")
    i = s.find(">Migration Jurisprudence from the South</h2>")
    if i >= 0 and 'id="teaching"' not in s:
        e = s.find("</section>", i)
        if e >= 0:
            e += len("</section>")
            s = s[:e] + BAND + s[e:]
            home.write_text(s, encoding="utf-8")
            print("  open courses: homepage Teaching section added")

# the Court Decisions page: point teachers to the course built on it
cd = SITE / "court-decisions" / "index.html"
TEACH = '<a href="/courses/coding-law-across-traditions/">A course built on these decisions</a>'
if cd.exists():
    s = cd.read_text(encoding="utf-8")
    k = s.find('<div class="g-acts">')
    if k >= 0 and TEACH not in s:
        e = s.find("</div>", k)
        s = s[:e] + TEACH + s[e:]
        cd.write_text(s, encoding="utf-8")
        print("  open courses: Court Decisions page links the coding course")

sm = SITE / "sitemap.xml"
if sm.exists():
    xml = sm.read_text(encoding="utf-8")
    add = ""
    for path in ("courses/", "courses/understanding-law-beyond-the-west/first-course/",
                 "courses/understanding-law-beyond-the-west/comparative-legal-reasoning/",
                 "courses/understanding-law-beyond-the-west/comparative-jurisprudence-in-the-south/",
                 "courses/understanding-law-beyond-the-west/law-in-time/",
                 "courses/understanding-law-beyond-the-west/law-and-religious-traditions/",
                 "courses/coding-law-across-traditions/"):
        if (SITE / path / "index.html").exists() and f"<loc>{BASE}/{path}</loc>" not in xml:
            add += f"<url><loc>{BASE}/{path}</loc></url>\n"
    # the course syllabus and brochures (PDF), so search engines list them too
    for pdf in sorted((SITE / "courses").glob("*/files/*.pdf")) + sorted((SITE / "courses").glob("*/*/files/*.pdf")):
        rel = pdf.relative_to(SITE).as_posix()
        if f"<loc>{BASE}/{rel}</loc>" not in xml:
            add += f"<url><loc>{BASE}/{rel}</loc></url>\n"
    if add:
        sm.write_text(xml.replace("</urlset>", add + "</urlset>"), encoding="utf-8")
llms = SITE / "llms.txt"
if llms.exists() and "theimr.org/courses/" not in llms.read_text(encoding="utf-8"):
    with llms.open("a", encoding="utf-8") as f:
        f.write("\n## Open courses\n- [Open courses](https://theimr.org/courses/): course outlines for law schools, free to teach "
                "and adapt under CC BY 4.0. The core course is Coding Law across Traditions, in which students code the "
                "decisions in IMR's Court Decisions database as an act of interpretation; it grew out of the five-course "
                "series Understanding Law beyond the West\n")
