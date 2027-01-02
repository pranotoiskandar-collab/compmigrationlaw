"""A clear next step at the top of a court decision page: "In short", "Need help with this?", "See similar cases".

Why: most visitors reach a decision page straight from Google and leave without opening a second page
(GoatCounter, 16-22 Dec 2026: only about a quarter of page views were onward clicks). The page opens with a
long title, then the court details, and the useful next steps sit far down. This box comes right under the
title and gives:
  1. In short: two plain lines, what happened and what the court decided.
  2. Need help with this?: free help for the same problem in the same country, the corridor page,
     the IMR Legal Clinic, and emergency numbers.
  3. See similar cases: three decisions on the same problem, then the topic pages.
On phones the photo band above the page is hidden and the title is smaller on these pages, so the box
starts on the first screen.

SAMPLE STAGE (oto, 23 Dec 2026): one decision page only, written by hand, so oto can look at it before any
roll-out. Each entry in PAGES is one page; a roll-out would fill PAGES from the decisions data.
Clicks inside the box are counted by /assets/imr-events.js as event/next/<help|similar|...>/<page>.
English and Indonesian are both in the page; lang.js shows the one chosen (.nx-id hidden in English view).
Safe to run more than once. The HTML in the repository is not changed.
"""
import html
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import SITE  # noqa: E402

MARK = 'id="imr-nextstep"'

PAGES = {
    "th-thammakaset-2019": {
        "short": {
            "en": ["Fourteen workers from Myanmar on a chicken farm in Thailand were owed wages and overtime.",
                   "In 2019 Thailand\u2019s Supreme Court made the farm pay them 1.7 million baht, as labour inspectors had ordered."],
            "id": ["Empat belas pekerja dari Myanmar di sebuah peternakan ayam di Thailand belum menerima upah dan uang lembur mereka.",
                   "Pada 2019 Mahkamah Agung Thailand mewajibkan peternakan itu membayar mereka 1,7 juta baht, sesuai perintah pengawas ketenagakerjaan."],
        },
        "help": {
            "en": "Unpaid wages, or an employer keeping your documents, in Thailand? The workers in this case started with a complaint to the labour office. You can get free help:",
            "id": "Upah tidak dibayar, atau dokumen anda ditahan majikan, di Thailand? Para pekerja dalam perkara ini memulai dengan pengaduan ke kantor ketenagakerjaan. Anda bisa mendapat bantuan gratis:",
        },
        # Free legal assistance, as listed on /countries/thailand/ (numbers checked there: two sources agree).
        "org": {
            "name": "MAP Foundation",
            "en": "helps workers from Myanmar with legal cases, in their languages.",
            "id": "membantu pekerja dari Myanmar dalam perkara hukum, dalam bahasa mereka.",
            "calls": [("+6653328134", "+66 53 328 134", "Chiang Mai"), ("+6655536685", "+66 55 536 685", "Mae Sot")],
        },
        "links": [
            ("/corridors/myanmar-to-thailand/#help", "/id/koridor/myanmar-ke-thailand/",
             "Rights and contacts for workers from Myanmar in Thailand", "Hak dan kontak bagi pekerja dari Myanmar di Thailand"),
            ("/legal-clinic/", "/legal-clinic/?lang=id",
             "Ask IMR\u2019s free Legal Clinic, in your language", "Tanya Klinik Hukum IMR yang gratis, dalam bahasa anda"),
            ("/help/", "/help/?lang=id",
             "In danger now? Emergency numbers", "Dalam bahaya sekarang? Nomor darurat"),
        ],
        "similar": [
            ("chowdury-2017", "Greece, 2017", "Yunani, 2017",
             "Strawberry pickers from Bangladesh went unpaid for months. The European Court of Human Rights called it forced labour.",
             "Pemetik stroberi dari Bangladesh tidak digaji berbulan-bulan. Pengadilan HAM Eropa menyebutnya kerja paksa."),
            ("my-fice-2022", "Malaysia, 2022", "Malaysia, 2022",
             "A domestic worker from Indonesia went unpaid for almost five years. The court said she could claim her wages without a valid permit.",
             "Pekerja rumah tangga dari Indonesia tidak digaji hampir lima tahun. Pengadilan menyatakan ia tetap boleh menuntut upahnya walau tanpa izin yang sah."),
            ("th-andy-hall-2016", "Thailand, 2016", "Thailand, 2016",
             "A fruit company sued a researcher who reported abuse of workers from Myanmar. Like the chicken farm, it went to court against those who spoke up.",
             "Sebuah perusahaan buah menggugat peneliti yang melaporkan penganiayaan pekerja dari Myanmar. Seperti peternakan ayam itu, perusahaan menggugat orang yang bersuara."),
        ],
        "topics": [
            ("/topics/unpaid-wages/", "/id/topik/upah-tidak-dibayar/", "All decisions on unpaid wages", "Semua putusan tentang upah tidak dibayar"),
            ("/topics/farmworkers/", "/id/topik/buruh-tani-migran/", "All decisions on farmworkers", "Semua putusan tentang buruh tani"),
        ],
    },
}

