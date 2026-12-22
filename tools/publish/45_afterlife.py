"""Context and afterlife of decisions: the story behind a decision and what came after.

Reads data/court-decisions/afterlife.json (written by
build/court-decisions-build/afterlife_entries.py) and, at publish time only:

1. On each decision page /court-decisions/d/<id>/ that has an entry, adds a section
   "The story behind it and what came after": a short hook, why the decision is in
   the collection, the story, an illustrated path of what happened afterwards, where
   it sits in the comparative and international debate (with a small web of linked
   decisions), IMR's importance rating (1 to 5 stars, with the five tests), a
   "Did you know?" line, the numbered references (every one a link), and a form
   where readers can give their own rating (Netlify form "decision-rating").
2. Writes /court-decisions/web/, the "web of decisions": every decision with a story
   and the decisions it is linked to, placed on one map by region, so a reader can see
   where a decision stands in the comparative landscape.
3. Writes /court-decisions/al-index.js (hook, stars) so the collection's detail panel
   can link to the story, and adds the script to /court-decisions/.

Everything is in English and Indonesian; the language switch shows one or the other.
"""
import csv
import html
import json
import math
import random
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, DATA, SITE  # noqa: E402

SRC = DATA / "court-decisions" / "afterlife.json"
if not SRC.is_file():
    print("  afterlife: no data file, skipped")
    sys.exit(0)
AL = json.loads(SRC.read_text(encoding="utf-8"))["entries"]
DEC = {r["id"]: r for r in csv.DictReader(open(DATA / "court-decisions" / "decisions.csv", encoding="utf-8"))}
CD = SITE / "court-decisions"
storied_ids = [a["id"] for a in AL]
e = lambda s: html.escape(str(s or ""), quote=True)

INK, GREEN, ORANGE, GREY, CREAM = "#172D24", "#1E6B4A", "#B8612A", "#8A8178", "#FBF7EF"

# kind -> (English label, Indonesian label, colour, icon drawn in a 24x24 box)
KIND = {
    "origin": ("What set it off", "Pemicunya", GREY, '<path d="M13 3L5 14h6l-1 7 8-11h-6z" />'),
    "decision": ("Decision", "Putusan", INK, '<path d="M5 19h9M7 15l6-6M10 6l5 5M12 4l5 5M9 9l4 4" />'),
    "appeal": ("Appeal", "Banding", INK, '<path d="M12 19V5M6 11l6-6 6 6" />'),
    "law": ("Law changed", "Undang-undang berubah", GREEN, '<path d="M7 4h8l3 3v13H7zM10 10h6M10 13h6M10 16h4" />'),
    "struck": ("Struck down or overturned", "Dibatalkan", ORANGE, '<path d="M7 4h8l3 3v13H7zM8 8l9 9M17 8l-9 9" />'),
    "followed": ("Followed or built on", "Diikuti atau dikembangkan", GREEN, '<path d="M10 14a4 4 0 0 1 0-6l2-2a4 4 0 0 1 6 6l-1 1M14 10a4 4 0 0 1 0 6l-2 2a4 4 0 0 1-6-6l1-1" />'),
    "cited": ("Cited in books and journals", "Dikutip dalam buku dan jurnal", GREEN, '<path d="M4 6c3-1 6-1 8 1 2-2 5-2 8-1v12c-3-1-6-1-8 1-2-2-5-2-8-1zM12 7v12" />'),
    "enforced": ("Carried out", "Dijalankan", GREEN, '<path d="M5 12l4 4 10-10" />'),
    "unenforced": ("Stalled or not carried out", "Tersendat atau tidak dijalankan", GREY, '<path d="M7 4h10M7 20h10M8 4c0 5 8 5 8 8s-8 3-8 8M16 4c0 5-8 5-8 8s8 3 8 8" />'),
    "people": ("What happened to the people", "Apa yang terjadi pada orang-orangnya", INK, '<circle cx="12" cy="7" r="3" /><path d="M6 20c0-4 3-7 6-7s6 3 6 7" />'),
    "resisted": ("Resisted", "Dilawan", ORANGE, '<path d="M8 13V6a1.5 1.5 0 0 1 3 0v5M11 11V4.5a1.5 1.5 0 0 1 3 0V11M14 11V6a1.5 1.5 0 0 1 3 0v7c0 4-2 7-6 7-3 0-5-2-6-5l-1-3a1.5 1.5 0 0 1 3-1l1 2" />'),
}
REL = {
    "sequel": ("What came next", "Kelanjutannya", GREEN, ""),
    "same": ("Same question elsewhere", "Pertanyaan yang sama di tempat lain", INK, "5 4"),
    "contrast": ("Same question, other answer", "Pertanyaan sama, jawaban berbeda", ORANGE, ""),
    "builds": ("Builds on or relies on it", "Dikembangkan atau bersandar padanya", GREEN, "2 4"),
    "compare": ("Comparator", "Pembanding", GREY, "5 4"),
}
TESTS = [
    ("reach", "Reach: it affects a large group of migrants, not only the parties", "Jangkauan: berdampak pada kelompok migran yang besar, bukan hanya para pihak"),
    ("force", "Force: it binds or guides other courts", "Kekuatan: mengikat atau menjadi pedoman pengadilan lain"),
    ("afterlife", "Afterlife: a law changed, or it was followed, carried out or resisted", "Kelanjutan: undang-undang berubah, atau putusan ini diikuti, dijalankan, atau dilawan"),
    ("debate", "Debate: it is a reference point in comparative or international debate", "Perdebatan: menjadi titik rujukan dalam perdebatan komparatif atau internasional"),
    ("attention", "Attention: it drew wide public or media attention", "Perhatian: menarik perhatian luas publik atau media"),
]
HELP = {"rating": ("rated it", "menilai"), "correction": ("corrected it", "mengoreksi"), "reading": ("offered another reading", "menawarkan cara membaca lain"),
        "gap": ("filled a gap", "mengisi kekosongan")}
REFKIND = {"official": ("official text", "teks resmi"), "scholarly": ("scholarly", "ilmiah"), "news": ("news report, secondary", "berita, sumber sekunder"),
           "secondary": ("secondary source", "sumber sekunder"), "imr": ("in this collection", "dalam koleksi ini")}
REGION_EN = {"asia": "Asia", "africa": "Africa", "latam": "Latin America", "americas": "Americas (comparison)", "europe": "Europe (comparison)",
             "gulf": "Gulf", "mideast": "Middle East", "intl": "International", "pacific": "Pacific"}
REGION_ID = {"asia": "Asia", "africa": "Afrika", "latam": "Amerika Latin", "americas": "Amerika (pembanding)", "europe": "Eropa (pembanding)",
             "gulf": "Teluk", "mideast": "Timur Tengah", "intl": "Internasional", "pacific": "Pasifik"}
RCOL = {"asia": "#1E6B4A", "africa": "#B8612A", "latam": "#7A4E9A", "americas": "#8A8178", "europe": "#8A8178", "gulf": "#2F6E8E",
        "mideast": "#2F6E8E", "intl": "#172D24", "pacific": "#3E8E7E"}

