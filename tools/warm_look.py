"""Give the published site a warmer, more human look ("People first", chosen by oto, December 2026).

Runs at publish time (see netlify.toml), BEFORE optimize_site.py so that the ?v= version
stamps it adds match the warmed files. Nothing in site/ is changed in the repository, so
build scripts need no rerun step and pages rebuilt later get the same look.

What it does, on the copy Netlify publishes:

1. Colours. The cool mint-grey neutrals (page backgrounds, panels, rules, pale sky of the
   drawn tea hills) become warm paper tones: every pale, low-saturation green is moved to
   hue 38 at the same lightness. Since 3 December 2026 (oto: "the farmworker law page is
   still green", "check all other pages") the dark tea greens go too: the green accent
   becomes the warm rust of the homepage Clinic box (#8F4422, PR #89), the green-black ink
   becomes warm ink, and other dark tea greens move to the same warm hue (UI_GREENS,
   warm_dark). Status and chart colours that carry meaning stay green (STATUS_KEEP,
   MEANING), so captions such as "Green: binding" or "A green bar marks a corridor with a
   bilateral instrument" stay true. The drawn tea-hill banners in images/ turn warm as well.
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
# Pale greens that carry meaning in charts and status labels ("binding", "full", "won"): they
# stay green so captions such as "Green: binding" stay true (oto, 2026-12-03).
KEEP = {"#CFE6D8", "#D5E6D0", "#DCEBE4", "#C9E3D7", "#E3F1EA"}
HEX = re.compile(r"#([0-9A-Fa-f]{6})\b")

# Dark tea greens of the old Puncak theme used for buttons, links, borders, selected
# toggles and text (oto, 2026-12-03: no green left in the page design).
UI_GREENS = {
    "#1E6B4A": "#8F4422",  # accent: links, selected buttons, rules (rust of the Clinic box, PR #89)
    "#134A33": "#6E3319",  # accent hover / dark
    "#17553A": "#6E3319",
    "#172D24": "#2E2116",  # ink
    "#182E24": "#2E2116",
    "#23302A": "#2E2116",
    "#24493A": "#4A3423",  # old dark Bentham strip / Clinic box green
    "#9CC9B2": "#E6C29B",  # light mint lines and text (border of the Clinic box, PR #89)
}
# Greens that mean something in charts and status labels: never changed.
STATUS_KEEP = {"#2F7D4A", "#0F4A30", "#2E6B27", "#1F4D1A", "#E8EFC9", "#24572C", "#1F5A2E"}
# Rules whose green is named in a caption ("A green bar marks a corridor with a bilateral
# instrument") or is the "won" status: pinned to the status greens before the colour pass.
MEANING = [
    (".fl.hi{background:#1E6B4A}", ".fl.hi{background:#2E6B27}"),
    (".cd-pill.o-won{background:#DCE8E1;border-color:#9CC9B2;color:#134A33}",
     ".cd-pill.o-won{background:#D5E6D0;border-color:#A9CDA0;color:#1F4D1A}"),
]


def warm_dark(raw):
    """Any other dark or mid tea green (hue 135-165) -> the same lightness at a warm hue."""
    if raw in STATUS_KEEP:
        return raw
    r, g, b = (int(raw[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if 135 <= h * 360 <= 165 and s >= 0.12 and l <= 0.76:
        r, g, b = colorsys.hls_to_rgb(24 / 360, l, s)
        return "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))
    return raw


def warm_hex(m):
    raw = "#" + m.group(1).upper()
    if raw in NAMED:
        return NAMED[raw]
    if raw in KEEP:
        return m.group(0)
    if raw in UI_GREENS:
        return UI_GREENS[raw]
    new = warm_dark(raw)
    if new != raw:
        return new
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
.imr-bentham{background:#F3DCC1!important}
[data-home=f] .qgrid{grid-gap:14px;gap:14px;border:0!important}
[data-home=f] .qgrid a{background:#fff;border:1px solid #ECE2CF!important;border-radius:18px;box-shadow:0 2px 12px rgba(80,60,30,.06);padding:22px!important}
[data-home=f] .stop .dot{box-shadow:0 0 0 6px #F7F0E3}
[data-home=f] #clinic-cta{background:transparent!important;padding:0!important;margin:8px 0 28px}
[data-home=f] #clinic-cta>.w{background:#F3DCC1;color:#2E2116;border:1px solid #E6C29B;border-radius:28px;padding:32px 36px!important;max-width:1132px}
[data-home=f] #clinic-cta h2{color:#2E2116!important}
[data-home=f] #clinic-cta p{color:#4A4236!important}
[data-home=f] #clinic-cta .kick{color:#8F4422!important}
.wm-hero{align-items:center!important}
.wm-ill{margin:0}
.wm-ill img{display:block;width:100%;height:auto;border-radius:22px;box-shadow:0 10px 30px rgba(80,60,30,.14);background:#EFE2CB}
.wm-ill figcaption{margin:10px 4px 0;font-size:13px;line-height:1.45;color:#5B5446}
.wm-story{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);grid-gap:28px;gap:28px;align-items:stretch}
.wm-story blockquote{margin:0;background:#fff;border-radius:22px;padding:30px 32px;box-shadow:0 2px 14px rgba(80,60,30,.07);border-left:6px solid #E8A93C}
.wm-story .wm-k{display:block;font-weight:600;margin-bottom:10px;color:#A3502C}
.wm-story .wm-q{font-size:24px;line-height:1.35;margin:0 0 14px;font-weight:700;color:#2E2116}
.wm-story .wm-b{margin:0 0 12px;font-size:16.5px;line-height:1.55;color:#3E463A}
.wm-story .wm-c{margin:0;font-size:14px;color:#5B5446}
.wm-who{background:#F2EADB;border-radius:22px;padding:28px 30px}
.wm-who .wm-k{color:#8F4422}
.wm-who .wm-l{font-size:19px;line-height:1.45;margin:0 0 14px;color:#2E2116}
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
<div><span class="kick">From Cianjur, West Java, since 2007</span><h1>Working abroad should never mean losing your rights.</h1>
<div class="wm-slogan"><b>Scattered wide, now side by side.</b><span>The law is there, scattered everywhere. We show you where, and how to make sense of it.</span> <a href="/databases/">See how →</a></div>
<p>We are a small team of lawyers, researchers and students. We assist migrant workers and their families to understand the law and use it, free of charge, and we share every court decision and law we gather so others can check our work.</p>
<p class="wm-act"><a class="btn" href="/legal-clinic/">Get free legal assistance →</a><a class="wm-link" href="/databases/">Explore the data →</a></p></div>
<figure class="wm-ill"><img src="/images/borobudur/ship-relief-1899.jpg" srcset="/images/borobudur/ship-relief-1899-640.jpg 640w, /images/borobudur/ship-relief-1899.jpg 1200w" sizes="(max-width:760px) 100vw, 560px" alt="Stone relief of an outrigger sailing ship at Borobudur, Central Java" width="1200" height="770" decoding="async" fetchpriority="high">
<figcaption>Ship relief at Borobudur, 9th century. Boats like this are thought to have carried people from the archipelago as far as Madagascar. Print, 1899. <a href="https://commons.wikimedia.org/wiki/File:%27Fragment_van_een_bas-relief_aan_den_Boroboedoer%27_(foto),_NG-1972-28-20-125.jpg" rel="noopener">Rijksmuseum, CC0</a></figcaption></figure>
</section>"""


