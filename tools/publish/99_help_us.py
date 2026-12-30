"""Ask for help wherever the site says something is not checked or not coded yet (30 Dec 2026).

oto, 30 Dec 2026: "Each time we show unverified or uncoded or not yet, offer whether they can help us or
ask them to spread the word about us so we can improve."
Why: thousands of entries are marked "Unverified", "unchecked candidate" or "not yet coded". Each label
is a visitor who has just seen exactly where IMR needs a reader, a translator or a coder, so that is the
best moment to ask, and to ask them to pass the page on to someone who can.

One shared wording, EN + ID (other pages and threads reuse HELP_EN / HELP_ID and the link LINK):
- Decision pages with a status note (Unverified, unchecked candidate, machine-coded, not yet checked):
  a short box right under that note. It names the judgment's language when we know it ("Do you read
  Thai?"), links to the volunteer card and has a "Share this page" button (phone share sheet, or the
  link is copied).
- Country pages (EN and ID) that hold unchecked decisions or say IMR has not coded the country yet:
  the same box, worded for the page, under the opening paragraph.
- The interactive collection (/court-decisions/): cd.js draws the same box in the decision panel
  (helpUs; keep its wording and languages in step with this file).
Clicks are counted: event/help-us/<volunteer|share>/<page> (imr-events.js, [data-imr-help]).
Runs after 99_downloads_up.py.
"""
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import SITE  # noqa: E402

MARK = 'class="imr-helpus"'
# The volunteer sign-up form; ?about= prefills "What would you most like to work on?" (PR 335; ignored before)
LINK = "/support/volunteer/"


def link_for(about):
    from urllib.parse import quote
    return LINK + "?about=" + quote(about[:120])

HELP_EN = {
    "decision": "Help us check this. We are a small team, and every check by a person makes this summary more reliable for the workers and families who use it.",
    "country": "Some of this page still waits for a person to check or code it. We are a small team, and every check makes it more reliable for the workers and families who use it.",
    "volunteer": "Help check or translate",
    "share": "Share this page",
    "copied": "Link copied",
    "reads": "Do you read {lang}?",
}
HELP_ID = {
    "decision": "Bantu kami memeriksanya. Tim kami kecil, dan setiap pemeriksaan oleh orang membuat ringkasan ini lebih andal bagi pekerja dan keluarga yang memakainya.",
    "country": "Sebagian isi halaman ini masih menunggu diperiksa atau dikodekan oleh orang. Tim kami kecil, dan setiap pemeriksaan membuatnya lebih andal bagi pekerja dan keluarga yang memakainya.",
    "volunteer": "Bantu memeriksa atau menerjemahkan",
    "share": "Bagikan halaman ini",
    "copied": "Tautan tersalin",
    "reads": "Anda bisa membaca bahasa {lang}?",
}