CSS = """<style id="imr-al">
html[lang="id"] .al-en{display:none}html:not([lang="id"]) .al-id{display:none}
.al{margin:40px 0 0;padding:28px 0 0;border-top:2px solid #172D24}
.al h2{margin-top:0}.al h3{margin:26px 0 8px;font-size:1.15rem}
.al-hook{font-family:'Libre Caslon Display','Libre Caslon Text',Georgia,serif;font-size:1.5rem;line-height:1.3;margin:6px 0 14px}
.al-why{background:#F3ECDD;border-left:4px solid #1E6B4A;padding:12px 16px;margin:0 0 16px}
.al-story p{font-size:1.08rem;line-height:1.65}
.al sup a{text-decoration:none;font-weight:600;padding:0 1px}
.al-svg{display:block;width:100%;height:auto;margin:8px 0}
.al-path{list-style:none;padding:0;margin:0}
.al-path li{display:flex;gap:12px;align-items:flex-start;padding:8px 0;border-bottom:1px dotted #C8BCB1}
.al-path .al-ic{flex:0 0 34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff}
.al-path .al-d{font-weight:600;display:block;font-size:.92rem}
.al-kind{font-size:.85rem;opacity:.8}
.al-stars{font-size:1.5rem;letter-spacing:2px;color:#B8612A}
.al-tests{list-style:none;padding:0}.al-tests li{padding:2px 0}
.al-tests .y{color:#1E6B4A;font-weight:700}.al-tests .n{color:#8A8178}
.al-trivia{background:#E5EEE8;border-radius:10px;padding:12px 16px}
.al-refs li{margin:0 0 6px}.al-rk{font-size:.85rem;opacity:.8}
.al-kin li{margin:0 0 6px}
.al-form{margin:18px 0 0;padding:14px 18px;border:1px solid rgba(120,110,100,.45);border-radius:10px;background:rgba(255,255,255,.45)}
.al-form summary{cursor:pointer;font-weight:600}
.al-form fieldset{border:0;padding:0;margin:10px 0 0}
.al-form .al-rate{display:flex;flex-wrap:wrap;gap:8px}
.al-form .al-rate label{border:1px solid #C8BCB1;border-radius:999px;padding:4px 12px;cursor:pointer;background:#fff}
.al-form textarea,.al-form select{display:block;width:100%;max-width:520px;box-sizing:border-box;margin-top:4px;padding:8px 10px;font:inherit;border:1px solid #C8BCB1;border-radius:6px;background:#fff}
.al-form label.b{display:block;margin:12px 0 0;font-weight:500}
.al-form button{margin-top:14px;font:600 15px 'Figtree',system-ui,sans-serif;padding:8px 18px;border-radius:999px;border:1px solid currentColor;background:transparent;color:inherit;cursor:pointer}
.al-note{font-size:.9rem;color:#2E2A26}
.al-gap{border:2px dashed #B8612A;border-radius:10px;padding:12px 16px;margin:18px 0;background:#FFF8F0}
</style>"""

FORM_JS = """<script>document.addEventListener('click',function(e){var b=e.target.closest('[data-algap]');if(!b)return;var d=document.getElementById('contribute');if(!d)return;d.open=true;var r=d.querySelector('input[name=contribution][value=gap]');if(r)r.checked=true;});</script><script>document.addEventListener('submit',function(e){var f=e.target;if(!f.matches||!f.matches('form[name="decision-rating"]')||!window.fetch)return;e.preventDefault();var l=f.querySelector('[name=language]');if(l)l.value=document.documentElement.lang||'en';fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()}).then(function(r){if(!r.ok)throw 0;var p=document.createElement('p');p.setAttribute('role','status');p.style.fontWeight='600';p.textContent=document.documentElement.lang==='id'?'Terima kasih. Masukan anda sudah kami terima.':'Thank you. We have received your contribution.';f.replaceWith(p);}).catch(function(){f.submit();});});</script>"""


def bi(en, id_, tag="span"):
    # Both languages are in the page; CSS shows one. data-noi18n keeps lang.js and the checks off them.
    return '<%s class="al-en" lang="en" data-noi18n>%s</%s><%s class="al-id" lang="id" data-noi18n>%s</%s>' % (tag, en, tag, tag, id_, tag)


def cite(text, slug):
    """Escape text, then turn [n] into a superscript link to reference n."""
    return re.sub(r"\[(\d+)\]", lambda m: '<sup><a href="#al-ref-%s-%s" aria-label="reference %s">[%s]</a></sup>' % (slug, m.group(1), m.group(1), m.group(1)), e(text))


def year(d):
    return (d or "")[:4] if d and d[:1].isdigit() else d


def icon(kind, x, y, r=17):
    lab_en, lab_id, col, paths = KIND[kind]
    s = r / 12 * 0.75
    return ('<g><circle cx="%.1f" cy="%.1f" r="%d" fill="%s"/><g transform="translate(%.1f %.1f) scale(%.3f)" fill="none" stroke="#fff" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</g></g>') % (x, y, r, col, x - 12 * s, y - 12 * s, s, paths)


def path_svg(a):
    """The afterlife as a river: the decision sails from left to right past each milestone."""
    P = a["path"]
    n = len(P)
    W, H = 760, 170
    x0, x1 = 70, W - 60
    xs = [x0 + (x1 - x0) * i / max(1, n - 1) for i in range(n)] if n > 1 else [W / 2]
    wave = "M20 92 " + " ".join("Q %.0f %d %.0f 92" % (20 + 60 * k + 30, 80 if k % 2 else 104, 20 + 60 * (k + 1)) for k in range(int((W - 20) / 60)))
    out = ['<svg class="al-svg" viewBox="0 0 %d %d" role="img" aria-labelledby="al-svgt-%s"><title id="al-svgt-%s">%s</title>' % (W, H, e(a["id"]), e(a["id"]),
           e("What happened afterwards: " + "; ".join("%s %s" % (year(p["d"]), KIND[p["kind"]][0].lower()) for p in P))),
           '<rect width="%d" height="%d" rx="14" fill="%s"/>' % (W, H, CREAM),
           '<path d="%s" fill="none" stroke="#9CC3B2" stroke-width="10" stroke-linecap="round" opacity=".55"/>' % wave,
           # the little boat (the site's emblem) at the start
           '<g transform="translate(18 52)" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"><path d="M2 30h34l-6 8H8z" fill="%s"/>'
           '<path d="M19 4v26M19 6l12 20H19M19 9L9 26h10"/></g>' % (INK, INK)]
    for i, (p, x) in enumerate(zip(P, xs)):
        up = i % 2 == 0
        out.append(icon(p["kind"], x, 92))
        out.append('<circle cx="%.1f" cy="%d" r="9" fill="#fff" stroke="%s" stroke-width="1.5"/><text x="%.1f" y="%d" font-size="11" font-weight="700" '
                   'text-anchor="middle" fill="%s" font-family="Figtree,system-ui,sans-serif">%d</text>' % (x + 15, 76, INK, x + 15, 80, INK, i + 1))
        out.append('<text x="%.1f" y="%d" font-size="14" font-weight="600" text-anchor="middle" fill="%s" font-family="Figtree,system-ui,sans-serif">%s</text>'
                   % (x, 48 if up else 142, INK, e(year(p["d"]))))
    out.append("</svg>")
    return "".join(out)


def mini_web(a):
    """A small star: this decision in the middle, linked decisions around it."""
    K = a["kin"]
    W, H, cx, cy, R = 760, 330, 380, 165, 125
    out = ['<svg class="al-svg" viewBox="0 0 %d %d" role="group" aria-labelledby="al-webt-%s"><title id="al-webt-%s">%s</title>' % (W, H, e(a["id"]), e(a["id"]),
           e("Linked decisions: " + "; ".join(DEC[k["id"]]["name"] for k in K))),
           '<rect width="%d" height="%d" rx="14" fill="%s"/>' % (W, H, CREAM)]
    pts = []
    for i, k in enumerate(K):
        ang = -math.pi / 2 + 2 * math.pi * i / len(K)
        x, y = cx + R * 1.75 * math.cos(ang), cy + R * math.sin(ang)
        pts.append((x, y))
        _, _, col, dash = REL[k["rel"]]
        out.append('<line x1="%d" y1="%d" x2="%.0f" y2="%.0f" stroke="%s" stroke-width="2.5"%s/>' % (cx, cy, x, y, col, ' stroke-dasharray="%s"' % dash if dash else ""))
    me = DEC[a["id"]]
    out.append('<circle cx="%d" cy="%d" r="30" fill="%s"/>' % (cx, cy, RCOL.get(me["region"], INK)))
    out.append('<text x="%d" y="%d" font-size="13" font-weight="700" text-anchor="middle" fill="#fff" font-family="Figtree,system-ui,sans-serif">%s</text>' % (cx, cy + 5, e(me["country"])))
    for (x, y), k in zip(pts, K):
        d = DEC[k["id"]]
        name = d["name"] if len(d["name"]) <= 34 else d["name"][:32].rstrip() + "…"
        out.append('<a href="/court-decisions/d/%s/"><circle cx="%.0f" cy="%.0f" r="16" fill="%s" stroke="#fff" stroke-width="2"/>'
                   '<text x="%.0f" y="%.0f" font-size="10" font-weight="700" text-anchor="middle" fill="#fff" font-family="Figtree,system-ui,sans-serif">%s</text>'
                   '<text x="%.0f" y="%.0f" font-size="12" text-anchor="middle" fill="%s" font-family="Figtree,system-ui,sans-serif">%s (%s)</text></a>'
                   % (e(k["id"]), x, y, RCOL.get(d["region"], INK), x, y + 4, e(d["country"]), x, y + 32 if y >= cy else y - 22, INK, e(name), e(d["date"][:4])))
    out.append("</svg>")
    return "".join(out)