# Magazine layer (oto, 2026-12-02: "more like the New Yorker website"; picked C): serif
# headlines in Libre Caslon Display (one 25 KB file, OFL), Figtree stays for text and labels;
# the name as a wordmark instead of the IMR square; quiet outline buttons; hairline rubrics;
# open, box-free sections on the homepage; Bentham as a large rotating quote on the homepage.
# Each web font is followed by local fonts resized to its width ("FB" faces below), so that on a
# slow phone the page does not jump when the web font arrives (Search Console, 5 Dec 2026: mobile
# decision pages shifted by 0.35, a "poor" layout shift; the name wrapped to three lines and the
# Legal Clinic button row to two). Widths measured against Libre Caslon and Figtree: Times 0.90 /
# 1.16, Georgia about 0.80 / 1.03, Noto Serif about 0.77 / 0.99, Arial 0.94, Roboto 0.97.
TEXT = "'Libre Caslon Text','CaslonT FB Georgia','CaslonT FB Noto','CaslonT FB Times',Georgia,'Times New Roman',serif"
SERIF = "'Libre Caslon Display','CaslonD FB Georgia','CaslonD FB Noto','CaslonD FB Times',Georgia,'Times New Roman',serif"
SANS = "'Figtree','Figtree FB Arial','Figtree FB Roboto',system-ui,sans-serif"
FALLBACK_FACES = "".join(
    "@font-face{font-family:'%s';src:%s;size-adjust:%d%%}\n" % (fam, ",".join("local('%s')" % n for n in names), pct)
    for fam, names, pct in [
        ("CaslonD FB Georgia", ["Georgia"], 80), ("CaslonD FB Noto", ["Noto Serif", "Droid Serif"], 77),
        ("CaslonD FB Times", ["Times New Roman", "Times", "Liberation Serif"], 90),
        ("CaslonT FB Georgia", ["Georgia"], 103), ("CaslonT FB Noto", ["Noto Serif", "Droid Serif"], 99),
        ("CaslonT FB Times", ["Times New Roman", "Times", "Liberation Serif"], 116),
        ("Figtree FB Arial", ["Arial", "Helvetica", "Liberation Sans"], 94),
        ("Figtree FB Roboto", ["Roboto"], 97),
    ])