CSS = """<style id="imr-nextstep-css">
html:not([lang="id"]) #imr-nextstep .nx-id{display:none!important}html[lang="id"] #imr-nextstep .nx-en{display:none!important}
#imr-nextstep{margin:22px 0 30px;font-size:17px;line-height:1.5;color:#172D24}
#imr-nextstep .nx-short{background:#DCE8E1;border-radius:12px;padding:16px 18px;margin:0 0 14px}
#imr-nextstep .nx-k{margin:0 0 6px;font-size:14px;font-weight:600;color:#1E6B4A}
#imr-nextstep .nx-short p.nx-l{margin:0;font-size:18px}#imr-nextstep .nx-short p.nx-l+p.nx-l{margin-top:6px}
#imr-nextstep .nx-two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
#imr-nextstep .nx-card{background:#FFFFFF;border:1.5px solid #172D24;border-radius:12px;padding:0}
#imr-nextstep details>summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:56px;padding:12px 18px;font-size:19px;font-weight:600}
#imr-nextstep details>summary::-webkit-details-marker{display:none}
#imr-nextstep details>summary::after{content:"+";font-size:24px;line-height:1;color:#1E6B4A}
#imr-nextstep details[open]>summary::after{content:"\\2212"}
#imr-nextstep details>summary:focus-visible{outline:2px solid #172D24;outline-offset:2px}
#imr-nextstep .nx-body{padding:0 18px 16px}#imr-nextstep .nx-body p{margin:0 0 10px}
#imr-nextstep .nx-org{background:#F6FAF7;border-radius:10px;padding:12px 14px;margin:0 0 12px}
#imr-nextstep .nx-calls{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
#imr-nextstep .nx-calls a{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border-radius:999px;background:#172D24;color:#FFFFFF;text-decoration:none;font-weight:600;font-size:15px;white-space:nowrap}
#imr-nextstep ul{list-style:none;margin:0;padding:0}
#imr-nextstep .nx-links li{border-top:1px solid #DCE8E1}
#imr-nextstep .nx-links a{display:flex;align-items:center;min-height:48px;padding:6px 0;color:#1E6B4A;font-weight:600;text-underline-offset:3px}
#imr-nextstep .nx-links a::after{content:"\\2192";margin-left:auto;padding-left:10px;text-decoration:none}
#imr-nextstep .nx-cases li{border-top:1px solid #DCE8E1;padding:10px 0}
#imr-nextstep .nx-cases a{font-weight:600;color:#1E6B4A;text-underline-offset:3px}
#imr-nextstep .nx-where{display:block;font-size:14px;color:#3D5A4D}
#imr-nextstep .nx-cases p{margin:4px 0 0;font-size:16px}
#imr-nextstep .nx-more{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
#imr-nextstep .nx-more a{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:1.5px solid #172D24;border-radius:999px;color:#172D24;text-decoration:none;font-size:15px;font-weight:600}
@media (max-width:760px){#imr-nextstep .nx-two{grid-template-columns:1fr}}
@media (max-width:640px){.imr-band{display:none!important}#court-decision h1{font-size:30px;line-height:1.15}}
</style>"""