def legend(keys, table):
    return "".join('<span style="display:inline-flex;align-items:center;gap:6px;margin:0 14px 6px 0;font-size:.9rem">'
                   '<svg width="28" height="10" aria-hidden="true"><line x1="0" y1="5" x2="28" y2="5" stroke="%s" stroke-width="3"%s/></svg>%s</span>'
                   % (table[k][2], ' stroke-dasharray="%s"' % table[k][3] if table[k][3] else "", bi(e(table[k][0]), e(table[k][1]))) for k in keys)


def section(a):
    s = a["id"]
    star = lambda n: "★" * n + "☆" * (5 - n)
    rows = []
    rows.append('<section class="al" id="story" aria-labelledby="al-h">')
    rows.append('<h2 id="al-h">%s</h2>' % bi("The story behind it, and what came after", "Kisah di baliknya, dan apa yang terjadi sesudahnya"))
    rows.append('<p class="al-hook">%s</p>' % bi(e(a["hook_en"]), e(a["hook_id"])))
    rows.append('<p class="al-why"><b>%s</b> %s</p>' % (bi("Why it is in the collection:", "Mengapa ada dalam koleksi ini:"), bi(e(a["why_en"]), e(a["why_id"]))))
    rows.append('<div class="al-story al-en" lang="en">%s</div>' % "".join("<p>%s</p>" % cite(p, s) for p in a["story_en"]))
    rows.append('<div class="al-story al-id" lang="id">%s</div>' % "".join("<p>%s</p>" % cite(p, s) for p in a["story_id"]))
    rows.append("<h3>%s</h3>" % bi("Its afterlife", "Kelanjutannya"))
    rows.append(path_svg(a))
    li = []
    for i, p in enumerate(a["path"]):
        k = KIND[p["kind"]]
        link = ""
        if p.get("link") and (CD / "d" / p["link"] / "index.html").is_file():
            link = ' <a href="/court-decisions/d/%s/">%s</a>' % (e(p["link"]), bi("Read it", "Baca"))
        refs = "".join('<sup><a href="#al-ref-%s-%d">[%d]</a></sup>' % (s, r, r) for r in p["refs"])
        li.append('<li><span class="al-ic" style="background:%s" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" '
                  'stroke-linecap="round" stroke-linejoin="round">%s</svg></span><span><span class="al-d">%d. %s · <span class="al-kind">%s</span></span>%s%s%s</span></li>'
                  % (k[2], k[3], i + 1, e(p["d"]), bi(e(k[0]), e(k[1])), bi(e(p["en"]), e(p["id"])), refs, link))
    rows.append('<ol class="al-path">%s</ol>' % "".join(li))
    rows.append("<h3>%s</h3>" % bi("Where it sits in the wider debate", "Posisinya dalam perdebatan yang lebih luas"))
    rows.append("<p>%s</p>" % bi(e(a["debate_en"]), e(a["debate_id"])))
    rows.append(mini_web(a))
    rows.append("<p>%s</p>" % legend([r for r in REL if any(k["rel"] == r for k in a["kin"])], REL))
    kin = []
    for k in a["kin"]:
        d = DEC[k["id"]]
        kin.append('<li><a href="/court-decisions/d/%s/">%s</a> (%s, %s): %s · <a href="/court-decisions/#compare/%s,%s">%s</a></li>' % (
            e(k["id"]), e(d["name"]), e(d["country"]), e(d["date"][:4]), bi(e(REL[k["rel"]][0].lower()), e(REL[k["rel"]][1].lower())), e(s), e(k["id"]), bi("compare side by side", "bandingkan berdampingan")))
    rows.append('<ul class="al-kin">%s</ul>' % "".join(kin))
    rows.append('<p><a href="/court-decisions/web/">%s</a></p>' % bi("See it in the web of decisions", "Lihat dalam jaring putusan"))
    rows.append("<h3>%s</h3>" % bi("How important is it?", "Seberapa penting?"))
    rows.append('<p><span class="al-stars" aria-hidden="true">%s</span> %s</p>' % (star(a["stars"]), bi("<b>%d of 5</b>, IMR's rating" % a["stars"], "<b>%d dari 5</b>, penilaian IMR" % a["stars"])))
    rows.append('<ul class="al-tests">%s</ul>' % "".join('<li><span class="%s" aria-hidden="true">%s</span> %s<span class="sr-only">%s</span></li>' % (
        "y" if a["rate"][k] else "n", "✓" if a["rate"][k] else "–", bi(e(en), e(id_)), bi(": yes" if a["rate"][k] else ": no", ": ya" if a["rate"][k] else ": tidak")) for k, en, id_ in TESTS))
    rows.append('<p class="al-note">%s</p>' % bi("One point for each test met, at least one star. Rated with AI assistance and checked by IMR; you can give your own rating below, correct this entry or offer another reading.",
                                                 "Satu poin untuk setiap uji yang terpenuhi, paling sedikit satu bintang. Dinilai dengan bantuan AI dan diperiksa IMR; anda dapat memberi penilaian sendiri di bawah, mengoreksi entri ini, atau menawarkan cara membaca lain."))
    if a["trivia"]:
        rows.append('<div class="al-trivia"><h3 style="margin-top:4px">%s</h3>%s</div>' % (bi("Did you know?", "Tahukah anda?"),
                    "".join("<p>%s%s</p>" % (bi(cite(t["en"], s), cite(t["id"], s)), "") for t in a["trivia"])))
    if a.get("gaps"):
        rows.append('<div class="al-gap"><h3 style="margin-top:4px">%s</h3><p>%s</p><ul>%s</ul><p><a class="g-btn" href="#contribute" data-algap>%s</a></p></div>' % (
            bi("Can you help? What we still don't know", "Bisakah anda membantu? Yang belum kami ketahui"),
            bi("We searched official records, court sites, scholarship and the press, and could not find the answer to this:",
               "Kami sudah menelusuri catatan resmi, situs pengadilan, karya ilmiah, dan pers, tetapi belum menemukan jawaban untuk hal ini:"),
            "".join("<li>%s</li>" % bi(e(g["en"]), e(g["id"])) for g in a["gaps"]),
            bi("I know something about this", "Saya tahu sesuatu tentang ini")))
    if a.get("readings"):
        rows.append("<h3>%s</h3>" % bi("Other readings", "Cara membaca lain"))
        rows.append("".join('<blockquote class="al-why" style="border-left-color:#B8612A">%s<footer>— %s%s</footer></blockquote>' % (
            bi(cite(r["en"], s), cite(r.get("id") or r["en"], s)), e(r["by"]), (", " + e(r["affiliation"])) if r.get("affiliation") else "") for r in a["readings"]))
    rows.append("<h3>%s</h3>" % bi("References", "Rujukan"))
    rows.append('<ol class="al-refs">%s</ol>' % "".join('<li id="al-ref-%s-%d"><a href="%s" rel="noopener">%s</a> <span class="al-rk">(%s)</span></li>' % (
        s, i + 1, e(r["u"]), e(r["t"]), bi(*REFKIND[r["kind"]])) for i, r in enumerate(a["refs"])))
    rows.append('<p class="al-note">%s</p>' % bi("Last checked %s. Know more about what happened after this decision? Write to secretariat@theimr.org with a source." % e(a["checked"]),
                                                 "Terakhir diperiksa %s. Tahu lebih banyak tentang kelanjutan putusan ini? Tulis ke secretariat@theimr.org beserta sumbernya." % e(a["checked"])))
    if a.get("contributors"):
        rows.append("<h3>%s</h3>" % bi("Contributors", "Kontributor"))
        rows.append('<ul class="al-kin">%s</ul>' % "".join("<li><b>%s</b>%s · <i>%s</i>: %s (%s)</li>" % (
            e(c["name"]), (", " + e(c["affiliation"])) if c.get("affiliation") else "", bi(*HELP[c.get("kind", "gap")]),
            bi(e(c["what_en"]), e(c.get("what_id") or c["what_en"])), e(c["date"])) for c in a["contributors"]))
    rows.append(rating_form(s))
    rows.append("</section>")
    return "".join(rows)