MAG_CSS = """<style id="imr-mag">
FALLBACK_FACES@font-face{font-family:'Libre Caslon Display';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/libre-caslon-display-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Libre Caslon Text';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/libre-caslon-text-400-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Libre Caslon Text';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/libre-caslon-text-700-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Libre Caslon Text';font-style:italic;font-weight:400;font-display:swap;src:url(/assets/fonts/libre-caslon-text-italic-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
body p,body li,body dd,body dt,body blockquote,body summary{font-family:TEXT!important}
main p,main li,main dd,#imr-research p{line-height:1.6}
body table p,body table li,body form p,body form li,body nav li,body .menu,body .src,body p.src,body .hc-sub,body p.hc-sub,body .hc-legend,body p.hc-legend,body .meter,body .what,body p.what,body .ans,body .lk,body .stop ul li,body .list small,body .imr-cite p,body .imr-cite li,body .wm-act,body p.wm-act,body figcaption p,body [data-noserif] p,body details.imr-plain p,body header p,body header li,body nav li,body .ed-mast li,body .menu p,body .imr-updates p,body .imr-updates li,body .imr-save p,body [role=dialog] p,footer .imr-foot-ai p{font-family:'Figtree',system-ui,sans-serif!important}
main h1,main h2,.hero h1,.shead h2,.wm-q,.qgrid .q,.hc-cap,.mag-bq q{font-family:SERIF!important;font-weight:400!important;letter-spacing:-.005em!important;font-synthesis:none}
main h1{line-height:1.08}
.ed-brand>i{display:none!important}
.ed-brand b{font-family:SERIF!important;font-weight:400!important;font-size:27px!important;line-height:1.05!important;color:#2E2116!important;font-synthesis:none}
.ed-brand small{font-weight:600!important;font-size:10.5px!important;line-height:1.4!important;letter-spacing:.13em!important;text-transform:uppercase!important;color:#5B5446!important;margin-top:3px!important}
.btn,a.btn,.ed-navrow>nav>a.cta-clinic,.go a.help{background:transparent!important;color:#2E2116!important;border:1.5px solid #2E2116!important;border-radius:2px!important;box-shadow:none!important;font-weight:600!important}
.btn:hover,a.btn:hover,.ed-navrow>nav>a.cta-clinic:hover,.go a.help:hover,.btn:focus-visible,.ed-navrow>nav>a.cta-clinic:focus-visible{background:#2E2116!important;color:#FBF6EC!important}
.ed-navrow>nav>a.cta-clinic{padding:8px 14px!important}
.gp-copy,.gp-btn,a.gp-btn{background:transparent!important;color:#2E2116!important;border:1.5px solid #2E2116!important;border-radius:2px!important;box-shadow:none!important;font-family:'Figtree',system-ui,sans-serif!important;font-weight:600!important}
.gp-copy:hover,.gp-btn:hover,.gp-copy:focus-visible,.gp-btn:focus-visible{background:#2E2116!important;color:#FBF6EC!important}
#clinic-cta .btn{border-color:#2E2116!important;color:#2E2116!important}
#clinic-cta .btn:hover,#clinic-cta .btn:focus-visible{background:#2E2116!important;color:#FBF6EC!important}
.wm-link{display:inline-block;padding:12px 4px;color:#2E2116!important;font-weight:600;text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1.5px}
.imr-bentham{background:#F2EADB!important;color:#2E2116!important;border-bottom:1px solid #DCCDB4}
.imr-bentham q{font-family:SERIF;font-size:17px}
.imr-bentham a,.imr-bentham button{color:#8F4422!important}
.imr-bentham q:not([hidden]),.mag-bq q:not([hidden]){animation:imr-fade .9s ease both}
@keyframes imr-fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.kick,.wm-k{display:block;font-size:12px!important;font-weight:700!important;letter-spacing:.14em!important;text-transform:uppercase!important;color:#8F4422!important;background:none!important;padding:0!important;border:0!important;margin:0 0 14px!important}
[data-home=f] .shead{display:block!important;border-top:1px solid #2E2116!important;padding-top:14px!important;margin-bottom:28px!important}
[data-home=f] .shead h2{font-size:44px!important;font-size:clamp(28px,4vw,44px)!important;line-height:1.08!important;margin:0 0 6px!important}
[data-home=f] .shead span,[data-home=f] .shead a{display:block;font-size:15px!important;color:#5B5446!important}
.wm-hero{display:-ms-grid;display:grid!important;grid-template-columns:minmax(0,7fr) minmax(0,5fr)!important;grid-gap:0 48px!important;gap:0 48px!important;align-items:start!important;padding-top:40px!important}
.wm-hero>div{display:contents}
.wm-hero .kick,.wm-hero h1{grid-column:1/-1}
/* Slogan (Pranoto, 25 Dec 2026: "make sure the visitor reads it"): right under the headline, above the fold. */
.wm-slogan{grid-column:1/-1;grid-row:3;margin:-12px 0 30px;padding:4px 0 4px 18px;border-left:4px solid #8F4422;max-width:44em}
.wm-slogan b{display:block;font-family:SERIF;font-style:italic;font-weight:400;font-size:clamp(24px,3vw,34px);line-height:1.2;color:#2E2116}
.wm-slogan span{font-family:TEXT;font-size:18px;line-height:1.5;color:#2E2116}
.wm-slogan a{font-family:SANS;font-size:15px;font-weight:600;white-space:nowrap}
.wm-hero h1{font-size:64px!important;font-size:clamp(38px,6.2vw,76px)!important;line-height:1.02!important;max-width:17ch;margin:0 0 32px!important;color:#2E2116}
.wm-hero figure{grid-column:1;grid-row:4/7;margin:0!important}
.wm-hero figure img{border-radius:0!important}
.wm-hero p{grid-column:2;font-size:18px;line-height:1.6}
.wm-hero p:first-of-type::first-letter{font-family:SERIF;float:left;font-size:4.1em;line-height:.82;padding:6px 8px 0 0;color:#2E2116}
.wm-act{display:flex;flex-wrap:wrap;align-items:center;grid-gap:10px 18px;gap:10px 18px;margin-top:18px}
.mag-bq{max-width:860px;margin:56px auto 8px;text-align:center;padding:36px 16px 30px;border-top:1px solid #2E2116}
.mag-bq q{display:block;font-style:italic;font-size:48px;font-size:clamp(30px,5vw,56px);line-height:1.1;color:#2E2116;min-height:2.2em}
.mag-bq q[hidden],.imr-bentham q[hidden]{display:none!important}
.mag-bq cite{display:block;margin-top:16px;font-weight:700;font-size:12px;line-height:1.3;letter-spacing:.14em;text-transform:uppercase;color:#8F4422;font-style:normal}
.mag-bq cite a{color:inherit;text-decoration:none}
.mag-bq button{margin-top:12px;background:none;border:0;padding:6px;color:#5B5446;font:inherit;font-size:14px;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.wm-story{grid-template-columns:minmax(0,2fr) minmax(0,1fr)!important;grid-gap:0!important;gap:0!important}
.wm-story blockquote,.wm-who{background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;padding:0 40px 0 0!important}
.wm-who{border-left:1px solid #C9B898!important;padding:0 0 0 32px!important}
.wm-story .wm-q{font-style:italic;font-size:34px!important;font-size:clamp(26px,3.2vw,38px)!important;line-height:1.18!important;color:#2E2116!important}
[data-home=f] .qgrid{grid-gap:0!important;gap:0!important;border:0!important;background:none!important}
[data-home=f] .qgrid>a{background:none!important;border:0!important;border-left:1px solid #C9B898!important;border-radius:0!important;box-shadow:none!important;padding:4px 28px 8px!important}
[data-home=f] .qgrid>a:first-child{border-left:0!important;padding-left:0!important}
[data-home=f] .qgrid .q{font-size:26px!important;line-height:1.2!important;color:#2E2116!important}
[data-home=f] .qgrid .n{font-family:SERIF!important;font-size:64px!important;color:#8F4422!important;font-weight:400!important}
.hc-cap{font-size:26px!important;line-height:1.2!important;color:#2E2116}
.hc-lab text{font-family:'Figtree',system-ui,sans-serif!important;font-weight:500!important;font-size:16px!important;fill:#2E2116!important;letter-spacing:.01em}
.hc-lab tspan{font-family:SERIF!important;font-weight:400!important;font-size:19px!important;fill:#9A4F2A!important}
.hc-dots circle{fill:rgba(181,101,58,.40)!important;stroke:#9A4F2A!important;stroke-width:1!important;transition:fill .2s}
.hc-dots circle:hover{fill:rgba(154,79,42,.85)!important}
.hc-lab text{stroke:#FBF6EC!important;stroke-width:5px!important}
.hc-tiers{grid-gap:0!important;gap:0!important}
.hc-tiers div{background:none!important;border-radius:0!important;border-left:1px solid #C9B898;padding:2px 16px!important}
.hc-tiers div:first-child{border-left:0;padding-left:0!important}
.hc-tiers b{font-family:SERIF!important;font-weight:400!important;font-size:34px!important;line-height:1.05!important;color:#2E2116;font-synthesis:none}
header.ed-mast{font-family:SANS!important}
@media (min-width:360px) and (max-width:760px){
.ed-mast:not(.ed-open) .ed-navrow{min-width:0;max-width:100%}
.ed-mast:not(.ed-open) .ed-navrow>nav{flex-wrap:nowrap!important;min-width:0}
.ed-mast:not(.ed-open) .ed-navrow>nav>a.cta-clinic{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ed-mast:not(.ed-open) .ed-navrow>nav>.imr-lang{flex-shrink:0}
}
@media (max-width:760px){
.ed-brand b{font-size:21px!important}
.hc-tiers b{font-size:26px!important}.hc-tiers div{padding:2px 10px!important}
.wm-hero{grid-template-columns:minmax(0,1fr)!important;padding-top:24px!important}
.wm-hero figure,.wm-hero p,.wm-slogan{grid-column:1!important;grid-row:auto!important}
.wm-hero figure{margin:0 -16px 22px!important;order:1}.wm-hero p{order:2}
.wm-hero h1{margin-bottom:22px!important}
.wm-story{grid-template-columns:minmax(0,1fr)!important}
.wm-story blockquote{padding:0!important}.wm-who{border-left:0!important;border-top:1px solid #C9B898!important;padding:24px 0 0!important;margin-top:24px}
[data-home=f] .qgrid>a,[data-home=f] .qgrid>a:first-child{border-left:0!important;border-top:1px solid #C9B898!important;padding:18px 0!important}
.mag-bq{margin:36px 0 0}
}
</style>""".replace("FALLBACK_FACES", FALLBACK_FACES).replace("SERIF", SERIF).replace("TEXT", TEXT).replace("SANS", SANS)

