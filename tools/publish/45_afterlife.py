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
    "issue": ("Shares an issue (from IMR's coding)", "Berbagi isu (dari pengodean IMR)", "#A99C8F", "1 3"),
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
    rows.append('<p><a href="/court-decisions/web/#%s">%s</a></p>' % (e(s), bi("See it in the web of decisions", "Lihat dalam jaring putusan")))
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
        rows.append('<p class="al-note">%s</p>' % bi("Chosen from the same topics in the same country, and in other regions.", "Dipilih dari topik yang sama di negara yang sama, dan di kawasan lain."))
    rows.append('<p><a href="/court-decisions/web/#%s">%s</a></p>' % (e(d["id"]), bi("See where it sits in the web of decisions", "Lihat posisinya dalam jaring putusan")))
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


storied = {a["id"]: a for a in AL}
nodes, edges = list(storied), []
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
# Every decision with a written summary (status S or P) joins the web, linked to the decisions it
# shares the most issues with: the closest one anywhere and the closest one in another region.
# Then any island left is joined to the main web through its closest pair, so nothing stands alone.
def _set(v):
    return {x.strip() for x in (v or "").split(";") if x.strip()}


STD = {}
_std = DATA / "international-standards" / "decisions.csv"
if _std.exists():
    for r in csv.DictReader(open(_std, encoding="utf-8")):
        STD[r["id"]] = _set(r.get("ilo")) | _set(r.get("icrmw"))
pool = [i for i, d in DEC.items() if d["status"] in ("S", "P")]
for n in pool:
    if n not in nodes:
        nodes.append(n)
pool = [n for n in nodes if n in DEC]
ISS = {n: _set(DEC[n]["issues"]) for n in pool}
linked = {frozenset((x, y)) for x, y, _ in edges}
ISSUE_OF = {}


def score(a, b):
    sh = ISS[a] & ISS[b]
    return (len(sh) * 3 + min(2, len(STD.get(a, set()) & STD.get(b, set()))), -abs(int(DEC[a]["date"][:4] or 0) - int(DEC[b]["date"][:4] or 0))), sh


def add_issue_edge(a, b):
    key = frozenset((a, b))
    if key in linked:
        return
    linked.add(key)
    edges.append((a, b, "issue"))
    ISSUE_OF[key] = sorted(ISS[a] & ISS[b])


for a in pool:
    if a in storied:
        continue
    best = sorted(((score(a, b), b) for b in pool if b != a and ISS[a] & ISS[b]), key=lambda t: t[0][0], reverse=True)
    picks = best[:1] + [t for t in best if DEC[t[1]]["region"] != DEC[a]["region"]][:1]
    for _, b in picks:
        add_issue_edge(a, b)
# join islands
parent = {n: n for n in nodes}


def root(n):
    while parent[n] != n:
        parent[n] = parent[parent[n]]
        n = parent[n]
    return n


for x, y, _ in edges:
    parent[root(x)] = root(y)
while True:
    comps = {}
    for n in nodes:
        comps.setdefault(root(n), []).append(n)
    if len(comps) < 2:
        break
    main = max(comps.values(), key=len)
    small = min(comps.values(), key=len)
    cand = [(score(a, b), a, b) for a in small for b in main if a in ISS and b in ISS]
    if not cand:
        cand = [(((0, 0), set()), small[0], main[0])]
    _, a, b = max(cand, key=lambda t: t[0][0])
    add_issue_edge(a, b)
    parent[root(a)] = root(b)
# The whole collection goes on the map: every decision is a dot, and every dot is linked (web_full.py).
from web_full import build as build_web  # noqa: E402

order, XY, WEDGES, GLAB = build_web(DEC, set(storied), edges)
nodes = order
edges = [(a, b, r) for a, b, r, _ in WEDGES]
RKEYS = [r for r in ["asia", "pacific", "gulf", "mideast", "africa", "intl", "europe", "americas", "latam"] if any(DEC[n]["region"] == r for n in nodes)]
RKEYS += sorted({DEC[n]["region"] or "intl" for n in nodes} - set(RKEYS))
COURTS = sorted({DEC[n]["court"] for n in nodes})
CI = {c: i for i, c in enumerate(COURTS)}
NI = {n: i for i, n in enumerate(nodes)}
RELK = list(REL)
WD = {"rg": [[r, REGION_EN.get(r, r), REGION_ID.get(r, r), RCOL.get(r, INK)] for r in RKEYS], "ct": COURTS,
      "rel": [[k, v[0], v[1], v[2], v[3]] for k, v in REL.items()],
      "out": {"won": ["Decided for the migrant side", "Diputus untuk pihak migran"], "lost": ["Decided against the migrant side", "Diputus melawan pihak migran"],
              "partly": ["Partly for the migrant side", "Sebagian untuk pihak migran"], "mixed": ["Mixed result", "Hasil campuran"],
              "unknown": ["Outcome to be confirmed", "Hasil belum dipastikan"]},
      "kind": {k: [v[0], v[1], v[2]] for k, v in KIND.items()},
      "n": [], "e": [], "st": {}, "g": [], "rl": []}