# Language of the court's judgments, by country of the decision (EN name, ID name). English-language
# courts are left out: there the ask is only to check.
LANG = {
    "TH": ("Thai", "Thai"), "KR": ("Korean", "Korea"), "JP": ("Japanese", "Jepang"),
    "TW": ("Chinese", "Mandarin"), "HK": ("Chinese", "Mandarin"), "MO": ("Chinese or Portuguese", "Mandarin atau Portugis"),
    "CN": ("Chinese", "Mandarin"), "ID": ("Indonesian", "Indonesia"), "MY": ("Malay", "Melayu"),
    "VN": ("Vietnamese", "Vietnam"), "MM": ("Burmese", "Myanmar"), "KH": ("Khmer", "Khmer"), "LA": ("Lao", "Laos"),
    "NP": ("Nepali", "Nepal"), "BD": ("Bengali", "Bengali"), "MV": ("Dhivehi", "Dhivehi"), "LK": ("Sinhala or Tamil", "Sinhala atau Tamil"),
    "TR": ("Turkish", "Turki"), "IL": ("Hebrew", "Ibrani"), "IR": ("Persian", "Persia"),
    "BR": ("Portuguese", "Portugis"), "TL": ("Portuguese or Tetum", "Portugis atau Tetun"),
    "AR": ("Spanish", "Spanyol"), "BO": ("Spanish", "Spanyol"), "CL": ("Spanish", "Spanyol"), "CO": ("Spanish", "Spanyol"),
    "CR": ("Spanish", "Spanyol"), "DO": ("Spanish", "Spanyol"), "EC": ("Spanish", "Spanyol"), "GT": ("Spanish", "Spanyol"),
    "MX": ("Spanish", "Spanyol"), "PE": ("Spanish", "Spanyol"), "PY": ("Spanish", "Spanyol"), "UY": ("Spanish", "Spanyol"),
    "AE": ("Arabic", "Arab"), "BH": ("Arabic", "Arab"), "EG": ("Arabic", "Arab"), "IQ": ("Arabic", "Arab"), "JO": ("Arabic", "Arab"),
    "KW": ("Arabic", "Arab"), "LB": ("Arabic or French", "Arab atau Prancis"), "OM": ("Arabic", "Arab"), "QA": ("Arabic", "Arab"),
    "SA": ("Arabic", "Arab"), "SD": ("Arabic", "Arab"), "MA": ("Arabic or French", "Arab atau Prancis"),
    "TN": ("Arabic or French", "Arab atau Prancis"), "DZ": ("Arabic or French", "Arab atau Prancis"),
}

CSS = """<style>
.imr-helpus{margin:14px 0 20px;padding:12px 16px;border-left:3px solid #8F4422;background:rgba(143,68,34,.06);border-radius:0 6px 6px 0;font-family:'Figtree',system-ui,sans-serif;font-size:16px;line-height:1.5}
.imr-helpus p{margin:0 0 8px}
.imr-helpus .hu-acts{display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;margin:0}
.imr-helpus a,.imr-helpus button{color:#8F4422;font:inherit;font-weight:600}
.imr-helpus button{background:none;border:1.5px solid #8F4422;border-radius:4px;padding:6px 12px;cursor:pointer}
.imr-helpus button:hover,.imr-helpus button:focus{background:#8F4422;color:#fff}
.imr-helpus b{font-weight:600}
html:not([lang="id"]) .imr-helpus .hu-id{display:none!important}html[lang="id"] .imr-helpus .hu-en{display:none!important}
</style>"""

# One small script per page: the share sheet on phones, otherwise copy the link.
JS = """<script>document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".hu-share");if(!b)return;var u=b.getAttribute("data-url")?new URL(b.getAttribute("data-url"),location.href).href:location.href.split("#")[0],t=document.title;if(navigator.share){navigator.share({title:t,url:u}).catch(function(){});return}var done=function(){b.querySelectorAll(".hu-lbl").forEach(function(s){s.textContent=s.getAttribute("data-done")})};if(navigator.clipboard){navigator.clipboard.writeText(u).then(done,function(){prompt("",u)})}else{prompt("",u)}});</script>"""


def both(en, id_, tag="span"):
    return f'<{tag} class="hu-en" lang="en">{en}</{tag}><{tag} class="hu-id" lang="id">{id_}</{tag}>'


