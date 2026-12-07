"""The international standards that IMR records are tagged to (written out as
data/international-standards/standards.csv by tag_standards.py).

Each entry: code, family, short label (EN, ID), full title (EN, ID), official link.
ICRMW articles have no official headings; the short labels say what the article
protects, in IMR's words. Titles of instruments are translated into Indonesian
with the English title in brackets (oto, 2026-12-03).
"""

NORMLEX = "https://normlex.ilo.org/dyn/nrmlx_en/f?p=NORMLEXPUB:12100:0::NO::P12100_ILO_CODE:"
ICRMW_URL = "https://www.ohchr.org/en/instruments-mechanisms/instruments/international-convention-protection-rights-all-migrant-workers"
GCM_URL = "https://undocs.org/en/A/RES/73/195"

FAMILIES = [
    ("ILO", "ILO conventions and protocols", "Konvensi dan protokol ILO"),
    ("ICRMW", "UN Migrant Workers Convention (1990), by article",
     "Konvensi Pekerja Migran PBB (1990), per pasal"),
    ("GCM", "Global Compact for Migration (2018), by objective",
     "Kesepakatan Global untuk Migrasi (2018), per tujuan"),
    ("UN", "Other UN treaties", "Perjanjian PBB lainnya"),
]

ILO = [
    # code, no, year, EN title, ID subject
    ("C019", 19, 1925, "Equality of Treatment (Accident Compensation) Convention", "Kesetaraan Perlakuan (Kompensasi Kecelakaan Kerja)"),
    ("C029", 29, 1930, "Forced Labour Convention", "Kerja Paksa"),
    ("P029", None, 2014, "Protocol of 2014 to the Forced Labour Convention, 1930", "Protokol 2014 atas Konvensi Kerja Paksa 1930"),
    ("C087", 87, 1948, "Freedom of Association and Protection of the Right to Organise Convention", "Kebebasan Berserikat dan Perlindungan Hak Berorganisasi"),
    ("C095", 95, 1949, "Protection of Wages Convention", "Perlindungan Upah"),
    ("C097", 97, 1949, "Migration for Employment Convention (Revised)", "Migrasi untuk Bekerja (Revisi)"),
    ("C111", 111, 1958, "Discrimination (Employment and Occupation) Convention", "Diskriminasi (Pekerjaan dan Jabatan)"),
    ("C129", 129, 1969, "Labour Inspection (Agriculture) Convention", "Pengawasan Ketenagakerjaan (Pertanian)"),
    ("C143", 143, 1975, "Migrant Workers (Supplementary Provisions) Convention", "Pekerja Migran (Ketentuan Tambahan)"),
    ("C158", 158, 1982, "Termination of Employment Convention", "Pemutusan Hubungan Kerja"),
    ("C181", 181, 1997, "Private Employment Agencies Convention", "Agen Penempatan Kerja Swasta"),
    ("C184", 184, 2001, "Safety and Health in Agriculture Convention", "Keselamatan dan Kesehatan di Sektor Pertanian"),
    ("MLC", None, 2006, "Maritime Labour Convention, 2006", "Konvensi Ketenagakerjaan Maritim 2006"),
    ("C188", 188, 2007, "Work in Fishing Convention", "Pekerjaan di Sektor Perikanan"),
    ("C189", 189, 2011, "Domestic Workers Convention", "Pekerja Rumah Tangga"),
    ("C190", 190, 2019, "Violence and Harassment Convention", "Kekerasan dan Pelecehan"),
]

