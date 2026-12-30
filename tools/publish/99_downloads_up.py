"""Put the downloads near the top of court decision and country pages (29 Dec 2026).

oto, 29 Dec 2026, "Go" to: "put the download button higher on the court decision and country pages".
Why: most of the 44 downloads counted since 12 Nov 2026 were judgments, official law texts and data,
not material about IMR. On a decision page the link to the judgment sat under "Sources" at the very
bottom, below the international standards, the data profile and the "what came after" box. On a country
page the data download sat at the very bottom.

Decision pages (/court-decisions/d/<id>/): a "Read the full decision" button right under the case
details (citation, type, outcome, last checked). It links to the first source that is not a news or NGO
report (almost always the court's own page or PDF); a PDF says "Download the decision (PDF)". A second
link jumps to the full list of sources, which gets id="sources". When the only sources are news or NGO
reports, there is no button, only the jump link, so nobody is told a news story is the judgment.

Country pages (/countries/<slug>/ and /id/negara/<slug>/): one "Downloads" box right under the title.
It holds the one-page country sheet (moved here from its own box, when the country has one), all IMR
data for the country (CSV zip, JSON; the same files as the box at the bottom, which stays) and a jump
to the laws and policies list, where each law links to its official text.

English and Indonesian are both in decision pages; lang.js shows the one chosen (.dl-id hidden in
English view), as in the other decision-page boxes. Country pages have one page per language.
Clicks on the new top links carry data-dl-where="top", which /assets/imr-events.js adds to the
download event name ("... @top"), so we can see whether people use the top links.
Runs after 45 (decision boxes) and 97 (country profile box), and does not touch the PR 311 sample box.
"""
import html
import re
import sys
from urllib.parse import urlparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import SITE  # noqa: E402

MARK = 'id="imr-dl-top"'

# News sites and NGO reports used as sources for a few decisions: never presented as the decision itself.
SECONDARY = {
    "khaleejtimes.com", "kathmandupost.com", "amnesty.org", "business-humanrights.org", "middleeasteye.net",
    "arabtimesonline.com", "sundaytimes.lk", "dailymirror.lk", "menafn.com", "thesun.my", "emirates247.com",
    "timesofoman.com", "koreatimes.co.kr", "gulfbusiness.com", "rfa.org", "malaymail.com", "thedailystar.net",
    "timeskuwait.com", "hrw.org", "prachatai.com", "refworld.org", "hrlibrary.umn.edu", "hrlibrary.law.umn.edu",
}

CSS_DEC = """<style>
#imr-dl-top{margin:14px 0 18px;display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;font-family:'Figtree',system-ui,sans-serif}
#imr-dl-top .dl-btn{display:inline-block;padding:10px 18px;border:1.5px solid #8F4422;border-radius:4px;color:#8F4422;font-weight:600;font-size:17px;line-height:1.3;text-decoration:none;background:transparent}
#imr-dl-top .dl-btn:hover,#imr-dl-top .dl-btn:focus{background:#8F4422;color:#fff}
#imr-dl-top .dl-from{font-size:14px;color:#3D5A4D;flex-basis:100%;margin:-2px 0 0}
#imr-dl-top .dl-jump{font-size:16px;color:#8F4422;text-underline-offset:3px}
html:not([lang="id"]) #imr-dl-top .dl-id{display:none!important}html[lang="id"] #imr-dl-top .dl-en{display:none!important}
</style>"""

CSS_CTY = """<style>
#imr-dl-top{border:1px solid #DCCDB4;background:#F2EADB;border-radius:8px;padding:12px 16px;margin:14px 0 18px;font-size:16px;line-height:1.5}
#imr-dl-top h2{margin:0 0 6px;font-size:18px;border:0;padding-top:0}
#imr-dl-top ul{margin:0;padding-left:18px}
#imr-dl-top li{margin:2px 0}
</style>"""


def both(en, id_):
    return f'<span class="dl-en" lang="en">{en}</span><span class="dl-id" lang="id">{id_}</span>'


def host(u):
    return urlparse(html.unescape(u)).netloc.lower().removeprefix("www.")


def decision_box(h):
    m = re.search(r"<h2>Sources</h2>\s*<ul>(.*?)</ul>", h, re.S)
    if not m:
        return None
    links = re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', m.group(1), re.S)
    main = next(((u, t) for u, t in links if host(u) not in SECONDARY), None)
    jump = f'<a class="dl-jump" href="#sources">{both("All sources ↓", "Semua sumber ↓")}</a>'
    if not main:
        jump = f'<a class="dl-jump" href="#sources">{both("Where this summary comes from ↓", "Sumber ringkasan ini ↓")}</a>'
        return f'<div {MARK} data-pn-skip data-noi18n>{jump}</div>'
    u, t = main
    pdf = urlparse(html.unescape(u)).path.lower().endswith(".pdf") or "pdf" in t.lower()
    label = (both("Download the decision (PDF)", "Unduh putusan (PDF)") if pdf
             else both("Read the full decision", "Baca putusan lengkap"))
    btn = f'<a class="dl-btn" href="{u}" rel="noopener" data-dl data-dl-where="top">{label}</a>'
    src = re.sub(r"<[^>]+>", "", t).strip()
    frm = f'<p class="dl-from">{both("From: ", "Sumber: ")}{src}</p>'
    return f'<div {MARK} data-pn-skip data-noi18n>{btn}{jump}{frm}</div>'


