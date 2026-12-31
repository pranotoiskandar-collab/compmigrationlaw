#!/usr/bin/env python3
"""Site improvements agreed with Pranoto on 3 December 2026. Runs at publish time (see netlify.toml),
on the copy Netlify publishes, after tools/para_numbers.py and before tools/optimize_site.py.
Nothing in site/ is changed in the repository. Idempotent.

1. Indonesian copies of the key pages at /id/<page> (Google can find and show them in Indonesian):
   html lang="id", their own canonical address, hreflang links both ways, Indonesian title and
   description where the site dictionary has them, links between the copies, and the sitemap.
   The body text is translated in the browser by /assets/lang.js, as on the English pages.
2. Lighter pages: the Indonesian word lists (lang-growth, lang-warm, lang-pages, the dictionary
   inside lang.js and lang-extra) become one file, /assets/lang-id.js, that is loaded only when the
   page is shown in Indonesian. Switching language on a page that has not loaded it reloads the page.
   The Legal Clinic pages keep loading it at once, because they work offline.
3. Homepage: "Start here" doors for workers, helpers and researchers, with a search box.
4. Country, topic and corridor pages: "Data last updated · How to cite · Report a problem" under the title.
5. /report/: not counted as a visit unless the visitor came from a page of this site (bots open the
   report links of every page), and closed to search engines in robots.txt.
6. Phones: larger tap areas for small links in lists and tables; the citation note link reads clearly.

Usage: python3 tools/upgrades.py [SITE_DIR]
"""
import hashlib
import html as H
import json
import pathlib
import re
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "site"
BASE = "https://theimr.org"

# The pages with an Indonesian copy. Key = English address; value = source file in site/.
KEY_PAGES = ["/", "/legal-help/", "/laws/", "/legal-clinic/", "/legal-clinic/how-we-work/",
             "/legal-clinic/trafficking-check/", "/legal-clinic/what-works/", "/rights-checklist/",
             "/databases/", "/court-decisions/", "/countries-of-origin/", "/southeast-asia/", "/gcc/",
             "/east-asia/", "/domestic-workers/", "/government-hate-speech/", "/support/volunteer/", "/open-data/",
             "/search/", "/people.html", "/contact.html", "/countries/", "/topics/",
             # Added 16 Dec 2026 (Pranoto): every other main page, each with an Indonesian description
             # (not /codebook/, whose text is English only; /field-guide/ has its own /field-guide/id/).
             "/ai-use/", "/app/", "/compare/", "/country-sheets/", "/coverage/", "/data-quality/",
             "/east-asia/mechanisms/", "/follow/", "/gcc/mechanisms/", "/government-hate-speech/elections/",
             "/impact/", "/international-standards/", "/legal-clinic/after-return.html", "/materials/",
             "/materials/flyers/", "/materials/flyers/governments/", "/materials/flyers/international-organisations/",
             "/materials/flyers/ngos/", "/materials/flyers/students/", "/materials/flyers/universities/",
             "/materials/flyers/workers-and-families/", "/migration-law/", "/migration-law/national-laws/",
             "/migration-policies/", "/partners/", "/publications.html", "/ratifications/", "/support/",
             "/timeline/", "/updates/"]

# Indonesian page descriptions (meta description and og:description of the /id/ copies), by English address.
# {0}, {1}, ... stand for the 1st, 2nd, ... number in the English description, so counts stay current.
# Standing rule (Pranoto, 16 Dec 2026): when a page's content changes, update its description here too.
ID_DESC = json.loads((ROOT / "tools" / "publish" / "id-descriptions.json").read_text(encoding="utf-8"))
NUM_RE = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])")


def id_desc(path, en):
    t = ID_DESC.get(path)
    if not t:
        return None
    if "{" in t:
        nums = [n.replace(",", ".") for n in NUM_RE.findall(en)]
        try:
            t = re.sub(r"\{(\d+)\}", lambda m: nums[int(m.group(1))], t)
        except IndexError:
            print("upgrades: description numbers changed for", path)
            return None
    return t

MON = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
       "id": ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]}


def src_file(path):
    return SITE / (path.lstrip("/") + "index.html" if path.endswith("/") else path.lstrip("/"))


def read(p):
    return p.read_text(encoding="utf-8")


def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding="utf-8")


def fhash(p):
    return hashlib.sha1(p.read_bytes()).hexdigest()[:10]


def fmt_date(iso, lang):
    y, m, d = (int(x) for x in iso[:10].split("-"))
    return "%d %s %d" % (d, MON[lang][m - 1], y)


