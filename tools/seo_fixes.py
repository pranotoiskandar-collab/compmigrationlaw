#!/usr/bin/env python3
"""Fixes for the warnings in Bing Webmaster Tools' site scan (4 December 2026). Runs at publish time
(see netlify.toml), on the copy Netlify publishes, after tools/press_subdomain.py and before
tools/search_prep.py. Nothing in site/ is changed in the repository. Idempotent.

1. "Title too long": every <title> is cut to at most 60 characters, ending in " · IMR" (or
   " · IMR Press" on the book pages). Long generated titles are shortened in a planned way first
   (for example "Migrant workers' rights in Nepal: court decisions, laws and treaties" becomes
   "Migrant workers' rights in Nepal: cases and laws"); a court decision keeps its
   "(Country, Year)". Only as a last resort are words cut, with "…". The full title stays in the
   page heading and social-media tags, and in <title data-full="…"> so that /assets/lang.js can
   still show its Indonesian translation in the browser tab.
2. "HTML size is too long": /court-decisions/all/ (every decision, by country) grew past 1 MB.
   It becomes a short index of countries, and the lists move to a few part pages of at most
   about 400 KB each (/court-decisions/all/1/, /2/, ...), marked noindex, follow (5 Dec 2026). Old links such as
   /court-decisions/all/#c-indonesia still land on that country's heading, which links on.
   The plain list /court-decisions/d/ (every decision as one link) is split the same way when it
   passes about 600 KB: the page keeps its heading and links to part pages /court-decisions/d/p1/, ...
3. Missing alt text is fixed where the images are made (tools/warm_look.py, the growth pages and the
   country sheets builders); tools/checks/seo_basics.py checks all three in CI.

Usage: python3 tools/seo_fixes.py [SITE_DIR]
"""
import html as H
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "site"
BASE = "https://theimr.org"
LIMIT = 60          # characters, brand included
PART_BYTES = 400_000

# ---------------------------------------------------------------------------------------- titles
BRAND_RE = re.compile(r"\s*[·|–—-]\s*(Institute for Migrant Rights Press|IMR Press|Institute for Migrant Rights(?: \(IMR\))?|IMR)\s*$")
TITLE_RE = re.compile(r"<title(?P<attrs>[^>]*)>(?P<t>.*?)</title>", re.S | re.I)

# Fixed titles for the two home pages (the institute's full name stays in them).
EXACT = {
    "Migration Jurisprudence from the South · Institute for Migrant Rights (IMR)":
        "Institute for Migrant Rights (IMR) · Migration Jurisprudence",
    "Pandangan Hukum Migrasi dari Dunia Berkembang · Institute for Migrant Rights (IMR)":
        "Institute for Migrant Rights (IMR) · Hukum Migrasi",
}

# Planned shorter forms of the generated titles, tried in order until one fits.
FAMILIES = [
    (r"^Migrant workers’ rights in (?P<x>.+): court decisions, laws and treaties$",
     ["Migrant workers’ rights in {x}: cases and laws", "Migrant workers’ rights in {x}", "Migrant rights in {x}"]),
    (r"^(?P<t>.+): migrant worker court decisions in (?P<x>.+)$",
     ["{t}: court decisions in {x}", "{t}: cases in {x}", "{t} in {x}", "{x}: {t}"]),
    (r"^(?P<t>.+): court decisions and law on migrant workers$",
     ["{t}: court decisions and law", "{t}: cases and law", "{t}"]),
    (r"^(?P<n>.+) migrant workers in (?P<x>.+): law, court decisions and legal assistance$",
     ["{n} workers in {x}: rights and free legal help", "{n} workers in {x}: rights and legal help",
      "{n} workers in {x}: rights and help", "{n} migrant workers in {x}: law and help", "{n} migrant workers in {x}", "{n} workers in {x}"]),
    (r"^Migration corridors: law for migrant workers from origin to destination$",
     ["Migration corridors: law from origin to destination"]),
    (r"^Hak pekerja migran di (?P<x>.+): putusan pengadilan, peraturan, dan perjanjian internasional$",
     ["Hak pekerja migran di {x}: putusan dan hukum", "Hak pekerja migran di {x}"]),
    (r"^(?P<t>.+): putusan pengadilan tentang pekerja migran di (?P<x>.+)$",
     ["{t}: putusan pengadilan di {x}", "{t}: putusan di {x}", "{t} di {x}", "{x}: {t}"]),
    (r"^(?P<t>.+): putusan pengadilan dan hukum tentang pekerja migran$",
     ["{t}: putusan pengadilan dan hukum", "{t}: putusan dan hukum", "{t}"]),
    (r"^Pekerja migran (?P<n>.+) di (?P<x>.+): hukum, putusan pengadilan, dan bantuan hukum$",
     ["Pekerja migran {n} di {x}: hak dan bantuan hukum", "Pekerja {n} di {x}: hak dan bantuan hukum",
      "Pekerja migran {n} di {x}: hukum dan bantuan", "Pekerja migran {n} di {x}"]),
    (r"^Koridor migrasi: hukum bagi pekerja migran dari negara asal ke negara tujuan$",
     ["Koridor migrasi: hukum dari negara asal ke tujuan"]),
]
FAMILIES = [(re.compile(p), c) for p, c in FAMILIES]
# Section names that only repeat the menu.
CRUMBS = [" · Migration Jurisprudence from the South", " · Pandangan Hukum Migrasi dari Dunia Berkembang"]