def acts(lang=None, one=None, about=""):
    """The two actions; one="en"/"id" for pages that exist in one language only."""
    def pick(en, id_):
        return en if one == "en" else id_ if one == "id" else both(en, id_)
    ask = ""
    if lang:
        ask = pick(HELP_EN["reads"].format(lang=lang[0]), HELP_ID["reads"].format(lang=lang[1])) + " "
    vol = f'<a href="{link_for(about) if about else LINK}" data-imr-help="volunteer">{ask}{pick(HELP_EN["volunteer"], HELP_ID["volunteer"])} →</a>'
    lbl_en = f'<span class="hu-lbl hu-en" lang="en" data-done="{HELP_EN["copied"]}">{HELP_EN["share"]}</span>'
    lbl_id = f'<span class="hu-lbl hu-id" lang="id" data-done="{HELP_ID["copied"]}">{HELP_ID["share"]}</span>'
    lbl = lbl_en if one == "en" else lbl_id if one == "id" else lbl_en + lbl_id
    if one:
        lbl = lbl.replace(' class="hu-lbl hu-en"', ' class="hu-lbl"').replace(' class="hu-lbl hu-id"', ' class="hu-lbl"')
    share = f'<button type="button" class="hu-share" data-imr-help="share">{lbl}</button>'
    return f'<p class="hu-acts">{vol}{share}</p>'


def box(kind, lang=None, one=None, about=""):
    text = HELP_EN[kind] if one == "en" else HELP_ID[kind] if one == "id" else both(HELP_EN[kind], HELP_ID[kind])
    return f'<aside {MARK} data-pn-skip data-noi18n aria-label="Help us"><p>{text}</p>{acts(lang, one, about)}</aside>'


STATUS = re.compile(r'<p class="g-note[^"]*">(?:(?!</p>).)*?(Unverified|unchecked candidate|not checked by a person|not yet checked|not yet read)(?:(?!</p>).)*?</p>', re.S)


def add_assets(h):
    return h.replace("</head>", CSS + "\n</head>", 1).replace("</body>", JS + "\n</body>", 1)


def decisions():
    import csv
    country = {}
    with open(SITE.parent / "data" / "court-decisions" / "decisions.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            country[r["id"]] = r["country"]
    done = 0
    for f in sorted((SITE / "court-decisions" / "d").glob("*/index.html")):
        h = f.read_text(encoding="utf-8")
        if MARK in h:
            continue
        start = h.find('id="court-decision"')
        m = STATUS.search(h, start if start > 0 else 0)
        if not m:
            continue
        h = h[:m.end()] + "\n" + box("decision", LANG.get(country.get(f.parent.name, "")),
                                             about=f"Check decision {f.parent.name}" + (f" ({LANG[country[f.parent.name]][0]})" if country.get(f.parent.name) in LANG else "")) + h[m.end():]
        f.write_text(add_assets(h), encoding="utf-8")
        done += 1
    print(f"  help us: box on {done} decision pages")


COUNTRY_GAP = re.compile(r"unchecked candidate|has not yet coded|kandidat yang belum diperiksa|belum mengodekan")


def countries():
    done = 0
    for one, folder in (("en", SITE / "countries"), ("id", SITE / "id" / "negara")):
        for f in sorted(folder.glob("*/index.html")):
            h = f.read_text(encoding="utf-8")
            if MARK in h or 'class="sp-lede"' not in h:
                continue
            main = h[h.find("<main"):h.find("</main>")]
            # "0 unchecked candidates" is not a gap
            gap = [m for m in COUNTRY_GAP.finditer(main)
                   if not re.search(r"\b0 (unchecked|kandidat)", main[max(0, m.start() - 4):m.end()])]
            if not gap:
                continue
            i = h.find('class="sp-lede"')
            end = h.find("</p>", i) + 4
            h = h[:end] + "\n" + box("country", one=one, about="Country page: " + f.parent.name.replace("-", " ").title()) + h[end:]
            f.write_text(add_assets(h), encoding="utf-8")
            done += 1
    print(f"  help us: box on {done} country pages (EN + ID)")


def collection():
    """The interactive collection draws the box itself (cd.js helpUs); it needs the style and share script."""
    f = SITE / "court-decisions" / "index.html"
    h = f.read_text(encoding="utf-8")
    if ".imr-helpus{" not in h:
        f.write_text(add_assets(h), encoding="utf-8")
        print("  help us: style and share script on /court-decisions/ (box drawn by cd.js)")


if __name__ == "__main__":
    decisions()
    countries()
    collection()