def both(en, id_, tag="span"):
    return (f'<{tag} class="nx-en" lang="en">{html.escape(en)}</{tag}>'
            f'<{tag} class="nx-id" lang="id">{html.escape(id_)}</{tag}>')


def link(href_en, href_id, en, id_, kind):
    return (f'<a class="nx-en" lang="en" href="{href_en}" data-imr-next="{kind}">{html.escape(en)}</a>'
            f'<a class="nx-id" lang="id" href="{href_id}" data-imr-next="{kind}">{html.escape(id_)}</a>')


def box(p):
    s = p["short"]
    short = ('<div class="nx-short"><p class="nx-k">' + both("In short", "Singkatnya") + "</p>"
             + "".join(f'<p class="nx-l">{both(e, i)}</p>' for e, i in zip(s["en"], s["id"])) + "</div>")
    o = p["org"]
    calls = "".join(f'<a href="tel:{t}" data-imr-next="help-call" aria-label="{html.escape(where)} {html.escape(show)}">'
                    f'<span aria-hidden="true">\u260e</span>&nbsp;{html.escape(where)}&nbsp;{html.escape(show)}</a>'
                    for t, show, where in o["calls"])
    org = (f'<div class="nx-org"><b>{html.escape(o["name"])}</b> ' + both(o["en"], o["id"])
           + f'<div class="nx-calls">{calls}</div></div>')
    links = "".join(f"<li>{link(*l[:4], 'help')}</li>" for l in p["links"])
    help_ = ('<details class="nx-card" open><summary>' + both("Need help with this?", "Butuh bantuan untuk hal serupa?")
             + '</summary><div class="nx-body"><p>' + both(p["help"]["en"], p["help"]["id"]) + "</p>"
             + org + f'<ul class="nx-links">{links}</ul></div></details>')
    cases = "".join(
        f'<li><span class="nx-where">{both(we, wi)}</span>'
        f'<a href="/court-decisions/d/{d}/" data-imr-next="similar">{both(*TITLES[d])}</a>'
        f"<p>{both(te, ti)}</p></li>" for d, we, wi, te, ti in p["similar"])
    more = "".join(link(*t, "similar-topic") for t in p["topics"])
    similar = ('<details class="nx-card" open><summary>' + both("See similar cases", "Lihat perkara serupa")
               + f'</summary><div class="nx-body"><ul class="nx-cases">{cases}</ul>'
               + f'<div class="nx-more">{more}</div></div></details>')
    return (f'<section {MARK} aria-label="In short, help and similar cases" data-noi18n>'
            + short + f'<div class="nx-two">{help_}{similar}</div></section>')


TITLES = {
    "chowdury-2017": ("Chowdury and Others v. Greece", "Chowdury dan lainnya v. Yunani"),
    "my-fice-2022": ("Fice Fransina Nenobais v. Lee Hee Chooi", "Fice Fransina Nenobais v. Lee Hee Chooi"),
    "th-andy-hall-2016": ("Natural Fruit Co. v. Andy Hall", "Natural Fruit Co. v. Andy Hall"),
}


def main():
    done = 0
    for did, p in PAGES.items():
        f = SITE / "court-decisions" / "d" / did / "index.html"
        if not f.exists():
            print(f"  next step: {did} has no page, skipped")
            continue
        h = f.read_text(encoding="utf-8")
        if MARK in h:
            continue
        for d, *_ in p["similar"]:
            if not (SITE / "court-decisions" / "d" / d / "index.html").exists():
                raise SystemExit(f"next step: similar decision {d} has no page")
        end = h.find("</h1>")
        if end < 0:
            print(f"  next step: no <h1> on {did}, skipped")
            continue
        end += len("</h1>")
        h = h[:end] + box(p) + h[end:]
        h = h.replace("</head>", CSS + "\n</head>", 1)
        f.write_text(h, encoding="utf-8")
        done += 1
    print(f"  next step box: {done} decision page(s) (sample stage)")


if __name__ == "__main__":
    main()
