"""Give the published site a warmer, more human look ("People first", chosen by oto, December 2026).

Runs at publish time (see netlify.toml), BEFORE optimize_site.py so that the ?v= version
stamps it adds match the warmed files. Nothing in site/ is changed in the repository, so
build scripts need no rerun step and pages rebuilt later get the same look.

What it does, on the copy Netlify publishes:

1. Colours. The cool mint-grey neutrals (page backgrounds, panels, rules, pale sky of the
   drawn tea hills) become warm paper tones: every pale, low-saturation green is moved to
   hue 38 at the same lightness. The tea green accent (#1E6B4A), the dark ink, the hill
   greens and all chart and status colours stay as they are, so charts keep their meaning.
   Muted grey-green text becomes a warm grey-brown with the same contrast.
2. Labels. Small capitals labels (in pages, style sheets and scripts that write styles) (eyebrows, kickers) are shown in sentence case with
   normal letter spacing, which reads less like a form.
3. Shapes. Buttons become rounded pills, the IMR square gets soft corners, cards on the
   homepage get rounded corners and a soft shadow.
4. Homepage. The hero leads with words and a photograph of the Borobudur ship relief
   (Rijksmuseum print of 1899, CC0; site/images/borobudur/, oto's choice). The world
   map with the case counts comes right under it (oto asked to keep it), then a real story from the courts (the current Case of the month, see
   STORIES) and a short "Who we are" box.
   Warmer wording for the Clinic band. Indonesian for all new text: /assets/lang-warm.js.

Idempotent. Usage:
    python3 tools/warm_look.py [SITE_DIR]
"""
import colorsys
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "site"
MARK = "<!-- imr-warm -->"
SKIP_DIRS = {"vendor", "leaflet", "fonts", "data", "embed"}

# Named neutrals first (exact, so related tints stay consistent), then the general rule.
NAMED = {
    "#B2C7BC": "#DCCDB4",  # rules
    "#9AB3A6": "#C9B898",  # outline of the coded-decisions bar
    "#BCCFC5": "#DDD0B8",
    "#C7D8CE": "#E2D6C0",
    "#3D5A4D": "#5B5446",  # muted text (7:1 on the new paper)
    "#2E493D": "#3E463A",  # soft text
    "#D8E5DE": "#EADFCB",  # light text on the dark Bentham strip
    "#F2E3B3": "#F4C46B",  # sun in the drawn banners
}
HEX = re.compile(r"#([0-9A-Fa-f]{6})\b")