for n in nodes:
    d = DEC[n]
    st = storied.get(n)
    tier = 0 if st else 1 if d["status"] in ("S", "P") else 2
    WD["n"].append([n, d["name"][:140], d["country"], d["date"][:4], RKEYS.index(d["region"] or "intl"), CI[d["court"]], d["outcome"] or "unknown",
                    round(XY[n][0], 1), round(XY[n][1], 1), st["stars"] if st else 0, tier, d["issues"], label(n) if st else ""])
    if st:
        WD["st"][NI[n]] = [st["hook_en"], st["hook_id"], st["why_en"], st["why_id"], [[p["d"], p["kind"], p["en"], p["id"]] for p in st["path"]]]
for a, b, r in edges:
    WD["e"].append([NI[a], NI[b], RELK.index(r)])
for x, y, r, iss, cnt, rad_ in GLAB:
    WD["g"].append([round(x, 1), round(y, 1), RKEYS.index(r), iss, cnt, round(rad_, 1)])
for ri, r in enumerate(RKEYS):
    pts = [XY[n] for n in nodes if (DEC[n]["region"] or "intl") == r]
    WD["rl"].append([round((min(p[0] for p in pts) + max(p[0] for p in pts)) / 2, 1), round(min(p[1] for p in pts) - 6, 1), ri, len(pts)])
