"""Country profiles for the major countries of origin and destination (24 Dec 2026).

oto, 24 Dec 2026: "create country profile for major sending and receiving countries, collect all
necessary key both legal and contextual informations".

For every country in data/country-profiles/countries.csv this step puts a "Country profile at a glance"
box near the top of its page, in English (/countries/<slug>/) and Indonesian (/id/negara/<slug>/):

- People and migration: population, migrants living in the country, its people living abroad (both with
  the share of women), the largest groups of migrants there and the countries where most of its
  emigrants live, remittances received and sent (UN DESA 2024, World Bank).
- Economy and work: World Bank income group, GDP per person, UNDP Human Development Index, share of
  workers in farming, poverty, unemployment, women in the labour force.
- Key legal facts: short answers to the same questions for every country, taken word for word from
  IMR's own coding (Gulf States comparison, Southeast and East Asia, Countries of Origin, Domestic
  Workers databases), each with its legal basis. Countries IMR has not coded yet say so.

It also builds /countries/profiles/ and /id/negara/profil/: one table comparing all profiled countries,
with how they were chosen. Every figure keeps its year and source; nothing is estimated here.
The figures are collected by build/country-profiles/fetch.py. Runs after 92/93 (descriptions), so it
adds a short lead to each profiled page's meta, og and twitter descriptions, and after 90 (sitemap), so
it adds the two overview pages to sitemap.xml itself.
"""
import datetime
import html
import json
import re
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, DATA, ROOT, SITE, read_csv  # noqa: E402

sys.path.insert(0, str(ROOT / "tools" / "features"))
from countries import BY2  # noqa: E402

E = lambda x: html.escape(str(x if x is not None else ""), quote=True)
PD = DATA / "country-profiles"
START, END = "<!-- country-profile -->", "<!-- /country-profile -->"
if not (PD / "countries.csv").is_file():
    print("  country profiles: no data, skipped")
    sys.exit(0)

CTRY = read_csv(PD / "countries.csv")
CTX = defaultdict(dict)
for r in read_csv(PD / "context.csv"):
    CTX[r["iso2"]][r["indicator"]] = r
COR = defaultdict(lambda: {"from": [], "to": []})
for r in read_csv(PD / "corridors.csv"):
    COR[r["iso2"]][r["direction"]].append(r)


def name(c, L):
    if c == "VN":
        return "Vietnam"
    if c == "HK":
        return "Hong Kong"
    n = BY2.get(c)
    return (n[2] if L == "en" else n[3]) if n else c


# ---------------------------------------------------------------- number formats (EN 1,234.5 / ID 1.234,5)
def num(x, d=0, L="en"):
    s = f"{x:,.{d}f}"
    return s if L == "en" else s.replace(",", "_").replace(".", ",").replace("_", ".")


def people(v, L):
    v = float(v)
    if v >= 1e6:
        return num(v / 1e6, 1, L) + (" million" if L == "en" else " juta")
    return num(round(v, -2) if v >= 10000 else v, 0, L)


def usd(v, L):
    v = float(v)
    if v >= 1e9:
        return "US$ " + num(v / 1e9, 1, L) + (" billion" if L == "en" else " miliar")
    return "US$ " + num(v / 1e6, 0, L) + (" million" if L == "en" else " juta")


def pct(v, L, d=1):
    return num(float(v), d, L) + "%"


# ---------------------------------------------------------------- legal coding, word for word from IMR's databases
def gcc_states():
    s = (SITE / "gcc" / "gcc-data.js").read_text(encoding="utf-8").split("GCC.states = ", 1)[1]
    depth = 0
    for i, ch in enumerate(s):
        depth += ch == "["
        depth -= ch == "]"
        if depth == 0:
            break
    return {x["k"]: x for x in json.loads(re.sub(r'([{,]\s*)([A-Za-z_]\w*)\s*:', r'\1"\2":', s[:i + 1]))}


GCC = gcc_states()
LVL = {"yes": ("In place", "Ada"), "partial": ("Partly", "Sebagian"), "no": ("No", "Tidak ada"), "unclear": ("Unclear", "Belum jelas")}
FARM = {"covered": ("Covered", "Tercakup"), "separate": ("Separate regulation", "Peraturan tersendiri"),
        "excluded": ("Excluded", "Dikecualikan"), "unclear": ("Unclear", "Belum jelas")}

INST = defaultdict(list)
if (PD / "institutions.csv").is_file():
    for r in read_csv(PD / "institutions.csv"):
        INST[r["iso2"]].append(r)
FORM = "profile-suggestion"

CB_SEA = {r["feature"]: r for r in read_csv(DATA / "southeast-asia" / "codebook.csv")}
SEA = defaultdict(list)
for p in ("southeast-asia", "east-asia"):
    for r in read_csv(DATA / p / "codings.csv"):
        r["db"] = "/southeast-asia/" if p == "southeast-asia" else "/east-asia/"
        SEA[r["group"]].append(r)
# One worker group per place: the farm group where IMR coded one (this is a farmworker-law project), else the main group.
SEA_GROUP = {"MY": "MY-PLT", "TH": "TH-AGR", "SG": "SG-WP", "HK": "HK-FDH", "JP": "JP-SSW", "KR": "KR-E9", "TW": "TW-C", "BN": "BN-FW"}
GROUP_ID = {"MY-PLT": "pekerja perkebunan dan pertanian", "TH-AGR": "pekerja pertanian", "SG-WP": "pemegang Work Permit",
            "HK-FDH": "pekerja rumah tangga asing", "JP-SSW": "pekerja berketerampilan khusus (specified skilled workers)",
            "KR-E9": "nelayan pesisir dan budi daya perikanan (E-9)", "TW-C": "nelayan pesisir dan lepas pantai",
            "BN-FW": "pekerja konstruksi dan pertanian"}