def rating_form(s):
    """One form for three kinds of contribution: a rating, a correction, or another reading."""
    opts = "".join('<label><input type="radio" name="stars" value="%d"> %s</label>' % (n, "★" * n) for n in range(1, 6))
    kinds = [("rating", "Rate how important it is", "Menilai seberapa penting"),
             ("correction", "Correct something in this entry", "Mengoreksi sesuatu dalam entri ini"),
             ("reading", "Propose another reading of the decision", "Mengusulkan cara membaca lain atas putusan ini"),
             ("gap", "Fill a gap: tell us what happened", "Mengisi kekosongan: ceritakan apa yang terjadi")]
    kr = "".join('<label><input type="radio" name="contribution" value="%s"%s> %s</label>' % (v, " checked" if i == 0 else "", bi(e(en), e(id_))) for i, (v, en, id_) in enumerate(kinds))
    return ('<details class="al-form" id="contribute"><summary>%s</summary><form name="decision-rating" method="POST" action="/court-decisions/web/" data-netlify="true" netlify-honeypot="website">'
            '<input type="hidden" name="form-name" value="decision-rating"><input type="hidden" name="decision" value="%s"><input type="hidden" name="language" value="en">'
            '<p hidden><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></p>'
            '<fieldset><legend>%s</legend><div class="al-rate">%s</div></fieldset>'
            '<fieldset><legend>%s</legend><div class="al-rate">%s</div></fieldset>'
            '<label class="b" for="al-what-%s">%s</label><textarea id="al-what-%s" name="text" rows="5" required></textarea>'
            '<label class="b" for="al-src-%s">%s</label><textarea id="al-src-%s" name="sources" rows="2"></textarea>'
            '<label class="b" for="al-role-%s">%s</label><select id="al-role-%s" name="role"><option value="">—</option><option value="researcher">Researcher / Peneliti</option>'
            '<option value="student">Student / Mahasiswa</option><option value="lawyer">Lawyer or judge / Pengacara atau hakim</option><option value="ngo">NGO or union / LSM atau serikat</option>'
            '<option value="worker">Migrant worker or family / Pekerja migran atau keluarga</option><option value="other">Other / Lainnya</option></select>'
            '<label class="b" for="al-name-%s">%s</label><input type="text" id="al-name-%s" name="credit_name" autocomplete="name" style="display:block;width:100%%;max-width:520px;box-sizing:border-box;margin-top:4px;padding:8px 10px;font:inherit;border:1px solid #C8BCB1;border-radius:6px;background:#fff">'
            '<label class="b" for="al-aff-%s">%s</label><input type="text" id="al-aff-%s" name="credit_affiliation" autocomplete="organization" style="display:block;width:100%%;max-width:520px;box-sizing:border-box;margin-top:4px;padding:8px 10px;font:inherit;border:1px solid #C8BCB1;border-radius:6px;background:#fff">'
            '<label class="b" style="display:flex;gap:8px;font-weight:400"><input type="checkbox" name="credit_ok" value="yes"> <span>%s</span></label>'
            '<label class="b" for="al-mail-%s">%s</label><input type="email" id="al-mail-%s" name="email" autocomplete="email" style="display:block;width:100%%;max-width:520px;box-sizing:border-box;margin-top:4px;padding:8px 10px;font:inherit;border:1px solid #C8BCB1;border-radius:6px;background:#fff">'
            '<p class="al-note">%s</p><button type="submit">%s</button></form></details>') % (
        bi("Help with this entry: rate it, correct it, fill a gap or offer another reading", "Bantu entri ini: nilai, koreksi, isi kekosongan, atau tawarkan cara membaca lain"), e(s),
        bi("What would you like to do?", "Apa yang ingin anda lakukan?"), kr,
        bi("Your rating (for a rating; optional otherwise)", "Penilaian anda (untuk menilai; selain itu tidak wajib)"), opts,
        e(s), bi("Your rating reason, correction, or reading of the decision", "Alasan penilaian, koreksi, atau cara anda membaca putusan ini"), e(s),
        e(s), bi("Sources, with links if you have them", "Sumber, dengan tautan jika ada"), e(s),
        e(s), bi("Who are you? (optional)", "Siapa anda? (tidak wajib)"), e(s),
        e(s), bi("Your name, to credit you (optional)", "Nama anda, untuk dicantumkan (tidak wajib)"), e(s),
        e(s), bi("University, organisation or place (optional)", "Universitas, organisasi, atau tempat (tidak wajib)"), e(s),
        bi("Credit me by name on this page if IMR uses my contribution.", "Cantumkan nama saya di halaman ini jika IMR memakai masukan saya."),
        e(s), bi("Your email, only if you are happy for us to ask a follow-up question (never published)", "Email anda, hanya jika anda bersedia kami hubungi untuk pertanyaan lanjutan (tidak pernah dipublikasikan)"), e(s),
        bi("IMR reads every contribution. Corrections with a source are checked and made at the next monthly update. A well-argued alternative reading can be added to this page beside ours. If you tick the box, we credit you by name (and affiliation) under Contributors on this page; otherwise we publish nothing that identifies you. Please do not write details of your own legal case here.",
           "IMR membaca setiap masukan. Koreksi yang disertai sumber diperiksa dan dilakukan pada pembaruan bulanan berikutnya. Cara membaca alternatif yang beralasan kuat dapat ditambahkan di halaman ini berdampingan dengan tafsir kami. Jika anda mencentang kotak itu, kami mencantumkan nama anda (dan lembaga anda) di bagian Kontributor halaman ini; jika tidak, kami tidak memublikasikan apa pun yang mengenali anda. Mohon jangan menulis rincian perkara hukum anda sendiri di sini."),
        bi("Send", "Kirim"))


# 1. Decision pages
done = 0
for a in AL:
    page = CD / "d" / a["id"] / "index.html"
    if not page.is_file():
        print("  afterlife: no page for", a["id"])
        continue
    h = page.read_text(encoding="utf-8")
    if 'id="story"' in h:
        continue
    sec = section(a)
    for anchor in ["<h2>Sources</h2>", '<p><a href="/court-decisions/#d/']:
        if anchor in h:
            h = h.replace(anchor, sec + anchor, 1)
            break
    else:
        h = h.replace("</main>", sec + "</main>", 1)
    h = h.replace("</head>", CSS + "</head>", 1).replace("</body>", FORM_JS + "</body>", 1)
    # a pointer near the top so readers know the story is there
    h = re.sub(r"(<h1>.*?</h1>)", lambda m: m.group(1) + '<p><a href="#story">%s</a> <span class="al-stars" style="font-size:1.1rem" aria-hidden="true">%s</span></p>'
               % (bi("Read the story behind it, and what came after ↓", "Baca kisah di baliknya, dan apa yang terjadi sesudahnya ↓"), "★" * a["stars"] + "☆" * (5 - a["stars"])), h, count=1)
    page.write_text(h, encoding="utf-8")
    done += 1


# 1b. Every other decision page: what we do not know yet, related decisions, and the help form.
# (oto, 22 Dec 2026: "build all this for each decision".) The researched story comes later,
# batch by batch; until then the page says plainly what is missing and invites help.
linked_from = {}
for a in AL:
    for k in a["kin"]:
        linked_from.setdefault(k["id"], []).append((a["id"], k["rel"]))
by_issue = {}
for d in DEC.values():
    if d["status"] in ("S", "P"):
        for iss in filter(None, d["issues"].split(";")):
            by_issue.setdefault(iss, []).append(d)
for v in by_issue.values():
    v.sort(key=lambda d: (d["id"] not in storied_ids, -int((d["date"] or "0")[:4] or 0)))


def related(d):
    out, seen = [], {d["id"]}
    for i, rel in linked_from.get(d["id"], []):
        out.append((i, {"sequel": "sequel", "same": "same", "contrast": "contrast", "builds": "builds", "compare": "compare"}[rel])); seen.add(i)
    issues = [x for x in d["issues"].split(";") if x]
    for iss in issues:
        for o in by_issue.get(iss, []):
            if len(out) >= 3:
                break
            if o["id"] not in seen and o["country"] == d["country"]:
                out.append((o["id"], "same")); seen.add(o["id"])
    for iss in issues:
        for o in by_issue.get(iss, []):
            if len(out) >= 6:
                break
            if o["id"] not in seen and o["region"] != d["region"]:
                out.append((o["id"], "compare")); seen.add(o["id"])
    return out[:6]