# ---------------------------------------------------------------- dictionary (for titles only)
def dictionary():
    D = {}
    for f in ("lang-pages.js", "lang-growth.js", "lang-warm.js", "lang-support.js"):  # lang-support.js: /support/ title (30 Dec 2026)
        m = re.search(r"var A = (\{.*?\n\});", read(SITE / "assets" / f), re.S)
        if m:
            try:
                D.update(json.loads(m.group(1)))
            except ValueError:
                pass
    first = read(SITE / "assets" / "lang.js").split("\n", 1)[0]
    if first.startswith("window.SITE_I18N="):
        try:
            for k, v in json.loads(first[len("window.SITE_I18N="):].rstrip(";")).get("id", {}).items():
                D.setdefault(k, v)
        except ValueError:
            pass
    try:
        for k, v in json.loads(read(ROOT / "tools" / "publish" / "id-extra.json")).items():
            if isinstance(v, str):
                D.setdefault(k, v)
    except (OSError, ValueError):
        pass
    return D


TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
SUFFIX = " · Institute for Migrant Rights"


def tr_title(t, D):
    t = H.unescape(t).strip()
    if t in D:
        return D[t]
    if t.endswith(SUFFIX) and t[: -len(SUFFIX)] in D:
        return D[t[: -len(SUFFIX)]] + SUFFIX
    return None


# ---------------------------------------------------------------- 1. Indonesian copies
def id_path(path):
    return "/id" + path if path != "/" else "/id/"


def alt_links(path):
    en, idp = BASE + path, BASE + id_path(path)
    return ('<link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="id" href="%s">'
            '<link rel="alternate" hreflang="x-default" href="%s">' % (en, idp, en))


def absolutize(s, path):
    """Relative src/href (not #anchors, not other schemes) become absolute, as seen from the English page."""
    folder = path if path.endswith("/") else path.rsplit("/", 1)[0] + "/"

    def sub(m):
        attr, q, ref = m.group(1), m.group(2), m.group(3)
        if re.match(r"^(?:[a-z][a-z0-9+.-]*:|/|#|\?|\{|\$)", ref, re.I) or not ref:
            return m.group(0)
        parts = (folder + ref).split("/")
        out = []
        for x in parts:
            if x == "..":
                if len(out) > 1:
                    out.pop()
            elif x != ".":
                out.append(x)
        return "%s=%s%s%s" % (attr, q, "/".join(out), q)

    return re.sub(r'\b(href|src|action)=(["\'])([^"\']*)\2', sub, s)


def make_id_copies(D):
    made = []
    for path in KEY_PAGES:
        src = src_file(path)
        if not src.is_file():
            print("upgrades: no page for", path)
            continue
        s = read(src)
        # English page: tell search engines about its Indonesian copy.
        if 'hreflang="id"' not in s:
            write(src, s.replace("</head>", alt_links(path) + "</head>", 1))
        made.append(path)

    copies = set(made)
    for path in made:
        s = read(src_file(path))
        s = absolutize(s, path)
        idp = id_path(path)
        # Links between the copies stay in Indonesian.
        def link(m):
            ref = m.group(2)
            base, _, frag = ref.partition("#")
            base_q, _, query = base.partition("?")
            if base_q in copies:
                return m.group(1) + id_path(base_q) + ("?" + query if query else "") + ("#" + frag if frag else "") + m.group(3)
            return m.group(0)
        s = re.sub(r'(<a\b[^>]*?\bhref=")([^"]*)(")', link, s)
        s = re.sub(r"<html\b[^>]*>", '<html lang="id" data-imr-lang="id">', s, count=1)
        s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % (BASE + idp), s, count=1)
        if 'rel="canonical"' not in s:
            s = s.replace("</head>", '<link rel="canonical" href="%s"></head>' % (BASE + idp), 1)
        s = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % (BASE + idp), s)
        s = s.replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="id_ID">')
        m = TITLE_RE.search(s)
        if m:
            t = tr_title(m.group(1), D)
            if t:
                s = s[: m.start()] + "<title>%s</title>" % H.escape(t, quote=False) + s[m.end():]
                s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % H.escape(t), s)
        for attr in ('name="description"', 'property="og:description"'):
            dm = re.search(r'<meta %s content="([^"]*)">' % attr, s)
            if dm:
                en_d = H.unescape(dm.group(1)).strip()
                t = id_desc(path, en_d) or D.get(en_d)
                if t:
                    s = s[: dm.start()] + '<meta %s content="%s">' % (attr, H.escape(t)) + s[dm.end():]
        # Before any other script: this page is Indonesian, unless the visitor asked for English with ?lang=en.
        boot = ("<script>try{if(new URLSearchParams(location.search).get('lang')!=='en')"
                "localStorage.setItem('imr-lang','id')}catch(e){}</script>")
        s = re.sub(r"(<head\b[^>]*>)", r"\1" + boot + '<meta name="imr-id-copy" content="1">', s, count=1)
        s = s.replace("<body", '<body data-en-href="%s"' % path, 1) if "data-en-href" not in s else s
        dst = SITE / idp.lstrip("/")
        write(dst / "index.html" if idp.endswith("/") else dst, s)
    # Sitemap
    sm = SITE / "sitemap.xml"
    if sm.is_file() and made:
        x = read(sm)
        add = "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (BASE + id_path(p), date.today().isoformat())
                      for p in made if "<loc>%s</loc>" % (BASE + id_path(p)) not in x)
        if add:
            write(sm, x.replace("</urlset>", add + "</urlset>", 1))
    print("upgrades: Indonesian copies of", len(made), "key pages")