SEA_FEATS = ["lab", "mob", "wage", "hours", "fees", "comp", "ins", "union", "res", "fam"]

CB_OC = {r["k"]: r for r in read_csv(DATA / "countries-of-origin" / "codebook.csv")}
OC = defaultdict(dict)
for r in read_csv(DATA / "countries-of-origin" / "codings.csv"):
    OC[r["country"]][r["feature"]] = r
OC_FEATS = ["rec", "fees", "contract", "exit", "predep", "welfare", "attache", "redress", "return"]

CB_DW = {(r["role"], r["feature"]): r for r in read_csv(DATA / "domestic-workers" / "codebook.csv")}
DW = defaultdict(dict)
for r in read_csv(DATA / "domestic-workers" / "codings.csv"):
    DW[(r["country"], r["role"])][r["feature"]] = r


def lead(label, text):
    # "Partly." in front of the explanation, unless the explanation already starts with it
    text = (text or "").strip()
    return text if text.lower().startswith(label.lower()) else (f"{label}. {text}" if text else label)


def dw_label(cb, r, L):
    lab = (cb.get("label", r["feature_name"]) if L == "en" else (cb.get("label_id") or r["feature_name"]))
    pre = "Domestic workers" if L == "en" else "Pekerja rumah tangga"
    return lab if lab.lower().startswith(pre.lower()) else f"{pre}: {lab[0].lower() + lab[1:]}"


def basis(src):
    # "Act X s. 2 · official text: https://..." -> text plus a link to the official text
    src = src or ""
    m = re.search(r"\s*·?\s*official text:\s*(https?://\S+)", src)
    if m:
        return E(src[:m.start()].strip(" ·")) + f' · <a href="{E(m.group(1))}" rel="noopener">official text</a>'
    return E(src)


def legal(c):
    """(question EN, question ID, answer EN, answer ID, legal basis HTML, database link) rows, and a note on the group coded."""
    rows, notes = [], []
    if c in GCC:
        s = GCC[c]
        rows.append(("Main labour law", "Undang-undang ketenagakerjaan utama", s["law"], s["law"], "", "/gcc/"))
        f = FARM.get(s["farm"], (s["farm"], s["farm"]))
        rows.append(("Farmworkers under the labour law", "Buruh tani dalam UU ketenagakerjaan",
                     lead(f[0], s.get('farm_t', '')), lead(f[1], s.get('farm_t_id') or s.get('farm_t', '')), "", "/gcc/"))
        for k, t, en, idn in (("mobility", "mob_t", "Changing employer without the employer’s consent", "Pindah majikan tanpa izin majikan"),
                              ("minwage", "mw_t", "Minimum wage for migrant workers", "Upah minimum bagi pekerja migran"),
                              ("wps", "wps_t", "Wage protection", "Perlindungan upah")):
            lv = LVL.get(s[k], (s[k], s[k]))
            rows.append((en, idn, lead(lv[0], s.get(t, '')), lead(lv[1], s.get(t + '_id') or s.get(t, '')), "", "/gcc/"))
        lv = LVL.get(s["union"], (s["union"], s["union"]))
        rows.append(("Trade unions allowed", "Serikat pekerja diizinkan", lv[0], lv[1], "", "/gcc/"))
        rows.append(("Where to complain", "Tempat mengadu", s["complaints"], s.get("complaints_id") or s["complaints"], "", "/gcc/"))
        if not s.get("checked"):
            notes.append(("The Gulf rows for this state rest partly on secondary sources, listed on the Gulf States page.",
                          "Baris Teluk untuk negara ini sebagian bersandar pada sumber sekunder, yang dicantumkan di halaman Negara Teluk."))
    g = SEA_GROUP.get(c)
    if g and SEA.get(g):
        by = {r["feature"]: r for r in SEA[g]}
        gname = SEA[g][0]["group_name"].split(" · ", 1)[-1]
        notes.append((f"Coded for one worker group: {gname}. Other groups are on the {SEA[g][0]['db'].strip('/').replace('-', ' ').title()} page.",
                      f"Dikodekan untuk satu kelompok pekerja: {GROUP_ID.get(g, gname)}. Kelompok lain ada di halaman {'Asia Tenggara' if 'south' in SEA[g][0]['db'] else 'Asia Timur'}."))
        for k in SEA_FEATS:
            r = by.get(k)
            if not r:
                continue
            cb = CB_SEA.get(k, {})
            v_id = cb.get("value_%s_id" % r["value"]) or r["value_label"]
            rows.append((r["feature_name"], cb.get("name_id") or r["feature_name"], r["value_label"], v_id, basis(r["source"]), r["db"]))
    if c in OC:
        for k in OC_FEATS:
            r = OC[c].get(k)
            if not r:
                continue
            cb = CB_OC.get(k, {})
            v_id = cb.get("l%s_id" % r["value"]) or r["value_label"]
            rows.append((r["feature_name"], cb.get("id") or r["feature_name"], r["value_label"], v_id, basis(r["source"]), "/countries-of-origin/"))
    d = DW.get((c, "destination"))
    if d:
        feats = (["cov", "con", "rest", "doc", "agen", "insp", "viol"] if (c in GCC or g) else
                 ["cov", "con", "wage", "pay", "hrs", "rest", "leave", "doc", "live", "mob", "fee", "agen", "insp", "disp", "soc", "viol", "org"])
        for k in feats:
            r = d.get(k)
            if not r:
                continue
            cb = CB_DW.get(("destination", k), {})
            rows.append((dw_label(cb, r, "en"), dw_label(cb, r, "id"),
                         r["value_label"], cb.get(r["value"] + "_id") or r["value_label"], basis(r["source"]), "/domestic-workers/"))
    d = DW.get((c, "origin"))
    if d:
        feats = ["home", "bil"] if c in OC else ["exit", "ocon", "ofee", "pdo", "wel", "att", "home", "bil"]
        for k in feats:
            r = d.get(k)
            if not r:
                continue
            cb = CB_DW.get(("origin", k), {})
            rows.append((dw_label(cb, r, "en"), dw_label(cb, r, "id"),
                         r["value_label"], cb.get(r["value"] + "_id") or r["value_label"], basis(r["source"]), "/domestic-workers/"))
    return rows, notes