LITE_CSS = """<style id="imr-al">html[lang="id"] .al-en{display:none}html:not([lang="id"]) .al-id{display:none}
.al{margin:40px 0 0;padding:24px 0 0;border-top:2px solid #172D24}.al h3{margin:22px 0 8px;font-size:1.1rem}.al-kin li{margin:0 0 6px}
.al-gap{border:2px dashed #B8612A;border-radius:10px;padding:12px 16px;margin:14px 0;background:#FFF8F0}.al-note{font-size:.9rem;color:#2E2A26}
.al-form{margin:18px 0 0;padding:14px 18px;border:1px solid rgba(120,110,100,.45);border-radius:10px;background:rgba(255,255,255,.45)}.al-form summary{cursor:pointer;font-weight:600}
.al-form fieldset{border:0;padding:0;margin:10px 0 0}.al-form .al-rate{display:flex;flex-wrap:wrap;gap:8px}.al-form .al-rate label{border:1px solid #C8BCB1;border-radius:999px;padding:4px 12px;cursor:pointer;background:#fff}
.al-form textarea,.al-form select{display:block;width:100%;max-width:520px;box-sizing:border-box;margin-top:4px;padding:8px 10px;font:inherit;border:1px solid #C8BCB1;border-radius:6px;background:#fff}
.al-form label.b{display:block;margin:12px 0 0;font-weight:500}.al-form button{margin-top:14px;font:600 15px 'Figtree',system-ui,sans-serif;padding:8px 18px;border-radius:999px;border:1px solid currentColor;background:transparent;color:inherit;cursor:pointer}</style>"""


def lite(d):
    cand = d["status"] == "C"
    q = []
    if cand:
        q.append(("Has anyone read this judgment? We have found it but not yet written it up.", "Apakah ada yang sudah membaca putusan ini? Kami sudah menemukannya, tetapi belum menuliskannya."))
    q.append(("What happened after it: was it carried out, appealed, overturned or ignored?", "Apa yang terjadi sesudahnya: apakah dijalankan, dibanding, dibatalkan, atau diabaikan?"))
    q.append(("Has another court followed it, or a book or article cited it?", "Apakah pengadilan lain mengikutinya, atau buku atau artikel mengutipnya?"))
    q.append(("Did a law, rule or practice change because of it?", "Apakah undang-undang, aturan, atau praktik berubah karenanya?"))
    q.append(("What happened to the people in the case?", "Apa yang terjadi pada orang-orang dalam perkara ini?"))
    rel = related(d)
    rows = ['<section class="al" id="story" aria-labelledby="al-h">',
            '<h2 id="al-h">%s</h2>' % bi("What came after, and how you can help", "Apa yang terjadi sesudahnya, dan bagaimana anda dapat membantu"),
            '<p>%s</p>' % bi("We are writing the story behind each decision and what came after it, most important decisions first. For this one, we do not know yet:",
                             "Kami sedang menulis kisah di balik setiap putusan dan apa yang terjadi sesudahnya, dimulai dari putusan yang paling penting. Untuk putusan ini, kami belum tahu:"),
            '<div class="al-gap"><ul>%s</ul><p><a class="g-btn" href="#contribute" data-algap>%s</a></p></div>' % (
                "".join("<li>%s</li>" % bi(e(en), e(id_)) for en, id_ in q), bi("I know something about this", "Saya tahu sesuatu tentang ini"))]
    if rel:
        rows.append("<h3>%s</h3>" % bi("Related decisions", "Putusan terkait"))
        rows.append('<ul class="al-kin">%s</ul>' % "".join('<li><a href="/court-decisions/d/%s/">%s</a> (%s, %s): %s · <a href="/court-decisions/#compare/%s,%s">%s</a></li>' % (
            e(i), e(DEC[i]["name"]), e(DEC[i]["country"]), e(DEC[i]["date"][:4]), bi(e(REL[r][0].lower()), e(REL[r][1].lower())), e(d["id"]), e(i),
            bi("compare side by side", "bandingkan berdampingan")) for i, r in rel))
        rows.append('<p class="al-note">%s <a href="/court-decisions/web/">%s</a></p>' % (
            bi("Chosen from the same topics in the same country, and in other regions.", "Dipilih dari topik yang sama di negara yang sama, dan di kawasan lain."),
            bi("See the web of decisions", "Lihat jaring putusan")))
    rows.append(rating_form(d["id"]))
    rows.append("</section>")
    return "".join(rows)


storied_ids = set(storied_ids)
n_lite = 0
for d in DEC.values():
    if d["id"] in storied_ids:
        continue
    page = CD / "d" / d["id"] / "index.html"
    if not page.is_file():
        continue
    h = page.read_text(encoding="utf-8")
    if 'id="story"' in h:
        continue
    sec = lite(d)
    for anchor in ["<h2>Sources</h2>", '<p><a href="/court-decisions/#d/']:
        if anchor in h:
            h = h.replace(anchor, sec + anchor, 1)
            break
    else:
        h = h.replace("</main>", sec + "</main>", 1)
    h = h.replace("</head>", LITE_CSS + "</head>", 1).replace("</body>", FORM_JS + "</body>", 1)
    page.write_text(h, encoding="utf-8")
    n_lite += 1
print("  afterlife: %d other decision pages with the help box, related decisions and form" % n_lite)


# 2. The web of decisions
# Short labels on the map; the full name is in the tooltip and the card.
SHORT = {"kr-mtu-2015": "Migrants' Trade Union", "in-migrants-2021": "Migrant Labourers (India)", "jp-nationality-2008": "Nationality Act art. 3",
         "kr-eps-2011": "Korea job-change limit", "mk-127-2023": "MK 127 (fishers)", "br-stf-adpf-509-2020": "Dirty list (ADPF 509)",
         "oc-18-2003": "Advisory Opinion OC-18", "do-tc-168-2013": "TC/0168/13", "tw-jy-708-2013": "J.Y. Interpretation 708",
         "brasil-verde-2016": "Hacienda Brasil Verde", "th-andy-hall-2016": "Andy Hall", "hk-erwiana-2015": "Erwiana",
         "pk-darshan-masih-1990": "Darshan Masih", "in-asiad-1982": "Asiad workers", "il-adam-2013": "Adam v. Knesset",
         "expelled-dominicans-2014": "Expelled Dominicans", "yean-bosico-2005": "Yean and Bosico", "za-larbi-odam-1997": "Larbi-Odam",
         "za-khosa-2004": "Khosa", "za-mahlangu-2020": "Mahlangu", "afct-anudo-2018": "Anudo", "jp-mclean-1978": "McLean",
         "hk-ga-2014": "GA (right to work)", "sg-parti-liyani-2020": "Parti Liyani", "hoffman-2002": "Hoffman Plastic",
         "kav-laoved-2006": "Kav LaOved", "velez-loor-2010": "Vélez Loor", "sameer-2014": "Sameer", "serrano-2009": "Serrano",
         "vallejos-2013": "Vallejos"}


def label(n):
    d = DEC[n]
    if n in SHORT:
        lab = SHORT[n]
    else:
        lab = d["name"].split(" v. ")[0] if " v. " in d["name"] else d["name"].split(" (")[0]
        lab = lab if len(lab) <= 24 else lab[:22].rstrip() + "…"
    return "%s (%s)" % (lab, d["date"][:4])