BQ = """<section class="mag-bq" aria-label="Jeremy Bentham"><q class="imr-bq">Every man his own lawyer!</q><q class="imr-bq" hidden>Whatever is not in the code of laws, ought not to be law.</q><cite><a href="/databases/#bentham">Jeremy Bentham, Legislator of the World</a></cite><button type="button" class="imr-bnext">Another maxim</button></section>
<script>(function(){var b=document.currentScript.previousElementSibling,q=b.querySelectorAll(".imr-bq"),i=0;function sw(){q[i].hidden=true;i=(i+1)%q.length;q[i].hidden=false;}var st=false;b.querySelector(".imr-bnext").addEventListener("click",function(){st=true;sw();});if(!(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches))setInterval(function(){if(!st&&!b.matches(":hover,:focus-within"))sw();},9000);})();</script>
"""
BENTHAM_STRIP = re.compile(r'<nav class="imr-bentham".*?</nav>\s*<script>\(function\(\)\{var b=document\.currentScript\.previousElementSibling.*?</script>\s*', re.S)


# Footer (oto, 2026-12-02: footer font and layout to match): the name as a large wordmark,
# then four columns (help, research, about, contact) under a hairline. Same address, email
# as before (phone numbers removed 2026-12-05, oto: email only); the small links row (imr-foot-ai) is kept and restyled.
FOOT_GRID = re.compile(r'<div style="max-width: 1120px; margin: 0 auto; padding: 0 24px; display: grid;[^"]*">\s*<div><p[^>]*>Institute for Migrant Rights</p>.*?</div>\s*(?=<div class="imr-foot-ai")', re.S)
FOOT_NEW = """<div class="wm-foot">
<div class="wm-foot-top"><p class="wm-foot-name">Institute for Migrant Rights</p><p class="wm-foot-sub"><span>and IMR Press</span> · <span>Founded in Cianjur in 2007</span></p></div>
<div class="wm-foot-cols">
<div><p class="wm-foot-h">Get help</p><ul><li><a href="/legal-clinic/">Prepare a rights communication</a></li><li><a href="/legal-help/">Find free legal assistance</a></li><li><a href="/rights-checklist/">Know your rights before you go</a></li></ul></div>
<div><p class="wm-foot-h">Research and data</p><ul><li><a href="/databases/">All databases</a></li><li><a href="/court-decisions/">Court Decisions</a></li><li><a href="/migration-law/">Migration Law Atlas</a></li><li><a href="/publications.html">Publications</a></li></ul></div>
<div><p class="wm-foot-h">About IMR</p><ul><li><a href="/people.html">People</a></li><li><a href="/support/">Support us</a></li><li><a href="/support/volunteer/">Join us</a></li><li><a href="/impact/">Our impact</a></li><li><a href="/terms/">Terms of use</a></li></ul></div>
<div><p class="wm-foot-h">Contact</p><p data-noi18n>Jl. Amalia Rubini 35, Sayang<br>Cianjur, Jawa Barat 43213<br>Indonesia</p><p data-noi18n>8F, No. 105, Sec. 2, Roosevelt Rd.<br>Da'an Dist., Taipei 106<br>Taiwan</p><p><a href="mailto:secretariat@theimr.org" data-noi18n>secretariat@theimr.org</a></p>@@SOCIAL@@</div>
</div>
</div>
"""