# ---------------------------------------------------------------- the box
ROLE = {"origin": ("mainly a country of origin", "terutama merupakan negara asal"),
        "destination": ("mainly a country of destination", "terutama merupakan negara tujuan"),
        "both": ("both a country of origin and a country of destination", "merupakan negara asal sekaligus negara tujuan")}
ROLE_SHORT = {"origin": ("Origin", "Asal"), "destination": ("Destination", "Tujuan"), "both": ("Both", "Keduanya")}
DB_NAME = {"/gcc/": ("Gulf States comparison", "perbandingan Negara Teluk"), "/southeast-asia/": ("Southeast Asia database", "basis data Asia Tenggara"),
           "/east-asia/": ("East Asia database", "basis data Asia Timur"), "/countries-of-origin/": ("Countries of Origin database", "basis data Negara Asal"),
           "/domestic-workers/": ("Domestic Workers database", "basis data Pekerja Rumah Tangga")}


def src_cell(r, L):
    if not r:
        return ""
    s = r["source"].replace("World Bank, World Development Indicators", "World Bank WDI")
    if L == "id":
        s = s.replace("UN DESA, International Migrant Stock 2024", "UN DESA, Stok Migran Internasional 2024")
    return f'{E(r["year"])} · <a href="{E(r["url"])}" rel="noopener">{E(s)}</a>'


def fig_rows(c, L):
    x = CTX[c]
    T = lambda en, idn: en if L == "en" else idn
    out = []

    def add(label, value, r):
        out.append(f"<tr><th scope=\"row\">{label}</th><td>{value}</td><td class=\"g-note\">{src_cell(r, L)}</td></tr>")
    if "SP.POP.TOTL" in x:
        add(T("Population", "Jumlah penduduk"), people(x["SP.POP.TOTL"]["value"], L), x["SP.POP.TOTL"])
    pop = float(x["SP.POP.TOTL"]["value"]) if "SP.POP.TOTL" in x else None
    for k, en, idn in (("immigrants", "Migrants living here", "Migran yang tinggal di sini"),
                       ("emigrants", "Its people living abroad", "Warganya yang tinggal di luar negeri")):
        if k in x:
            v = float(x[k]["value"]); w = float(x[k + "_women"]["value"]) if k + "_women" in x else None
            extra = []
            if pop and k == "immigrants":
                extra.append(T(f"{pct(100 * v / pop, L)} of the population", f"{pct(100 * v / pop, L)} dari penduduk"))
            if w:
                extra.append(T(f"{pct(100 * w / v, L, 0)} women", f"{pct(100 * w / v, L, 0)} perempuan"))
            add(T(en, idn), people(v, L) + (f' <span class="g-note">({"; ".join(extra)})</span>' if extra else ""), x[k])
    for d, en, idn in (("from", "Largest groups of migrants here, by country of origin", "Kelompok migran terbesar di sini, menurut negara asal"),
                       ("to", "Where most of its emigrants live", "Negara tempat sebagian besar emigrannya tinggal")):
        lst = COR[c][d]
        if lst:
            items = ", ".join(f"{E(name(r['partner'], L))} {people(r['migrants_2024'], L)}" for r in lst)
            add(T(en, idn), items, {"year": "2024", "url": x.get("immigrants", x.get("emigrants", {})).get("url", ""),
                                    "source": "UN DESA, International Migrant Stock 2024"})
    if "BX.TRF.PWKR.CD.DT" in x:
        v = usd(x["BX.TRF.PWKR.CD.DT"]["value"], L)
        if "BX.TRF.PWKR.DT.GD.ZS" in x:
            sh = float(x["BX.TRF.PWKR.DT.GD.ZS"]["value"])
            v += f' <span class="g-note">({(pct(sh, L) if sh >= 0.1 else T("less than 0.1%", "kurang dari 0,1%"))} {T("of GDP", "dari PDB")})</span>'
        add(T("Money sent home by migrants (remittances received)", "Kiriman uang dari migran (remitansi diterima)"), v, x["BX.TRF.PWKR.CD.DT"])
    if "BM.TRF.PWKR.CD.DT" in x:
        add(T("Money migrants here send abroad (remittances paid)", "Uang yang dikirim migran dari sini ke luar negeri (remitansi dibayar)"),
            usd(x["BM.TRF.PWKR.CD.DT"]["value"], L), x["BM.TRF.PWKR.CD.DT"])
    people_rows = out
    out = []
    INCOME = {"Low income": "Berpendapatan rendah", "Lower middle income": "Berpendapatan menengah ke bawah",
              "Upper middle income": "Berpendapatan menengah ke atas", "High income": "Berpendapatan tinggi"}
    if "income_group" in x:
        v = x["income_group"]["value"]
        add(T("World Bank income group", "Kelompok pendapatan Bank Dunia"), E(v if L == "en" else INCOME.get(v, v)), x["income_group"])
    if "NY.GDP.PCAP.PP.KD" in x:
        add(T("GDP per person (PPP, constant 2021 international $)", "PDB per kapita (PPP, dolar internasional konstan 2021)"),
            "$ " + num(float(x["NY.GDP.PCAP.PP.KD"]["value"]), 0, L), x["NY.GDP.PCAP.PP.KD"])
    if "hdi" in x:
        v = num(float(x["hdi"]["value"]), 3, L)
        if "hdi_rank" in x:
            v += f' <span class="g-note">({T("rank", "peringkat")} {x["hdi_rank"]["value"]})</span>'
        add(T("Human Development Index (0 to 1)", "Indeks Pembangunan Manusia (0 sampai 1)"), v, x["hdi"])
    for k, en, idn in (("SL.AGR.EMPL.ZS", "Workers employed in farming, forestry and fishing", "Pekerja di pertanian, kehutanan, dan perikanan"),
                       ("SI.POV.DDAY", "People living on less than $3.00 a day (2021 prices)", "Penduduk yang hidup dengan kurang dari $3,00 per hari (harga 2021)"),
                       ("SL.UEM.TOTL.ZS", "Unemployment (share of the labour force, ILO estimate)", "Pengangguran (bagian dari angkatan kerja, perkiraan ILO)"),
                       ("SL.TLF.CACT.FE.ZS", "Women aged 15 and over in the labour force (ILO estimate)", "Perempuan usia 15 tahun ke atas dalam angkatan kerja (perkiraan ILO)")):
        if k in x:
            add(T(en, idn), pct(x[k]["value"], L), x[k])
    return people_rows, out


