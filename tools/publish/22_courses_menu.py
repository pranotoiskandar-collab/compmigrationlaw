"""Open courses (/courses/): link them from the main menu, the homepage, the sitemap and llms.txt.

The pages are built by build/course-pages/build_course.py and build/course-pages/build_series.py.
Coding Law across Traditions is the centre of the open courses, and the five courses of
Understanding Law beyond the West are its background. In the "Migration Jurisprudence from the South"
menu of every page, a "Teaching" section is added at the end: the coding course, then the background
courses and all open courses under it. On the homepage, a card for the coding course is added to the
end of the same section's grid, and the Court Decisions page links the coding course. Indonesian for
the menu and the card is in id-extra.json. Safe to run more than once. The HTML in the repository is
not changed.
"""
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, SITE  # noqa: E402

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
CARD = ('<a href="/courses/coding-law-across-traditions/"><b>Coding Law across Traditions</b><span>An open course on coding the decisions '
        'in our Court Decisions database, with five background courses.</span></a>')
if home.exists():
    s = home.read_text(encoding="utf-8")
    i = s.find(">Migration Jurisprudence from the South</h2>")
    if i >= 0 and '<b>Coding Law across Traditions</b>' not in s:
        g = s.find('<div class="dbgrid">', i)
        e = s.find("</div></section>", g)
        if g >= 0 and e >= 0:
            s = s[:e] + CARD + s[e:]
            home.write_text(s, encoding="utf-8")
            print("  open courses: homepage card added")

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