def layout(nodes, edges, seed=7):
    """Small force layout, pulled towards a home spot for each region so continents cluster."""
    order = ["latam", "americas", "intl", "europe", "africa", "mideast", "gulf", "asia", "pacific"]
    home = {r: (0.5 + 0.36 * math.cos(-math.pi + 2 * math.pi * i / len(order)), 0.5 + 0.36 * math.sin(-math.pi + 2 * math.pi * i / len(order))) for i, r in enumerate(order)}
    rnd = random.Random(seed)
    P = {n: [home.get(DEC[n]["region"], (0.5, 0.5))[0] + rnd.uniform(-.05, .05), home.get(DEC[n]["region"], (0.5, 0.5))[1] + rnd.uniform(-.05, .05)] for n in nodes}
    k = 0.35 / math.sqrt(len(nodes))
    for it in range(400):
        t = 0.05 * (1 - it / 400) + 0.002
        F = {n: [0.0, 0.0] for n in nodes}
        for i, a in enumerate(nodes):
            for b in nodes[i + 1:]:
                dx, dy = P[a][0] - P[b][0], P[a][1] - P[b][1]
                d = math.hypot(dx, dy) or 1e-3
                f = k * k / d
                F[a][0] += dx / d * f; F[a][1] += dy / d * f; F[b][0] -= dx / d * f; F[b][1] -= dy / d * f
        for a, b in edges:
            dx, dy = P[a][0] - P[b][0], P[a][1] - P[b][1]
            d = math.hypot(dx, dy) or 1e-3
            f = d * d / k * 0.5
            F[a][0] -= dx / d * f; F[a][1] -= dy / d * f; F[b][0] += dx / d * f; F[b][1] += dy / d * f
        for n in nodes:
            hx, hy = home.get(DEC[n]["region"], (0.5, 0.5))
            F[n][0] += (hx - P[n][0]) * 0.8; F[n][1] += (hy - P[n][1]) * 0.8
            d = math.hypot(*F[n]) or 1e-3
            P[n][0] += F[n][0] / d * min(d, t)
            P[n][1] += F[n][1] / d * min(d, t)
    # fit the drawing into the frame, then push apart dots that still overlap
    xs, ys = [P[n][0] for n in nodes], [P[n][1] for n in nodes]
    for n in nodes:
        P[n][0] = .07 + .86 * (P[n][0] - min(xs)) / ((max(xs) - min(xs)) or 1)
        P[n][1] = .06 + .86 * (P[n][1] - min(ys)) / ((max(ys) - min(ys)) or 1)
    W_, H_ = WEB_W, WEB_H
    rad = lambda n: (10 + 4 * storied[n]["stars"]) if n in storied else 9

    def box(n):
        """Half-width, top and bottom of a dot plus its label, in pixels around the dot's centre."""
        r = rad(n)
        if n not in storied:
            return r + 6, r + 6, r + 6
        return max(r, 3.9 * len(label(n)) + 4) + 8, r + 6, r + 26
    for _ in range(600):
        moved = False
        for i, a in enumerate(nodes):
            ba = box(a)
            for b in nodes[i + 1:]:
                bb = box(b)
                dx, dy = (P[a][0] - P[b][0]) * W_, (P[a][1] - P[b][1]) * H_
                ox = ba[0] + bb[0] - abs(dx)
                oy = (ba[2] + bb[1] + dy) if dy <= 0 else (bb[2] + ba[1] - dy)
                if ox > 0 and oy > 0:
                    # separate along the axis that needs the smaller move
                    if ox * H_ / W_ < oy:
                        m = (ox / 2 + 1) / W_ * (1 if dx >= 0 else -1)
                        P[a][0] += m; P[b][0] -= m
                    else:
                        m = (oy / 2 + 1) / H_ * (1 if dy >= 0 else -1)
                        P[a][1] += m; P[b][1] -= m
                    moved = True
        for n in nodes:
            hw, top, bot = box(n)
            P[n][0] = min(1 - hw / W_, max(hw / W_, P[n][0]))
            P[n][1] = min(1 - bot / H_, max(top / H_, P[n][1]))
        if not moved:
            break
    return P


storied = {a["id"]: a for a in AL}
nodes, edges = list(storied), []
WEB_W = 1200
for a in AL:
    for k in a["kin"]:
        if k["id"] not in nodes:
            nodes.append(k["id"])
        edges.append((a["id"], k["id"], k["rel"]))
    for p in a["path"]:
        if p.get("link") and p["link"] in DEC and p["link"] not in [k["id"] for k in a["kin"]]:
            if p["link"] not in nodes:
                nodes.append(p["link"])
            edges.append((a["id"], p["link"], "sequel"))
WEB_H = max(820, 15 * len(nodes))
P = layout(nodes, [(x, y) for x, y, _ in edges])
W, H = WEB_W, WEB_H
svg = ['<svg class="al-svg" id="al-web" viewBox="0 0 %d %d" role="group" aria-labelledby="al-web-t"><title id="al-web-t">%s</title><rect width="%d" height="%d" rx="16" fill="%s"/>'
       % (W, H, "Web of decisions: %d decisions and the links between them, grouped by region" % len(nodes), W, H, CREAM)]
for x, y, r in edges:
    _, _, col, dash = REL[r]
    svg.append('<line class="wl" data-a="%s" data-b="%s" data-rel="%s" x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="%s" stroke-width="2" opacity=".75"%s/>' % (
        e(x), e(y), r, P[x][0] * W, P[x][1] * H, P[y][0] * W, P[y][1] * H, col, ' stroke-dasharray="%s"' % dash if dash else ""))
for n in nodes:
    d = DEC[n]
    x, y = P[n][0] * W, P[n][1] * H
    st = storied.get(n)
    r = 10 + 4 * st["stars"] if st else 9
    svg.append('<g class="wn" data-id="%s" data-region="%s"><a href="/court-decisions/d/%s/%s"><title>%s (%s, %s)</title><circle cx="%.0f" cy="%.0f" r="%d" fill="%s" stroke="%s" stroke-width="%d"/>' % (
        e(n), e(d["region"]), e(n), "#story" if st else "", e(d["name"]), e(d["country"]), e(d["date"][:4]), x, y, r, RCOL.get(d["region"], INK), "#fff" if not st else INK, 2 if not st else 3))
    if st:
        svg.append('<text x="%.0f" y="%.0f" font-size="13" font-weight="700" text-anchor="middle" fill="%s" font-family="Figtree,system-ui,sans-serif" '
                   'paint-order="stroke" stroke="%s" stroke-width="4">%s</text>' % (x, y + r + 16, INK, CREAM, e(label(n))))
    svg.append("</a></g>")
svg.append("</svg>")
# Data and script for the interactive web: tap or hover a decision to light up its links
# and read its card; filter by region or kind of link; search by name or country.
WD = {"n": {}, "rel": {k: [v[0], v[1]] for k, v in REL.items()}}
for n in nodes:
    d = DEC[n]
    st = storied.get(n)
    WD["n"][n] = {"name": d["name"], "cc": d["country"], "y": d["date"][:4], "court": d["court"], "o": d["outcome"],
                  "s": st["stars"] if st else 0, "en": st["hook_en"] if st else d.get("plain_en", "")[:220], "id": st["hook_id"] if st else d.get("plain_id", "")[:220],
                  "w": [st["why_en"], st["why_id"]] if st else None,
                  "p": [[p["d"], p["kind"], p["en"], p["id"]] for p in st["path"]] if st else [[d["date"], "decision", d.get("holding", "")[:200], d.get("holding", "")[:200]]]}
WD["out"] = {"won": ["Decided for the migrant side", "Diputus untuk pihak migran"], "lost": ["Decided against the migrant side", "Diputus melawan pihak migran"],
             "partly": ["Partly for the migrant side", "Sebagian untuk pihak migran"], "mixed": ["Mixed result", "Hasil campuran"], "unknown": ["Outcome to be confirmed", "Hasil belum dipastikan"]}