# ---------------------------------------------------------------- 2. lazy Indonesian word lists
DICT_TAGS = re.compile(r'[ \t]*<script src="/assets/(lang-growth|lang-warm|lang-pages|lang-extra)\.js(?:\?v=[^"]*)?"[^>]*></script>\n?')
LANG_TAG = re.compile(r'<script src="/assets/lang\.js(?:\?v=[^"]*)?"[^>]*></script>')

ENGINE_CLICK_OLD = "box.addEventListener('click', function (e) { var b = e.target.closest('[data-sl]'); if (b) setLang(b.dataset.sl); });"
ENGINE_CLICK_NEW = ("box.addEventListener('click', function (e) { var b = e.target.closest('[data-sl]'); if (!b) return; var l = b.dataset.sl;"
                    " var en = document.body && document.body.getAttribute('data-en-href');"
                    " if (l === 'en' && en) { store('en'); location.href = en + location.hash; return; }"
                    " if (l !== 'en' && !D[l]) { store(l); var u = new URL(location.href); if (u.searchParams.has('lang')) { u.searchParams.set('lang', l); location.href = u.href; } else location.reload(); return; }"
                    " setLang(l); });")
ENGINE_Q_OLD = "var q = new URLSearchParams(location.search).get('lang');"
ENGINE_Q_NEW = "var q = new URLSearchParams(location.search).get('lang') || document.documentElement.getAttribute('data-imr-lang');"