# IMR's official social media accounts (oto, 2026-12-04). Add new ones here for the footer, and
# to SAME_AS in tools/publish/30_structured_data.py for the Organization markup.
SOCIAL = [
    ("Instagram", "https://www.instagram.com/theimr.official/",
     '<path d="M12 2.2c3.2 0 3.58.01 4.85.07 3.25.15 4.77 1.69 4.92 4.92.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.15 3.23-1.66 4.77-4.92 4.92-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-3.26-.15-4.77-1.7-4.92-4.92C2.17 15.58 2.16 15.2 2.16 12s.01-3.58.07-4.85C2.38 3.92 3.9 2.38 7.15 2.23 8.42 2.17 8.8 2.16 12 2.16zm0 4.68a5.12 5.12 0 1 0 0 10.24 5.12 5.12 0 0 0 0-10.24zm0 8.45a3.33 3.33 0 1 1 0-6.66 3.33 3.33 0 0 1 0 6.66zm5.34-9.87a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/>'),
    ("Facebook", "https://www.facebook.com/profile.php?id=61596901794349",
     '<path d="M22 12.06C22 6.5 17.52 2 12 2S2 6.5 2 12.06c0 5 3.66 9.15 8.44 9.94v-7.03H7.9v-2.91h2.54V9.84c0-2.52 1.49-3.91 3.78-3.91 1.1 0 2.24.2 2.24.2v2.47h-1.26c-1.24 0-1.63.78-1.63 1.57v1.89h2.78l-.44 2.91h-2.34V22c4.78-.79 8.43-4.94 8.43-9.94z"/>'),
    ("X", "https://x.com/theimrofficial",
     '<path d="M17.75 3h3.07l-6.71 7.67L22 21h-6.18l-4.84-6.33L5.44 21H2.37l7.18-8.2L2 3h6.34l4.37 5.78zm-1.08 16.18h1.7L7.4 4.73H5.58z"/>'),
    ("LinkedIn", "https://www.linkedin.com/company/institute-for-migrant-rights/",
     '<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.2c0-1.24-.02-2.84-1.73-2.84-1.73 0-2 1.35-2 2.75V21h-4z"/>'),
]
SOCIAL_HTML = '<p class="wm-social">' + "".join(
    f'<a href="{u}" rel="me noopener" aria-label="IMR on {n}" title="IMR on {n}">'
    f'<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true">{icon}</svg></a>'
    for n, u, icon in SOCIAL) + "</p>"
FOOT_NEW = FOOT_NEW.replace("@@SOCIAL@@", SOCIAL_HTML)

FOOT_CSS = """<style id="imr-foot">
footer{background:#2A2119!important;color:#E9DECB!important;padding:56px 0 40px!important}
footer .banana{display:none!important}
.imr-ridge svg path:last-child{fill:#2A2119}
.wm-foot{max-width:1120px;margin:0 auto;padding:0 24px}
.wm-foot-top{padding-bottom:26px;border-bottom:1px solid #5B5446;margin-bottom:28px}
.wm-foot p.wm-foot-name{margin:0;font-family:SERIF;font-size:40px;font-size:clamp(30px,4.4vw,48px);line-height:1.05;color:#FBF6EC;font-synthesis:none}
.wm-foot p.wm-foot-sub{margin:8px 0 0;font-family:TEXT;font-style:italic;font-size:17px;color:#D8C9AE}
.wm-foot-cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-gap:28px;gap:28px}
.wm-foot-h{margin:0 0 12px!important;font:700 12px/1.3 'Figtree',system-ui,sans-serif!important;letter-spacing:.14em;text-transform:uppercase;color:#C9B898!important}
.wm-foot ul{list-style:none;margin:0;padding:0}
.wm-foot li{margin:0 0 9px}
.wm-foot li a,.wm-foot p{font-family:TEXT;font-size:16px;line-height:1.55;color:#E9DECB}
.wm-foot p{margin:0 0 10px}
.wm-foot a{color:#FBF6EC!important;text-decoration:none;border-bottom:1px solid rgba(251,246,236,.28)}
.wm-foot a:hover,.wm-foot a:focus-visible{border-bottom-color:#FBF6EC}
.imr-updates button{background:transparent!important;color:#2E2116!important;border:1.5px solid #2E2116!important;border-radius:2px!important}
.imr-updates button:hover,.imr-updates button:focus-visible{background:#2E2116!important;color:#FBF6EC!important}
.imr-updates input[type=email]{border-radius:2px!important}
footer .imr-foot-ai{margin-top:34px!important}
footer .imr-foot-ai p{border-top-color:#5B5446!important;color:#C9B898!important;font-size:13.5px!important}
footer .imr-foot-ai a{color:#E9DECB!important;text-underline-offset:3px}
@media (max-width:900px){.wm-foot-cols{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:420px){.wm-foot-cols{grid-template-columns:minmax(0,1fr);grid-gap:22px;gap:22px}}
.wm-social{display:flex;gap:14px;margin-top:14px!important}.wm-social a{color:#EADFCB!important;display:inline-flex;text-decoration:none!important;border-bottom:0!important;background-image:none!important;padding:3px}.wm-social a:hover,.wm-social a:focus-visible{color:#F4C46B!important}
</style>""".replace("FALLBACK_FACES", FALLBACK_FACES).replace("SERIF", SERIF).replace("TEXT", TEXT).replace("SANS", SANS)


