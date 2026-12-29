#!/usr/bin/env python3
"""Build the "Why we need you" page (/support/) and its homepage band from the published data.

Everything stated as a number on the page is counted from data/court-decisions/decisions.csv
when this script runs, so the page can never fall behind the data. It writes:

  site/support/index.html        the page (English text; the language switch translates it)
  site/assets/lang-support.js    Indonesian for every sentence on the page and the band, with the
                                 Indonesian number format (8.860), made in the same run so the
                                 keys always match the English sentences
  site/support/home-band.inc     the homepage band; tools/warm_look.py places it after the
                                 "Who we are" story and deletes the file from the published copy

It runs at publish (tools/publish/18_support_page.py) and can be run by hand to refresh the
committed copy:  python3 build/support-page/support.py [SITE_DIR]

Chart colours avoid the tea-green hues that tools/warm_look.py repaints, so the captions
(rust, blue, ochre, purple, olive) stay true after the warm look is applied. The categorical
order was checked with the dataviz palette validator (light surface #FBF7EF): all adjacent pairs
pass the colour-blind and normal-vision checks; ochre is below 3:1 contrast, so every chart has
direct labels and a table view.
"""
import collections
import csv
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "site"
TEMPLATE = SITE / "impact" / "index.html"   # same head, menu and footer as the other growth pages

RUST, BLUE, OCHRE, PLUM, OLIVE = "#A4492A", "#1F6FB2", "#D9A21B", "#7A4FA0", "#9C9C30"
LIGHT_FILLS = {OCHRE, OLIVE}

# --------------------------------------------------------------------------- counting
with open(DATA / "court-decisions" / "decisions.csv", encoding="utf-8-sig", newline="") as f:
    DEC = list(csv.DictReader(f))


def year(r):
    y = (r.get("date") or "")[:4]
    return int(y) if y.isdigit() else None


N = len(DEC)
COUNTRIES = len({r["country"] for r in DEC if len(r["country"]) == 2 and not r["country"].startswith("X")})  # X..: regional/international bodies
COURTS = len({r["court"] for r in DEC if r["court"]})
STATUS = collections.Counter(r["status"] for r in DEC)
UNCHECKED, SECONDARY, CHECKED = STATUS["C"], STATUS["S"], STATUS["P"]
CODED = SECONDARY + CHECKED
OUT = collections.Counter(r["outcome"] for r in DEC)
WON, LOST = OUT["won"], OUT["lost"]
KNOWN = N - OUT["unknown"]
KNOWN_ON_UNCHECKED = sum(1 for r in DEC if r["outcome"] != "unknown" and r["status"] == "C")
NO_GROUP = sum(1 for r in DEC if not r["sector"].strip())
ID_PENDING = sum(1 for r in DEC if r["plain_id"].strip().startswith("Ringkasan bahasa Indonesia sedang disiapkan"))
YEARS = [year(r) for r in DEC]
NO_YEAR = sum(1 for y in YEARS if y is None)
LAST = max(y for y in YEARS if y)
FIRST_BAR = 1990
BEFORE_BARS = sum(1 for y in YEARS if y and y < FIRST_BAR)


