"""Write site/international-standards/index.html from the /laws/ page shell.

    python3 tools/standards/build_page.py

The page reads /international-standards/standards.json (written at publish by
tools/publish/38_standards.py) through std.js. Static text carries its Indonesian
in data-id (see site/features/ft.js).
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHELL = ROOT / "site" / "laws" / "index.html"
OUT = ROOT / "site" / "international-standards" / "index.html"

TITLE = "International standards for migrant workers: decisions and laws"
DESC = ("Every court decision and national law in the IMR databases tagged to the ILO conventions, articles of the UN Migrant Workers "
        "Convention and objectives of the Global Compact for Migration that address its subject. Filters, counts and open data.")


def T(en, id_, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-id="{html.escape(id_)}">{html.escape(en)}</{tag}>'


def P(en, id_, cls=""):
    return T(en, id_, "p", cls)


METHOD = [
    ("What is tagged",
     "Apa yang ditandai",
     [("Every court decision in Migration Jurisprudence from the South and every national law in five databases (the Migration Law Atlas, "
       "Gulf States, East Asia, Southeast Asia and Countries of Origin) carries a list of the international standards that address its subject. "
       "The international and regional instruments in those databases are not tagged, because they are themselves standards.",
       "Setiap putusan pengadilan dalam Yurisprudensi Migrasi dari Selatan dan setiap undang-undang nasional di lima basis data (Atlas Hukum "
       "Migrasi, Negara-Negara Teluk, Asia Timur, Asia Tenggara dan Negara Asal) memuat daftar standar internasional yang berkaitan dengan "
       "pokok perkaranya. Instrumen internasional dan kawasan di basis data itu tidak ditandai karena instrumen itu sendiri adalah standar.")]),
    ("Which standards",
     "Standar yang dipakai",
     [("Sixteen ILO conventions and protocols: the migrant worker conventions (C97 and C143), the domestic workers convention (C189), the "
       "forced labour convention and its 2014 protocol (C29, P29), the conventions on violence and harassment (C190), private employment "
       "agencies (C181), wages (C95), discrimination (C111), termination of employment (C158), freedom of association (C87), equal treatment "
       "in accident compensation (C19), agriculture (C184, C129), seafarers (the Maritime Labour Convention, 2006) and fishers (C188). "
       "Thirty articles of the International Convention on the Protection of the Rights of All Migrant Workers and Members of Their Families "
       "(1990), and a tag for the Convention as a whole where a law ratifies or carries it out. The 23 objectives of the Global Compact for "
       "Safe, Orderly and Regular Migration (General Assembly resolution 73/195, 2018). And three other UN treaties: the Refugee Convention "
       "(1951) and the Trafficking and Smuggling Protocols (2000).",
       "Enam belas konvensi dan protokol ILO: konvensi pekerja migran (K97 dan K143), konvensi pekerja rumah tangga (K189), konvensi kerja "
       "paksa dan protokol 2014-nya (K29, P29), konvensi tentang kekerasan dan pelecehan (K190), agen penempatan kerja swasta (K181), upah "
       "(K95), diskriminasi (K111), pemutusan hubungan kerja (K158), kebebasan berserikat (K87), kesetaraan perlakuan dalam kompensasi "
       "kecelakaan kerja (K19), pertanian (K184, K129), pelaut (Konvensi Ketenagakerjaan Maritim 2006) dan awak kapal perikanan (K188). Tiga "
       "puluh pasal Konvensi Internasional tentang Perlindungan Hak-Hak Seluruh Pekerja Migran dan Anggota Keluarganya (1990), serta satu "
       "tag untuk Konvensi secara keseluruhan bila suatu undang-undang meratifikasi atau melaksanakannya. Dua puluh tiga tujuan Kesepakatan "
       "Global untuk Migrasi yang Aman, Tertib dan Teratur (resolusi Majelis Umum 73/195, 2018). Serta tiga perjanjian PBB lainnya: Konvensi "
       "Pengungsi (1951) dan Protokol Perdagangan Orang serta Protokol Penyelundupan Migran (2000)."),
      ("The Global Compact objectives make the collection comparable with work that maps migrants' rights in national law to international "
       "law and the Global Compact, such as the Migrant Rights Database developed at Cornell Law School, and with the reporting of states and "
       "UN bodies on the Compact.",
       "Tujuan Kesepakatan Global membuat koleksi ini dapat dibandingkan dengan kajian yang memetakan hak migran dalam hukum nasional terhadap "
       "hukum internasional dan Kesepakatan Global, seperti Migrant Rights Database yang dikembangkan di Cornell Law School, serta dengan "
       "laporan negara dan badan PBB tentang Kesepakatan itu.")]),
    ("How the tags are made",
     "Cara tag dibuat",
     [("The tags come from about a hundred written rules. A rule reads what a record already says, such as the coded issues, situations, "
       "sector and argument codes of a decision, or the title, subject and scheme codes of a law, and words in its title and summary. When a "
       "rule matches, it adds the standards that deal with that subject. For example, a claim for unpaid wages adds C95 (protection of wages), "
       "Article 25 of the Migrant Workers Convention (equal treatment in pay and conditions) and Objective 6 of the Global Compact (fair "
       "recruitment and decent work). Each rule, and the standards it adds, is listed in rules.csv, and each record lists the rules that "
       "matched it.",
       "Tag berasal dari sekitar seratus aturan tertulis. Setiap aturan membaca apa yang sudah tercatat, seperti isu, situasi, sektor dan kode "
       "argumen suatu putusan, atau judul, pokok bahasan dan kode skema suatu undang-undang, serta kata-kata dalam judul dan ringkasannya. "
       "Bila aturan cocok, aturan itu menambahkan standar yang mengatur pokok tersebut. Misalnya, gugatan upah yang tidak dibayar menambahkan "
       "K95 (perlindungan upah), Pasal 25 Konvensi Pekerja Migran (perlakuan setara dalam upah dan syarat kerja) dan Tujuan 6 Kesepakatan "
       "Global (perekrutan yang adil dan pekerjaan layak). Setiap aturan beserta standar yang ditambahkannya tercantum dalam rules.csv, dan "
       "setiap catatan menyebutkan aturan yang cocok dengannya."),
      ("Some standards leave groups out, and the rules follow them. Seafarers and fishers are tagged to the Maritime Labour Convention and "
       "C188 but not to the Migrant Workers Convention, C97 or C143, which exclude most of them (ICRMW Art. 3(f); C97 and C143 Art. 11(2)). "
       "Decisions only about asylum are tagged to the Refugee Convention and not to the Migrant Workers Convention or the Global Compact, "
       "which leave refugee status to other instruments. Decisions about internal migrants are not tagged to the migration instruments.",
       "Sebagian standar mengecualikan kelompok tertentu, dan aturan kami mengikutinya. Pelaut dan awak kapal perikanan ditandai dengan "
       "Konvensi Ketenagakerjaan Maritim dan K188, tetapi tidak dengan Konvensi Pekerja Migran, K97 atau K143, yang mengecualikan sebagian "
       "besar dari mereka (Pasal 3(f) ICRMW; Pasal 11(2) K97 dan K143). Putusan yang hanya tentang suaka ditandai dengan Konvensi Pengungsi, "
       "bukan dengan Konvensi Pekerja Migran atau Kesepakatan Global, yang menyerahkan status pengungsi kepada instrumen lain. Putusan "
       "tentang migran internal tidak ditandai dengan instrumen migrasi.")]),
    ("Review",
     "Pemeriksaan",
     [("The rules were drafted with AI assistance and then checked against all 257 fully coded decisions and samples of candidate "
       "decisions and laws; rules that misfired were rewritten, and single records the rules could not get right are corrected by hand in "
       "review.csv, which every rerun keeps. Tags on unchecked candidate decisions follow their guessed topic and are provisional. Researchers "
       "will confirm the tags when they check each decision against its judgment.",
       "Aturan ini disusun dengan bantuan AI, lalu diperiksa terhadap seluruh 257 putusan yang dikodekan lengkap dan sampel putusan kandidat "
       "serta undang-undang; aturan yang keliru ditulis ulang, dan catatan tunggal yang tidak dapat ditangani aturan dikoreksi secara manual "
       "dalam review.csv, yang tetap dipakai setiap kali tag dibuat ulang. Tag pada putusan kandidat yang belum diperiksa mengikuti perkiraan "
       "pokok perkaranya dan bersifat sementara. Peneliti akan mengonfirmasi tag ketika memeriksa setiap putusan terhadap teks putusannya.")]),
    ("What a tag does not say",
     "Apa yang tidak dinyatakan oleh tag",
     [("A tag says that a standard speaks to the subject of a decision or law. It does not say that the court cited the standard, that the "
       "state has ratified it, or whether the law meets it. Decision pages add the ratification status of the state where IMR's ratification "
       "data records it. The counts on this page describe the collection, not how well any state protects migrant workers, and they are not a "
       "ranking.",
       "Tag menyatakan bahwa suatu standar berkaitan dengan pokok perkara suatu putusan atau undang-undang. Tag tidak menyatakan bahwa "
       "pengadilan mengutip standar itu, bahwa negara telah meratifikasinya, atau apakah undang-undang itu memenuhinya. Halaman putusan "
       "menambahkan status ratifikasi negara bila tercatat dalam data ratifikasi IMR. Angka di halaman ini menggambarkan koleksi, bukan "
       "seberapa baik suatu negara melindungi pekerja migran, dan bukan peringkat.")]),
]

DLS = [("standards.csv", "The standards and their links (CSV)", "Daftar standar dan tautannya (CSV)"),
       ("decisions.csv", "Tags per court decision (CSV)", "Tag per putusan pengadilan (CSV)"),
       ("laws.csv", "Tags per national law (CSV)", "Tag per undang-undang nasional (CSV)"),
       ("rules.csv", "The rules (CSV)", "Aturan (CSV)"),
       ("review.csv", "Corrections by hand (CSV)", "Koreksi manual (CSV)"),
       ("codebook.csv", "Codebook (CSV)", "Buku kode (CSV)")]


def main_html():
    m = ['<main id="main" class="ft" data-noi18n>',
         '<div class="ft-wrap ft-intro">',
         T("Migration Jurisprudence from the South", "Yurisprudensi Migrasi dari Selatan", "p", "ft-eye"),
         T("International standards", "Standar internasional", "h1"),
         P("Every court decision and national law in our databases is tagged to the international standards that address its subject: "
           "ILO conventions, articles of the UN Migrant Workers Convention (1990) and objectives of the Global Compact for Migration (2018). "
           "Choose a standard to see the decisions and laws that deal with it.",
           "Setiap putusan pengadilan dan undang-undang nasional di basis data kami ditandai dengan standar internasional yang berkaitan dengan "
           "pokok perkaranya: konvensi ILO, pasal-pasal Konvensi Pekerja Migran PBB (1990) dan tujuan Kesepakatan Global untuk Migrasi (2018). "
           "Pilih satu standar untuk melihat putusan dan undang-undang yang berkaitan dengannya.", "ft-lede"),
         '</div><div class="ft-wrap">',
         '<p class="ft-flag">' + T("A tag says that a standard speaks to the subject of a decision or law. It does not say that a court cited it, that the state is bound by it, or whether the law meets it. The tags are made by rules with AI assistance.",
                                   "Tag menyatakan bahwa suatu standar berkaitan dengan pokok perkara suatu putusan atau undang-undang. Tag tidak menyatakan bahwa pengadilan mengutipnya, bahwa negara terikat olehnya, atau apakah undang-undang itu memenuhinya. Tag dibuat dengan aturan dan bantuan AI.")
         + ' <a href="#method">' + T("How the tags are made", "Cara tag dibuat") + '</a> · <a href="/ai-use/">' + T("How we use AI", "Cara kami memakai AI") + "</a></p>",
         '<form class="ft-pick" onsubmit="return false">',
         '<label>' + T("Standard", "Standar") + '<select id="st-s"></select></label>',
         '<label>' + T("Show", "Tampilkan") + '<select id="st-k"><option value="both" data-id="Putusan dan undang-undang">Decisions and laws</option>'
         '<option value="d" data-id="Putusan pengadilan">Court decisions</option><option value="l" data-id="Undang-undang nasional">National laws</option></select></label>',
         '<label>' + T("Country", "Negara") + '<select id="st-c"></select></label>',
         '<label>' + T("Search", "Cari") + '<input id="st-q" type="search" autocomplete="off"></label>',
         '</form>',
         '<p class="ft-note" id="st-count"></p><div id="st-out"></div>',
         '<section id="method" style="margin-top:40px">',
         T("Method", "Metode", "h2")]
    for h, hid, paras in METHOD:
        m.append(T(h, hid, "h3"))
        for en, id_ in paras:
            m.append(P(en, id_))
    m.append(T("Open data", "Data terbuka", "h3"))
    m.append('<p class="ft-dls">' + " · ".join(f'<a href="/international-standards/data/{f}" download>{T(en, id_)}</a>' for f, en, id_ in DLS) + "</p>")
    m.append(P("To cite: Institute for Migrant Rights (2026), International standards tags for Migration Jurisprudence from the South, https://theimr.org/international-standards/.",
               "Kutip sebagai: Institute for Migrant Rights (2026), International standards tags for Migration Jurisprudence from the South, https://theimr.org/international-standards/.", "ft-note"))
    m.append("</section></div>\n</main>")
    return "\n".join(m)


def main():
    s = SHELL.read_text(encoding="utf-8")
    old_title = re.search(r"<title>(.*?)</title>", s).group(1)
    old_desc = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
    full = f"{TITLE} · Institute for Migrant Rights"
    s = s.replace(old_title, html.escape(full, quote=False)).replace(old_desc, html.escape(DESC))
    s = s.replace("https://theimr.org/laws/", "https://theimr.org/international-standards/")
    i, j = s.index('<main id="main"'), s.index("</main>") + len("</main>")
    s = s[:i] + main_html() + s[j:]
    s = s.replace('<script src="/features/laws.js" defer></script>', '<script src="/international-standards/std.js" defer></script>')
    OUT.write_text(s, encoding="utf-8")
    print("wrote", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