WD["kind"] = {k: [v[0], v[1], v[2]] for k, v in KIND.items()}
WEB_JS = """<script>(function(){var W=%s;var svg=document.getElementById('al-web');if(!svg)return;var card=document.getElementById('al-card');
var ID=function(){return document.documentElement.lang==='id'};var esc=function(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
var L=[].slice.call(svg.querySelectorAll('.wl')),N=[].slice.call(svg.querySelectorAll('.wn'));var off={},offRel={},cur=null;
function vis(){var q=(document.getElementById('al-q').value||'').toLowerCase();N.forEach(function(g){var d=W.n[g.dataset.id];var m=!off[g.dataset.region]&&(!q||(d.name+' '+d.cc+' '+d.y).toLowerCase().indexOf(q)>=0);g.style.display=m?'':'none';g.dataset.v=m?1:0});
L.forEach(function(l){var a=svg.querySelector('.wn[data-id="'+l.dataset.a+'"]'),b=svg.querySelector('.wn[data-id="'+l.dataset.b+'"]');l.style.display=(offRel[l.dataset.rel]||a.dataset.v==0&&b.dataset.v==0||off[a.dataset.region]||off[b.dataset.region])?'none':''});}
function focus(id){cur=id;var nb={};nb[id]=1;L.forEach(function(l){var on=l.dataset.a===id||l.dataset.b===id;if(on){nb[l.dataset.a]=1;nb[l.dataset.b]=1}l.style.opacity=id?(on?1:.08):.75;l.style.strokeWidth=on?4:2});
N.forEach(function(g){g.style.opacity=!id||nb[g.dataset.id]?1:.18});if(!id){card.hidden=true;return}
var d=W.n[id],links=L.filter(function(l){return l.dataset.a===id||l.dataset.b===id}).map(function(l){var o=l.dataset.a===id?l.dataset.b:l.dataset.a,r=W.rel[l.dataset.rel];return '<li><a href="/court-decisions/d/'+o+'/" data-go="'+o+'">'+esc(W.n[o].name)+'</a> ('+esc(W.n[o].cc)+', '+esc(W.n[o].y)+'): '+esc(ID()?r[1]:r[0]).toLowerCase()+'</li>'}).join('');
card.innerHTML='<button type="button" class="al-x" aria-label="'+(ID()?'Tutup':'Close')+'">×</button><p style="margin:0" class="al-note">'+esc(d.court)+' · '+esc(d.y)+'</p><h3 style="margin:4px 0 6px">'+esc(d.name)+'</h3>'+(d.s?'<p class="al-stars" style="font-size:1.1rem;margin:0">'+'★★★★★'.slice(0,d.s)+'☆☆☆☆☆'.slice(0,5-d.s)+'</p>':'')+'<p>'+esc(ID()?d.id:d.en)+'</p>'+(links?'<p style="margin:8px 0 4px"><b>'+(ID()?'Terkait dengan':'Linked to')+'</b></p><ul class="al-kin">'+links+'</ul>':'')+'<p style="display:flex;gap:8px;flex-wrap:wrap"><a class="g-btn" href="/court-decisions/d/'+id+'/'+(d.s?'#story':'')+'">'+(d.s?(ID()?'Baca kisahnya':'Read the story'):(ID()?'Buka putusan':'Open the decision'))+' →</a><button type="button" class="g-btn" data-cmp="'+id+'">'+(pick.indexOf(id)>=0?(ID()?'✓ Dibandingkan':'✓ In comparison'):(ID()?'+ Bandingkan':'+ Compare'))+'</button></p>';card.hidden=false;}
var pick=[];function tray(){var t=document.getElementById('al-cmp');if(!pick.length){t.hidden=true;return}t.hidden=false;var c=pick.map(function(k){return W.n[k]});
var row=function(lab,f){return '<tr><th scope="row">'+lab+'</th>'+c.map(function(d){return '<td>'+f(d)+'</td>'}).join('')+'</tr>'};
var en=!ID();t.innerHTML='<h2 style="margin-top:0">'+(en?'Compare side by side':'Bandingkan berdampingan')+'</h2>'+(pick.length<2?'<p class="al-note">'+(en?'Pick one or two more decisions on the map with “+ Compare”.':'Pilih satu atau dua putusan lagi di peta dengan “+ Bandingkan”.')+'</p>':'')+
'<div class="g-scroll"><table class="al-ct"><thead><tr><th></th>'+c.map(function(d,i){return '<th scope="col">'+esc(d.name)+' <button type="button" class="al-x2" data-rm="'+pick[i]+'" aria-label="'+(en?'Remove':'Hapus')+'">×</button></th>'}).join('')+'</tr></thead><tbody>'+
row(en?'Court and year':'Pengadilan dan tahun',function(d){return esc(d.court)+', '+esc(d.y)})+row(en?'Country or system':'Negara atau sistem',function(d){return esc(d.cc)})+
row(en?'Outcome':'Hasil',function(d){var o=W.out[d.o]||W.out.unknown;return esc(en?o[0]:o[1])})+row(en?'IMR rating':'Penilaian IMR',function(d){return d.s?'<span class="al-stars" style="font-size:1rem">'+'★★★★★'.slice(0,d.s)+'☆☆☆☆☆'.slice(0,5-d.s)+'</span>':(en?'No story yet':'Belum ada kisah')})+
row(en?'In one line':'Dalam satu kalimat',function(d){return esc(en?d.en:d.id)})+row(en?'Why it matters':'Mengapa penting',function(d){return d.w?esc(en?d.w[0]:d.w[1]):'–'})+
row(en?'What came after':'Apa yang terjadi sesudahnya',function(d){return '<ol style="margin:0;padding-left:18px">'+d.p.map(function(p){var k=W.kind[p[1]];return '<li><b style="color:'+k[2]+'">'+esc(String(p[0]).slice(0,4))+' · '+esc(en?k[0]:k[1])+'</b>: '+esc(en?p[2]:p[3])+'</li>'}).join('')+'</ol>'})+
'</tbody></table></div><p style="display:flex;gap:8px;flex-wrap:wrap"><a class="g-btn" href="/court-decisions/#compare/'+pick.join(',')+'">'+(en?'Open the full comparison in the collection (arguments, coded variables) →':'Buka perbandingan lengkap di koleksi (argumen, variabel kode) →')+'</a><button type="button" class="g-btn" data-clear>'+(en?'Clear':'Kosongkan')+'</button></p>';}
document.addEventListener('click',function(ev){var b=ev.target.closest('[data-cmp],[data-rm],[data-clear]');if(!b)return;if(b.dataset.cmp){var k=b.dataset.cmp;if(pick.indexOf(k)<0)pick=pick.concat([k]).slice(-3);focus(k);tray();if(pick.length>1)document.getElementById('al-cmp').scrollIntoView({behavior:'smooth',block:'start'})}else if(b.dataset.rm){pick=pick.filter(function(x){return x!==b.dataset.rm});tray()}else{pick=[];tray()}});
N.forEach(function(g){g.addEventListener('click',function(ev){if(cur!==g.dataset.id){ev.preventDefault();focus(g.dataset.id)}});g.addEventListener('mouseenter',function(){if(!cur)L.forEach(function(l){var on=l.dataset.a===g.dataset.id||l.dataset.b===g.dataset.id;l.style.opacity=on?1:.25})});
g.addEventListener('mouseleave',function(){if(!cur)L.forEach(function(l){l.style.opacity=.75})});g.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();focus(g.dataset.id)}})});
card.addEventListener('click',function(ev){if(ev.target.closest('.al-x')){focus(null);return}var a=ev.target.closest('[data-go]');if(a&&W.n[a.dataset.go]&&ev.target.closest('#al-card')){ev.preventDefault();focus(a.dataset.go)}});
svg.addEventListener('click',function(ev){if(ev.target.tagName==='rect')focus(null)});
document.querySelectorAll('[data-fr]').forEach(function(b){b.addEventListener('click',function(){var r=b.dataset.fr;off[r]=!off[r];b.setAttribute('aria-pressed',String(!off[r]));vis()})});
document.querySelectorAll('[data-fl]').forEach(function(b){b.addEventListener('click',function(){var r=b.dataset.fl;offRel[r]=!offRel[r];b.setAttribute('aria-pressed',String(!offRel[r]));vis()})});
document.getElementById('al-q').addEventListener('input',function(){vis();var q=this.value.toLowerCase();if(q.length>2){var hit=Object.keys(W.n).filter(function(k){return (W.n[k].name+' '+W.n[k].cc).toLowerCase().indexOf(q)>=0});if(hit.length===1)focus(hit[0])}});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape')focus(null)});})();</script>""" % json.dumps(WD, ensure_ascii=False).replace("</", "<\\/")
WEB_CSS = """<style>.al-tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}.al-chip{font:500 14px 'Figtree',system-ui,sans-serif;padding:5px 12px;border-radius:999px;border:1px solid #C8BCB1;background:#fff;cursor:pointer;display:inline-flex;gap:6px;align-items:center}
.al-chip[aria-pressed=false]{opacity:.45;text-decoration:line-through}#al-q{font:inherit;padding:7px 12px;border:1px solid #C8BCB1;border-radius:999px;width:min(360px,100%)}
.al-webwrap{position:relative}#al-card{position:absolute;right:12px;top:12px;width:min(340px,92%);max-height:92%;overflow:auto;background:#fff;border:1px solid #C8BCB1;border-radius:12px;padding:14px 16px;box-shadow:0 6px 24px rgba(0,0,0,.12)}
#al-card .al-x{position:absolute;right:8px;top:4px;border:0;background:none;font-size:24px;cursor:pointer}.wn{cursor:pointer;transition:opacity .2s}.wl{transition:opacity .2s}
.al-ct{border-collapse:collapse;width:100%;min-width:640px;font-size:.95rem}.al-ct th,.al-ct td{border:1px solid #D9CFC3;padding:8px 10px;vertical-align:top;text-align:left;background:#fff}.al-ct thead th{background:#F3ECDD}.al-ct tbody th{background:#FBF7EF;width:150px}.al-x2{border:0;background:none;font-size:18px;cursor:pointer}
@media (max-width:700px){#al-card{position:relative;right:auto;top:auto;width:auto;margin-top:8px;box-shadow:none}.al-mapscroll{overflow-x:auto}.al-mapscroll svg{min-width:720px}}</style>"""
regions = sorted({DEC[n]["region"] for n in nodes}, key=lambda r: REGION_EN.get(r, r))
rleg = "".join('<span style="display:inline-flex;align-items:center;gap:6px;margin:0 14px 6px 0;font-size:.9rem"><svg width="14" height="14" aria-hidden="true"><circle cx="7" cy="7" r="6" fill="%s"/></svg>%s</span>'
               % (RCOL.get(r, INK), bi(e(REGION_EN.get(r, r)), e(REGION_ID.get(r, r)))) for r in regions)