# ICRMW article: short EN, short ID
ICRMW = [
    (7, "Non-discrimination in respect of rights", "Larangan diskriminasi dalam pemenuhan hak"),
    (8, "Freedom to leave any state, including one's own", "Kebebasan meninggalkan negara mana pun, termasuk negara sendiri"),
    (10, "No torture or cruel, inhuman or degrading treatment", "Larangan penyiksaan dan perlakuan kejam, tidak manusiawi atau merendahkan"),
    (11, "No slavery, servitude or forced labour", "Larangan perbudakan, perhambaan dan kerja paksa"),
    (13, "Freedom of opinion and expression", "Kebebasan berpendapat dan berekspresi"),
    (16, "Liberty and security of person; safeguards on arrest", "Kebebasan dan keamanan pribadi; jaminan saat penangkapan"),
    (17, "Humane treatment in detention", "Perlakuan manusiawi dalam penahanan"),
    (18, "Equality before the courts and a fair trial", "Kesetaraan di depan pengadilan dan peradilan yang adil"),
    (21, "No confiscation of identity documents or passports", "Larangan penyitaan dokumen identitas atau paspor"),
    (22, "No collective expulsion; safeguards in expulsion", "Larangan pengusiran massal; jaminan dalam pengusiran"),
    (23, "Recourse to consular protection", "Hak atas perlindungan konsuler"),
    (25, "Equal treatment with nationals in pay and conditions of work", "Perlakuan setara dengan warga negara dalam upah dan syarat kerja"),
    (26, "Joining trade unions", "Hak bergabung dengan serikat pekerja"),
    (27, "Social security on equal terms", "Jaminan sosial dengan perlakuan setara"),
    (28, "Urgent medical care", "Perawatan medis darurat"),
    (29, "A child's right to a name, birth registration and a nationality", "Hak anak atas nama, pencatatan kelahiran dan kewarganegaraan"),
    (30, "A child's access to education", "Hak anak atas pendidikan"),
    (32, "Transfer of earnings and savings on leaving", "Pengiriman penghasilan dan tabungan saat meninggalkan negara"),
    (33, "Information about rights and conditions", "Informasi tentang hak dan persyaratan"),
    (41, "Taking part in public affairs and voting in the state of origin", "Ikut serta dalam urusan publik dan memilih di negara asal"),
    (43, "Equal access to services, including housing", "Akses setara ke layanan, termasuk perumahan"),
    (44, "Protection of the family unit", "Perlindungan kesatuan keluarga"),
    (49, "Residence and work authorization; losing a job does not end residence", "Izin tinggal dan izin kerja; kehilangan pekerjaan tidak mengakhiri izin tinggal"),
    (52, "Free choice of employment and changing employer", "Kebebasan memilih pekerjaan dan berpindah majikan"),
    (54, "Protection against dismissal and access to remedies", "Perlindungan dari pemecatan dan akses ke upaya hukum"),
    (56, "Expulsion of regular migrants only on lawful grounds", "Pengusiran migran reguler hanya atas dasar hukum yang sah"),
    (65, "State services on migration, including pre-departure information", "Layanan negara tentang migrasi, termasuk informasi pra-keberangkatan"),
    (66, "Who may recruit workers for employment abroad", "Pihak yang boleh merekrut pekerja untuk bekerja di luar negeri"),
    (68, "Measures against irregular movements and trafficking", "Tindakan terhadap perpindahan tidak reguler dan perdagangan orang"),
    (69, "Regularization of migrants in an irregular situation", "Regularisasi migran dalam situasi tidak reguler"),
]