(CD / "web-data.json").write_text(json.dumps(WD, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

WEB_JS = """<script>(function(){var cv=document.getElementById('al-cv');if(!cv||!window.fetch)return;var cx=cv.getContext('2d'),card=document.getElementById('al-card'),tip=document.getElementById('al-tip'),box=cv.parentNode;
var ID=function(){return document.documentElement.lang==='id'},esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
var D,N,E,SO=[],adj,idx={},grid={},CELL=12,offR={},offL={},cur=-1,hits=null,pick=[],V={s:1,x:0,y:0},S0=1,dpr=Math.min(2,window.devicePixelRatio||1),Wd=0,Hd=0,raf=0,COL=0,OC={won:'#1E6B4A',lost:'#B8612A',advisory:'#2F6E8E'};
function T(a,b){return ID()?b:a}
function rpx(n){var z=Math.sqrt(Math.max(1,V.s/S0));return n[10]===0?(5+1.4*n[9])*Math.min(z,2.2):n[10]===1?2.4*Math.min(z,3):1.2*Math.min(z,4)}
function on(i){var n=N[i];return !offR[n[4]]}
function size(){Wd=box.clientWidth;Hd=Math.max(420,Math.min(780,Math.round(window.innerHeight*.72)));cv.width=Wd*dpr;cv.height=Hd*dpr;cv.style.width=Wd+'px';cv.style.height=Hd+'px'}
function fit(){S0=Math.min(Wd,Hd)/1070;V.s=S0;V.x=(Wd-1000*S0)/2;V.y=(Hd-1000*S0)/2+12}
function sx(x){return x*V.s+V.x}function sy(y){return y*V.s+V.y}
function req(){if(!raf)raf=requestAnimationFrame(draw)}
function draw(){raf=0;if(!D)return;cx.setTransform(dpr,0,0,dpr,0,0);cx.fillStyle='#FBF7EF';cx.fillRect(0,0,Wd,Hd);var z=V.s/S0,sel=cur>=0,nb={};
if(sel){nb[cur]=1;adj[cur].forEach(function(k){nb[E[k][0]]=1;nb[E[k][1]]=1})}
D.rel.forEach(function(rl,ri){var ki=rl[0]==='issue';cx.beginPath();var c=0;for(var k=0;k<E.length;k++){var e=E[k];if(e[2]!==ri||offL[rl[0]]||!on(e[0])||!on(e[1]))continue;var a=N[e[0]],b=N[e[1]];var x1=sx(a[7]),y1=sy(a[8]),x2=sx(b[7]),y2=sy(b[8]);if(Math.max(x1,x2)<0||Math.min(x1,x2)>Wd||Math.max(y1,y2)<0||Math.min(y1,y2)>Hd)continue;cx.moveTo(x1,y1);cx.lineTo(x2,y2);c++}
cx.setLineDash(rl[4]?rl[4].split(' ').map(Number):[]);cx.strokeStyle=rl[3];cx.globalAlpha=sel||hits?.06:(ki?.22:.7);cx.lineWidth=ki?.7:1.6;if(c)cx.stroke()});cx.setLineDash([]);
if(sel){adj[cur].forEach(function(k){var e=E[k];if(offL[D.rel[e[2]][0]])return;var a=N[e[0]],b=N[e[1]],rl=D.rel[e[2]];cx.beginPath();cx.setLineDash(rl[4]?rl[4].split(' ').map(Number):[]);cx.moveTo(sx(a[7]),sy(a[8]));cx.lineTo(sx(b[7]),sy(b[8]));cx.strokeStyle=rl[0]==='issue'?'#6F6357':rl[3];cx.globalAlpha=1;cx.lineWidth=2.4;cx.stroke()});cx.setLineDash([])}
for(var i=0;i<N.length;i++){var n=N[i];if(!on(i))continue;var x=sx(n[7]),y=sy(n[8]),r=rpx(n);if(x<-20||x>Wd+20||y<-20||y>Hd+20)continue;var dim=sel?!nb[i]:(hits&&!hits[i]);cx.globalAlpha=dim?.15:1;cx.beginPath();cx.arc(x,y,r,0,6.2832);cx.fillStyle=COL?(OC[n[6]]||'#D4CABE'):D.rg[n[4]][3];cx.fill();if(n[10]===0||i===cur||(hits&&hits[i])){cx.lineWidth=i===cur?3:n[10]===0?2:1.5;cx.strokeStyle=i===cur?'#B8612A':'#172D24';cx.stroke()}}
cx.globalAlpha=1;cx.textAlign='center';cx.lineJoin='round';var R=[];
function free(x,y,w,h){for(var k=0;k<R.length;k++){var q=R[k];if(x<q[0]+q[2]&&x+w>q[0]&&y<q[1]+q[3]&&y+h>q[1])return false}R.push([x,y,w,h]);return true}
function lab(t,x,y,f,w,force){cx.font=f;var tw=cx.measureText(t).width,h=+f.match(/(\\d+)px/)[1];if(!free(x-tw/2-3,y-h,tw+6,h+5)&&!force)return;cx.lineWidth=4;cx.strokeStyle='#FBF7EF';cx.strokeText(t,x,y);cx.fillStyle=w||'#172D24';cx.fillText(t,x,y)}
function nl(i,force){var n=N[i];if(!on(i))return;var x=sx(n[7]),y=sy(n[8]);if(x<-80||x>Wd+80||y<0||y>Hd+20)return;var t=n[12]||((n[1].length>34?n[1].slice(0,32)+'…':n[1])+' ('+n[3]+')');
cx.globalAlpha=(sel?!nb[i]:(hits&&!hits[i]))?.35:1;lab(t,x,y+rpx(n)+13,(n[10]===0?'700 12px ':'500 11px ')+'Figtree,system-ui,sans-serif',null,force);cx.globalAlpha=1}
if(sel)nl(cur,true);
if(z<2.2)D.rl.forEach(function(l){if(!offR[l[2]])lab(T(D.rg[l[2]][1],D.rg[l[2]][2]).replace(' (comparison)','').replace(' (pembanding)','')+' · '+l[3].toLocaleString(ID()?'id-ID':'en-US'),sx(l[0]),sy(l[1]),'700 15px Figtree,system-ui,sans-serif')});
if(sel)adj[cur].forEach(function(k){var e=E[k];nl(e[0]===cur?e[1]:e[0])});
SO.forEach(function(i){if(i!==cur)nl(i)});
if(z>=1.8)D.g.forEach(function(g){var rr=g[5]*V.s;if(rr<34||offR[g[2]])return;var x=sx(g[0]),y=sy(g[1])-rr-3;if(x<0||x>Wd||y<0||y>Hd)return;lab(g[3]+' · '+g[4],x,y,'600 12px Figtree,system-ui,sans-serif','#6F6357')});
if(z>=5)for(var i=0;i<N.length;i++){var n=N[i];if(n[10]===0||i===cur)continue;if(n[10]===1||z>=14){if(sel&&!nb[i])continue;if(hits&&!hits[i])continue;nl(i)}}}
function pickAt(px,py){var wx=(px-V.x)/V.s,wy=(py-V.y)/V.s,R=14/V.s,best=-1,bd=1e9;var c0=Math.floor((wx-R)/CELL),c1=Math.floor((wx+R)/CELL),r0=Math.floor((wy-R)/CELL),r1=Math.floor((wy+R)/CELL);
for(var a=c0;a<=c1;a++)for(var b=r0;b<=r1;b++){var L=grid[a+','+b];if(!L)continue;L.forEach(function(i){if(!on(i))return;var n=N[i],d=Math.hypot(sx(n[7])-px,sy(n[8])-py)-rpx(n)-(n[10]===0?4:0);if(d<bd){bd=d;best=i}})}return bd<10?best:-1}
function shared(a,b){var A=(N[a][11]||'').split(';').map(function(s){return s.trim()}),B=(N[b][11]||'').split(';').map(function(s){return s.trim()});return A.filter(function(x){return x&&B.indexOf(x)>=0}).join(', ')}
function info(i){var n=N[i],s=D.st[i],o=D.out[n[6]]||D.out.unknown;return {name:n[1],cc:n[2],y:n[3],court:D.ct[n[5]],o:n[6],s:n[9],en:s?s[0]:(n[11]?'Issues: '+n[11].split(';').join(',')+'. ':'')+o[0]+'.',id:s?s[1]:(n[11]?'Isu: '+n[11].split(';').join(',')+'. ':'')+o[1]+'.',w:s?[s[2],s[3]]:null,p:s?s[4]:[]}}
function focus(i,zoom){cur=i;tip.hidden=true;if(i<0){card.hidden=true;req();if(history.replaceState)history.replaceState(null,'',location.pathname);return}var n=N[i],d=info(i);
if(zoom){var s=Math.max(V.s,S0*6);V.s=s;V.x=Wd/2-n[7]*s;V.y=Hd/2-n[8]*s}
var L=adj[i].slice().sort(function(a,b){return (D.rel[E[a][2]][0]==='issue')-(D.rel[E[b][2]][0]==='issue')});var more=L.length-12;
var links=L.slice(0,12).map(function(k){var e=E[k],o=e[0]===i?e[1]:e[0],r=D.rel[e[2]],m=N[o],sh=r[0]==='issue'?shared(i,o):'';return '<li><a href="/court-decisions/d/'+esc(m[0])+'/" data-go="'+o+'">'+esc(m[1])+'</a> ('+esc(m[2])+', '+esc(m[3])+'): '+esc(T(r[1],r[2])).toLowerCase()+(sh?' ('+esc(sh)+')':'')+'</li>'}).join('')+(more>0?'<li>'+T('and '+more+' more','dan '+more+' lainnya')+'</li>':'');
card.innerHTML='<button type="button" class="al-x" aria-label="'+T('Close','Tutup')+'">×</button><p style="margin:0" class="al-note">'+esc(d.court)+' · '+esc(d.y)+'</p><h3 style="margin:4px 0 6px">'+esc(d.name)+'</h3>'+(d.s?'<p class="al-stars" style="font-size:1.1rem;margin:0">'+'★★★★★'.slice(0,d.s)+'☆☆☆☆☆'.slice(0,5-d.s)+'</p>':'')+'<p>'+esc(T(d.en,d.id))+'</p>'+(links?'<p style="margin:8px 0 4px"><b>'+T('Linked to','Terkait dengan')+'</b></p><ul class="al-kin">'+links+'</ul>':'')+'<p style="display:flex;gap:8px;flex-wrap:wrap"><a class="g-btn" href="/court-decisions/d/'+esc(n[0])+'/'+(d.s?'#story':'')+'">'+(d.s?T('Read the story','Baca kisahnya'):T('Open the decision','Buka putusan'))+' →</a><button type="button" class="g-btn" data-cmp="'+i+'">'+(pick.indexOf(i)>=0?T('✓ In comparison','✓ Dibandingkan'):T('+ Compare','+ Bandingkan'))+'</button></p>';card.hidden=false;
if(history.replaceState)history.replaceState(null,'','#'+n[0]);req()}
function tray(){var t=document.getElementById('al-cmp');if(!pick.length){t.hidden=true;return}t.hidden=false;var c=pick.map(info),en=!ID();
var row=function(lab,f){return '<tr><th scope="row">'+lab+'</th>'+c.map(function(d){return '<td>'+f(d)+'</td>'}).join('')+'</tr>'};
t.innerHTML='<h2 style="margin-top:0">'+T('Compare side by side','Bandingkan berdampingan')+'</h2>'+(pick.length<2?'<p class="al-note">'+T('Pick one or two more decisions on the map with “+ Compare”.','Pilih satu atau dua putusan lagi di peta dengan “+ Bandingkan”.')+'</p>':'')+
'<div class="g-scroll"><table class="al-ct"><thead><tr><th></th>'+c.map(function(d,k){return '<th scope="col">'+esc(d.name)+' <button type="button" class="al-x2" data-rm="'+pick[k]+'" aria-label="'+T('Remove','Hapus')+'">×</button></th>'}).join('')+'</tr></thead><tbody>'+
row(T('Court and year','Pengadilan dan tahun'),function(d){return esc(d.court)+', '+esc(d.y)})+row(T('Country or system','Negara atau sistem'),function(d){return esc(d.cc)})+
row(T('Outcome','Hasil'),function(d){var o=D.out[d.o]||D.out.unknown;return esc(T(o[0],o[1]))})+row(T('IMR rating','Penilaian IMR'),function(d){return d.s?'<span class="al-stars" style="font-size:1rem">'+'★★★★★'.slice(0,d.s)+'☆☆☆☆☆'.slice(0,5-d.s)+'</span>':T('No story yet','Belum ada kisah')})+
row(T('In one line','Dalam satu kalimat'),function(d){return esc(T(d.en,d.id))})+row(T('Why it matters','Mengapa penting'),function(d){return d.w?esc(T(d.w[0],d.w[1])):'–'})+
row(T('What came after','Apa yang terjadi sesudahnya'),function(d){return d.p.length?'<ol style="margin:0;padding-left:18px">'+d.p.map(function(p){var k=D.kind[p[1]];return '<li><b style="color:'+k[2]+'">'+esc(String(p[0]).slice(0,4))+' · '+esc(T(k[0],k[1]))+'</b>: '+esc(T(p[2],p[3]))+'</li>'}).join('')+'</ol>':'–'})+
'</tbody></table></div><p style="display:flex;gap:8px;flex-wrap:wrap"><a class="g-btn" href="/court-decisions/#compare/'+pick.map(function(k){return N[k][0]}).join(',')+'">'+T('Open the full comparison in the collection (arguments, coded variables) →','Buka perbandingan lengkap di koleksi (argumen, variabel kode) →')+'</a><button type="button" class="g-btn" data-clear>'+T('Clear','Kosongkan')+'</button></p>'}
function search(q){var h=document.getElementById('al-hits');q=(q||'').toLowerCase().trim();if(q.length<2){hits=null;h.innerHTML='';h.hidden=true;req();return}hits={};var list=[];
for(var i=0;i<N.length;i++){var n=N[i];if((n[1]+' '+n[2]+' '+n[3]+' '+n[0]).toLowerCase().indexOf(q)>=0){hits[i]=1;list.push(i)}}
list.sort(function(a,b){return N[a][10]-N[b][10]||N[b][3]-N[a][3]});h.hidden=false;h.innerHTML='<p class="al-note" style="margin:4px 0">'+T(list.length.toLocaleString(ID()?'id-ID':'en-US')+' decisions match; the best are listed, all are lit on the map.',list.length.toLocaleString(ID()?'id-ID':'en-US')+' putusan cocok; yang terbaik dicantumkan, semuanya disorot di peta.')+'</p>'+list.slice(0,8).map(function(i){var n=N[i];return '<button type="button" class="al-chip" data-go="'+i+'">'+esc(n[1].length>60?n[1].slice(0,58)+'…':n[1])+' ('+esc(n[2])+', '+esc(n[3])+')</button>'}).join(' ');req()}
function init(d){D=d;N=D.n;E=D.e;SO=N.map(function(n,i){return i}).filter(function(i){return N[i][10]===0}).sort(function(a,b){return N[b][9]-N[a][9]});adj=N.map(function(){return []});E.forEach(function(e,k){adj[e[0]].push(k);adj[e[1]].push(k)});N.forEach(function(n,i){idx[n[0]]=i;var key=Math.floor(n[7]/CELL)+','+Math.floor(n[8]/CELL);(grid[key]=grid[key]||[]).push(i)});
document.getElementById('al-load').hidden=true;size();fit();var h=decodeURIComponent(location.hash.slice(1));if(h&&idx[h]!=null)focus(idx[h],true);else req()}
fetch('/court-decisions/web-data.json').then(function(r){return r.json()}).then(init);
var P={},moved=0,pinch=0;cv.addEventListener('pointerdown',function(ev){cv.setPointerCapture(ev.pointerId);P[ev.pointerId]=[ev.offsetX,ev.offsetY];moved=0;var k=Object.keys(P);if(k.length===2){var a=P[k[0]],b=P[k[1]];pinch=Math.hypot(a[0]-b[0],a[1]-b[1])}});
cv.addEventListener('pointermove',function(ev){if(!D)return;var p=P[ev.pointerId];if(!p){var i=pickAt(ev.offsetX,ev.offsetY);cv.style.cursor=i>=0?'pointer':'grab';if(i>=0){tip.textContent=N[i][1]+' ('+N[i][2]+', '+N[i][3]+')';tip.style.left=Math.min(Wd-220,ev.offsetX+12)+'px';tip.style.top=(ev.offsetY+14)+'px';tip.hidden=false}else tip.hidden=true;return}
var k=Object.keys(P);if(k.length===2){P[ev.pointerId]=[ev.offsetX,ev.offsetY];var a=P[k[0]],b=P[k[1]],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pinch){zoomAt((a[0]+b[0])/2,(a[1]+b[1])/2,d/pinch)}pinch=d;moved=9;return}
var dx=ev.offsetX-p[0],dy=ev.offsetY-p[1];if(Math.abs(dx)+Math.abs(dy)>3)moved+=Math.abs(dx)+Math.abs(dy);V.x+=dx;V.y+=dy;P[ev.pointerId]=[ev.offsetX,ev.offsetY];tip.hidden=true;req()});
function up(ev){var was=P[ev.pointerId];delete P[ev.pointerId];pinch=0;if(was&&moved<6&&D){var i=pickAt(ev.offsetX,ev.offsetY);focus(i,false)}}
cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',function(ev){delete P[ev.pointerId];pinch=0});cv.addEventListener('pointerleave',function(){tip.hidden=true});
function zoomAt(px,py,f){var s=Math.min(S0*60,Math.max(S0*.8,V.s*f));f=s/V.s;V.x=px-(px-V.x)*f;V.y=py-(py-V.y)*f;V.s=s;req()}
cv.addEventListener('wheel',function(ev){if(!(ev.ctrlKey||ev.metaKey||document.activeElement===cv))return;ev.preventDefault();zoomAt(ev.offsetX,ev.offsetY,Math.exp(-ev.deltaY*.0025))},{passive:false});
cv.addEventListener('dblclick',function(ev){zoomAt(ev.offsetX,ev.offsetY,2)});
document.querySelectorAll('[data-zoom]').forEach(function(b){b.addEventListener('click',function(){var z=b.dataset.zoom;if(z==='0'){fit();req()}else zoomAt(Wd/2,Hd/2,z==='+'?1.6:1/1.6)})});
document.addEventListener('click',function(ev){var b=ev.target.closest('[data-cmp],[data-rm],[data-clear],[data-go]');if(!b||!D)return;if(b.dataset.go!=null&&(b.closest('#al-card')||b.closest('#al-hits'))){ev.preventDefault();focus(+b.dataset.go,true);return}
if(b.dataset.cmp!=null){var k=+b.dataset.cmp;if(pick.indexOf(k)<0)pick=pick.concat([k]).slice(-3);focus(k,false);tray();if(pick.length>1)document.getElementById('al-cmp').scrollIntoView({behavior:'smooth',block:'start'})}else if(b.dataset.rm!=null){pick=pick.filter(function(x){return x!==+b.dataset.rm});tray()}else if(b.dataset.clear!=null){pick=[];tray()}});
card.addEventListener('click',function(ev){if(ev.target.closest('.al-x'))focus(-1)});
document.querySelectorAll('[data-fr]').forEach(function(b){b.addEventListener('click',function(){var r=+b.dataset.fr;offR[r]=!offR[r];b.setAttribute('aria-pressed',String(!offR[r]));req()})});
document.querySelectorAll('[data-col]').forEach(function(b){b.addEventListener('click',function(){COL=+b.dataset.col;document.querySelectorAll('[data-col]').forEach(function(x){x.setAttribute('aria-pressed',String(+x.dataset.col===COL))});document.getElementById('al-oleg').hidden=!COL;req()})});
document.querySelectorAll('[data-fl]').forEach(function(b){b.addEventListener('click',function(){var r=b.dataset.fl;offL[r]=!offL[r];b.setAttribute('aria-pressed',String(!offL[r]));req()})});
var qt;document.getElementById('al-q').addEventListener('input',function(){var v=this.value;clearTimeout(qt);qt=setTimeout(function(){if(D)search(v)},180)});
document.getElementById('al-q').addEventListener('keydown',function(ev){if(ev.key==='Enter'&&hits){ev.preventDefault();var f=document.querySelector('#al-hits [data-go]');if(f)focus(+f.dataset.go,true)}});
window.addEventListener('resize',function(){if(!D)return;var w=Wd;size();V.x+=(Wd-w)/2;req()});
window.addEventListener('hashchange',function(){var h=decodeURIComponent(location.hash.slice(1));if(D&&idx[h]!=null&&idx[h]!==cur)focus(idx[h],true)});
new MutationObserver(req).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape')focus(-1)})})();</script>"""
WEB_CSS = """<style>.al-tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}.al-chip{font:500 14px 'Figtree',system-ui,sans-serif;padding:5px 12px;border-radius:999px;border:1px solid #C8BCB1;background:#fff;cursor:pointer;display:inline-flex;gap:6px;align-items:center}
.al-chip[aria-pressed=false]{opacity:.45;text-decoration:line-through}.al-chip[data-col][aria-pressed=false]{opacity:.7;text-decoration:none}.al-chip[data-col][aria-pressed=true]{border-color:#172D24;font-weight:600}#al-q{font:inherit;padding:7px 12px;border:1px solid #C8BCB1;border-radius:999px;width:min(360px,100%)}
.al-webwrap{position:relative}#al-card{position:absolute;right:12px;top:12px;width:min(340px,92%);max-height:92%;overflow:auto;background:#fff;border:1px solid #C8BCB1;border-radius:12px;padding:14px 16px;box-shadow:0 6px 24px rgba(0,0,0,.12)}
#al-card .al-x{position:absolute;right:8px;top:4px;border:0;background:none;font-size:24px;cursor:pointer}.wn{cursor:pointer;transition:opacity .2s}.wl{transition:opacity .2s}
.al-ct{border-collapse:collapse;width:100%;min-width:640px;font-size:.95rem}.al-ct th,.al-ct td{border:1px solid #D9CFC3;padding:8px 10px;vertical-align:top;text-align:left;background:#fff}.al-ct thead th{background:#F3ECDD}.al-ct tbody th{background:#FBF7EF;width:150px}.al-x2{border:0;background:none;font-size:18px;cursor:pointer}
#al-cv{display:block;width:100%;border-radius:16px;background:#FBF7EF;touch-action:none;cursor:grab}#al-cv:focus{outline:2px solid #1E6B4A}
.al-zoom{position:absolute;left:10px;top:10px;display:flex;flex-direction:column;gap:6px}.al-zoom button{width:34px;height:34px;border-radius:8px;border:1px solid #C8BCB1;background:#fff;font:600 18px Figtree,system-ui,sans-serif;cursor:pointer}
#al-tip{position:absolute;pointer-events:none;background:#172D24;color:#fff;font:500 12px Figtree,system-ui,sans-serif;padding:4px 8px;border-radius:6px;max-width:220px}
#al-load{position:absolute;left:50%;top:45%;transform:translate(-50%,-50%);font:500 15px Figtree,system-ui,sans-serif}#al-hits{margin:6px 0}
@media (max-width:700px){#al-card{position:relative;right:auto;top:auto;width:auto;margin-top:8px;box-shadow:none}}</style>"""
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
WEB_DESC = ("A map of all %s court decisions on migrant workers in IMR's collection and how they link across countries: what followed, "
            "what contradicted, what shares the same issue, coloured by region or by outcome. Landmark decisions told as stories, key ones profiled from IMR's data." % "{:,}".format(len(nodes)))
head = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="%s">' % html.escape(WEB_DESC), head)
head = re.sub(r'(<meta (?:property="og:description"|name="twitter:description") content=")[^"]*(")', lambda m: m.group(1) + html.escape(WEB_DESC) + m.group(2), head)
head = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*(")', lambda m: m.group(1) + "Web of decisions · Institute for Migrant Rights" + m.group(2), head)
head = head.replace("</head>", CSS + WEB_CSS + "</head>", 1)
foot = foot.replace("</body>", WEB_JS + "</body>", 1)
COLSW = ('<span class="al-note" style="margin-left:6px">%s</span><button type="button" class="al-chip" data-col="0" aria-pressed="true">%s</button><button type="button" class="al-chip" data-col="1" aria-pressed="false">%s</button>' % (bi("Colour by", "Warna menurut"), bi("region", "kawasan"), bi("outcome for the migrant side", "hasil bagi pihak migran")) +
         '<span id="al-oleg" class="al-note" hidden>%s</span>' % " ".join('<span style="white-space:nowrap"><span style="color:%s;font-size:1.1em">●</span> %s</span>' % (c, bi(a, b)) for c, a, b in (
             ("#1E6B4A", "won", "menang"), ("#B8612A", "lost", "kalah"), ("#2F6E8E", "advisory", "nasihat"), ("#D4CABE", "not yet confirmed (most)", "belum dipastikan (sebagian besar)"))))
MAPBLOCK = (('<div class="al-tools"><input id="al-q" type="search" placeholder="Search / Cari: Serrano, Japan, 2013…" aria-label="Search">' + COLSW +
     '</div><div class="al-tools">%s</div><div id="al-hits" hidden></div><div class="al-webwrap"><div class="al-mapscroll">%s</div><div id="al-card" hidden aria-live="polite"></div></div><div class="al-tools">%s</div><section id="al-cmp" hidden aria-live="polite" style="margin-top:24px"></section>') % (
        "".join('<button type="button" class="al-chip" data-fr="%d" aria-pressed="true"><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="6" fill="%s"/></svg>%s</button>'
                % (ri, RCOL.get(r, INK), bi(e(REGION_EN.get(r, r)), e(REGION_ID.get(r, r)))) for ri, r in enumerate(RKEYS)),
        '<canvas id="al-cv" tabindex="0" role="img" aria-label="%s" data-noi18n></canvas><p id="al-load">%s</p><div id="al-tip" hidden></div>'
        '<div class="al-zoom" data-noi18n><button type="button" data-zoom="+" aria-label="Zoom in" data-noi18n>+</button><button type="button" data-zoom="-" aria-label="Zoom out" data-noi18n>−</button><button type="button" data-zoom="0" aria-label="Show all" data-noi18n style="font-size:13px">⤢</button></div>'
        '<noscript><p>%s</p></noscript>' % (
            "Web of decisions: %d decisions and %d links, grouped by region and main issue" % (len(nodes), len(edges)),
            bi("Loading %s decisions…" % "{:,}".format(len(nodes)), "Memuat %s putusan…" % "{:,}".format(len(nodes)).replace(",", ".")),
            'The web of decisions needs JavaScript. Every decision is also listed in <a href="/court-decisions/">the collection</a>, and each one has its own page.'),
        "".join('<button type="button" class="al-chip" data-fl="%s" aria-pressed="true"><svg width="24" height="8" aria-hidden="true"><line x1="0" y1="4" x2="24" y2="4" stroke="%s" stroke-width="3"%s/></svg>%s</button>'
                % (k, v[2], ' stroke-dasharray="%s"' % v[3] if v[3] else "", bi(e(v[0]), e(v[1]))) for k, v in REL.items())))
USAGE = bi("Drag to move around; pinch, use the + and − buttons, double-click or Ctrl + scroll to zoom in. Names appear as you zoom. Tap a dot to light up its links and read its card. Tap a region or a kind of link to hide or show it. Use “+ Compare” on up to three decisions to set them side by side. Each decision's page links straight to its place here.",
       "Seret untuk bergeser; cubit, gunakan tombol + dan −, klik dua kali, atau Ctrl + gulir untuk memperbesar. Nama muncul saat diperbesar. Ketuk sebuah titik untuk menyorot kaitannya dan membaca kartunya. Ketuk kawasan atau jenis kaitan untuk menyembunyikan atau menampilkannya. Gunakan “+ Bandingkan” pada sampai tiga putusan untuk menyandingkannya. Halaman setiap putusan menautkan langsung ke tempatnya di sini.")
main = ('<main style="padding:24px 0 72px" id="court-decisions-web"><div style="max-width:1120px;margin:0 auto;padding:0 24px">'
        '<p class="g-note"><a href="/court-decisions/">Migration Jurisprudence from the South</a> ›</p>'
        '<h1>%s</h1><p class="al-hook">%s</p>%s<p class="al-note">%s</p><h2>%s</h2><p>%s</p>'
        '<h2>%s</h2><ol class="al-kin">%s</ol><p class="al-note">%s</p>%s</div></main>') % (
    bi("Web of decisions", "Jaring putusan"),
    bi("No court decides alone. Each ruling answers an older one, is answered by a newer one, or meets its twin in another country. Here are all %s decisions in the collection, each one a dot." % "{:,}".format(len(nodes)),
       "Tidak ada pengadilan yang memutus sendirian. Setiap putusan menjawab putusan yang lebih tua, dijawab oleh putusan yang lebih baru, atau bertemu kembarannya di negara lain. Di sini ada seluruh %s putusan dalam koleksi, masing-masing sebagai satu titik." % "{:,}".format(len(nodes)).replace(",", ".")),
    MAPBLOCK,
    USAGE,
    bi("How to read the map", "Cara membaca peta"),
    bi("All %s decisions in the collection are here, and every one is linked to at least one other: there are no loose ends. Each dot is a decision. Decisions sit with others from the same region on the same main issue, so each cluster is one question in one part of the world. Big dots with a name have a full story, and their size shows IMR's importance rating. Coloured lines are links IMR has read and named (what came next, same question elsewhere, a different answer). Thin dotted lines join decisions that share an issue in IMR's coding, within a cluster and across regions, so you can follow one question from Manila to Pretoria, San José or Tokyo." % "{:,}".format(len(nodes)),
       "Seluruh %s putusan dalam koleksi ada di sini, dan setiap putusan terkait dengan paling sedikit satu putusan lain: tidak ada yang terlepas. Setiap titik adalah satu putusan. Putusan berkumpul dengan putusan lain dari kawasan yang sama tentang isu utama yang sama, sehingga setiap gugus adalah satu pertanyaan di satu bagian dunia. Titik besar bernama memiliki kisah lengkap, dan ukurannya menunjukkan penilaian kepentingan dari IMR. Garis berwarna adalah kaitan yang telah dibaca dan dinamai IMR (apa yang terjadi berikutnya, pertanyaan yang sama di tempat lain, jawaban yang berbeda). Garis titik-titik tipis menghubungkan putusan yang berbagi isu dalam pengodean IMR, di dalam gugus dan antarkawasan, sehingga anda dapat menelusuri satu pertanyaan dari Manila ke Pretoria, San José, atau Tokyo." % "{:,}".format(len(nodes)).replace(",", ".")),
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
    # A way in to the web, the stories and the data profiles from the collection's front page
    # (oto, 22 Dec 2026: "make sure the web is indexed", "can improve further the web").
    if 'id="al-way"' not in t:
        way = ('<p id="al-way" class="al-note" style="font-size:1rem;margin:10px 0 0"><a href="/court-decisions/web/"><b>%s</b></a> %s</p>' % (
            bi("See the web of decisions", "Lihat jaring putusan"),
            bi("All %s decisions on one map, linked across countries. The most important ones have a story or a profile built from IMR's data." % "{:,}".format(len(nodes)),
               "Seluruh %s putusan dalam satu peta, saling terkait antarnegara. Putusan yang paling penting memiliki kisah atau profil yang disusun dari data IMR." % "{:,}".format(len(nodes)).replace(",", "."))))
        t = re.sub(r'(<p class="g-lede">.*?</p>)', lambda m: m.group(1) + way, t, count=1, flags=re.S)
        if 'html[lang="id"] .al-en' not in t:
            t = t.replace("</head>", '<style>html[lang="id"] .al-en{display:none}html:not([lang="id"]) .al-id{display:none}</style></head>', 1)
        # Description rule (16 Dec 2026): the page now offers the web, stories and profiles; the
        # Indonesian description is in tools/publish/id-descriptions.json.
        CDESC = ("Court decisions on migrant workers from national, regional and international courts, led by Asia, Africa, the Middle East and Latin America: "
                 "what was decided and why, what happened afterwards, plain-language summaries, a web of how the decisions link, and stories or data profiles of the key ones.")
        t = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*(")', lambda m: m.group(1) + html.escape(CDESC) + m.group(2), t)
    ci.write_text(t, encoding="utf-8")
print("  afterlife: %d decision pages with a story; web of decisions with %d decisions and %d links" % (done, len(nodes), len(edges)))