cards = []
for a in sorted(AL, key=lambda a: (-a["stars"], DEC[a["id"]]["date"])):
    d = DEC[a["id"]]
    cards.append('<li><a href="/court-decisions/d/%s/#story"><b>%s</b></a> (%s, %s) <span class="al-stars" style="font-size:1rem" aria-label="%d of 5">%s</span><br>%s</li>' % (
        e(a["id"]), e(d["name"]), e(d["country"]), e(d["date"][:4]), a["stars"], "★" * a["stars"] + "☆" * (5 - a["stars"]), bi(e(a["hook_en"]), e(a["hook_id"]))))
helpers = [(c, a["id"]) for a in AL for c in a.get("contributors", [])]
gaps = [(a, g) for a in AL for g in a.get("gaps", [])]
extra = '<h2>%s</h2><p>%s</p><ul class="al-kin">%s</ul>' % (
    bi("Open questions: help us fill the gaps", "Pertanyaan terbuka: bantu kami mengisi kekosongan"),
    bi("We looked first, in official records, court sites, scholarship and the press. These are the answers we could not find. If you know, or know where to look, tell us on the decision's page; with your permission we credit you by name.",
       "Kami sudah menelusuri lebih dahulu, di catatan resmi, situs pengadilan, karya ilmiah, dan pers. Inilah jawaban yang belum kami temukan. Jika anda tahu, atau tahu di mana mencarinya, beri tahu kami di halaman putusan itu; dengan izin anda, nama anda kami cantumkan."),
    "".join('<li><a href="/court-decisions/d/%s/#contribute">%s</a>: %s</li>' % (e(a["id"]), e(DEC[a["id"]]["name"]), bi(e(g["en"]), e(g["id"]))) for a, g in gaps))
extra += '<h2>%s</h2>%s' % (bi("Readers who helped", "Pembaca yang membantu"),
    '<ul class="al-kin">%s</ul>' % "".join("<li><b>%s</b>%s · <i>%s</i> · <a href=\"/court-decisions/d/%s/#story\">%s</a></li>" % (
        e(c["name"]), (", " + e(c["affiliation"])) if c.get("affiliation") else "", bi(*HELP[c.get("kind", "gap")]), e(i), e(DEC[i]["name"])) for c, i in helpers)
    if helpers else "<p>%s</p>" % bi("No one yet. Be the first: rate a decision, correct an entry, fill a gap or offer another reading, and we will credit you here and on the decision's page.",
                                    "Belum ada. Jadilah yang pertama: nilai sebuah putusan, koreksi entri, isi kekosongan, atau tawarkan cara membaca lain, dan nama anda kami cantumkan di sini dan di halaman putusan itu."))
shell = (CD / "d" / "index.html").read_text(encoding="utf-8")
head, rest = shell.split("<main", 1)
foot = rest[rest.index("</main>") + 7:]
head = re.sub(r"<title>.*?</title>", "<title>Web of decisions · Migration Jurisprudence from the South · Institute for Migrant Rights</title>", head, count=1, flags=re.S)
head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s/court-decisions/web/">' % BASE, head)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="A map of landmark court decisions on migrant workers and how they link across countries: what followed, what contradicted, what was built on them. Each one told as a story, with references.">', head)
head = head.replace("</head>", CSS + WEB_CSS + "</head>", 1)
foot = foot.replace("</body>", WEB_JS + "</body>", 1)
main = ('<main style="padding:48px 0 72px" id="court-decisions-web"><div style="max-width:1120px;margin:0 auto;padding:0 24px">'
        '<p class="g-note"><a href="/court-decisions/">Migration Jurisprudence from the South</a> ›</p>'
        '<h1>%s</h1><p class="al-hook">%s</p><p>%s</p>%s<p class="al-note">%s</p>'
        '<h2>%s</h2><ol class="al-kin">%s</ol><p class="al-note">%s</p>%s</div></main>') % (
    bi("Web of decisions", "Jaring putusan"),
    bi("No court decides alone. Each ruling answers an older one, is answered by a newer one, or meets its twin in another country.",
       "Tidak ada pengadilan yang memutus sendirian. Setiap putusan menjawab putusan yang lebih tua, dijawab oleh putusan yang lebih baru, atau bertemu kembarannya di negara lain."),
    bi("Each dot is a decision; big dots with a name have a full story, and their size shows IMR's importance rating. Lines show how decisions are linked. Decisions from the same region sit close together, so you can see where a ruling from Manila stands against one from Pretoria, San José or Tokyo.",
       "Setiap titik adalah satu putusan; titik besar bernama memiliki kisah lengkap, dan ukurannya menunjukkan penilaian kepentingan dari IMR. Garis menunjukkan kaitan antarputusan. Putusan dari kawasan yang sama berdekatan, sehingga anda dapat melihat posisi putusan dari Manila dibandingkan putusan dari Pretoria, San José, atau Tokyo."),
    ('<div class="al-tools"><input id="al-q" type="search" placeholder="Search / Cari: Serrano, Japan, 2013…" aria-label="Search">'
     '</div><div class="al-tools">%s</div><div class="al-tools">%s</div><div class="al-webwrap"><div class="al-mapscroll">%s</div><div id="al-card" hidden aria-live="polite"></div></div><section id="al-cmp" hidden aria-live="polite" style="margin-top:24px"></section>') % (
        "".join('<button type="button" class="al-chip" data-fr="%s" aria-pressed="true"><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="6" fill="%s"/></svg>%s</button>'
                % (r, RCOL.get(r, INK), bi(e(REGION_EN.get(r, r)), e(REGION_ID.get(r, r)))) for r in regions),
        "".join('<button type="button" class="al-chip" data-fl="%s" aria-pressed="true"><svg width="24" height="8" aria-hidden="true"><line x1="0" y1="4" x2="24" y2="4" stroke="%s" stroke-width="3"%s/></svg>%s</button>'
                % (k, v[2], ' stroke-dasharray="%s"' % v[3] if v[3] else "", bi(e(v[0]), e(v[1]))) for k, v in REL.items()),
        "".join(svg)),
    bi("Tap or hover a dot to light up its links and read its card. Tap a region or a kind of link to hide or show it. Use “+ Compare” on up to three decisions to set them side by side.",
       "Ketuk atau arahkan kursor ke sebuah titik untuk menyorot kaitannya dan membaca kartunya. Ketuk kawasan atau jenis kaitan untuk menyembunyikan atau menampilkannya. Gunakan “+ Bandingkan” pada sampai tiga putusan untuk menyandingkannya."),
    bi("Decisions with a story", "Putusan dengan kisah"), "".join(cards),
    bi("We add stories in batches, starting with the most important decisions. Stars: one point each for reach, force, afterlife, place in the debate and public attention.",
       "Kami menambahkan kisah secara bertahap, dimulai dari putusan yang paling penting. Bintang: satu poin masing-masing untuk jangkauan, kekuatan, kelanjutan, tempat dalam perdebatan, dan perhatian publik."), extra)
(CD / "web").mkdir(exist_ok=True)
(CD / "web" / "index.html").write_text(head + main + foot, encoding="utf-8")
sm = SITE / "sitemap.xml"
if sm.is_file():
    x = sm.read_text(encoding="utf-8")
    u = "%s/court-decisions/web/" % BASE
    if "<loc>%s</loc>" % u not in x:
        sm.write_text(x.replace("</urlset>", "  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n</urlset>" % (u, AL[0]["checked"])), encoding="utf-8")

# 3. Pointer for the collection's detail panel
idx = {a["id"]: {"s": a["stars"], "en": a["hook_en"], "id": a["hook_id"]} for a in AL}
(CD / "al-index.js").write_text("window.CD_AL=%s;\n" % json.dumps(idx, ensure_ascii=False), encoding="utf-8")
ci = CD / "index.html"
if ci.is_file():
    t = ci.read_text(encoding="utf-8")
    if "al-index.js" not in t:
        t = t.replace('<script src="cd.js"', '<script src="al-index.js" defer></script>\n<script src="cd.js"', 1)
        ci.write_text(t, encoding="utf-8")
print("  afterlife: %d decision pages with a story; web of decisions with %d decisions and %d links" % (done, len(nodes), len(edges)))