def warm_hex(m):
    raw = "#" + m.group(1).upper()
    if raw in NAMED:
        return NAMED[raw]
    r, g, b = (int(raw[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if 85 <= h * 360 <= 175 and s < 0.4 and l > 0.76:
        r, g, b = colorsys.hls_to_rgb(38 / 360, l, min(0.55, s * 1.6 + 0.12))
        return "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))
    return m.group(0)


UPPER_BLOCK = re.compile(r"(\{[^{}]*?text-transform:\s*uppercase[^{}]*\}|style=\"[^\"]*?text-transform:\s*uppercase[^\"]*\")", re.I)


def sentence_case(text):
    def fix(m):
        s = re.sub(r"text-transform:\s*uppercase", "text-transform:none", m.group(0), flags=re.I)
        return re.sub(r"letter-spacing:\s*[.\d]+em", "letter-spacing:.01em", s)
    return UPPER_BLOCK.sub(fix, text)


WARM_CSS = """<style id="imr-warm">
.btn,a.btn,.ed-navrow>nav>a.cta-clinic,.go a.help,.imr-updates button,.imr-updates input[type=email],.ed-burger{border-radius:999px!important}
.btn{padding-left:24px!important;padding-right:24px!important}
.ed-brand i{border-radius:10px}
.hc-tiers div{border-radius:14px!important}
.imr-bentham{background:#24493A!important}
[data-home=f] .qgrid{grid-gap:14px;gap:14px;border:0!important}
[data-home=f] .qgrid a{background:#fff;border:1px solid #ECE2CF!important;border-radius:18px;box-shadow:0 2px 12px rgba(80,60,30,.06);padding:22px!important}
[data-home=f] .stop .dot{box-shadow:0 0 0 6px #F7F0E3}
[data-home=f] #clinic-cta{background:transparent!important;padding:0!important;margin:8px 0 28px}
[data-home=f] #clinic-cta>.w{background:#24493A;color:#fff;border-radius:28px;padding:32px 36px!important;max-width:1132px}
[data-home=f] #clinic-cta .btn{background:#F4C46B!important;color:#23302A!important}
.wm-hero{align-items:center!important}
.wm-ill{margin:0}
.wm-ill img{display:block;width:100%;height:auto;border-radius:22px;box-shadow:0 10px 30px rgba(80,60,30,.14);background:#EFE2CB}
.wm-ill figcaption{margin:10px 4px 0;font-size:13px;line-height:1.45;color:#5B5446}
.wm-story{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);grid-gap:28px;gap:28px;align-items:stretch}
.wm-story blockquote{margin:0;background:#fff;border-radius:22px;padding:30px 32px;box-shadow:0 2px 14px rgba(80,60,30,.07);border-left:6px solid #E8A93C}
.wm-story .wm-k{display:block;font-weight:600;margin-bottom:10px;color:#A3502C}
.wm-story .wm-q{font-size:24px;line-height:1.35;margin:0 0 14px;font-weight:700;color:#23302A}
.wm-story .wm-b{margin:0 0 12px;font-size:16.5px;line-height:1.55;color:#3E463A}
.wm-story .wm-c{margin:0;font-size:14px;color:#5B5446}
.wm-who{background:#F2EADB;border-radius:22px;padding:28px 30px}
.wm-who .wm-k{color:#1E6B4A}
.wm-who .wm-l{font-size:19px;line-height:1.45;margin:0 0 14px;color:#23302A}
.wm-who .wm-b{margin:0 0 18px}
.imr-cite .imr-cite-lab{text-transform:none!important;letter-spacing:.01em!important}
.wm-data .hc{max-width:900px;margin:0 auto!important}.wm-data .hc-map,.wm-data .hc-tiers,.wm-data .hc-bar,.wm-data p.hc-legend{max-width:900px}
@media (max-width:760px){.wm-story{grid-template-columns:minmax(0,1fr);grid-gap:16px;gap:16px}.wm-story blockquote,.wm-who{padding:22px}.wm-story .wm-q{font-size:20px}[data-home=f] #clinic-cta>.w{border-radius:20px;padding:24px 20px!important;margin:0 12px}}
</style>"""

# One short, hand-written story per Case of the month (newest first). Each must be a real,
# published decision from the database with its citation; keep the wording plain.
STORIES = [
    {
        "month": "2026-12",
        "quote": "She worked for five years without pay. When she asked for her wages, she was told she had no work permit.",
        "body": "An Indonesian domestic worker in Klang, Malaysia, took her claim to court. The courts said the permit was her employer’s duty, and an employer cannot take a worker’s labor and then use the permit rule to refuse to pay.",
        "court": "Court of Appeal, Malaysia,",
        "case": "Fice Fransina Nenobais v. Lee Hee Chooi",
        "year": "(2022)",
    },
]

HERO_OLD = re.compile(r'<section class="hero split">\s*<div>.*?</div>\s*(<!-- imr-home-cases:start -->.*?<!-- imr-home-cases:end -->)\s*</section>', re.S)
HERO_NEW = """<section class="hero split wm-hero">
<div><span class="kick">From Cianjur, West Java, since 2007</span><h1 style="font-size:clamp(32px,4.2vw,54px)">Working abroad should never mean losing your rights.</h1>
<p>We are a small team of lawyers, researchers and students. We help migrant workers and their families understand the law and use it, free of charge, and we share every court decision and law we gather so others can check our work.</p>
<p style="margin-top:18px;display:flex;flex-wrap:wrap;gap:10px"><a class="btn" href="/legal-clinic/" style="background:#1E6B4A">Get free legal help →</a><a class="btn" href="/databases/">Explore the data →</a></p></div>
<figure class="wm-ill"><img src="/images/borobudur/ship-relief-1899.jpg" srcset="/images/borobudur/ship-relief-1899-640.jpg 640w, /images/borobudur/ship-relief-1899.jpg 1200w" sizes="(max-width:760px) 100vw, 560px" alt="Stone relief of an outrigger sailing ship at Borobudur, Central Java" width="1200" height="770" decoding="async" fetchpriority="high">
<figcaption>Ship relief at Borobudur, 9th century. Boats like this are thought to have carried people from the archipelago as far as Madagascar. Print, 1899. <a href="https://commons.wikimedia.org/wiki/File:%27Fragment_van_een_bas-relief_aan_den_Boroboedoer%27_(foto),_NG-1972-28-20-125.jpg" rel="noopener">Rijksmuseum, CC0</a></figcaption></figure>
</section>"""


def story_block():
    s = STORIES[0]
    return f"""<section class="band wm-story-band"><div class="wm-story">
<blockquote><span class="wm-k">A story from the courts · Case of the month</span>
<p class="wm-q">“{s['quote']}”</p>
<p class="wm-b">{s['body']}</p>
<p class="wm-c"><span>{s['court']}</span> <i data-noi18n>{s['case']}</i> <span data-noi18n>{s['year']}</span> · <a href="/court-decisions/highlights/">Read the full case →</a></p></blockquote>
<div class="wm-who"><span class="wm-k">Who we are</span>
<p class="wm-l">A small institute in Cianjur, West Java, founded in 2007, working with law lecturers, students and volunteers in Indonesia and abroad.</p>
<p class="wm-b">We link what we publish to its official source, and we say plainly what is still being checked.</p>
<a class="btn" href="/people.html" style="background:#1E6B4A">Meet the people →</a></div>
</div></section>
"""


DATA_HEAD = '<section class="band wm-data"><div class="shead"><h2>What the databases hold</h2><span>Counted when this page was published</span></div>\n'

COPY = [
    ("Free · International Legal Clinic", "Free help from the International Legal Clinic"),
    ("Were your rights violated? Prepare a rights communication to a UN or regional human rights body.",
     "Has something gone wrong at work abroad? We can help you tell a UN or regional human rights body."),
    ("Start your communication →", "Let’s start together →"),
    ("<span>Short answers from the databases</span>", "<span>Short answers, from real court cases</span>"),
]


def warm_home(html):
    m = HERO_OLD.search(html)
    if not m:
        print("warm_look: homepage hero not found, homepage layout left as is")
        return html
    cases = m.group(1)
    html = html[: m.start()] + HERO_NEW + html[m.end():]
    # The drawn hills band under the old hero is replaced by the people drawing.
    html = re.sub(r'<figure data-hills="home".*?</figure>', "", html, count=1, flags=re.S)
    # The world map with the case counts follows the hero; then the story and "Who we are".
    journey = '<section class="band"><div class="shead"><h2>Where are you on the journey?'
    if journey in html:
        html = html.replace(journey, DATA_HEAD + cases + "</section>\n" + story_block() + journey, 1)
    for old, new in COPY:
        html = html.replace(old, new, 1)
    return html


# Blocks that tools/cite_blocks.py owns: left byte-for-byte as it writes them, so that
# "cite_blocks.py --check" still passes on the built site. WARM_CSS restyles them instead.
OWNED = re.compile(r"<!-- imr-cite(?:as)?:start -->.*?<!-- imr-cite(?:as)?:end -->", re.S)


def warm_part(path, text):
    text = HEX.sub(warm_hex, text)
    if path.suffix in (".html", ".css", ".js"):
        text = sentence_case(text)
    return text


def warm_text(path, text):
    out, last = [], 0
    for m in OWNED.finditer(text) if path.suffix == ".html" else ():
        out += [warm_part(path, text[last:m.start()]), m.group(0)]
        last = m.end()
    out.append(warm_part(path, text[last:]))
    return "".join(out)


def main():
    n = {"pages": 0, "css": 0, "svg": 0, "js": 0, "home": 0}
    for path in sorted(SITE.rglob("*")):
        if not path.is_file() or path.suffix not in (".html", ".css", ".svg", ".js"):
            continue
        if SKIP_DIRS & set(path.relative_to(SITE).parts[:-1]) or path.name in ("sw.js", "lang-warm.js"):
            continue
        text = path.read_text(encoding="utf-8", errors="surrogateescape")
        if path.suffix == ".html":
            if MARK in text or "<head" not in text:
                continue
            text = warm_text(path, text)
            if path == SITE / "index.html" and 'data-home="f"' in text:
                text = warm_home(text)
                n["home"] += 1
            head = text.find("</head>")
            if head >= 0:
                text = text[:head] + MARK + WARM_CSS + text[head:]
            lang = '<script src="/assets/lang.js'
            if lang in text and "/assets/lang-warm.js" not in text:
                text = text.replace(lang, '<script src="/assets/lang-warm.js" defer></script>\n' + lang, 1)
            n["pages"] += 1
        else:
            new = warm_text(path, text)
            if new == text:
                continue
            text = new
            n[path.suffix[1:]] += 1
        path.write_text(text, encoding="utf-8", errors="surrogateescape")
    print("warm_look:", ", ".join(f"{k}={v}" for k, v in n.items()))


if __name__ == "__main__":
    main()