def decisions():
    done = jump_only = 0
    for f in sorted((SITE / "court-decisions" / "d").glob("*/index.html")):
        h = f.read_text(encoding="utf-8")
        if MARK in h:
            continue
        box = decision_box(h)
        start = h.find("</h1>")
        cit = h.find("Citation:", start)
        if box is None or start < 0 or cit < 0:
            continue
        at = h.find("</p>", cit) + 4
        chk = re.compile(r'\s*<p class="g-note imr-checked">.*?</p>', re.S).match(h, at)
        if chk:
            at = chk.end()
        h = h[:at] + "\n" + box + h[at:]
        h = h.replace("<h2>Sources</h2>", '<h2 id="sources">Sources</h2>', 1)
        h = h.replace("</head>", CSS_DEC + "\n</head>", 1)
        f.write_text(h, encoding="utf-8")
        done += 1
        jump_only += 'class="dl-btn"' not in box
    print(f"  downloads up: decision button on {done - jump_only} pages, sources link only on {jump_only}")


TXT = {
    "en": {"title": "Downloads", "laws_h2": "Laws and policies", "data": "All IMR data on {c}",
           "rows": "{n} rows", "laws": "Official texts of the laws and policies: see the list ↓"},
    "id": {"title": "Unduhan", "laws_h2": "Peraturan dan kebijakan", "data": "Semua data IMR tentang {c}",
           "rows": "{n} baris", "laws": "Teks resmi peraturan dan kebijakan: lihat daftarnya ↓"},
}


def country_box(h, L, other=""):
    t = TXT[L]
    c = re.search(r"<h1[^>]*>.*?\b(?:in|di) (.+?):", h)
    items = []
    sheet = re.search(r"<!-- country-sheet-box -->\s*<p[^>]*>\s*<b>(.*?)</b>\s*(.*?)</p>\s*<!-- /country-sheet-box -->", h, re.S)
    if sheet:
        body = sheet.group(2).replace(" download>", ' download data-dl-where="top">')
        items.append(f"<li>{sheet.group(1).rstrip(':')}: {body}</li>")
    pat = r'class="imr-country-data".*?<p[^>]*>\s*(\d[\d.,]*)[^<]*?:\s*(<a [^>]*\.zip"[^>]*>.*?</a>)\s*·\s*(<a [^>]*\.json"[^>]*>.*?</a>)'
    # A few Indonesian pages have no data box at the bottom: take the files from the English page
    data = re.search(pat, h, re.S) or re.search(pat, other, re.S)
    if data:
        z, j = (re.sub(r'\s*data-goatcounter-click="[^"]*"', "", x).replace("<a ", '<a data-dl-where="top" ', 1)
                for x in data.group(2, 3))
        name = t["data"].format(c=c.group(1) if c else "")
        items.append(f'<li>{name} ({t["rows"].format(n=data.group(1))}): {z} · {j}</li>')
    if f"<h2>{t['laws_h2']}</h2>" in h:
        items.append(f'<li><a href="#laws">{t["laws"]}</a></li>')
    if not items:
        return None, sheet
    return (f'<section {MARK} data-pn-skip aria-label="{t["title"]}"><h2>{t["title"]}</h2>'
            f'<ul>{"".join(items)}</ul></section>'), sheet


def countries():
    done = 0
    for L, folder in (("en", SITE / "countries"), ("id", SITE / "id" / "negara")):
        for f in sorted(folder.glob("*/index.html")):
            h = f.read_text(encoding="utf-8")
            if MARK in h or 'class="sp-main"' not in h:
                continue
            en = re.search(r'<p class="sp-lang" lang="en"><a href="/countries/([^/"]+)/"', h)
            other = ""
            if L == "id" and en and (SITE / "countries" / en.group(1) / "index.html").exists():
                other = (SITE / "countries" / en.group(1) / "index.html").read_text(encoding="utf-8")
            box, sheet = country_box(h, L, other)
            if not box:
                continue
            if sheet:
                h = h[:sheet.start()] + h[sheet.end():]
            end = h.find("</h1>")
            if end < 0:
                continue
            end += 5
            h = h[:end] + box + h[end:]
            h = h.replace(f"<h2>{TXT[L]['laws_h2']}</h2>", f'<h2 id="laws">{TXT[L]["laws_h2"]}</h2>', 1)
            h = h.replace("</head>", CSS_CTY + "\n</head>", 1)
            f.write_text(h, encoding="utf-8")
            done += 1
    print(f"  downloads up: downloads box on {done} country pages (EN + ID)")


if __name__ == "__main__":
    decisions()
    countries()