def table(rows, L):
    T = lambda en, idn: en if L == "en" else idn
    return (f'<div class="g-scroll"><table class="g-t cp-t"><thead><tr><th>{T("Measure", "Ukuran")}</th><th>{T("Figure", "Angka")}</th>'
            f'<th>{T("Year and source", "Tahun dan sumber")}</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table></div>")


def box(c, row, L):
    T = lambda en, idn: en if L == "en" else idn
    n = name(c, L)
    role = ROLE[row["role"]][0 if L == "en" else 1]
    h = [f'<section class="cp-box" id="profile" data-pn-skip style="border:1px solid #DCCDB4;background:#FBF7EF;border-radius:8px;padding:6px 18px 12px;margin:18px 0 22px">',
         f'<h2>{T("Country profile at a glance", "Profil negara secara sekilas")}</h2>']
    x = CTX[c]
    emi, imm = x.get("emigrants"), x.get("immigrants")
    if emi and imm:
        nt = {"PH": "the Philippines", "AE": "the United Arab Emirates"}.get(c, n) if L == "en" else n
        lead = T(f"{E(nt[0].upper() + nt[1:])} is {role} for migrants: about {people(emi['value'], L)} of its people live abroad, and about {people(imm['value'], L)} migrants live in {E(nt)} (UN DESA, mid-2024).",
                 f"{E(n)} {role} migran: sekitar {people(emi['value'], L)} warganya tinggal di luar negeri, dan sekitar {people(imm['value'], L)} migran tinggal di {E(n)} (UN DESA, pertengahan 2024).")
        h.append(f"<p>{lead}</p>")
    ppl, eco = fig_rows(c, L)
    if ppl:
        h.append(f'<h3>{T("People and migration", "Penduduk dan migrasi")}</h3>' + table(ppl, L))
    if eco:
        h.append(f'<h3>{T("Economy and work", "Ekonomi dan pekerjaan")}</h3>' + table(eco, L))
    else:
        h.append('<p class="g-note">' + T(f"The World Bank and UNDP do not publish figures for {E(n)}, so the economy figures are left out.",
                                          f"Bank Dunia dan UNDP tidak menerbitkan angka untuk {E(n)}, sehingga angka ekonomi tidak dicantumkan.") + "</p>")
    rows, notes = legal(c)
    h.append(f'<h3>{T("Key legal facts", "Fakta hukum utama")}</h3>')
    if rows:
        body = "".join(f'<tr><th scope="row">{E(r[0] if L == "en" else r[1])}</th><td>{E(r[2] if L == "en" else r[3])}</td>'
                       f'<td class="g-note">{r[4]}{" · " if r[4] else ""}<a href="{r[5]}">{E(DB_NAME[r[5]][0 if L == "en" else 1])}</a></td></tr>' for r in rows)
        h.append(f'<div class="g-scroll"><table class="g-t cp-t"><thead><tr><th>{T("Question", "Pertanyaan")}</th><th>{T("What the law says", "Isi aturan")}</th>'
                 f'<th>{T("Legal basis and IMR database", "Dasar hukum dan basis data IMR")}</th></tr></thead><tbody>{body}</tbody></table></div>')
        for en, idn in notes:
            h.append(f'<p class="g-note">{E(T(en, idn))}</p>')
        if L == "id" and any(r[2] == r[3] for r in rows):
            h.append('<p class="g-note">Sebagian jawaban dan dasar hukum masih dalam bahasa Inggris, sebagaimana dikodekan.</p>')
    else:
        h.append("<p>" + T(f"IMR has not yet coded the rules for migrant workers in {E(n)} question by question. The laws and policies we hold are listed below, with links to the official texts.",
                           f"IMR belum mengodekan aturan bagi pekerja migran di {E(n)} pertanyaan demi pertanyaan. Peraturan dan kebijakan yang kami himpun tercantum di bawah, dengan tautan ke teks resminya.") + "</p>")
    h.append(f'<h3>{T("Government bodies that deal with migration", "Lembaga pemerintah yang menangani migrasi")}</h3>')
    if INST.get(c):
        body = "".join(f'<tr><th scope="row">{E(r["name"] if L == "en" else r["name_id"])}</th><td>{E(r["what_it_does"] if L == "en" else r["what_it_does_id"])}</td>'
                       f'<td class="g-note"><a href="{E(r["url"])}" rel="noopener">{E(r["url"].split("//", 1)[1].split("/", 1)[0].replace("www.", ""))}</a></td></tr>' for r in INST[c])
        h.append(f'<div class="g-scroll"><table class="g-t cp-t"><thead><tr><th>{T("Body", "Lembaga")}</th><th>{T("What it does for migrants", "Tugasnya bagi migran")}</th>'
                 f'<th>{T("Official site", "Situs resmi")}</th></tr></thead><tbody>{body}</tbody></table></div>')
        h.append('<p class="g-note">' + T("The main national bodies only, each linked to its own site (checked 24 December 2026). For hotlines in an emergency and free legal help, see the list further down this page.",
                                          "Hanya lembaga nasional utama, masing-masing ditautkan ke situsnya sendiri (diperiksa 24 Desember 2026). Untuk hotline darurat dan bantuan hukum gratis, lihat daftar di bagian bawah halaman ini.") + "</p>")
    else:
        h.append("<p>" + T("Not listed yet. If you know the official body, please tell us in the box below.",
                           "Belum dicantumkan. Bila anda mengetahui lembaga resminya, mohon beri tahu kami melalui kotak di bawah.") + "</p>")
    h.append(form(c, n, L, page=T(f"/countries/{row['slug']}/", row.get("id_path", "/id/negara/"))))
    h.append('<p class="g-note">' + T(
        "How to read this: figures are as published by each source, with their year; IMR does not estimate or adjust them. UN DESA counts everyone living outside their country of birth (or, where only that is recorded, citizenship), so refugees and long-settled people are included, not only workers. The legal answers are IMR’s own coding of the official texts, as of the date checked in each database; they are a summary, not legal advice. Treaties are listed further down this page. ",
        "Cara membaca: angka disajikan sebagaimana diterbitkan setiap sumber, beserta tahunnya; IMR tidak memperkirakan atau menyesuaikannya. UN DESA menghitung semua orang yang tinggal di luar negara kelahirannya (atau kewarganegaraannya, bila hanya itu yang tercatat), sehingga pengungsi dan orang yang sudah lama menetap ikut terhitung, bukan hanya pekerja. Jawaban hukum adalah pengodean IMR atas teks resmi, per tanggal pemeriksaan di setiap basis data; isinya ringkasan, bukan nasihat hukum. Perjanjian internasional tercantum di bagian bawah halaman ini. ")
        + f'<a href="{T("/countries/profiles/", "/id/negara/profil/")}">{T("Compare all profiled countries →", "Bandingkan semua negara yang diprofilkan →")}</a></p>')
    h.append("</section>")
    return "".join(h)


def form(c, n, L, page=None):
    """A short suggestion box (Netlify form). Every field but the suggestion is optional."""
    T = lambda en, idn: en if L == "en" else idn
    page = page or T(f"/countries/{c.lower()}/", f"/id/negara/{c.lower()}/")
    k = f"cp-{c.lower()}-{L}"
    lab = 'style="display:block;margin:10px 0 2px;font-weight:500"'
    fld = 'style="display:block;width:100%;max-width:560px;box-sizing:border-box;padding:8px 10px;font:inherit;border:1px solid #C8BCB1;border-radius:6px;background:#fff"'
    opts = [("figures", T("A figure is wrong or out of date", "Ada angka yang salah atau usang")), ("legal", T("A legal fact is wrong or missing", "Ada fakta hukum yang salah atau kurang")),
            ("institution", T("A government body is missing or wrong", "Ada lembaga pemerintah yang kurang atau salah")),
            ("add", T("Something else this profile should show", "Hal lain yang perlu ditampilkan profil ini")), ("other", T("Other", "Lainnya"))]
    return (f'<details class="cp-suggest" data-pn-skip style="margin:16px 0 6px;padding:10px 14px;border:1px solid #DCCDB4;border-radius:8px;background:#fff">'
            f'<summary style="cursor:pointer;font-weight:600">{T("Help us improve this profile", "Bantu kami memperbaiki profil ini")} '
            f'<span style="font-weight:400">{T("(suggestions and corrections, about one minute)", "(saran dan koreksi, sekitar satu menit)")}</span></summary>'
            f'<form name="{FORM}" method="POST" action="{T("/countries/profiles/thanks/", "/id/negara/profil/terima-kasih/")}" data-netlify="true" netlify-honeypot="website">'
            f'<input type="hidden" name="form-name" value="{FORM}"><input type="hidden" name="country" value="{E(n)}"><input type="hidden" name="page" value="{E(page)}"><input type="hidden" name="language" value="{L}">'
            f'<p hidden><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></p>'
            f'<label for="{k}-about" {lab}>{T("What is it about?", "Tentang apa?")}</label><select id="{k}-about" name="about" {fld}>'
            + "".join(f'<option value="{v}">{E(t)}</option>' for v, t in opts) + '</select>'
            f'<label for="{k}-text" {lab}>{T("Your suggestion", "Saran anda")}</label><textarea id="{k}-text" name="suggestion" rows="4" required {fld} '
            f'placeholder="{E(T("For example: the labour ministry has a new name; please add the welfare fund; the source for this figure is", "Misalnya: nama kementerian tenaga kerja sudah berubah; mohon tambahkan dana kesejahteraan; sumber angka ini adalah"))}"></textarea>'
            f'<label for="{k}-src" {lab}>{T("Official source, if you have one (optional)", "Sumber resmi, bila ada (tidak wajib)")}</label><input type="text" id="{k}-src" name="source" {fld}>'
            f'<label for="{k}-credit" {lab}>{T("Your name, if you would like to be credited when we use it (optional)", "Nama anda, bila ingin disebut saat kami memakainya (tidak wajib)")}</label><input type="text" id="{k}-credit" name="credit_name" autocomplete="name" {fld}>'
            f'<label for="{k}-mail" {lab}>{T("Email, only if you want a reply (optional)", "Email, hanya bila anda ingin dibalas (tidak wajib)")}</label><input type="email" id="{k}-mail" name="email" autocomplete="email" {fld}>'
            f'<p class="g-note">{T("Please do not include personal details about your own case here. For help with a problem, use the Legal Clinic.", "Mohon jangan mencantumkan data pribadi tentang kasus anda di sini. Untuk bantuan atas suatu masalah, gunakan Klinik Hukum.")} '
            f'<a href="/legal-clinic/">{T("Legal Clinic", "Klinik Hukum")}</a></p>'
            f'<p><button type="submit" style="margin-top:8px;padding:8px 18px;font:inherit;font-weight:600;border:1.5px solid #172D24;border-radius:999px;background:transparent;cursor:pointer">{T("Send", "Kirim")}</button></p>'
            '</form></details>')


DESC = {"en": "Country profile: migration figures, the economy and key legal facts. ",
        "id": "Profil negara: angka migrasi, ekonomi, dan fakta hukum utama. "}


def lead_desc(x, L):
    for pat in (r'(<meta name="description" content=")', r'(<meta property="og:description" content=")', r'(<meta name="twitter:description" content=")'):
        x = re.sub(pat + r'(?!' + re.escape(E(DESC[L])) + ')', lambda m: m.group(1) + E(DESC[L]), x, count=1)
    return x


def put(path, content, L):
    if not path.is_file():
        print("  country profiles: missing page", path.relative_to(SITE)); return False
    x = path.read_text(encoding="utf-8")
    x = re.sub(re.escape(START) + ".*?" + re.escape(END), "", x, flags=re.S)
    m = re.search(r'<ul class="sp-facts">.*?</ul>', x, flags=re.S) or re.search(r'<p class="sp-lede">.*?</p>', x, flags=re.S)
    if not m:
        print("  country profiles: no anchor in", path.relative_to(SITE)); return False
    x = x[:m.end()] + "\n" + START + content + END + x[m.end():]
    path.write_text(lead_desc(x, L), encoding="utf-8")
    return True


done = []
for row in CTRY:
    c = row["iso2"]
    en = SITE / "countries" / row["slug"] / "index.html"
    if not en.is_file():
        print("  country profiles: no page for", c); continue
    m = re.search(r'hreflang="id" href="https://theimr\.org(/id/negara/[^"]+/)"', en.read_text(encoding="utf-8"))
    idp = SITE / m.group(1).strip("/") / "index.html" if m else None
    if m:
        row["id_path"] = m.group(1)
    if put(en, box(c, row, "en"), "en"):
        row["en_url"] = f"/countries/{row['slug']}/"
        if idp and put(idp, box(c, row, "id"), "id"):
            row["id_url"] = m.group(1)
        done.append(row)


# ---------------------------------------------------------------- the comparison page
def overview(L):
    T = lambda en, idn: en if L == "en" else idn
    src = SITE / ("countries" if L == "en" else "id/negara") / "index.html"
    x = src.read_text(encoding="utf-8")
    url = BASE + T("/countries/profiles/", "/id/negara/profil/")
    title = T("Country profiles: major countries of origin and destination", "Profil negara: negara asal dan tujuan utama")
    desc = T(f"Migration figures, economy and key legal facts for {len(done)} major countries of origin and destination of migrant workers, side by side, with official sources.",
             f"Angka migrasi, ekonomi, dan fakta hukum utama untuk {len(done)} negara asal dan tujuan utama pekerja migran, berdampingan, dengan sumber resmi.")
    head_t = [T("Country", "Negara"), T("Role", "Peran"), T("Its people abroad", "Warga di luar negeri"), T("Migrants living there", "Migran yang tinggal di sana"),
              T("Migrants, % of population", "Migran, % penduduk"), T("Remittances received", "Remitansi diterima"), T("GDP per person (PPP $)", "PDB per kapita (PPP $)"),
              T("HDI", "IPM"), T("Workers in farming", "Pekerja pertanian"), T("Legal questions coded by IMR", "Pertanyaan hukum yang dikodekan IMR")]
    trs = []
    for r in sorted(done, key=lambda r: name(r["iso2"], L)):
        c, k = r["iso2"], CTX[r["iso2"]]
        g = lambda i, f: f(k[i]["value"]) if i in k else "–"
        share = pct(100 * float(k["immigrants"]["value"]) / float(k["SP.POP.TOTL"]["value"]), L) if "immigrants" in k and "SP.POP.TOTL" in k else "–"
        link = r.get("en_url") if L == "en" else r.get("id_url", r.get("en_url"))
        trs.append(f'<tr><td><a href="{link}#profile">{E(name(c, L))}</a></td><td>{E(ROLE_SHORT[r["role"]][0 if L == "en" else 1])}</td>'
                   f'<td class="c">{g("emigrants", lambda v: people(v, L))}</td><td class="c">{g("immigrants", lambda v: people(v, L))}</td><td class="c">{share}</td>'
                   f'<td class="c">{g("BX.TRF.PWKR.CD.DT", lambda v: usd(v, L))}</td><td class="c">{g("NY.GDP.PCAP.PP.KD", lambda v: num(float(v), 0, L))}</td>'
                   f'<td class="c">{g("hdi", lambda v: num(float(v), 3, L))}</td><td class="c">{g("SL.AGR.EMPL.ZS", lambda v: pct(v, L))}</td>'
                   f'<td class="c">{len(legal(c)[0]) or "–"}</td></tr>')
    why = T("Bahrain (it completes the six Gulf states), South Korea and Taiwan (major East Asian destinations that IMR covers) and Sri Lanka (a major origin of domestic workers in the Gulf)",
            "Bahrain (melengkapi enam Negara Teluk), Korea Selatan dan Taiwan (tujuan utama di Asia Timur yang dicakup IMR), serta Sri Lanka (negara asal utama pekerja rumah tangga di Teluk)")
    body = (f'<main class="sp-main" id="sp" data-noi18n><div class="g-wrap">'
            + (f'<p class="sp-lang" lang="id"><a href="/id/negara/profil/" hreflang="id">Baca dalam bahasa Indonesia</a></p><p class="g-note"><a href="/">Home</a> › <a href="/countries/">Countries</a></p>'
               if L == "en" else
               f'<p class="sp-lang" lang="en"><a href="/countries/profiles/" hreflang="en">Read in English</a></p><p class="g-note"><a href="/id/">Beranda</a> › <a href="/id/negara/">Negara</a></p>')
            + f'<h1 class="g-h1">{E(title)}</h1><p class="sp-lede">'
            + T(f"About one in every 27 people in the world now lives outside the country they were born in (UN DESA, 2024). Most of the migrant workers IMR works with move between a small number of countries, and the rules that protect them are written in both places. This page sets the {len(done)} largest of those countries side by side: how many people leave or arrive, what the economy looks like, and what the law says. Open a country for its full profile, court decisions, laws and treaties.",
                f"Sekitar satu dari setiap 27 orang di dunia kini tinggal di luar negara kelahirannya (UN DESA, 2024). Sebagian besar pekerja migran yang didampingi IMR berpindah di antara sejumlah kecil negara, dan aturan yang melindungi mereka ditulis di kedua tempat. Halaman ini menyandingkan {len(done)} negara terbesar di antaranya: berapa banyak orang yang pergi atau datang, seperti apa ekonominya, dan apa kata hukumnya. Buka satu negara untuk profil lengkap, putusan pengadilan, peraturan, dan perjanjian internasionalnya.")
            + "</p>"
            + '<div class="g-scroll"><table class="g-t"><thead><tr>' + "".join(f"<th>{E(t)}</th>" for t in head_t) + "</tr></thead><tbody>" + "".join(trs) + "</tbody></table></div>"
            + f'<h2>{T("How the countries were chosen", "Cara memilih negara")}</h2><p>'
            + T("We took the 30 largest countries of origin and the 40 largest destinations in the UN’s count of international migrants for mid-2024 (UN DESA, International Migrant Stock 2024), kept those outside Europe and North America, which is where IMR works, and that already have an IMR country page, and added four places central to the corridors IMR follows: ",
                "Kami mengambil 30 negara asal terbesar dan 40 negara tujuan terbesar dalam hitungan PBB tentang migran internasional per pertengahan 2024 (UN DESA, International Migrant Stock 2024), mempertahankan yang berada di luar Eropa dan Amerika Utara, wilayah kerja IMR, dan yang sudah memiliki halaman negara IMR, lalu menambahkan empat tempat yang penting bagi koridor yang diikuti IMR: ")
            + E(why) + ". "
            + T("Role: “origin” when more than twice as many of its people live abroad as migrants live in it, “destination” in the opposite case, and “both” otherwise. “Legal questions coded by IMR” counts the rows in the Key legal facts table of each profile; a dash means IMR has not coded that country question by question yet.",
                "Peran: “asal” bila warganya yang tinggal di luar negeri lebih dari dua kali jumlah migran yang tinggal di sana, “tujuan” bila sebaliknya, dan “keduanya” untuk selebihnya. “Pertanyaan hukum yang dikodekan IMR” menghitung baris dalam tabel Fakta hukum utama di setiap profil; tanda pisah berarti IMR belum mengodekan negara itu pertanyaan demi pertanyaan.")
            + "</p>"
            + f'<h2>{T("Sources", "Sumber")}</h2><ul class="sp-list">'
            + '<li><a href="https://www.un.org/development/desa/pd/content/international-migrant-stock" rel="noopener">UN DESA, International Migrant Stock 2024</a></li>'
            + '<li><a href="https://data.worldbank.org/" rel="noopener">World Bank, World Development Indicators</a> ' + T("(population, remittances, GDP per person, farm employment, poverty, unemployment, women in the labour force; latest year from 2010)", "(penduduk, remitansi, PDB per kapita, pekerja pertanian, kemiskinan, pengangguran, perempuan dalam angkatan kerja; tahun terbaru sejak 2010)") + "</li>"
            + '<li><a href="https://hdr.undp.org/data-center/documentation-and-downloads" rel="noopener">UNDP, Human Development Report 2026 data</a></li>'
            + "<li>" + T("Legal facts: IMR’s own coding in the ", "Fakta hukum: pengodean IMR sendiri dalam ") + '<a href="/gcc/">' + T("Gulf States", "Negara Teluk") + '</a>, <a href="/southeast-asia/">' + T("Southeast Asia", "Asia Tenggara") + '</a>, <a href="/east-asia/">' + T("East Asia", "Asia Timur") + '</a>, <a href="/countries-of-origin/">' + T("Countries of Origin", "Negara Asal") + '</a> ' + T("and", "dan") + ' <a href="/domestic-workers/">' + T("Domestic Workers", "Pekerja Rumah Tangga") + "</a> " + T("databases.", "basis data.") + "</li></ul>"
            + f'<p class="g-note">' + T("The data behind this page: ", "Data di balik halaman ini: ") + '<a href="/country-profiles/data/context.csv">context.csv</a> · <a href="/country-profiles/data/corridors.csv">corridors.csv</a> · <a href="/country-profiles/data/countries.csv">countries.csv</a> (CC BY 4.0).</p>'
            + form("all", T("all profiled countries", "semua negara yang diprofilkan"), L, page=T("/countries/profiles/", "/id/negara/profil/"))
            + "</div></main>")
    x = re.sub(r"<main.*?</main>", lambda m: body, x, count=1, flags=re.S)
    x = re.sub(r"<title>.*?</title>", f"<title>{E(title)} · Institute for Migrant Rights</title>", x, count=1, flags=re.S)
    for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
        x = re.sub(pat, lambda m: m.group(1) + E(desc), x, count=1)
    for pat in (r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*'):
        x = re.sub(pat, lambda m: m.group(1) + E(title), x, count=1)
    old = BASE + T("/countries/", "/id/negara/")
    x = x.replace(f'<link rel="canonical" href="{old}">', f'<link rel="canonical" href="{url}">').replace(f'<meta property="og:url" content="{old}">', f'<meta property="og:url" content="{url}">')
    x = x.replace(f'hreflang="en" href="{BASE}/countries/"', f'hreflang="en" href="{BASE}/countries/profiles/"')
    x = x.replace(f'hreflang="id" href="{BASE}/id/negara/"', f'hreflang="id" href="{BASE}/id/negara/profil/"')
    x = x.replace(f'hreflang="x-default" href="{BASE}/countries/"', f'hreflang="x-default" href="{BASE}/countries/profiles/"')
    x = re.sub(r'<script type="application/ld\+json">.*?</script>', "", x, flags=re.S)  # the index's list markup does not fit this page
    out = SITE / ("countries/profiles" if L == "en" else "id/negara/profil") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(x, encoding="utf-8")
    # where the suggestion box goes after sending (not indexed)
    back = T("/countries/profiles/", "/id/negara/profil/")
    ty = re.sub(r"<main.*?</main>", lambda m: (f'<main class="sp-main" id="sp" data-noi18n><div class="g-wrap"><h1 class="g-h1">{T("Thank you", "Terima kasih")}</h1>'
                f'<p class="sp-lede">{T("We have received your suggestion. We read every one and check it against official sources before we change a profile.", "Kami telah menerima saran anda. Kami membaca setiap saran dan memeriksanya dengan sumber resmi sebelum mengubah profil.")}</p>'
                f'<p><a href="{back}">{T("Back to the country profiles", "Kembali ke profil negara")}</a></p></div></main>'), x, count=1, flags=re.S)
    ty = re.sub(r"<title>.*?</title>", f"<title>{T('Thank you', 'Terima kasih')} · Institute for Migrant Rights</title>", ty, count=1, flags=re.S)
    ty = ty.replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
    tp = out.parent / T("thanks", "terima-kasih") / "index.html"
    tp.parent.mkdir(parents=True, exist_ok=True)
    tp.write_text(ty, encoding="utf-8")
    # a link from the country index
    t = src.read_text(encoding="utf-8")
    link = (f'{START}<p class="cs-box" data-pn-skip style="border:1px solid #DCCDB4;background:#F2EADB;border-radius:8px;padding:12px 16px;margin:14px 0 18px">'
            + T(f'<b>New: country profiles.</b> Migration figures, economy and key legal facts for {len(done)} major countries of origin and destination. <a href="/countries/profiles/">Compare them →</a>',
                f'<b>Baru: profil negara.</b> Angka migrasi, ekonomi, dan fakta hukum utama untuk {len(done)} negara asal dan tujuan utama. <a href="/id/negara/profil/">Bandingkan →</a>')
            + f"</p>{END}")
    t = re.sub(re.escape(START) + ".*?" + re.escape(END), "", t, flags=re.S)
    t = re.sub(r'(<p class="sp-lede">.*?</p>)', lambda m: m.group(1) + link, t, count=1, flags=re.S)
    src.write_text(t, encoding="utf-8")
    return url


if done:
    urls = [overview("en"), overview("id")]
    sm = SITE / "sitemap.xml"
    if sm.is_file():
        xml = sm.read_text(encoding="utf-8")
        today = datetime.date.today().isoformat()
        for u in urls:
            if f"<loc>{u}</loc>" not in xml:
                xml = xml.replace("</urlset>", f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n</urlset>")
        sm.write_text(xml, encoding="utf-8")
print(f"  country profiles: {len(done)} countries (EN + ID), with the comparison page")