# A few pages (the Atlas, the thank-you pages) had only a one-line footer; they get the full one.
FOOT_SHORT = re.compile(r'<footer class="imr-foot-ai"[^>]*><div[^>]*><span>Institute for Migrant Rights</span>\s*·\s*(.*?)</div></footer>', re.S)


# Pages with their own dark mode (the Migration Law / Farmworker Atlas): some later-added
# parts carry light-theme colours in inline styles or in the outline-button rule above, so
# in dark mode they were dark text on the dark page (oto, 2026-12-03, "It's unreadable
# here"). These rules follow the page's own dark variables. Checked: every text element in
# every Atlas tab reaches 4.5:1 in dark mode.
DARK_RULES = (
    ".btn{border-color:var(--fg)!important;color:var(--fg)!important}"
    ".btn:hover,.btn:focus-visible{background:var(--fg)!important;color:var(--bg)!important}"
    ".btn.primary{background:var(--accent)!important;color:var(--accent-ink)!important;border-color:var(--accent)!important}"
    "#imr-research{color:var(--fg)!important;border-top-color:var(--rule)!important}"
    "#imr-research p{color:var(--fg)!important}"
    "#imr-research p:last-child{color:var(--muted)!important}"
    ".imr-research a{color:#8F4422!important}"
    ".st-rej,.st-sig{color:var(--accent)!important}"
    ".cell.r{color:#fff!important}"
    ".cell.rf{color:#10203A!important}"
    "pre[id^=imr-bib-]{background:var(--surface)!important;color:var(--fg)!important;border-color:var(--rule)!important}"
)


def dark_css():
    out = []
    for rule in DARK_RULES.split("}"):
        if not rule:
            continue
        sel, body = rule.split("{", 1)
        out.append((sel, body))
    a = "".join(",".join(':root:not([data-theme="light"]) ' + x for x in sel.split(",")) + "{" + body + "}" for sel, body in out)
    b = "".join(",".join(':root[data-theme="dark"] ' + x for x in sel.split(",")) + "{" + body + "}" for sel, body in out)
    return '<style id="imr-warm-dark">@media (prefers-color-scheme: dark){' + a + "}" + b + "</style>"