GCM = [
    (1, "Collect and utilize accurate and disaggregated data as a basis for evidence-based policies",
     "Mengumpulkan dan memanfaatkan data yang akurat dan terpilah sebagai dasar kebijakan berbasis bukti"),
    (2, "Minimize the adverse drivers and structural factors that compel people to leave their country of origin",
     "Mengurangi faktor pendorong buruk dan faktor struktural yang memaksa orang meninggalkan negara asalnya"),
    (3, "Provide accurate and timely information at all stages of migration",
     "Menyediakan informasi yang akurat dan tepat waktu di semua tahap migrasi"),
    (4, "Ensure that all migrants have proof of legal identity and adequate documentation",
     "Menjamin setiap migran memiliki bukti identitas hukum dan dokumen yang memadai"),
    (5, "Enhance availability and flexibility of pathways for regular migration",
     "Memperluas ketersediaan dan keluwesan jalur migrasi reguler"),
    (6, "Facilitate fair and ethical recruitment and safeguard conditions that ensure decent work",
     "Memfasilitasi perekrutan yang adil dan etis serta menjaga kondisi yang menjamin pekerjaan layak"),
    (7, "Address and reduce vulnerabilities in migration",
     "Menangani dan mengurangi kerentanan dalam migrasi"),
    (8, "Save lives and establish coordinated international efforts on missing migrants",
     "Menyelamatkan nyawa dan membangun upaya internasional yang terkoordinasi untuk migran yang hilang"),
    (9, "Strengthen the transnational response to smuggling of migrants",
     "Memperkuat tanggapan lintas negara terhadap penyelundupan migran"),
    (10, "Prevent, combat and eradicate trafficking in persons in the context of international migration",
     "Mencegah, memerangi dan menghapus perdagangan orang dalam konteks migrasi internasional"),
    (11, "Manage borders in an integrated, secure and coordinated manner",
     "Mengelola perbatasan secara terpadu, aman dan terkoordinasi"),
    (12, "Strengthen certainty and predictability in migration procedures for appropriate screening, assessment and referral",
     "Memperkuat kepastian dan keterdugaan prosedur migrasi untuk penyaringan, penilaian dan rujukan yang tepat"),
    (13, "Use migration detention only as a measure of last resort and work towards alternatives",
     "Menggunakan penahanan imigrasi hanya sebagai upaya terakhir dan mengupayakan alternatifnya"),
    (14, "Enhance consular protection, assistance and cooperation throughout the migration cycle",
     "Meningkatkan perlindungan, bantuan dan kerja sama konsuler di seluruh siklus migrasi"),
    (15, "Provide access to basic services for migrants",
     "Menyediakan akses ke layanan dasar bagi migran"),
    (16, "Empower migrants and societies to realize full inclusion and social cohesion",
     "Memberdayakan migran dan masyarakat untuk mewujudkan inklusi penuh dan kohesi sosial"),
    (17, "Eliminate all forms of discrimination and promote evidence-based public discourse to shape perceptions of migration",
     "Menghapus segala bentuk diskriminasi dan mendorong wacana publik berbasis bukti tentang migrasi"),
    (18, "Invest in skills development and facilitate mutual recognition of skills, qualifications and competences",
     "Berinvestasi dalam pengembangan keterampilan dan memfasilitasi saling pengakuan keterampilan, kualifikasi dan kompetensi"),
    (19, "Create conditions for migrants and diasporas to fully contribute to sustainable development in all countries",
     "Menciptakan kondisi agar migran dan diaspora dapat berkontribusi penuh bagi pembangunan berkelanjutan di semua negara"),
    (20, "Promote faster, safer and cheaper transfer of remittances and foster financial inclusion of migrants",
     "Mendorong pengiriman uang yang lebih cepat, aman dan murah serta inklusi keuangan migran"),
    (21, "Cooperate in facilitating safe and dignified return and readmission, as well as sustainable reintegration",
     "Bekerja sama memfasilitasi pemulangan dan penerimaan kembali yang aman dan bermartabat serta reintegrasi berkelanjutan"),
    (22, "Establish mechanisms for the portability of social security entitlements and earned benefits",
     "Membangun mekanisme portabilitas hak jaminan sosial dan manfaat yang telah diperoleh"),
    (23, "Strengthen international cooperation and global partnerships for safe, orderly and regular migration",
     "Memperkuat kerja sama internasional dan kemitraan global untuk migrasi yang aman, tertib dan teratur"),
]