def cut_words(s, n):
    """At most n characters, cut at a word end, with an ellipsis."""
    if len(s) <= n:
        return s
    s = s[:max(n - 1, 1)]
    if " " in s[n // 2:]:
        s = s[:s.rindex(" ")]
    s = s.rstrip(" ,;:·–-(&/")
    # Do not end on a small word ("Minister of…", "Rights and…").
    s = re.sub(r"(?:\s+(?:of|the|and|or|for|in|on|to|by|a|an|de|del|la|dan|di|ke|dari|yang|v\.?|vs\.?|&|And/Or))+$", "", s, flags=re.I)
    return s.rstrip(" ,;:·–-(&/") + "…"


def party(s):
    """First name in a list of parties: 'A, B and C' -> 'A'; keeps 'Inc.' style endings."""
    first = re.split(r",\s+(?!(?:Inc|Ltd|Jr|Sr|Corp|Co|S\.A|LLC|N\.?V)\b)", s, maxsplit=1)[0]
    return first.strip()


ABBR = [("Administrative", "Admin."), ("District", "Dist."), ("Court", "Ct."), ("Branch", "Br."),
        ("Constitutional", "Const."), ("Tribunal", "Trib."), ("Division", "Div.")]


def abbreviate(s):
    for a, b in ABBR:
        s = s.replace(a, b)
    return s


def short_decision(core, room):
    """'Names or court, docket (description) (Country, Year)' -> a shorter form that keeps the
    '(Country, Year)' and, where it fits, the case number, so that titles stay different."""
    m = re.match(r"^(?P<h>.*\S)\s*(?P<tail>\((?:[^()]*,\s*\d{4}|[^()\d]{2,30})\))$", core)
    if not m:
        return None
    head, tail = m.group("h"), m.group("tail")
    budget = room - len(tail) - 1
    if budget < 12:
        return None
    tries = [head]
    # A description in brackets, e.g. "(extension of immigration detention)", goes first.
    base = re.sub(r"\s*\((?:[^()]|\([^()]*\))*\)\s*$", "", head) or head
    tries.append(base)
    docket = None
    if ", " in base:
        a, b = base.rsplit(", ", 1)
        if re.search(r"\d", b) and len(b) <= 30:
            base, docket = a, b
    vs = re.split(r"\s+(?:v\.?|vs\.?|V\.)\s+", base, maxsplit=1)
    left = party(vs[0])
    right = party(vs[1]) if len(vs) == 2 else ""
    left = re.sub(r"^People of the Philippines$", "People", left)

    def names(n):
        """Both names in at most n characters: the second one is cut first."""
        full = left + (" v. " + right if right else "")
        if len(full) <= n:
            return full
        if right and n - len(left) - 4 >= 8:
            return left + " v. " + cut_words(right, n - len(left) - 4)
        if right and len(left) > 14 and n >= 30:
            return cut_words(left, n // 2) + " v. " + cut_words(right, n - n // 2 - 4)
        return cut_words(left, n)

    if docket:
        for nm in (left + (" v. " + right if right else ""), abbreviate(left) if not right else None):
            if nm and len(nm) + len(docket) + 2 <= budget:
                tries.append(nm + ", " + docket)
        n = budget - len(docket) - 2
        if n >= 12:
            tries.append(names(n) + ", " + docket)
            if not right:
                tries.append(cut_words(abbreviate(left), n) + ", " + docket)
    tries.append(names(budget))
    for t in tries:
        if len(t) <= budget:
            return t + " " + tail
    return None


def shorten(title):
    t = H.unescape(re.sub(r"\s+", " ", title)).strip()
    if t in EXACT:
        return EXACT[t]
    m = BRAND_RE.search(t)
    press = bool(m and "Press" in m.group(1))
    brand = " · IMR Press" if press else " · IMR"
    core = BRAND_RE.sub("", t).strip() if m else t
    room = LIMIT - len(brand)
    if len(core) <= room:
        return core + brand
    for c in CRUMBS:
        if core.endswith(c) or c + " ·" in core:
            core = core.replace(c, "")
    if len(core) <= room:
        return core + brand
    for rx, forms in FAMILIES:
        fm = rx.match(core)
        if fm:
            for f in forms:
                c = f.format(**fm.groupdict())
                if len(c) <= room:
                    return c + brand
            core = forms[-1].format(**fm.groupdict())
            break
    d = short_decision(core, room)
    if d:
        return d + brand
    # A page or book title with a subtitle or a "· section" ending: drop those first.
    c = core
    while " · " in c and len(c) > room:
        c = c.rsplit(" · ", 1)[0]
    if len(c) > room and ": " in c and len(c.split(": ", 1)[0]) >= 15:
        c = c.split(": ", 1)[0]
    return cut_words(c, room) + brand


def fix_title(s):
    m = TITLE_RE.search(s)
    if not m or "data-full=" in m.group("attrs"):
        return s, False
    old = H.unescape(re.sub(r"\s+", " ", m.group("t"))).strip()
    new = shorten(m.group("t"))
    if new == old:
        return s, False
    tag = '<title%s data-full="%s">%s</title>' % (m.group("attrs"), H.escape(old, quote=True), H.escape(new, quote=False))
    return s[:m.start()] + tag + s[m.end():], True


# ------------------------------------------------------------------------ /court-decisions/all/
def split_section(sec):
    """A country section bigger than one part (Hong Kong passed 1 MB on 5 Dec 2026) is cut into pieces of
    at most PART_BYTES. The first piece keeps the heading and its anchor; the others get a heading
    "<country>, continued" without an id, so each anchor stays unique."""
    if len(sec.encode("utf-8")) <= PART_BYTES:
        return [sec]
    m = re.match(r"(<h2[^>]*>.*?</h2>)\s*(<ul[^>]*>)(.*)(</ul>)(.*)$", sec, re.S)
    if not m:
        return [sec]
    h, ul, body, _, tail = m.groups()
    items = re.findall(r"<li\b.*?</li>\s*", body, re.S)
    chunks, cur, size = [], [], 0
    for x in items:
        n = len(x.encode("utf-8"))
        if cur and size + n > PART_BYTES:
            chunks.append(cur)
            cur, size = [], 0
        cur.append(x)
        size += n
    if cur:
        chunks.append(cur)
    if len(chunks) < 2:
        return [sec]
    name = re.sub(r"<span.*?</span>", "", re.match(r"<h2[^>]*>(.*?)</h2>", h, re.S).group(1), flags=re.S).strip()
    out = []
    for i, c in enumerate(chunks):
        head = h if i == 0 else '<h2>%s, continued <span class="g-note">(%d)</span></h2>' % (name, len(c))
        out.append(head + ul + "".join(c) + "</ul>" + (tail if i == len(chunks) - 1 else ""))
    return out


def split_all():
    page = SITE / "court-decisions" / "all" / "index.html"
    if not page.exists():
        return 0
    s = page.read_text(encoding="utf-8")
    if len(s.encode("utf-8")) <= PART_BYTES * 1.5 or 'id="cd-all-parts"' in s:
        return 0
    first, last = s.find("<h2 "), s.find("</article>")
    if first < 0 or last < first:
        print("seo_fixes: /court-decisions/all/ is not in the expected form; left as it is")
        return 0
    body = s[first:last]
    # The country sections end where the article's closing </div> starts.
    end = body.rfind("</div>")
    sections, rest = body[:end], body[end:]
    secs = re.split(r"(?=<h2 )", sections)
    secs = [x for x in secs if x.strip()]
    secs = [y for x in secs for y in split_section(x)]
    parts, cur, size = [], [], 0
    for x in secs:
        n = len(x.encode("utf-8"))
        if cur and size + n > PART_BYTES:
            parts.append(cur)
            cur, size = [], 0
        cur.append(x)
        size += n
    if cur:
        parts.append(cur)
    if len(parts) < 2:
        return 0

    def heading_text(sec):
        h = re.match(r"<h2[^>]*>(.*?)</h2>", sec, re.S).group(1)
        h = re.sub(r'<a class="sp-cl".*?</a>', "", h, flags=re.S)
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip()

    def name_of(sec):
        return re.sub(r"\s*\(\d+\)$", "", heading_text(sec))

    def letters(group):
        a, b = name_of(group[0])[:1].upper(), name_of(group[-1])[:1].upper()
        return "countries %s–%s" % (a, b) if a != b else "countries %s" % a

    shell_top, shell_end = s[:first], s[last:]
    index_items, sitemap_urls = [], []
    for k, secs_k in enumerate(parts, 1):
        url = "/court-decisions/all/%d/" % k
        label = letters(secs_k)
        count = sum(len(re.findall(r"<li\b", x)) for x in secs_k)
        # Index: each country keeps its heading and anchor, with a link to its part page.
        idx = []
        for x in secs_k:
            h = re.match(r"<h2[^>]*>.*?</h2>", x, re.S).group(0)
            aid = re.search(r'id="([^"]+)"', h)
            n = len(re.findall(r"<li\b", x))
            href = url + ("#" + aid.group(1) if aid else "")
            idx.append(h.replace("<h2", '<h2 style="font-size:20px;margin:22px 0 4px"', 1)
                       + '<p style="margin:0"><a href="%s">%d decision%s →</a></p>' % (href, n, "" if n == 1 else "s"))
        index_items.append("".join(idx))
        # Part page: the same page shell, with this part's sections.
        top = shell_top
        top = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s%s">' % (BASE, url), top, count=1)
        top = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r"\g<1>%s%s\2" % (BASE, url), top, count=1)
        top = TITLE_RE.sub(lambda m: "<title>%s</title>" % H.escape("All court decisions, %s (part %d) · IMR" % (label, k)), top, count=1)
        top = re.sub(r"<h1>.*?</h1>", "<h1>All court decisions, part %d of %d</h1>" % (k, len(parts)), top, count=1, flags=re.S)
        top = re.sub(r'(<h1>.*?</h1>)\s*<p>.*?</p>\s*<p class="g-note">.*?</p>',
                     lambda m: m.group(1) + '<p>Decisions from %s: %d. <a href="/court-decisions/all/">All countries</a>%s%s</p>' % (
                         H.escape(label), count,
                         (' · <a href="/court-decisions/all/%d/">← Part %d</a>' % (k - 1, k - 1)) if k > 1 else "",
                         (' · <a href="/court-decisions/all/%d/">Part %d →</a>' % (k + 1, k + 1)) if k < len(parts) else ""),
                     top, count=1, flags=re.S)
        top = top.replace(' id="cd-all"', ' id="cd-all-part"', 1)
        # Search Console, 5 Dec 2026: the long lists drew searches for party names (2,679
        # impressions, 0.4% clicked). Keep them out of results so each decision's own page is
        # shown instead; "follow" still lets Google reach every decision through them.
        if 'name="robots"' not in top:
            top = top.replace("</title>", '</title>\n<meta name="robots" content="noindex, follow">', 1)
        out = SITE / "court-decisions" / "all" / str(k) / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(top + "".join(secs_k) + rest + shell_end, encoding="utf-8")
        # Not added to sitemap.xml: a sitemap lists only pages meant to be in search results.

    nav = '<p id="cd-all-parts">The lists are in %d parts: %s.</p>' % (len(parts), " · ".join(
        '<a href="/court-decisions/all/%d/">%s</a>' % (k, H.escape(letters(p)))
        for k, p in enumerate(parts, 1)))
    page.write_text(shell_top.replace("</h1>", "</h1>", 1) + nav + "".join(index_items) + rest + shell_end, encoding="utf-8")

    sm = SITE / "sitemap.xml"
    if sm.exists():
        x = sm.read_text(encoding="utf-8")
        add = "".join("  <url><loc>%s</loc></url>\n" % u for u in sitemap_urls if "<loc>%s</loc>" % u not in x)
        if add:
            sm.write_text(x.replace("</urlset>", add + "</urlset>"), encoding="utf-8")
    return len(parts)


# ------------------------------------------------------------------- /court-decisions/d/ (list)
def split_list():
    page = SITE / "court-decisions" / "d" / "index.html"
    if not page.exists():
        return 0
    s = page.read_text(encoding="utf-8")
    if len(s.encode("utf-8")) <= PART_BYTES * 1.5 or 'id="cd-list-parts"' in s:
        return 0
    k = s.find("All decisions: list")
    u = s.find("<ul>", k)
    e = s.find("</ul>", u)
    if k < 0 or u < 0 or e < 0:
        print("seo_fixes: /court-decisions/d/ is not in the expected form; left as it is")
        return 0
    items = re.findall(r"<li>.*?</li>\n?", s[u + 4:e], re.S)
    parts, cur, size = [], [], 0
    for x in items:
        n = len(x.encode("utf-8"))
        if cur and size + n > PART_BYTES:
            parts.append(cur)
            cur, size = [], 0
        cur.append(x)
        size += n
    if cur:
        parts.append(cur)
    if len(parts) < 2:
        return 0
    top, end = s[:u], s[e + 5:]
    links, first = [], 1
    for i, part in enumerate(parts, 1):
        url = "/court-decisions/d/p%d/" % i
        last = first + len(part) - 1
        t = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s%s">' % (BASE, url), top, count=1)
        t = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r"\g<1>%s%s\2" % (BASE, url), t, count=1)
        t = TITLE_RE.sub(lambda m: "<title>%s</title>" % H.escape("All decisions, list part %d · IMR" % i), t, count=1)
        t = t.replace("<h1>All decisions: list</h1>", "<h1>All decisions: list, part %d of %d</h1>" % (i, len(parts)), 1)
        nav = '<p>Decisions %d to %d. <a href="/court-decisions/d/">All parts</a>%s%s</p>' % (
            first, last,
            (' · <a href="/court-decisions/d/p%d/">← Part %d</a>' % (i - 1, i - 1)) if i > 1 else "",
            (' · <a href="/court-decisions/d/p%d/">Part %d →</a>' % (i + 1, i + 1)) if i < len(parts) else "")
        # Same as the /court-decisions/all/N/ parts: out of search results, links still followed.
        if 'name="robots"' not in t:
            t = t.replace("</title>", '</title>\n<meta name="robots" content="noindex, follow">', 1)
        out = SITE / "court-decisions" / "d" / ("p%d" % i) / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(t + nav + "<ul>\n" + "".join(part) + "</ul>" + end, encoding="utf-8")
        links.append('<li><a href="%s">Part %d: decisions %d to %d</a></li>' % (url, i, first, last))
        first = last + 1
    # The intro count is written by the data scripts and can lag behind; use the real number.
    top = re.sub(r"as plain links\. [\d,]+ decisions\.", "as plain links. %d decisions." % len(items), top, count=1)
    page.write_text(top + '<p id="cd-list-parts">The list is in %d parts.</p><ul>\n%s\n</ul>' % (len(parts), "\n".join(links)) + end,
                    encoding="utf-8")
    # The parts are noindex, so they stay out of sitemap.xml.
    return len(parts)


def main():
    n_parts = split_all()
    n_list = split_list()
    changed = total = 0
    for p in SITE.rglob("*.html"):
        s = p.read_text(encoding="utf-8", errors="surrogateescape")
        total += 1
        s2, ch = fix_title(s)
        if ch:
            p.write_text(s2, encoding="utf-8", errors="surrogateescape")
            changed += 1
    print("seo_fixes: titles shortened on %d of %d pages; /court-decisions/all/ split into %d parts; /court-decisions/d/ into %d" % (changed, total, n_parts, n_list))


if __name__ == "__main__":
    main()