def lazy_lang():
    A = SITE / "assets"
    lang = read(A / "lang.js")
    if "lang-id.js" in lang or not lang.startswith("window.SITE_I18N="):
        print("upgrades: lang.js already split or not in the expected form; skipped")
        return
    dict_line, engine = lang.split("\n", 1)
    if ENGINE_CLICK_OLD not in engine or ENGINE_Q_OLD not in engine:
        print("upgrades: lang.js switch code changed; word lists not split (pages unchanged)")
        return
    parts = [read(A / "lang-growth.js"), read(A / "lang-warm.js"), read(A / "lang-pages.js"), dict_line,
             read(A / "lang-extra.js")]
    write(A / "lang-id.js", "/* Indonesian word lists for the site switch, in one file (tools/upgrades.py). */\n" + "\n;\n".join(parts) + "\n")
    engine = engine.replace(ENGINE_CLICK_OLD, ENGINE_CLICK_NEW).replace(ENGINE_Q_OLD, ENGINE_Q_NEW)
    write(A / "lang.js", "/* The word lists are in /assets/lang-id.js, loaded only for Indonesian (tools/upgrades.py). */" + engine)
    v = fhash(A / "lang-id.js")
    eager = '<script src="/assets/lang-id.js?v=%s" defer></script>\n' % v
    boot = ("<script>(function(){var l;try{var q=new URLSearchParams(location.search).get('lang');"
            "l=(q==='en'||q==='id')?q:localStorage.getItem('imr-lang');}catch(e){}"
            "if(!l)l=document.documentElement.getAttribute('data-imr-lang');"
            "if(l==='id')document.write('<script src=\"/assets/lang-id.js?v=%s\" defer><\\/script>');})();</script>\n" % v)
    n = 0
    for p in SITE.rglob("*.html"):
        s = read(p)
        if not LANG_TAG.search(s) or "/assets/lang-id.js" in s:
            continue
        first = DICT_TAGS.search(s)
        clinic = 'id="langs"' in s
        tag = eager if clinic else boot
        if first:
            s = s[: first.start()] + tag + DICT_TAGS.sub("", s[first.start():])
        else:
            m = LANG_TAG.search(s)
            s = s[: m.start()] + tag + s[m.start():]
        write(p, s)
        n += 1
    sw = SITE / "sw.js"
    if sw.is_file():
        x = read(sw)
        if "'/assets/lang-id.js'" not in x:
            write(sw, x.replace("'/assets/lang.js',", "'/assets/lang.js', '/assets/lang-id.js',", 1))
    print("upgrades: Indonesian word lists load on demand on", n, "pages (lang-id.js %d KB)" % ((A / "lang-id.js").stat().st_size // 1024))


# ---------------------------------------------------------------- 3. homepage doors
START = """<section class="imr-start" aria-labelledby="imr-start-h">
<h2 id="imr-start-h">Start here</h2>
<div class="imr-doors">
<div class="imr-door"><h3>I work abroad, or my family does</h3><p>Find free help near you, check your rights before you go, and read the laws in simple words.</p>
<ul><li><a href="/legal-help/">Find free legal assistance</a></li><li><a href="/rights-checklist/">Know your rights before you go</a></li><li><a href="/laws/">Laws in plain words</a></li></ul></div>
<div class="imr-door"><h3>I help migrant workers</h3><p>For lawyers, unions, NGOs and paralegals: arguments that worked in court, and where to take a case.</p>
<ul><li><a href="/legal-clinic/">Prepare a rights communication</a></li><li><a href="/legal-clinic/what-works/">What works where</a></li><li><a href="/court-decisions/#argument">Arguments courts accepted or rejected</a></li></ul></div>
<div class="imr-door"><h3>I do research</h3><p>Open data on court decisions, laws and treaties, with sources, methods and citations.</p>
<ul><li><a href="/databases/">All databases</a></li><li><a href="/court-decisions/">Court decisions</a></li><li><a href="/open-data/">Open data and downloads</a></li></ul></div>
</div>
<form class="imr-home-search" role="search" action="/search/" method="get"><label for="imr-hq">Search the whole site</label><span><input id="imr-hq" name="q" type="search" placeholder="For example: unpaid wages, Malaysia"><button type="submit">Search</button></span></form>
</section>
"""
START_CSS = """<style id="imr-start-css">
.imr-start{max-width:1120px;margin:8px auto 40px;padding:0 24px;box-sizing:border-box}
.imr-start h2{margin:0 0 16px}
.imr-doors{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:16px}
.imr-door{border:1px solid rgba(128,128,128,.45);padding:18px 20px;border-radius:6px}
.imr-door h3{margin:0 0 6px;font-size:1.15em}
.imr-door p{margin:0 0 10px;font-size:.92em}
.imr-door ul{margin:0;padding:0;list-style:none}
.imr-door li{margin:0;border-top:1px solid rgba(128,128,128,.25)}
.imr-door li a{display:block;padding:10px 0;font-weight:600;font-family:'Figtree',system-ui,sans-serif;font-size:16px}
.imr-door li a::after{content:" \\2192"}
.imr-home-search{margin:20px 0 0;font-family:'Figtree',system-ui,sans-serif}
.imr-home-search label{display:block;font-weight:600;margin:0 0 6px;font-size:16px}
.imr-home-search span{display:flex;gap:8px;max-width:620px}
.imr-home-search input{flex:1;min-width:0;font:inherit;font-size:17px;padding:10px 12px;border:1px solid currentColor;border-radius:4px;background:transparent;color:inherit}
.imr-home-search button{font:600 16px 'Figtree',system-ui,sans-serif;padding:10px 18px;border:1px solid currentColor;border-radius:4px;background:transparent;color:inherit;cursor:pointer}
</style>"""


def homepage():
    for p in (SITE / "index.html",):
        s = read(p)
        if "imr-start" in s:
            continue
        i = s.find("wm-hero")
        j = s.find("</section>", i) if i >= 0 else -1
        if j < 0:
            m = re.search(r"<main\b[^>]*>", s)
            if not m:
                print("upgrades: homepage doors not placed")
                return
            j = m.end()
        else:
            j += len("</section>")
        s = s[:j] + "\n" + START + s[j:]
        s = s.replace("</head>", START_CSS + "</head>", 1)
        write(p, s)
    print("upgrades: homepage doors added")


# ---------------------------------------------------------------- 4. country, topic and corridor pages
LD_DATE = re.compile(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})')


def doi():
    try:
        m = re.search(r'^doi:\s*"?([^"\s]+)', read(ROOT / "CITATION.cff"), re.M)
        return m.group(1) if m else ""
    except OSError:
        return ""


def trust_lines():
    d = doi()
    n = 0
    for p in SITE.rglob("*.html"):
        s = read(p)
        if 'class="sp-main"' not in s or "sp-trust" in s:
            continue
        rel = "/" + str(p.relative_to(SITE)).replace("index.html", "")
        idl = '<html lang="id"' in s
        dates = LD_DATE.findall(s)
        when = max(dates) if dates else ""
        rep = "/report/?page=" + rel.replace("/", "%2F")
        bits = []
        if when:
            bits.append(('Data terakhir diperbarui <time datetime="%s">%s</time>' if idl else 'Data last updated <time datetime="%s">%s</time>')
                        % (when, fmt_date(when, "id" if idl else "en")))
        if re.search(r'<p class="g-note">(Cite as|Kutip sebagai)', s):
            s = re.sub(r'<p class="g-note">(Cite as|Kutip sebagai)', r'<p class="g-note" id="cite">\1', s, count=1)
            bits.append('<a href="#cite">%s</a>' % ("Cara mengutip halaman ini" if idl else "How to cite this page"))
            if d:
                s = re.sub(r'(<p class="g-note" id="cite">[^<]*?)(Data CC BY 4\.0\.|Data CC BY 4\.0|CC BY 4\.0\.)',
                           lambda m: m.group(1) + 'Dataset DOI: <a href="https://doi.org/%s">%s</a>. ' % (d, d) + m.group(2), s, count=1)
        bits.append('<a href="%s" rel="nofollow">%s</a>' % (rep, "Laporkan kesalahan" if idl else "Report a problem"))
        line = '<p class="sp-trust g-note" style="margin:6px 0 14px;font-size:15px">%s</p>' % " · ".join(bits)
        m = re.search(r'(<main class="sp-main"[^>]*>.*?</h1>)', s, re.S)
        if not m:
            continue
        s = s[: m.end()] + line + s[m.end():]
        write(p, s)
        n += 1
    print("upgrades: date, citation and report line on", n, "country, topic and corridor pages")


# ---------------------------------------------------------------- 5. /report/ visits and robots.txt
REPORT_GUARD = ("<script>(function(){var r='';try{r=document.referrer?new URL(document.referrer).hostname:''}catch(e){}"
                "if(!/(^|\\.)theimr\\.org$/.test(r)&&r!==location.hostname){window.goatcounter={no_onload:true};window.IMR_NO_COUNT=1;}})();</script>")


def report_page():
    for p in (SITE / "report" / "index.html",):
        if not p.is_file():
            continue
        s = read(p)
        if "IMR_NO_COUNT" in s:
            continue
        i = s.find("<script data-goatcounter")
        s = s[:i] + REPORT_GUARD + s[i:] if i >= 0 else s.replace("</head>", REPORT_GUARD + "</head>", 1)
        write(p, s)
    ev = SITE / "assets" / "imr-events.js"
    if ev.is_file():
        x = read(ev)
        if "IMR_NO_COUNT" not in x:
            write(ev, x.replace("function send(path, title) {", "function send(path, title) {\n    if (window.IMR_NO_COUNT) return;", 1))
    rb = SITE / "robots.txt"
    x = read(rb)
    if "Disallow: /report/" not in x:
        x = x.replace("Allow: /\n", "Allow: /\n# Every page links to its own problem-report form; crawlers need not open them.\nDisallow: /report/\n", 1)
        write(rb, x)
    print("upgrades: /report/ guarded")


# ---------------------------------------------------------------- 6. phones: tap areas and contrast
A11Y_CSS = ('<style id="imr-a11y">.imr-cite-note a{color:inherit!important;text-decoration:underline}'
            '.rail li:not([aria-current]):not(.done){color:inherit}'
            '@media (pointer:coarse){main li a,main p.m a,main p.src a,main figcaption a,main .imr-ai-note a,main p.ft-flag a,main td a{padding-top:4px;padding-bottom:4px}}</style>')


def a11y_css():
    n = 0
    for p in SITE.rglob("*.html"):
        s = read(p)
        if 'id="imr-a11y"' in s or "</head>" not in s:
            continue
        write(p, s.replace("</head>", A11Y_CSS + "</head>", 1))
        n += 1
    print("upgrades: tap-area and contrast rules on", n, "pages")


def main():
    if (SITE / "assets" / "lang-id.js").exists():
        print("upgrades: already applied")
        return
    D = dictionary()
    homepage()            # before the copies, so /id/ gets the doors too
    trust_lines()
    report_page()
    a11y_css()
    make_id_copies(D)
    lazy_lang()           # last: works on every page, the copies included


if __name__ == "__main__":
    main()