UN = [
    ("CSR51", "Convention relating to the Status of Refugees (1951)",
     "Konvensi tentang Status Pengungsi (Convention relating to the Status of Refugees), 1951",
     "https://www.ohchr.org/en/instruments-mechanisms/instruments/convention-relating-status-refugees",
     "Refugee Convention (1951)", "Konvensi Pengungsi (1951)"),
    ("TIP", "Protocol to Prevent, Suppress and Punish Trafficking in Persons, Especially Women and Children (2000)",
     "Protokol untuk Mencegah, Menindak dan Menghukum Perdagangan Orang, Terutama Perempuan dan Anak (Protocol to Prevent, Suppress and Punish Trafficking in Persons, Especially Women and Children), 2000",
     "https://www.ohchr.org/en/instruments-mechanisms/instruments/protocol-prevent-suppress-and-punish-trafficking-persons",
     "Trafficking Protocol (2000)", "Protokol Perdagangan Orang (2000)"),
    ("SOM", "Protocol against the Smuggling of Migrants by Land, Sea and Air (2000)",
     "Protokol Menentang Penyelundupan Migran melalui Darat, Laut dan Udara (Protocol against the Smuggling of Migrants by Land, Sea and Air), 2000",
     "https://www.unodc.org/unodc/en/organized-crime/intro/UNTOC.html",
     "Smuggling Protocol (2000)", "Protokol Penyelundupan Migran (2000)"),
]


def all_codes():
    """List of dicts, one per standard, in display order."""
    out = []
    for code, no, yr, en, idt in ILO:
        if code == "MLC":
            short_en, short_id = "MLC, 2006", "MLC 2006"
            full_id = "Konvensi Ketenagakerjaan Maritim (Maritime Labour Convention), 2006"
        elif code == "P029":
            short_en, short_id = "P29 (forced labour protocol, 2014)", "P29 (protokol kerja paksa, 2014)"
            full_id = "Protokol 2014 atas Konvensi Kerja Paksa, 1930 (Protocol of 2014 to the Forced Labour Convention, 1930)"
        else:
            short_en = f"C{no} {en.replace(' Convention', '').replace(' (Revised)', ' (Revised)')}"
            short_id = f"K{no} {idt}"
            full_id = f"Konvensi ILO No. {no} tentang {idt} ({en}), {yr}"
        full_en = en if code in ("MLC", "P029") else f"{en}, {yr} (No. {no})"
        out.append(dict(code=f"ILO-{code}", family="ILO", short_en=short_en, short_id=short_id,
                        title_en=full_en, title_id=full_id, url=NORMLEX + code, ref=""))
    out.append(dict(code="ICRMW", family="ICRMW", short_en="The Convention as a whole (ratification or implementation)",
                    short_id="Konvensi secara keseluruhan (ratifikasi atau pelaksanaan)",
                    title_en="International Convention on the Protection of the Rights of All Migrant Workers and Members of Their Families (1990)",
                    title_id="Konvensi Internasional tentang Perlindungan Hak-Hak Seluruh Pekerja Migran dan Anggota Keluarganya (International Convention on the Protection of the Rights of All Migrant Workers and Members of Their Families), 1990",
                    url=ICRMW_URL, ref=""))
    for art, en, idt in ICRMW:
        out.append(dict(code=f"ICRMW-{art}", family="ICRMW", short_en=f"Art. {art}: {en}", short_id=f"Pasal {art}: {idt}",
                        title_en=f"International Convention on the Protection of the Rights of All Migrant Workers and Members of Their Families (1990), Art. {art}",
                        title_id=f"Konvensi Internasional tentang Perlindungan Hak-Hak Seluruh Pekerja Migran dan Anggota Keluarganya (International Convention on the Protection of the Rights of All Migrant Workers and Members of Their Families), 1990, Pasal {art}",
                        url=ICRMW_URL, ref=f"Art. {art}"))
    for n, en, idt in GCM:
        out.append(dict(code=f"GCM-{n}", family="GCM", short_en=f"Objective {n}: {en}", short_id=f"Tujuan {n}: {idt}",
                        title_en=f"Global Compact for Safe, Orderly and Regular Migration (2018), Objective {n}",
                        title_id=f"Kesepakatan Global untuk Migrasi yang Aman, Tertib dan Teratur (Global Compact for Safe, Orderly and Regular Migration), 2018, Tujuan {n}",
                        url=GCM_URL, ref=f"A/RES/73/195, para. {16 + n}"))
    for code, en, idt, url, s_en, s_id in UN:
        out.append(dict(code=code, family="UN", short_en=s_en, short_id=s_id, title_en=en, title_id=idt, url=url, ref=""))
    return out