def decade(y):
    if y is None:
        return None
    return "pre" if y < 2000 else str(y // 10 * 10)


DECADES = ["pre", "2000", "2010", "2020"]
DEC_TOTAL = collections.Counter(decade(y) for y in YEARS)
PRE2000, D2020 = DEC_TOTAL["pre"], DEC_TOTAL["2020"]
PREV = LAST - 1   # the last full year
N_PREV = sum(1 for y in YEARS if y == PREV)

# Topic groups. One decision can touch several groups; a share is "decisions of that decade
# with at least one issue in the group", out of all decisions of that decade.
THEMES = [
    ("prot", {"asylum", "nonrefoulement"},
     "Asylum and protection from return", "Suaka dan perlindungan dari pemulangan paksa"),
    ("res", {"residence", "work permission", "expulsion", "detention", "nationality", "status", "exit", "mobility", "family"},
     "Residence, permits, detention and removal", "Izin tinggal, izin kerja, penahanan, dan pengusiran"),
    ("work", {"wages", "injury", "contract", "dismissal", "hours", "health", "welfare", "equality", "discrimination"},
     "Pay, injury and conditions at work", "Upah, cedera, dan kondisi kerja"),
    ("traf", {"recruitment", "fees", "trafficking", "forced", "abuse", "punish"},
     "Recruitment, trafficking and forced labor", "Perekrutan, perdagangan orang, dan kerja paksa"),
]
THEME_N = collections.Counter()
for r, y in zip(DEC, YEARS):
    d = decade(y)
    if not d:
        continue
    iss = set(filter(None, r["issues"].split(";")))
    for key, words, *_ in THEMES:
        if iss & words:
            THEME_N[d, key] += 1
NO_ISSUE = sum(1 for r in DEC if not r["issues"].strip())

FORUMS = [("destination", "Courts of destination countries", "Pengadilan negara tujuan", RUST),
          ("origin", "Courts of countries of origin", "Pengadilan negara asal", BLUE),
          ("other", "Regional and international bodies", "Badan kawasan dan internasional", OCHRE)]


def forum(r):
    return r["forum"] if r["forum"] in ("destination", "origin") else "other"


BY_YEAR = collections.Counter((y, forum(r)) for r, y in zip(DEC, YEARS) if y and y >= FIRST_BAR)
FORUM_DEC = collections.Counter((decade(y), forum(r)) for r, y in zip(DEC, YEARS) if y)

REGIONS = [("asia", {"asia"}, "Asia", "Asia", RUST),
           ("africa", {"africa"}, "Africa", "Afrika", BLUE),
           ("me", {"mideast", "gulf"}, "Middle East and Gulf", "Timur Tengah dan Teluk", OCHRE),
           ("pac", {"pacific"}, "Pacific, with Australia and New Zealand", "Pasifik, dengan Australia dan Selandia Baru", PLUM),
           ("oth", None, "Americas, Europe and international bodies", "Amerika, Eropa, dan badan internasional", OLIVE)]


def region(r):
    for key, regs, *_ in REGIONS:
        if regs and r["region"] in regs:
            return key
    return "oth"


REG_DEC = collections.Counter((decade(y), region(r)) for r, y in zip(DEC, YEARS) if y)


def pct(a, b):
    return round(100 * a / b) if b else 0


# --------------------------------------------------------------------------- text helpers
ID = {}


def en(x):
    return f"{x:,}"


def idn(x):
    return f"{x:,}".replace(",", ".")


def t(e, i):
    """Register an English text with its Indonesian and return the English, escaped."""
    e2 = " ".join(e.split())
    if e2 in ID and ID[e2] != i:
        raise SystemExit(f"two translations for {e2!r}")
    ID[e2] = " ".join(i.split())
    return html.escape(e2, quote=False)


def num(x):
    """A number standing alone in an element: registered so it shows 8.860 in Indonesian."""
    return t(en(x), idn(x))


DEC_LABEL = {"pre": ("before 2000", "sebelum 2000"), "2000": ("2000s", "2000-an"),
             "2010": ("2010s", "2010-an"), "2020": ("2020s", "2020-an")}


def dlabel(d):
    return t(*DEC_LABEL[d])


def dshort(d):
    """Shorter label under narrow bars."""
    return t("<2000", "<2000") if d == "pre" else dlabel(d)


def tip(e, i):
    return f' tabindex="0" data-tip="{html.escape(e)}" data-tip-id="{html.escape(i)}"'


# --------------------------------------------------------------------------- charts (HTML bars)
def chart_years():
    years = list(range(FIRST_BAR, LAST + 1))
    top = max(sum(BY_YEAR[y, k] for k, *_ in FORUMS) for y in years)
    step = 200 if top > 800 else 100
    ymax = (top // step + 1) * step
    cols = []
    for y in years:
        tot = sum(BY_YEAR[y, k] for k, *_ in FORUMS)
        segs = []
        for k, le, li, col in reversed(FORUMS):
            v = BY_YEAR[y, k]
            if v:
                segs.append(f'<i style="height:{100 * v / ymax:.2f}%;background:{col}"></i>')
        so_far_e = " (so far)" if y == LAST else ""
        so_far_i = " (sejauh ini)" if y == LAST else ""
        parts_e = ", ".join(f"{le}: {en(BY_YEAR[y, k])}" for k, le, li, col in FORUMS)
        parts_i = ", ".join(f"{li}: {idn(BY_YEAR[y, k])}" for k, le, li, col in FORUMS)
        tipe = f"{y}{so_far_e}: {en(tot)} decisions. {parts_e}"
        tipi = f"{y}{so_far_i}: {idn(tot)} putusan. {parts_i}"
        lab = f'<b>{y}</b>' if y % 5 == 0 or (y == LAST and y % 5 >= 2) else ""
        cls = ' class="sp-last"' if y == LAST else ""
        cols.append(f'<div{cls}{tip(tipe, tipi)}><span class="sp-stack">{"".join(segs)}</span>{lab}</div>')
    grid = "".join(f'<span class="sp-gl" style="bottom:{100 * g / ymax:.2f}%"><em>{num(g)}</em></span>'
                   for g in range(0, ymax + 1, step))
    legend = "".join(f'<li><i style="background:{c}"></i>{t(le, li)}</li>' for k, le, li, c in FORUMS)
    rows = "".join(f"<tr><td>{y}{' *' if y == LAST else ''}</td>" + "".join(f"<td>{num(BY_YEAR[y, k])}</td>" for k, *_ in FORUMS)
                   + f"<td>{num(sum(BY_YEAR[y, k] for k, *_ in FORUMS))}</td></tr>" for y in years)
    head = "".join(f"<th>{t(le, li)}</th>" for k, le, li, c in FORUMS)
    return f"""<figure class="sp-fig">
<figcaption class="sp-title">{t("Court decisions in the collection, by year of decision", "Putusan pengadilan dalam koleksi, menurut tahun putusan")}</figcaption>
<ul class="sp-legend">{legend}</ul>
<div class="sp-years" role="img" aria-label="{t('Bar chart of decisions per year; the numbers are in the table below.', 'Diagram batang jumlah putusan per tahun; angkanya ada di tabel di bawah.')}">{grid}<div class="sp-cols">{"".join(cols)}</div></div>
<p class="sp-cap">{t(f"Rust: courts of destination countries. Blue: courts of countries of origin. Ochre: regional and international bodies. {LAST} counts decisions to date only. Not shown: {BEFORE_BARS} decisions from before {FIRST_BAR} and {NO_YEAR} without a confirmed year.",
                    f"Merah bata: pengadilan negara tujuan. Biru: pengadilan negara asal. Kuning oker: badan kawasan dan internasional. Angka {LAST} hanya mencakup putusan sampai hari ini. Tidak ditampilkan: {idn(BEFORE_BARS)} putusan dari sebelum {FIRST_BAR} dan {idn(NO_YEAR)} putusan yang tahunnya belum dipastikan.")}</p>
<details class="sp-table"><summary>{t("Show the numbers as a table", "Tampilkan angkanya dalam tabel")}</summary>
<table><thead><tr><th>{t("Year", "Tahun")}</th>{head}<th>{t("All", "Semua")}</th></tr></thead><tbody>{rows}</tbody></table>
<p class="sp-cap">{t(f"* {LAST}: to date.", f"* {LAST}: sampai hari ini.")}</p></details>
</figure>"""


def chart_themes():
    panels = []
    for key, words, le, li in THEMES:
        bars = []
        for d in DECADES:
            v, tot = THEME_N[d, key], DEC_TOTAL[d]
            p = pct(v, tot)
            de, di = DEC_LABEL[d]
            bars.append(f'<div{tip(f"{le}, {de}: {en(v)} of {en(tot)} decisions ({p}%)", f"{li}, {di}: {idn(v)} dari {idn(tot)} putusan ({p}%)")}>'
                        f'<em>{t(f"{p}%", f"{p}%")}</em><span style="height:{max(p, 1) * 100 / 60:.2f}%"></span><b>{dshort(d)}</b></div>')
        panels.append(f'<div class="sp-panel"><p>{t(le, li)}</p><div class="sp-mini">{"".join(bars)}</div></div>')
    rows = "".join(f"<tr><td>{t(le, li)}</td>" + "".join(f"<td>{num(THEME_N[d, key])} ({pct(THEME_N[d, key], DEC_TOTAL[d])}%)</td>" for d in DECADES) + "</tr>"
                   for key, words, le, li in THEMES)
    rows += f"<tr><td>{t('All decisions with a year', 'Semua putusan yang tahunnya diketahui')}</td>" + "".join(f"<td>{num(DEC_TOTAL[d])}</td>" for d in DECADES) + "</tr>"
    return f"""<figure class="sp-fig">
<figcaption class="sp-title">{t("Share of each decade's decisions that touch a topic", "Persentase putusan per dasawarsa yang menyentuh suatu topik")}</figcaption>
<div class="sp-panels">{"".join(panels)}</div>
<p class="sp-cap">{t(f"One decision can touch more than one topic, so the shares in a decade do not add up to 100%. {en(NO_ISSUE)} decisions have no topic yet and count only in the totals. On most unchecked entries the topic was guessed from words in the case name or summary, so read these shares as a first sketch.",
                    f"Satu putusan bisa menyentuh lebih dari satu topik, sehingga persentase dalam satu dasawarsa tidak berjumlah 100%. Sebanyak {idn(NO_ISSUE)} putusan belum memiliki topik dan hanya dihitung dalam jumlah keseluruhan. Pada sebagian besar entri yang belum diperiksa, topiknya diperkirakan dari kata-kata dalam nama perkara atau ringkasannya, sehingga persentase ini perlu dibaca sebagai gambaran awal.")}</p>
<details class="sp-table"><summary>{t("Show the numbers as a table", "Tampilkan angkanya dalam tabel")}</summary>
<table><thead><tr><th>{t("Topic", "Topik")}</th>{"".join(f"<th>{dlabel(d)}</th>" for d in DECADES)}</tr></thead><tbody>{rows}</tbody></table></details>
</figure>"""


def stacked_rows(counter, groups, title_e, title_i, cap_e, cap_i):
    rows, trows = [], []
    for d in DECADES:
        tot = DEC_TOTAL[d]
        segs = []
        for key, *_rest in groups:
            le, li, col = _rest[-3], _rest[-2], _rest[-1]
            v = counter[d, key]
            if not v:
                continue
            p = 100 * v / tot
            ink = "#2E2116" if col in LIGHT_FILLS else "#FFFFFF"   # labels on ochre and olive need dark text (contrast)
            lab = f'<em style="color:{ink}">{round(p)}%</em>' if p >= 9 else ""
            de, di = DEC_LABEL[d]
            segs.append(f'<i style="width:{p:.2f}%;background:{col}"{tip(f"{de}, {le}: {en(v)} of {en(tot)} ({round(p)}%)", f"{di}, {li}: {idn(v)} dari {idn(tot)} ({round(p)}%)")}>{lab}</i>')
        rows.append(f'<div class="sp-hrow"><b>{dlabel(d)}</b><span class="sp-hbar">{"".join(segs)}</span><small>{num(tot)}</small></div>')
        trows.append(f"<tr><td>{dlabel(d)}</td>" + "".join(f"<td>{num(counter[d, g[0]])}</td>" for g in groups) + f"<td>{num(tot)}</td></tr>")
    legend = "".join(f'<li><i style="background:{g[-1]}"></i>{t(g[-3], g[-2])}</li>' for g in groups)
    head = "".join(f"<th>{t(g[-3], g[-2])}</th>" for g in groups)
    return f"""<figure class="sp-fig">
<figcaption class="sp-title">{t(title_e, title_i)}</figcaption>
<ul class="sp-legend">{legend}</ul>
<div class="sp-hbars">{"".join(rows)}</div>
<p class="sp-cap">{t(cap_e, cap_i)}</p>
<details class="sp-table"><summary>{t("Show the numbers as a table", "Tampilkan angkanya dalam tabel")}</summary>
<table><thead><tr><th>{t("Decade", "Dasawarsa")}</th>{head}<th>{t("All", "Semua")}</th></tr></thead><tbody>{"".join(trows)}</tbody></table></details>
</figure>"""


def chart_regions():
    return stacked_rows(REG_DEC, REGIONS,
                        "Where the decisions come from, by decade", "Asal putusan, menurut dasawarsa",
                        "Each bar is one decade; the number at the end is how many decisions it holds. Rust: Asia. Blue: Africa. Ochre: Middle East and Gulf. Purple: Pacific. Olive: Americas, Europe and international bodies. These shares follow what courts publish and what we could reach: several court websites in the Middle East and the Gulf cannot be opened from outside the region, so recent decisions from there are under-counted.",
                        "Setiap batang mewakili satu dasawarsa; angka di ujungnya menunjukkan jumlah putusannya. Merah bata: Asia. Biru: Afrika. Kuning oker: Timur Tengah dan Teluk. Ungu: Pasifik. Hijau zaitun: Amerika, Eropa, dan badan internasional. Persentase ini mengikuti apa yang diterbitkan pengadilan dan apa yang dapat kami jangkau. Beberapa situs pengadilan di Timur Tengah dan Teluk tidak dapat dibuka dari luar kawasan itu, sehingga putusan terbaru dari sana masih kurang terhitung.")


def chart_forums():
    return stacked_rows(FORUM_DEC, FORUMS,
                        "Which courts decided, by decade", "Pengadilan yang memutus, menurut dasawarsa",
                        "Rust: courts of destination countries. Blue: courts of countries of origin. Ochre: regional and international bodies. The fall in the share of origin courts in the 2020s reflects in part the large sets of recent judgments we collected from destination courts in East Asia.",
                        "Merah bata: pengadilan negara tujuan. Biru: pengadilan negara asal. Kuning oker: badan kawasan dan internasional. Turunnya persentase pengadilan negara asal pada 2020-an sebagian disebabkan oleh banyaknya putusan terbaru dari pengadilan negara tujuan di Asia Timur yang kami himpun.")


def chart_reading():
    parts = [(CHECKED, "Checked against the judgment", "Diperiksa terhadap teks putusan", RUST),
             (SECONDARY, "Coded from secondary sources", "Dikodekan dari sumber sekunder", BLUE),
             (UNCHECKED, "Listed, not yet read", "Tercatat, belum dibaca", "#D8CDBA")]
    def share(v):
        return f"{100 * v / N:.1f}"
    segs = "".join(f'<i style="width:{max(100 * v / N, 0.6):.2f}%;background:{c}"'
                   f'{tip(f"{le}: {en(v)} ({share(v)}%)", f"{li}: {idn(v)} ({share(v).replace(chr(46), chr(44))}%)")}></i>'
                   for v, le, li, c in parts)
    legend = "".join(f'<li><i style="background:{c}"></i>{t(le + ":", li + ":")} <b>{num(v)}</b></li>' for v, le, li, c in parts)
    return f"""<figure class="sp-fig">
<figcaption class="sp-title">{t(f"How far the {en(N)} decisions have been read", f"Sejauh mana {idn(N)} putusan telah dibaca")}</figcaption>
<div class="sp-read">{segs}</div>
<ul class="sp-legend sp-legend-col">{legend}</ul>
</figure>"""


# --------------------------------------------------------------------------- the page
def stat(value_e, value_i, label_e, label_i, small_e, small_i):
    return (f'<div class="gp-stat"><b>{t(value_e, value_i)}</b><span>{t(label_e, label_i)}</span>'
            f'<small>{t(small_e, small_i)}</small></div>')


def card(h_e, h_i, p_e, p_i):
    return f'<div class="gp-card"><h3>{t(h_e, h_i)}</h3><p>{t(p_e, p_i)}</p></div>'


MAIL = "mailto:secretariat@theimr.org?subject="


# --------------------------------------------------------------------------- ways to work with us
# One card per way of taking part (oto, 29 Dec 2026: "Make it easy to work with us"). Each card says
# who it is for, what you would do, the small first step, and what you get, with one button.
# The button either opens an existing page or picks the matching choice in the short form below.
# The card ids are stable addresses for flyers and emails: /support/#research, /support/#law-schools ...
FORM_CHOICES = [
    ("research", "Research with us", "Meneliti bersama kami"),
    ("law-school", "Bring my law school or class", "Mengajak fakultas hukum atau kelas saya"),
    ("organisation", "Work with us as an NGO, union or public body", "Bekerja sama sebagai LSM, serikat pekerja, atau lembaga publik"),
    ("fund", "Fund the work", "Danai pekerjaan ini"),
    ("correction", "Report a mistake or a new ruling or law", "Melaporkan kekeliruan atau putusan atau undang-undang baru"),
    ("other", "Something else", "Hal lain"),
]


def paths_block():
    U = UNCHECKED
    cards = [
        dict(id="volunteer", k="I",
             h=("Intern or volunteer", "Magang atau menjadi relawan"),
             who=("For students, recent graduates, translators and anyone who reads a second language well, whether in law, languages, social science or computing.",
                  "Untuk mahasiswa, lulusan baru, penerjemah, dan siapa saja yang membaca bahasa kedua dengan baik, baik di bidang hukum, bahasa, ilmu sosial, maupun komputer."),
             do=("Check court decisions against the official source, translate and review our pages, or find new laws and rulings. Volunteers choose their own hours; interns follow a twelve-week program.",
                 "Memeriksa putusan pengadilan terhadap sumber resminya, menerjemahkan dan menelaah halaman kami, atau menemukan undang-undang dan putusan baru. Relawan memilih sendiri jam kerjanya; peserta magang mengikuti program dua belas minggu."),
             first=("First step: check five decisions against the official court website. About one hour.",
                    "Langkah awal: memeriksa lima putusan terhadap situs resmi pengadilan. Sekitar satu jam."),
             get=("You get feedback on your work, your name on what you gathered if you wish, and for interns a certificate.",
                  "Anda mendapat masukan atas pekerjaan anda, nama anda dicantumkan pada data yang anda himpun bila anda menghendakinya, dan sertifikat bagi peserta magang."),
             why=(f"Why it matters: {en(U)} decisions are still waiting for a first reader.",
                  f"Mengapa penting: {idn(U)} putusan masih menunggu pembaca pertamanya."),
             btn=("Sign up in three minutes", "Daftar dalam tiga menit"), href="/support/volunteer/"),
        dict(id="research", k="II",
             h=("Research with us", "Meneliti bersama kami"),
             who=("For scholars and graduate students in law, migration, labor, political science or data science.",
                  "Untuk akademisi dan mahasiswa pascasarjana di bidang hukum, migrasi, ketenagakerjaan, ilmu politik, atau ilmu data."),
             do=("Use our data in a paper, write a joint paper with us, add a country or a court you know well, or second-code a sample to test how reliable the coding is.",
                 "Menggunakan data kami dalam tulisan, menulis tulisan bersama kami, menambahkan negara atau pengadilan yang anda kuasai, atau melakukan pengodean kedua atas sampel untuk menguji keandalan pengodean."),
             first=("First step: tell us your research question. We reply with the part of the data that fits it and the codebook.",
                    "Langkah awal: beri tahu kami pertanyaan penelitian anda. Kami membalas dengan bagian data yang sesuai dan buku kode (codebook)-nya."),
             get=("You get documented open data with a DOI, help from the people who built it, and co-authorship when you share the work.",
                  "Anda mendapat data terbuka yang terdokumentasi dengan DOI, bantuan dari orang-orang yang membangunnya, dan kepengarangan bersama bila anda ikut mengerjakannya."),
             why=("Why it matters: most comparative work on migration law still draws on Europe and North America. These courts are rarely studied side by side.",
                  "Mengapa penting: sebagian besar kajian perbandingan hukum migrasi masih bertumpu pada Eropa dan Amerika Utara. Pengadilan-pengadilan ini jarang dikaji secara berdampingan."),
             btn=("Tell us your question", "Sampaikan pertanyaan anda"), choice="research"),
        dict(id="law-schools", k="III",
             h=("Bring your law school or class", "Ajak fakultas hukum atau kelas anda"),
             who=("For lecturers, clinic supervisors and deans, wherever your faculty is.",
                  "Untuk dosen, pembimbing klinik hukum, dan dekan, di mana pun fakultas anda berada."),
             do=("A seminar or clinic takes one country or one court for a term. Students read and code real decisions under your supervision, using our open course outlines.",
                 "Satu seminar atau klinik hukum mengambil satu negara atau satu pengadilan selama satu semester. Mahasiswa membaca dan mengodekan putusan nyata di bawah bimbingan anda, dengan memakai garis besar mata kuliah kami yang terbuka."),
             first=("First step: tell us the course and the term. We suggest a country or court that fits your students' languages.",
                    "Langkah awal: beri tahu kami mata kuliah dan semesternya. Kami mengusulkan negara atau pengadilan yang sesuai dengan bahasa yang dikuasai mahasiswa anda."),
             get=("You get ready teaching material, real research tasks, each student credited in the data, and a written agreement (MoU) if your faculty wants one.",
                  "Anda mendapat bahan ajar yang siap pakai, tugas penelitian yang nyata, nama setiap mahasiswa dicantumkan dalam data, dan perjanjian tertulis (MoU) bila fakultas anda menghendakinya."),
             why=("Why it matters: students learn how courts reason by reading the judgments themselves, and their work stays in use after the term ends.",
                  "Mengapa penting: mahasiswa belajar cara pengadilan bernalar dengan membaca sendiri putusannya, dan hasil kerja mereka tetap dipakai setelah semester berakhir."),
             btn=("Tell us about your course", "Ceritakan mata kuliah anda"), choice="law-school",
             more=("See the course outlines", "Lihat garis besar mata kuliah", "/courses/")),
        dict(id="organisations", k="IV",
             h=("NGOs, unions and public bodies", "LSM, serikat pekerja, dan lembaga publik"),
             who=("For legal aid groups, shelters, migrant worker unions, ministries, embassies and international organizations.",
                  "Untuk lembaga bantuan hukum, rumah aman (shelter), serikat pekerja migran, kementerian, kedutaan, dan organisasi internasional."),
             do=("Use our country data in casework or policy work, ask for a short brief on one country or one problem, or invite us to show your staff how to use the databases.",
                 "Menggunakan data negara kami dalam penanganan perkara atau penyusunan kebijakan, meminta ringkasan singkat tentang satu negara atau satu masalah, atau mengundang kami untuk menunjukkan kepada staf anda cara memakai basis data ini."),
             first=("First step: tell us the country and the question. We reply with what our data holds on it.",
                    "Langkah awal: beri tahu kami negara dan pertanyaannya. Kami membalas dengan apa yang ada dalam data kami tentang hal itu."),
             get=("You get the laws and rulings in one place with links to the official texts, free to use with credit, and a partner badge for your website.",
                  "Anda mendapat undang-undang dan putusan di satu tempat dengan tautan ke teks resminya, bebas dipakai dengan menyebut sumbernya, dan lencana mitra untuk situs anda."),
             why=("Why it matters: a worker's case often turns on a ruling from another country, and finding it should take minutes, not weeks.",
                  "Mengapa penting: perkara seorang pekerja sering bergantung pada putusan dari negara lain, dan menemukannya semestinya hanya perlu beberapa menit, bukan berminggu-minggu."),
             btn=("Tell us what you need", "Sampaikan kebutuhan anda"), choice="organisation",
             more=("Partner badge and reuse terms", "Lencana mitra dan syarat pemakaian ulang", "/partners/")),
        dict(id="fund", k="V",
             h=("Fund the work", "Danai pekerjaan ini"),
             who=("For foundations, institutions and people who give.",
                  "Untuk yayasan, lembaga, dan perorangan yang ingin memberi."),
             do=("Pay for reading and coding, second coding, translation and field staff. Reading, coding and checking one decision costs about US$5 in a reader's time.",
                 "Membiayai pembacaan dan pengodean, pengodean kedua, penerjemahan, dan pendamping lapangan. Membaca, mengodekan, dan memeriksa satu putusan memerlukan waktu pembaca senilai sekitar US$5."),
             first=("First step: ask for our costed plan and timeline.",
                    "Langkah awal: mintalah rencana kami beserta anggaran dan jadwalnya."),
             get=("You get a clear plan, and reports with every figure counted from the open data. IMR does not take payments on this website.",
                  "Anda mendapat rencana yang jelas, dan laporan yang setiap angkanya dihitung dari data terbuka. IMR tidak menerima pembayaran melalui situs ini."),
             why=("Why it matters: each decision that is read becomes evidence that workers, families and their lawyers can use.",
                  "Mengapa penting: setiap putusan yang dibaca menjadi bukti yang dapat dipakai pekerja, keluarga, dan pengacara mereka."),
             btn=("Ask for the plan", "Minta rencananya"), choice="fund",
             more=("What we have built", "Apa yang telah kami bangun", "/impact/")),
        dict(id="quick", k="VI",
             h=("Ten minutes, no sign-up", "Sepuluh menit, tanpa mendaftar"),
             who=("For anyone who visits the site.", "Untuk siapa saja yang mengunjungi situs ini."),
             do=("Share a page with someone who needs it, cite the data in your work, or tell us about a mistake, a broken link or a new ruling you read about.",
                 "Membagikan halaman kepada orang yang membutuhkannya, mengutip data dalam karya anda, atau memberi tahu kami tentang kekeliruan, tautan yang rusak, atau putusan baru yang anda baca."),
             first=None,
             get=("Every correction improves the data for everyone who uses it.",
                  "Setiap koreksi memperbaiki data bagi semua orang yang memakainya."),
             why=None,
             btn=("Report a mistake or a new ruling", "Laporkan kekeliruan atau putusan baru"), choice="correction",
             more=("How to cite and reuse", "Cara mengutip dan memakai ulang", "/partners/")),
    ]
    out = []
    for c in cards:
        if c.get("href"):
            b = f'<a class="gp-btn" href="{c["href"]}" data-wk="{c["id"]}">{t(*c["btn"])}</a>'
        else:
            b = f'<a class="gp-btn" href="#form" data-wk="{c["id"]}" data-choice="{c["choice"]}">{t(*c["btn"])}</a>'
        if c.get("more"):
            me, mi, mh = c["more"]
            b += f'<a class="gp-btn ghost" href="{mh}">{t(me, mi)}</a>'
        first = f'<p class="wk-first">{t(*c["first"])}</p>' if c["first"] else ""
        why = f'<p class="wk-why">{t(*c["why"])}</p>' if c["why"] else ""
        out.append(f'''<div class="gp-card wk-card" id="{c["id"]}"><p class="wk-k">{c["k"]}</p><h3>{t(*c["h"])}</h3>
<p class="wk-who">{t(*c["who"])}</p><p>{t(*c["do"])}</p>{first}<p>{t(*c["get"])}</p>{why}<p class="wk-btns">{b}</p></div>''')
    return f"""<section class="gp-sec" id="choose"><span id="help"></span><h2>{t("Choose how you would like to take part", "Pilih cara anda ingin ikut serta")}</h2>
<p><span>{t("You would join a team that so far comes from many linguistic backgrounds and reads the law in ten languages, and we still need more. Every language you bring adds to what we can read.", "Anda akan bergabung dengan tim yang sejauh ini berasal dari beragam latar belakang bahasa dan membaca hukum dalam sepuluh bahasa, dan kami masih membutuhkan lebih banyak lagi. Setiap bahasa yang anda kuasai menambah hukum yang dapat kami baca.")}</span> <span>{t("We have hosted law students from Cornell, Duke and Oxford, among others, as well as students from universities in Australia and Indonesia.", "Kami pernah menerima mahasiswa hukum dari, antara lain, Cornell, Duke, dan Oxford, serta mahasiswa dari berbagai universitas di Australia dan Indonesia.")}</span> <a href="/people.html#alumni">{t("Meet our alumni →", "Kenali alumni kami →")}</a></p>
<div class="gp-grid wk-grid">
{"".join(out)}
</div>
</section>
"""


def form_block():
    opts = "".join(f'<label class="opt"><input type="radio" name="choice" value="{k}" required>{t(e, i)}</label>'
                   for k, e, i in FORM_CHOICES)
    return f"""<section class="gp-sec" id="form"><h2>{t("Tell us in two minutes", "Sampaikan kepada kami dalam dua menit")}</h2>
<p>{t("One short form for every way of working with us. Want to volunteer or intern? Use the", "Satu formulir singkat untuk setiap cara bekerja sama dengan kami. Ingin menjadi relawan atau magang? Gunakan")} <a href="/support/volunteer/">{t("volunteer and internship sign-up", "formulir pendaftaran relawan dan magang")}</a>{t(", which asks about your languages and time.", ", yang menanyakan bahasa dan waktu anda.")}</p>
<form class="wk-form" name="work-with-us" method="POST" action="/support/thanks/" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="work-with-us">
<p class="wk-hide"><label>Leave this empty <input name="bot-field"></label></p>
<fieldset><legend>{t("How would you like to work with us?", "Bagaimana anda ingin bekerja sama dengan kami?")}</legend>{opts}</fieldset>
<label>{t("Your name", "Nama anda")}<input type="text" name="name" required autocomplete="name"></label>
<label>{t("Email", "Email")}<input type="email" name="email" required autocomplete="email"></label>
<label>{t("University or organization", "Universitas atau organisasi")}<small>{t("Optional", "Tidak wajib")}</small><input type="text" name="organisation" autocomplete="organization"></label>
<label>{t("Country", "Negara")}<small>{t("Optional", "Tidak wajib")}</small><input type="text" name="country" autocomplete="country-name"></label>
<label>{t("In one or two sentences, what would you like to do?", "Dalam satu atau dua kalimat, apa yang ingin anda lakukan?")}<small>{t("For example: a question for your research, the course and term, the country you work on, or the page with the mistake.", "Misalnya: pertanyaan penelitian anda, mata kuliah dan semesternya, negara yang anda tangani, atau halaman yang memuat kekeliruan.")}</small><textarea name="message" required></textarea></label>
<p class="wk-note">{t("We use your details only to reply to you. Please do not write about anyone's legal case here. If you need help yourself, use the", "Kami memakai data anda hanya untuk membalas anda. Mohon jangan menulis tentang perkara hukum seseorang di sini. Bila anda sendiri memerlukan bantuan, gunakan")} <a href="/legal-clinic/">{t("Legal Clinic", "Klinik Hukum")}</a>{t(".", ".")}</p>
<button type="submit" class="gp-btn">{t("Send", "Kirim")}</button>
</form>
<h3 class="wk-next-h">{t("What happens next", "Apa yang terjadi selanjutnya")}</h3>
<ol class="wk-next">
<li>{t("You send the form. It takes about two minutes.", "Anda mengirim formulir. Hanya perlu sekitar dua menit.")}</li>
<li>{t("We reply by email, usually within two weeks, with one small first step that fits what you chose.", "Kami membalas melalui email, biasanya dalam dua minggu, dengan satu langkah awal yang kecil yang sesuai dengan pilihan anda.")}</li>
<li>{t("If it works for both sides, we agree the rest in writing: a task plan, a course plan, a written agreement or a grant.", "Bila cocok bagi kedua pihak, kami menyepakati selebihnya secara tertulis: rencana tugas, rencana mata kuliah, perjanjian tertulis, atau hibah.")}</li>
</ol>
<p class="gp-note">{t("You can also write to secretariat@theimr.org. A small team answers every message, by email only.", "Anda juga dapat menulis ke secretariat@theimr.org. Tim kecil kami menjawab setiap pesan, hanya melalui email.")}</p>
</section>
"""


WK_CSS = """<style>
.wk-grid{grid-template-columns:repeat(auto-fill,minmax(min(300px,100%),1fr))}
.wk-card{display:flex;flex-direction:column;scroll-margin-top:90px}
.wk-card p{font-size:15.5px}
.wk-k{margin:0!important;font-size:12.5px!important;letter-spacing:.14em;color:#A4492A;font-weight:600}
.wk-who{color:#3D5A4D;font-style:italic}
.wk-first{background:#F3EBDD;border-left:3px solid #D9A21B;padding:6px 10px;border-radius:0 4px 4px 0}
.wk-why{color:#3D5A4D;font-size:14.5px!important}
.wk-btns{margin-top:auto!important;padding-top:6px}
.wk-card:target,.wk-card.wk-on{box-shadow:0 0 0 3px #D9A21B}
#form{scroll-margin-top:80px}
.wk-form{display:grid;gap:16px;max-width:640px;margin-top:16px}
.wk-form label,.wk-form legend{font-weight:600;font-size:16px}
.wk-form small{display:block;font-weight:400;color:#3D5A4D;font-size:14px}
.wk-form input[type=text],.wk-form input[type=email],.wk-form textarea{display:block;width:100%;box-sizing:border-box;margin-top:6px;padding:11px 12px;font:inherit;font-size:17px;border:1px solid #8DA79B;background:#FFFFFF;color:#172D24;border-radius:4px}
.wk-form textarea{min-height:96px}
.wk-form fieldset{border:1px solid #B2C7BC;border-radius:6px;padding:10px 14px;margin:0}
.wk-form .opt{display:flex;gap:10px;align-items:flex-start;font-weight:400;padding:6px 0}
.wk-form .opt input{margin-top:4px;width:18px;height:18px;flex:none}
.wk-form button{border:0;cursor:pointer;justify-self:start;font-size:17px;padding:11px 22px}
.wk-hide{position:absolute;left:-9999px}
.wk-note{font-size:14.5px;color:#3D5A4D;margin:0}
.wk-next{margin:8px 0 0;padding-left:22px}
.wk-next li{margin:6px 0}
.wk-next-h{margin-top:28px}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .wk-first{background:#3A3124}:root:not([data-theme="light"]) .wk-who,:root:not([data-theme="light"]) .wk-why,:root:not([data-theme="light"]) .wk-note,:root:not([data-theme="light"]) .wk-form small{color:#D8CDBA}}
:root[data-theme="dark"] .wk-first{background:#3A3124}:root[data-theme="dark"] .wk-who,:root[data-theme="dark"] .wk-why,:root[data-theme="dark"] .wk-note,:root[data-theme="dark"] .wk-form small{color:#D8CDBA}
</style>"""

# A card's button picks its choice in the form (also from /support/?choice=research or #research links),
# and GoatCounter counts the pick and the send: event/work-with-us/pick/<id>, event/work-with-us/sent/<choice>.
WK_JS = """<script>
(function(){
function gc(p,ti){try{if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:p,title:ti,event:true});}catch(e){}}
function pick(v){var r=document.querySelector('.wk-form input[name=choice][value="'+v+'"]');if(r)r.checked=true;}
var CARD={research:'research','law-schools':'law-school',organisations:'organisation',fund:'fund',quick:'correction'};
try{var q=new URLSearchParams(location.search).get('choice');if(q)pick(q);}catch(e){}
var h=location.hash.slice(1);if(CARD[h])pick(CARD[h]);
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-wk]');if(!a)return;
gc('event/work-with-us/pick/'+a.getAttribute('data-wk'),'Work with us: card button '+a.getAttribute('data-wk'));
var c=a.getAttribute('data-choice');if(c){pick(c);document.querySelectorAll('.wk-card.wk-on').forEach(function(x){x.classList.remove('wk-on');});}
},true);
var f=document.querySelector('.wk-form');if(f)f.addEventListener('submit',function(){var r=f.querySelector('input[name=choice]:checked');gc('event/work-with-us/sent/'+(r?r.value:'none'),'Work with us form sent');});
})();
</script>"""


def thanks_page():
    tpl = TEMPLATE.read_text(encoding="utf-8")
    head, rest = tpl.split("</header>", 1)
    tail = rest[rest.index("</main>"):]
    head = (head.replace("Impact · Institute for Migrant Rights", "Thank you · Institute for Migrant Rights")
                .replace('href="https://theimr.org/impact/"', 'href="https://theimr.org/support/thanks/"')
                .replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1))
    t("Thank you · Institute for Migrant Rights", "Terima kasih · Institute for Migrant Rights")
    tail = tail.replace('<script src="/assets/lang.js" defer></script>',
                        '<script src="/assets/lang-support.js" defer></script>\n<script src="/assets/lang.js" defer></script>', 1)
    main = f"""<section class="gp gp-hero"><p class="gp-eb">{t("Work with us", "Bekerja sama dengan kami")}</p>
<h1>{t("Thank you, we have your message", "Terima kasih, pesan anda sudah kami terima")}</h1>
<p>{t("We reply by email, usually within two weeks, with one small first step that fits what you chose. If you do not hear from us, please check your spam folder or write to secretariat@theimr.org.", "Kami membalas melalui email, biasanya dalam dua minggu, dengan satu langkah awal yang kecil yang sesuai dengan pilihan anda. Bila anda belum menerima kabar dari kami, mohon periksa folder spam anda atau tulis ke secretariat@theimr.org.")}</p>
<p class="sp-cta"><a class="gp-btn" href="/court-decisions/">{t("Explore the decisions", "Telusuri putusannya")}</a><a class="gp-btn ghost" href="/support/">{t("Back to Work with us", "Kembali ke Bekerja sama dengan kami")}</a></p></section>
"""
    return head + "</header>\n<main id=\"support-thanks\">\n" + main + "\n" + tail


def body():
    pct_unchecked = pct(UNCHECKED, N)
    pct_nogroup = pct(NO_GROUP, N)
    hero = f"""<section class="gp gp-hero"><p class="gp-eb">{t("Work with us", "Bekerja sama dengan kami")}</p>
<h1>{t("How would you like to work with us?", "Bagaimana anda ingin bekerja sama dengan kami?")}</h1>
<p>{t(f"We have gathered {en(N)} court decisions on migrant workers, from {COUNTRIES} countries and {COURTS} courts and bodies, and {pct_unchecked}% of them still have to be read by a person. Pick the way that fits you. Each one starts with a short form and one small first step, and most can be done from anywhere.",
      f"Kami telah menghimpun {idn(N)} putusan pengadilan tentang pekerja migran, dari {COUNTRIES} negara dan {COURTS} pengadilan serta badan, dan {pct_unchecked}% di antaranya masih harus dibaca oleh manusia. Pilihlah cara yang sesuai bagi anda. Setiap cara dimulai dengan formulir singkat dan satu langkah awal yang kecil, dan sebagian besar dapat dikerjakan dari mana saja.")}</p>
<p class="sp-cta"><a class="gp-btn" href="#choose">{t("See the ways to take part", "Lihat cara untuk ikut serta")}</a><a class="gp-btn ghost" href="#why">{t("Why we need you", "Mengapa kami membutuhkan anda")}</a></p></section>
<div class="gp">
""" + paths_block() + form_block()

    s1 = f"""<section class="gp-sec" id="why"><h2>{t("Why we need you", "Mengapa kami membutuhkan anda")}</h2>
<p>{t("The rest of this page shows what the collection holds and how much is still to be read. Every number is counted from the open data each time the site is published.", "Bagian selanjutnya dari halaman ini menunjukkan isi koleksi dan berapa banyak yang masih harus dibaca. Setiap angka dihitung dari data terbuka setiap kali situs diterbitkan.")}</p></section>
<section class="gp-sec" id="growing"><p class="gp-num">I</p><h2>{t("Migration case law is growing fast", "Putusan pengadilan tentang migrasi bertambah dengan cepat")}</h2>
<p>{t(f"Only {en(PRE2000)} of the decisions we hold are from before 2000{', fewer than the ' + en(N_PREV) + ' from ' + str(PREV) + ' alone' if N_PREV > PRE2000 else ''}. {en(D2020)} are from the 2020s, and the decade is not over. Courts in countries of destination and of origin now decide more migrant-worker cases every year, and they publish more of them.",
      f"Hanya {idn(PRE2000)} putusan dalam koleksi kami berasal dari sebelum tahun 2000{', lebih sedikit daripada ' + idn(N_PREV) + ' putusan dari tahun ' + str(PREV) + ' saja' if N_PREV > PRE2000 else ''}. Sebanyak {idn(D2020)} putusan berasal dari 2020-an, padahal dasawarsa ini belum berakhir. Pengadilan di negara tujuan maupun negara asal kini memutus lebih banyak perkara pekerja migran setiap tahun, dan juga menerbitkan lebih banyak putusannya.")}</p>
<p>{t("Part of the gap comes from access: older judgments are less often online, so we find fewer of them. Even so, the rise is steep enough to show that this body of law is still taking shape. That makes now the right time to read it carefully and to make it usable, while the patterns are forming and before they set.",
      "Sebagian kesenjangan ini disebabkan oleh akses: putusan lama lebih jarang tersedia secara daring, sehingga kami menemukan lebih sedikit putusan lama. Meskipun demikian, kenaikannya cukup tajam untuk menunjukkan bahwa hukum ini masih terus terbentuk. Karena itu, sekaranglah saat yang tepat untuk membacanya dengan cermat dan membuatnya dapat digunakan, selagi polanya masih terbentuk dan belum mengeras.")}</p>
{chart_years()}
</section>"""

    prot_pre, prot_now = pct(THEME_N["pre", "prot"], PRE2000), pct(THEME_N["2020", "prot"], D2020)
    s2 = f"""<section class="gp-sec" id="topics"><p class="gp-num">II</p><h2>{t("What courts are being asked", "Apa yang diajukan ke pengadilan")}</h2>
<p>{t(f"The questions are changing as well as the numbers. Asylum and protection from return touched {prot_pre}% of the decisions from before 2000 and {prot_now}% of those from the 2020s. Residence, permits and removal remain the largest group, while pay, injury, recruitment and forced labor run steadily through every decade. Whether these shifts hold up once each decision is read is exactly what the coding work will tell us.",
      f"Yang berubah bukan hanya jumlahnya, melainkan juga pertanyaannya. Suaka dan perlindungan dari pemulangan paksa menyentuh {prot_pre}% putusan dari sebelum tahun 2000 dan {prot_now}% putusan dari 2020-an. Izin tinggal, izin kerja, dan pengusiran tetap menjadi kelompok terbesar, sedangkan upah, cedera, perekrutan, dan kerja paksa muncul secara ajek di setiap dasawarsa. Apakah pergeseran ini tetap terlihat setelah setiap putusan dibaca, itulah yang akan ditunjukkan oleh pekerjaan pengodean.")}</p>
{chart_themes()}
{chart_forums()}
{chart_regions()}
</section>"""

    s3 = f"""<section class="gp-sec" id="read"><p class="gp-num">III</p><h2>{t("How much has been read so far", "Berapa banyak yang sudah dibaca")}</h2>
<p>{t(f"{pct_unchecked}% of the decisions are listed with only a name, court, year and topic. Until a person reads them, they cannot tell anyone what courts actually decide, which arguments work, or for whom.",
      f"Sebanyak {pct_unchecked}% putusan baru tercatat dengan nama, pengadilan, tahun, dan topik saja. Selama belum dibaca oleh manusia, putusan itu belum dapat memberi tahu siapa pun apa yang sebenarnya diputus pengadilan, argumen mana yang berhasil, atau bagi siapa.")}</p>
{chart_reading()}
<div class="gp-grid">
{stat(en(CODED), idn(CODED), "decisions read and coded", "putusan telah dibaca dan dikodekan",
      f"{en(SECONDARY)} from summaries and other secondary sources, {en(CHECKED)} checked line by line against the judgment.",
      f"{idn(SECONDARY)} dari ringkasan dan sumber sekunder lain, {idn(CHECKED)} diperiksa baris demi baris terhadap teks putusan.")}
{stat(en(KNOWN), idn(KNOWN), "decisions with a known outcome", "putusan yang hasilnya diketahui",
      f"The worker side won {en(WON)} and lost {en(LOST)}. This is preliminary: {en(KNOWN_ON_UNCHECKED)} of these outcomes sit on entries not yet checked.",
      f"Pihak pekerja menang dalam {idn(WON)} putusan dan kalah dalam {idn(LOST)} putusan. Angka ini masih sementara: {idn(KNOWN_ON_UNCHECKED)} di antaranya berasal dari entri yang belum diperiksa.")}
{stat(f"{pct_nogroup}%", f"{pct_nogroup}%", "with no worker group recorded", "belum mencatat kelompok pekerja",
      "Without it we cannot yet say how courts treat domestic workers, farmworkers or seafarers as groups.",
      "Tanpa data ini, kami belum dapat mengatakan bagaimana pengadilan memperlakukan pekerja rumah tangga, pekerja pertanian, atau pelaut sebagai kelompok.")}
{stat(en(ID_PENDING), idn(ID_PENDING), "Indonesian summaries still to be written", "ringkasan bahasa Indonesia yang masih harus ditulis",
      "For workers, families and field staff who read Indonesian, a decision without a summary is closed to them.",
      "Bagi pekerja, keluarga, dan pendamping lapangan yang membaca bahasa Indonesia, putusan tanpa ringkasan masih tertutup bagi mereka.")}
</div>
</section>"""

    s4 = f"""<section class="gp-sec" id="makes-possible"><p class="gp-num">IV</p><h2>{t("What your support makes possible", "Apa yang dimungkinkan oleh dukungan anda")}</h2>
<div class="gp-grid">
{card("Reading and coding decisions", "Membaca dan mengodekan putusan",
      "A trained reader opens each judgment, records the facts, the worker group, the arguments made for the worker and what the court decided, using one public codebook.",
      "Pembaca terlatih membuka setiap putusan, lalu mencatat fakta, kelompok pekerja, argumen yang diajukan untuk pekerja, dan putusan pengadilan, dengan satu buku kode (codebook) yang terbuka untuk umum.")}
{card("Second coding for reliability", "Pengodean kedua untuk keandalan",
      "About one decision in five is coded again, blind, by a second reader. Agreement is measured (Cohen's kappa), so others can judge how far to trust the data.",
      "Sekitar satu dari lima putusan dikodekan ulang secara buta (blind) oleh pembaca kedua. Tingkat kesesuaiannya diukur (Cohen's kappa), sehingga pihak lain dapat menilai seberapa jauh data ini dapat dipercaya.")}
{card("Summaries in Indonesian", "Ringkasan dalam bahasa Indonesia",
      "Plain summaries in Indonesian, checked by a second person, so that the decisions reach the people they are about.",
      "Ringkasan sederhana dalam bahasa Indonesia, yang diperiksa oleh orang kedua, agar putusan itu sampai kepada orang-orang yang dibicarakannya.")}
{card("Field staff", "Pendamping lapangan",
      "IMR's field staff work directly with migrant workers and families. Most are not lawyers. Support pays for their time, training and printed guides.",
      "Pendamping lapangan IMR bekerja langsung dengan pekerja migran dan keluarganya. Sebagian besar dari mereka bukan pengacara. Dukungan anda membiayai waktu, pelatihan, dan buku panduan cetak mereka.")}
{card("Guides in the languages workers speak", "Panduan dalam bahasa para pekerja",
      "Plain flyers and the field staff booklet in the languages migrants and their families use, starting with Indonesian, Chinese, Sundanese and Javanese, each checked by a native speaker before it goes out. More languages need translators, reviewers and funding.",
      "Selebaran sederhana dan buku saku pendamping lapangan dalam bahasa yang digunakan pekerja migran dan keluarganya, dimulai dengan bahasa Indonesia, Mandarin, Sunda, dan Jawa, yang masing-masing diperiksa oleh penutur asli sebelum diterbitkan. Bahasa lain memerlukan penerjemah, penelaah, dan pendanaan.")}
{card("Ask IMR", "Tanya IMR",
      "The free question box on the Legal Clinic answers from our data. Each decision that is read and coded makes its answers more precise.",
      "Kotak pertanyaan gratis di Klinik Hukum menjawab berdasarkan data kami. Setiap putusan yang dibaca dan dikodekan membuat jawabannya lebih tepat.")}
{card("Full texts to download, next", "Teks lengkap untuk diunduh, berikutnya",
      "With funding, we plan to keep copies of laws and judgments for download where the source allows it, so a text stays available when an official website changes or goes offline.",
      "Bila pendanaan tersedia, kami berencana menyimpan salinan undang-undang dan putusan untuk diunduh sejauh sumbernya mengizinkan, agar teksnya tetap tersedia ketika situs resmi berubah atau tidak dapat diakses.")}
</div>
</section>"""

    s6 = f"""<section class="gp-sec" id="method"><p class="gp-num">V</p><h2>{t("How we counted", "Cara kami menghitung")}</h2>
<ul class="gp-list">
<li>{t("Every number on this page is counted from the open court decisions table each time the site is published. Nothing is estimated.", "Setiap angka di halaman ini dihitung dari tabel putusan pengadilan yang terbuka setiap kali situs diterbitkan. Tidak ada yang diperkirakan.")}</li>
<li>{t("Listed means an entry with a name, court, year and topic, still to be confirmed. Coded means read and coded from summaries and other secondary sources. Checked means compared line by line with the judgment.", "Tercatat berarti entri dengan nama, pengadilan, tahun, dan topik, yang masih harus dipastikan. Dikodekan berarti telah dibaca dan dikodekan dari ringkasan dan sumber sekunder lain. Diperiksa berarti telah dibandingkan baris demi baris dengan teks putusan.")}</li>
<li>{t("Counts by year and region follow what courts publish online and what we could reach. They describe our collection, not all the cases courts have decided.", "Jumlah menurut tahun dan kawasan mengikuti apa yang diterbitkan pengadilan secara daring dan apa yang dapat kami jangkau. Angka ini menggambarkan koleksi kami, bukan seluruh perkara yang pernah diputus pengadilan.")}</li>
<li>{t("We do not rank countries.", "Kami tidak memeringkat negara.")}</li>
</ul>
<p><a class="gp-btn ghost" href="/court-decisions/">{t("Explore the decisions", "Telusuri putusannya")}</a><a class="gp-btn ghost" href="/impact/">{t("What we have built", "Apa yang telah kami bangun")}</a></p>
</section>
</div>"""
    return hero + s1 + s2 + s3 + s4 + s6


CSS = """<style>
.sp-cta{margin-top:22px!important}
.sp-fig{margin:22px 0 0;padding:16px 18px;background:#FFFFFF;border:1px solid #B2C7BC;border-radius:6px}
.sp-title{font-weight:600;font-size:17px;line-height:1.35;margin:0 0 8px}
.sp-legend{list-style:none;margin:0 0 10px;padding:0;display:flex;flex-wrap:wrap;gap:4px 16px;font-size:14.5px;color:#2E493D}
.sp-legend li{display:flex;align-items:center;gap:6px}
.sp-legend i{display:inline-block;width:12px;height:12px;border-radius:3px;flex:none}
.sp-legend-col{flex-direction:column;margin-top:10px}
.sp-cap{margin:10px 0 0!important;font-size:14px;line-height:1.5;color:#3D5A4D}
.sp-years{position:relative;height:240px;margin:6px 0 0 38px}
.sp-gl{position:absolute;left:0;right:0;border-top:1px solid #E2D6C0;height:0}
.sp-gl em{position:absolute;right:100%;margin-right:6px;transform:translateY(-50%);font-style:normal;font-size:12px;color:#5B5446;white-space:nowrap}
.sp-cols{position:absolute;inset:0;display:flex;align-items:flex-end;gap:2px}
.sp-cols>div{flex:1;height:100%;position:relative;display:flex;flex-direction:column;justify-content:flex-end;outline:none}
.sp-stack{display:flex;flex-direction:column;justify-content:flex-end;height:100%;gap:1px}
.sp-stack i{display:block;min-height:1px}
.sp-stack i:first-child{border-radius:3px 3px 0 0}
.sp-cols>div b{position:absolute;top:100%;left:50%;transform:translateX(-50%);margin-top:4px;font-size:12px;font-weight:500;color:#5B5446}
.sp-cols>div:hover .sp-stack,.sp-cols>div:focus .sp-stack{opacity:.75}
.sp-last .sp-stack{background:repeating-linear-gradient(135deg,transparent 0 3px,rgba(0,0,0,.06) 3px 5px)}
.sp-years+.sp-cap{margin-top:30px!important}
.sp-panels{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(220px,100%),1fr));gap:14px}
.sp-panel p{margin:0 0 6px!important;font-size:15px;font-weight:600;line-height:1.3;min-height:2.6em}
.sp-mini{display:flex;align-items:flex-end;gap:6px;height:130px;border-bottom:1px solid #C9B898;padding-top:18px}
.sp-mini>div{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;position:relative;outline:none}
.sp-mini span{display:block;width:100%;background:#A4492A;border-radius:3px 3px 0 0}
.sp-mini em{font-style:normal;font-size:13px;font-weight:600;margin-bottom:2px}
.sp-mini b{position:absolute;top:100%;margin-top:4px;font-size:11.5px;font-weight:500;color:#5B5446;white-space:nowrap}
.sp-mini+*{margin-top:0}
.sp-panel{padding-bottom:22px}
.sp-hbars{display:grid;gap:8px}
.sp-hrow{display:grid;grid-template-columns:96px 1fr 52px;align-items:center;gap:8px;font-size:14px}
.sp-hrow b{font-weight:500;color:#3E463A}
.sp-hrow small{text-align:right;color:#5B5446;font-size:13px}
.sp-hbar,.sp-read{display:flex;gap:2px;height:26px}
.sp-hbar i,.sp-read i{display:flex;align-items:center;justify-content:center;outline:none}
.sp-hbar i:first-child,.sp-read i:first-child{border-radius:4px 0 0 4px}
.sp-hbar i:last-child,.sp-read i:last-child{border-radius:0 4px 4px 0}
.sp-hbar em{font-style:normal;font-size:12px;font-weight:600}
.sp-read{height:34px}
.sp-table{margin-top:10px;font-size:14.5px}
.sp-table summary{cursor:pointer;color:#1E6B4A;font-weight:600}
.sp-table table{border-collapse:collapse;margin-top:8px;width:100%;font-size:14px;font-variant-numeric:tabular-nums}
.sp-table th,.sp-table td{border-bottom:1px solid #E2D6C0;padding:4px 8px;text-align:right}
.sp-table th:first-child,.sp-table td:first-child{text-align:left}
.sp-table{overflow-x:auto}
#sp-tip{position:fixed;z-index:80;pointer-events:none;max-width:280px;padding:7px 10px;border-radius:6px;background:#2E2116;color:#FFFFFF;font:14px/1.4 'Figtree',system-ui,sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.2)}
@media (max-width:560px){.sp-years{height:200px}.sp-hrow{grid-template-columns:78px 1fr 44px}.sp-cols>div b{font-size:10.5px}}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .sp-fig{background:#2A241C;border-color:#5B5446}:root:not([data-theme="light"]) .sp-legend,:root:not([data-theme="light"]) .sp-cap,:root:not([data-theme="light"]) .sp-hrow b,:root:not([data-theme="light"]) .sp-hrow small,:root:not([data-theme="light"]) .sp-gl em,:root:not([data-theme="light"]) .sp-cols>div b,:root:not([data-theme="light"]) .sp-mini b{color:#D8CDBA}}
:root[data-theme="dark"] .sp-fig{background:#2A241C;border-color:#5B5446}:root[data-theme="dark"] .sp-legend,:root[data-theme="dark"] .sp-cap,:root[data-theme="dark"] .sp-hrow b,:root[data-theme="dark"] .sp-hrow small,:root[data-theme="dark"] .sp-gl em,:root[data-theme="dark"] .sp-cols>div b,:root[data-theme="dark"] .sp-mini b{color:#D8CDBA}
@media print{.sp-table[open] summary{display:none}#sp-tip{display:none}}
</style>"""

# One tooltip for every mark: hover, or focus with the keyboard. Text follows the page language.
TIP_JS = """<script>
(function(){var tip;function show(el){if(!tip){tip=document.createElement('div');tip.id='sp-tip';tip.setAttribute('role','tooltip');document.body.appendChild(tip);}
var id=document.documentElement.lang==='id';tip.textContent=el.getAttribute(id?'data-tip-id':'data-tip');tip.hidden=false;var r=el.getBoundingClientRect();
var x=Math.min(Math.max(8,r.left+r.width/2-140),innerWidth-288);tip.style.left=x+'px';tip.style.top=Math.max(8,r.top-tip.offsetHeight-8)+'px';}
function hide(){if(tip)tip.hidden=true;}
document.addEventListener('mouseover',function(e){var el=e.target.closest&&e.target.closest('[data-tip]');if(el)show(el);else hide();});
document.addEventListener('focusin',function(e){var el=e.target.closest&&e.target.closest('[data-tip]');if(el)show(el);else hide();});
document.addEventListener('scroll',hide,{passive:true});})();
</script>"""


def home_band():
    tops = [DEC_TOTAL[d] for d in DECADES]
    mx = max(tops)
    bars = "".join(f'<div{tip(f"{DEC_LABEL[d][0]}: {en(DEC_TOTAL[d])} decisions", f"{DEC_LABEL[d][1]}: {idn(DEC_TOTAL[d])} putusan")}><em>{num(DEC_TOTAL[d])}</em>'
                   f'<span style="height:{100 * DEC_TOTAL[d] / mx:.1f}%"></span><b>{dshort(d)}</b></div>' for d in DECADES)
    return f"""<section class="band wm-support" aria-labelledby="wm-support-h"><div class="wm-support-in">
<div class="wm-support-text"><span class="wm-k">{t("Why we need you", "Mengapa kami membutuhkan anda")}</span>
<h2 id="wm-support-h">{t(f"{en(N)} court decisions collected. {en(CODED)} read and coded so far.", f"{idn(N)} putusan pengadilan telah terhimpun. Baru {idn(CODED)} yang dibaca dan dikodekan.")}</h2>
<p>{t("Most migrant-worker case law is recent, and more arrives every year. Help us read it, so workers, families and their lawyers can use it: volunteer, bring your law school in, or fund the work.",
      "Sebagian besar putusan tentang pekerja migran masih baru, dan jumlahnya bertambah setiap tahun. Bantu kami membacanya, agar pekerja, keluarga, dan pengacara mereka dapat menggunakannya: jadilah relawan, ajak fakultas hukum anda, atau danai pekerjaan ini.")}</p>
<p><a class="btn" href="/support/">{t("Why we need you →", "Mengapa kami membutuhkan anda →")}</a> <a class="btn" href="/support/volunteer/">{t("Volunteer →", "Menjadi relawan →")}</a></p></div>
<figure class="wm-support-fig"><figcaption>{t("Decisions in the collection, by decade", "Putusan dalam koleksi, menurut dasawarsa")}</figcaption>
<div class="sp-mini wm-support-mini">{bars}</div>
<p class="sp-cap">{t("Older judgments are less often online, so part of the rise reflects access.", "Putusan lama lebih jarang tersedia secara daring, sehingga sebagian kenaikan ini mencerminkan akses.")}</p></figure>
</div></section>
""" + BAND_CSS + TIP_JS


BAND_CSS = """<style>
.wm-support-in{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:28px;align-items:center;padding:26px 0;border-top:1px solid #DCCDB4;border-bottom:1px solid #DCCDB4}
.wm-support h2{margin:6px 0 10px;font-size:clamp(24px,3.2vw,34px);line-height:1.2}
.wm-support-text p{margin:0 0 12px}
.wm-support-fig{margin:0}
.wm-support-fig figcaption{font-size:14.5px;font-weight:600;margin-bottom:4px}
.wm-support .sp-mini{display:flex;align-items:flex-end;gap:10px;height:170px;border-bottom:1px solid #C9B898;padding-top:20px}
.wm-support .sp-mini>div{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;position:relative;outline:none}
.wm-support .sp-mini span{display:block;width:100%;background:#A4492A;border-radius:4px 4px 0 0}
.wm-support .sp-mini em{font-style:normal;font-size:13.5px;font-weight:600;margin-bottom:2px}
.wm-support .sp-mini b{position:absolute;top:100%;margin-top:4px;font-size:12.5px;font-weight:500;white-space:nowrap;opacity:.8}
.wm-support .sp-cap{margin:28px 0 0;font-size:13.5px;line-height:1.45;opacity:.85}
@media (max-width:760px){.wm-support-in{grid-template-columns:1fr}}
</style>
"""


TITLE_EN = "Work with us: volunteer, intern, research or partner · Institute for Migrant Rights"
DESC_EN = ("Work with the Institute for Migrant Rights: volunteer or intern, research with our open data on migrant workers' "
           "court cases and laws, bring your law school, partner as an NGO, union or public body, or fund the work. One short form.")


def page():
    tpl = TEMPLATE.read_text(encoding="utf-8")
    head, rest = tpl.split("</header>", 1)
    tail = rest[rest.index("</main>"):]
    # Meta and og description; its Indonesian is "/support/" in tools/publish/id-descriptions.json (keep both in step).
    desc_e = DESC_EN
    head = (head.replace("Impact · Institute for Migrant Rights", TITLE_EN)
                .replace("https://theimr.org/impact/", "https://theimr.org/support/")
                .replace('"name": "Impact"', '"name": "Work with us"'))
    old_desc = "What the Institute for Migrant Rights has built and who uses it: data counted from the open databases, use counted without cookies, citations, partner sites and stories."
    head = head.replace(old_desc, desc_e)
    head = head.replace("</head>", CSS + WK_CSS + "\n</head>", 1)
    t(TITLE_EN, "Bekerja sama dengan kami: relawan, magang, penelitian, atau kemitraan · Institute for Migrant Rights")
    tail = tail.replace('<script src="/assets/lang.js" defer></script>',
                        '<script src="/assets/lang-support.js" defer></script>\n<script src="/assets/lang.js" defer></script>', 1)
    tail = tail.replace("</body>", TIP_JS + WK_JS + "\n</body>", 1)
    return head + "</header>\n<main id=\"support\">\n" + body() + "\n" + tail


LANG_JS = """/* Indonesian for the "Why we need you" page (/support/), its homepage band and its menu and footer links.
   Made by build/support-page/support.py together with the page, so the numbers always match. Loaded before /assets/lang.js. */
(function () {
  var A = %s;
  function merge(D) { D.id = D.id || {}; for (var k in A) if (!Object.prototype.hasOwnProperty.call(D.id, k)) D.id[k] = A[k]; return D; }
  if (window.SITE_I18N) { merge(window.SITE_I18N); return; }
  var d = Object.getOwnPropertyDescriptor(window, "SITE_I18N");
  if (d && d.set && d.get) {
    try { Object.defineProperty(window, "SITE_I18N", {configurable: true, enumerable: true, get: d.get, set: function (v) { d.set.call(window, v); merge(d.get.call(window)); }}); return; } catch (e) {}
  }
  var cur;
  try { Object.defineProperty(window, "SITE_I18N", {configurable: true, enumerable: true, get: function () { return cur; }, set: function (v) { cur = merge(v || {}); }}); }
  catch (e) { window.SITE_I18N = merge({}); }
})();
"""


def main():
    out = SITE / "support"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page(), encoding="utf-8")
    (out / "home-band.inc").write_text(home_band(), encoding="utf-8")
    (out / "thanks").mkdir(exist_ok=True)
    (out / "thanks" / "index.html").write_text(thanks_page(), encoding="utf-8")
    t("Support us", "Dukung kami")             # main menu link (tools/publish/18_support_page.py)
    (SITE / "assets" / "lang-support.js").write_text(
        LANG_JS % json.dumps(dict(sorted(ID.items())), ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"support page: {N:,} decisions, {CODED} coded, {len(ID)} Indonesian strings")


if __name__ == "__main__":
    main()