# Banner: old photographs of Cianjur that change in turn (oto, 2026-12-03: the drawn hills
# looked "robotic"; "make them slide, so readers can see in turn"). KITLV, Leiden University
# Libraries, CC BY 4.0: each slide shows its own caption and credit link. Warm sepia copies in
# images/cianjur-warm/ (2000 px, 1000 px for phones). The ink-brush hills (build/ink/inkhills.py,
# oto's idea) move down to sit just above the footer ("the brush put in below").
COMMONS = "https://commons.wikimedia.org/wiki/File:"
SLIDES = [
    ("gede-rice-fields", "Rice fields at Sindanglaya, with Mount Gede behind, c. 1900",
     "Sawah di Sindanglaya dengan Gunung Gede di belakangnya, sekitar 1900",
     "KITLV_A1143_-_Rijstvelden_met_op_de_achtergrond_de_Gede_te_Sindanglaja_bij_Tjiandjoer,_KITLV_159390.tiff"),
    ("sindanglaya-plain", "The plain of Sindanglaya near Cianjur, c. 1900",
     "Dataran Sindanglaya dekat Cianjur, sekitar 1900",
     "Vlakte_van_Sindanglaja_bij_Tjiandjoer,_KITLV_407957.tiff"),
    ("pasir-nangka-tea-fields", "Pasir Nangka tea estate south of Cianjur, with dry rice fields, c. 1920",
     "Perkebunan teh Pasir Nangka di selatan Cianjur, dengan ladang padi, sekitar 1920",
     "Theeonderneming_Pasir_Nangka_ten_zuiden_van_Tjiandjoer_met_droge_rijstvelden_op_de_achtergrond,_KITLV_18544.tiff"),
    ("sawah-priangan", "Wet rice fields in the Priangan highlands, before 1874",
     "Sawah di dataran tinggi Priangan, sebelum 1874",
     "KITLV_A750_-_Sawah_in_de_Preanger,_KITLV_111077.tiff"),
    ("cimacan-road", "The road from Cianjur to Sindanglaya through Cimacan, c. 1880",
     "Jalan dari Cianjur ke Sindanglaya melalui Cimacan, sekitar 1880",
     "Weg_van_Tjiandjoer_naar_Sindanglaja_door_Tjimatjan,_KITLV_151303.tiff"),
    ("pasir-nangka-tea-estate", "Pasir Nangka tea and cinchona estate, c. 1920",
     "Perkebunan teh dan kina Pasir Nangka, sekitar 1920",
     "Thee-_en_kinaonderneming_Pasir_Nangka_ten_zuiden_van_Tjiandjoer,_KITLV_18539.tiff"),
    ("cianjur-alun-alun", "The town square (alun-alun) of Cianjur, before 1880",
     "Alun-alun Cianjur, sebelum 1880",
     "Aloen-aloen_te_Tjiandjoer,_KITLV_3194.tiff"),
    ("cianjur-railway-station", "Cianjur railway station, c. 1890",
     "Stasiun kereta api Cianjur, sekitar 1890",
     "Station_te_Tjiandjoer,_KITLV_40312.tiff"),
    ("cisokan-bridge", "A train on the Cisokan bridge near Ciranjang, c. 1890",
     "Kereta api di jembatan Cisokan dekat Ciranjang, sekitar 1890",
     "Trein_met_twee_locomotieven_op_een_spoorbrug_van_de_Staatsspoorwegen_over_de_Tjisokan_bij_Tjirandjang_in_de_lijn_van_Tjiandjoer_naar_Bandoeng,_KITLV_19385.tiff"),
]
HILLS_FIG = re.compile(r'<figure class="imr-band imr-hills"[^>]*>\s*<img src="/images/puncak/hills-\d\.svg"[^>]*>\s*</figure>')
SLIDE_CSS = (
    "<style id=\"imr-slides-css\">"
    ".imr-slides{margin:0;position:relative;background:#EFE4D2}"
    ".imr-slides .sl{position:relative;height:120px;height:clamp(120px,16vw,230px);overflow:hidden}"
    ".imr-slides .sl img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 55%;opacity:0;transition:opacity 1.6s ease}"
    ".imr-slides .sl img.on{opacity:1}"
    ".imr-slides figcaption{display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px;max-width:1180px;margin:0 auto;padding:7px 16px 8px;font:13px/1.45 'Figtree',system-ui,sans-serif;color:#5B5446}"
    ".imr-slides figcaption a{color:#5B5446}"
    ".imr-slides .dots{margin-left:auto;display:flex;gap:2px}"
    ".imr-slides .dots button{width:24px;height:24px;padding:0;border:0;background:none;cursor:pointer;display:grid;place-items:center}"
    ".imr-slides .dots button::before{content:'';width:8px;height:8px;border-radius:50%;border:1px solid #8F4422}"
    ".imr-slides .dots button[aria-current=true]::before{background:#8F4422}"
    ".imr-slides .slp{min-height:24px;min-width:24px;padding:2px 10px;border:1px solid #8F4422;border-radius:4px;background:none;color:#5B3A1E;font:inherit;font-size:13px;cursor:pointer}"
    ".imr-slides .slp:focus-visible,.imr-slides .dots button:focus-visible{outline:3px solid #1E6B4A;outline-offset:2px}"
    "@media (prefers-reduced-motion:reduce){.imr-slides .sl img{transition:none}}"
    ".imr-ink{margin:48px 0 0}"
    ".imr-ink{height:90px;height:clamp(90px,12vw,170px);background:#F7F0E3 url(/images/ink/hills-ink.svg) center bottom/cover no-repeat}"
    "</style>"
)
SLIDE_JS = r"""<script>(function(){var f=document.currentScript.previousElementSibling;if(!f||!f.classList.contains('imr-slides'))return;
var im=f.querySelectorAll('.sl img'),cap=f.querySelector('.cap'),cr=f.querySelector('.cr'),ds=f.querySelectorAll('.dots button'),i=0,t,paused=false,
rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function lang(){return (document.documentElement.lang||'en').slice(0,2)==='id'?'id':'en'}
function load(k){var g=im[k];if(g&&!g.getAttribute('src')){g.srcset=g.dataset.srcset;g.src=g.dataset.src}}
function show(k){im[i].classList.remove('on');im[i].setAttribute('aria-hidden','true');ds[i].removeAttribute('aria-current');i=(k+im.length)%im.length;load(i);load(i+1);
im[i].classList.add('on');im[i].removeAttribute('aria-hidden');ds[i].setAttribute('aria-current','true');cap.textContent=im[i].dataset[lang()];cr.href=im[i].dataset.href}
function go(){clearInterval(t);if(!rm&&!stop)t=setInterval(function(){if(!paused&&!document.hidden)show(i+1)},7000)}
ds.forEach(function(b,k){b.onclick=function(){show(k);stop=true;pl();go()}});
var pb=f.querySelector('.slp'),stop=rm;function pl(){if(!pb)return;var e=lang()==='en';pb.setAttribute('aria-pressed',String(stop));pb.textContent=stop?(e?'Play':'Putar'):(e?'Pause':'Jeda')}if(pb){if(rm)pb.hidden=true;pb.onclick=function(){stop=!stop;pl();go()}}pl();f.onmouseenter=function(){paused=true};f.onmouseleave=function(){paused=false};f.addEventListener('focusin',function(){paused=true});f.addEventListener('focusout',function(){paused=false});
window.addEventListener('load',function(){load(1)});setTimeout(function(){cap.textContent=im[i].dataset[lang()];pl()},800);go()})();</script>"""


def slides_html():
    imgs, dots = [], []
    for k, (n, en, idn, f) in enumerate(SLIDES):
        big, small = f"/images/cianjur-warm/{n}.jpg", f"/images/cianjur-warm/{n}-1000.jpg"
        srcset = f"{small} 1000w, {big} 2000w"
        # Each photo is described by its caption (Bing and screen readers ask for alt text); lang.js
        # shows the Indonesian caption from tools/publish/id-extra.json. Only the photo on show is read out.
        common = (f'alt="{en}" width="2000" height="500" decoding="async" sizes="100vw" '
                  f'data-en="{en}" data-id="{idn}" data-href="{COMMONS}{f}"')
        if k == 0:
            imgs.append(f'<img class="on" src="{big}" srcset="{srcset}" {common}>')
        else:
            imgs.append(f'<img data-src="{big}" data-srcset="{srcset}" loading="lazy" aria-hidden="true" {common}>')
        dots.append(f'<button type="button" aria-label="Photo {k + 1} of {len(SLIDES)}"' + (' aria-current="true"' if k == 0 else "") + "></button>")
    n, en, idn, f = SLIDES[0]
    return ('<div role="region" aria-label="Old photographs of Cianjur, where IMR was founded"><figure class="imr-band imr-slides">'
            '<div class="sl">' + "".join(imgs) + "</div>"
            f'<figcaption><span class="cap" data-noi18n>{en}</span>'
            f'<span>KITLV, Leiden University Libraries, <a class="cr" href="{COMMONS}{f}" rel="noopener">CC BY 4.0</a></span>'
            '<span class="dots">' + "".join(dots) + '</span><button type="button" class="slp" aria-pressed="false" data-noi18n>Pause</button></figcaption></figure>' + SLIDE_JS + "</div>")


# Purely decorative, so it is a CSS background rather than an <img> (an empty alt counts as "missing" in Bing).
INK_BAND = '<div class="imr-ink" aria-hidden="true"></div>\n'


def warm_banner(html):
    html, n = HILLS_FIG.subn(lambda m: slides_html(), html, count=1)
    if not n:
        return html
    html = HILLS_FIG.sub("", html)
    i = html.rfind("<footer")
    if i >= 0:
        html = html[:i] + INK_BAND + html[i:]
    head = html.find("</head>")
    if head >= 0:
        html = html[:head] + SLIDE_CSS + html[head:]
    return html


def warm_footer(html):
    html, n = FOOT_GRID.subn(FOOT_NEW, html, count=1)
    if not n:
        html = FOOT_SHORT.sub(lambda m: '<footer>' + FOOT_NEW + '<div class="imr-foot-ai" style="max-width:1120px;margin:32px auto 0;padding:0 24px;font-size:14px"><p style="margin:0;padding-top:16px;border-top:1px solid #5B5446">' + m.group(1) + '</p></div></footer>', html, count=1)
    return html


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
<a class="btn" href="/people.html">Meet the people →</a></div>
</div></section>
"""


def support_band():
    """The "Why we need you" band (oto, 2026-12-05: "this should also show up in the first page").
    Made from the data by build/support-page/support.py (publish step 18); the file is removed
    from the published copy once placed."""
    inc = SITE / "support" / "home-band.inc"
    if not inc.exists():
        return ""
    band = inc.read_text(encoding="utf-8")
    inc.unlink()
    return band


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
        html = html.replace(journey, BQ + DATA_HEAD + cases + "</section>\n" + story_block() + support_band() + journey, 1)
    for old, new in COPY:
        html = html.replace(old, new, 1)
    # On the homepage Bentham moves from the top strip into the large quote above.
    html = BENTHAM_STRIP.sub("", html, count=1)
    return html


# Blocks that tools/cite_blocks.py owns: left byte-for-byte as it writes them, so that
# "cite_blocks.py --check" still passes on the built site. WARM_CSS restyles them instead.
OWNED = re.compile(r"<!-- imr-cite(?:as)?:start -->.*?<!-- imr-cite(?:as)?:end -->", re.S)


def warm_part(path, text):
    for old, new in MEANING:
        text = text.replace(old, new)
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


# A reader who chose Bahasa Indonesia should not see the English text first while /assets/lang.js
# loads. The page stays blank until it is translated, for at most 2.5 seconds; lang.js lifts this.
LANG_WAIT = (
    "<script>try{var l=new URLSearchParams(location.search).get('lang')||localStorage.getItem('imr-lang');"
    "if(l&&l!=='en'){var h=document.documentElement;h.classList.add('imr-i18n-wait');"
    "setTimeout(function(){h.classList.remove('imr-i18n-wait')},2500)}}catch(e){}</script>"
    "<style>html.imr-i18n-wait body{visibility:hidden}</style>\n"
)


JOIN_US = re.compile(r'(<a href="(?:/support)?/volunteer/"[^>]*>)Volunteer</a>')

def main():
    n = {"pages": 0, "css": 0, "svg": 0, "js": 0, "home": 0}
    for path in sorted(SITE.rglob("*")):
        if not path.is_file() or path.suffix not in (".html", ".css", ".svg", ".js"):
            continue
        if SKIP_DIRS & set(path.relative_to(SITE).parts[:-1]) or path.name in ("sw.js", "lang-warm.js", "lang-pages.js"):
            continue
        text = path.read_text(encoding="utf-8", errors="surrogateescape")
        if path.suffix == ".html":
            if MARK in text or "<head" not in text:
                continue
            text = warm_text(path, text)
            if path == SITE / "index.html" and 'data-home="f"' in text:
                text = warm_home(text)
                n["home"] += 1
            text = warm_footer(text)
            text = warm_banner(text)
            text = JOIN_US.sub(r"\1Join us</a>", text)  # menu item renamed (Pranoto, 20 Dec 2026)
            head = text.find("</head>")
            if head >= 0:
                dark = dark_css() if re.search(r"prefers-color-scheme:\s*dark", text) else ""
                text = text[:head] + MARK + WARM_CSS + MAG_CSS + FOOT_CSS + dark + text[head:]
            lang = '<script src="/assets/lang.js'
            if lang in text and "imr-i18n-wait" not in text and head >= 0:
                head = text.find("</head>")
                text = text[:head] + LANG_WAIT + text[head:]
            if lang in text and "/assets/lang-warm.js" not in text:
                text = text.replace(lang, '<script src="/assets/lang-warm.js" defer></script>\n' + lang, 1)
            if lang in text and "/assets/lang-pages.js" not in text:
                text = text.replace(lang, '<script src="/assets/lang-pages.js" defer></script>\n' + lang, 1)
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
