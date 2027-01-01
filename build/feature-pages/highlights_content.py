"""Case of the month: the write-ups. One entry per month, newest first. Each entry must point at a decision in
data/court-decisions/decisions.csv (field "id"), say on what it rests ("basis"), and carry a short social post in
English and Indonesian. Facts come only from the decision entry and the official judgment; analysis is ours and is
labelled as such. After adding an entry run:  python3 build/feature-pages/highlights.py
"""

HIGHLIGHTS = [
    {
        "month": "2027-01",
        "id": "c-l-ph-gr-230211-2021",
        "title_en": "Sent home sick is still dismissed",
        "title_id": "Dipulangkan karena sakit tetap merupakan pemecatan",
        "court_en": "Supreme Court of the Philippines (First Division), Jerzon Manpower and Trading v. Nato, G.R. No. 230211, 6 October 2021",
        "court_id": "Mahkamah Agung Filipina (Divisi Pertama), Jerzon Manpower and Trading v. Nato, G.R. No. 230211, 6 Oktober 2021",
        "basis": "P",
        "body_en": [
            ("What the Court decided",
             "A Filipino machine operator was deployed to a factory in Taiwan in 2008 by a Philippine recruitment agency. "
             "About a year later he fell seriously ill. His supervisor told him to keep working; in hospital he was found to "
             "have end-stage kidney disease and had ten days of dialysis. His broker then took him from the hospital to a "
             "hotel and, two days later, to the airport, and he was flown home. No one from the agency met him, and when he "
             "asked its office for help he was turned away. He died in 2013, while his claim was still pending, and his "
             "widow continued it. The Supreme Court held that he had been dismissed, not that he had asked to go home. "
             "Dismissal for illness is lawful only with a certificate from a competent public authority that the disease "
             "cannot be cured within six months, and after two written notices; neither was given. The Court awarded his "
             "pay for the whole unexpired contract (NT$102,528), not only three months, following its earlier rulings in "
             "Serrano and Sameer. It raised moral and exemplary damages to P200,000 each, saying it was increasing the usual "
             "amounts on purpose, and awarded P500,000 in financial assistance because he had been denied the health and "
             "labour insurance his contract promised. The agency, the Taiwanese employer and the agency's head are liable "
             "together for the whole sum."),
            ("Why it matters",
             "The ruling puts the duty of care on the agency that sends a worker abroad, not only on the employer far away. "
             "Philippine law makes the recruitment agency jointly liable with the foreign employer for every money claim, "
             "and the Court read that as a duty to come to the aid of a worker in distress. In our reading, that is what "
             "makes the case matter beyond one family: it shows a court at home reaching a foreign employer through the "
             "agency it used. Taiwan is the same destination for many Indonesians. Our corridor data count 314,751 "
             "Indonesian workers there with valid permits in September 2026, and our database holds an earlier Supreme "
             "Court case, Sameer (2014), about a Filipina factory worker in Taiwan who was also sent home early."),
            ("What to watch",
             "Two details are practical lessons. The worker's claim for a refund of his placement fee failed because he had "
             "no receipt, so workers and those who help them should keep proof of every payment. And because neither side "
             "proved what Taiwan's law says, the Court applied Philippine law instead. It remains to be seen whether lower "
             "tribunals follow the higher damages the Court set as a reminder to agencies. We will record what follows, "
             "including whether the award was paid, in the decision's follow-up field."),
        ],
        "body_id": [
            ("Putusan Mahkamah",
             "Seorang operator mesin asal Filipina ditempatkan di sebuah pabrik di Taiwan pada 2008 oleh sebuah agen "
             "penempatan di Filipina. Sekitar satu tahun kemudian ia jatuh sakit parah. Atasannya menyuruhnya tetap bekerja; "
             "di rumah sakit ia didiagnosis menderita penyakit ginjal stadium akhir dan menjalani cuci darah selama sepuluh "
             "hari. Perantaranya kemudian membawanya dari rumah sakit ke sebuah hotel dan, dua hari kemudian, ke bandara, lalu "
             "ia diterbangkan pulang. Tidak seorang pun dari agen tersebut menjemputnya, dan ketika ia meminta bantuan di "
             "kantor agen tersebut, ia diusir. Ia meninggal dunia pada 2013, ketika tuntutannya masih diperiksa, dan istrinya "
             "melanjutkan tuntutan tersebut. Mahkamah Agung menyatakan bahwa ia telah dipecat, bukan meminta pulang. "
             "Pemecatan karena sakit hanya sah apabila terdapat surat keterangan dari pejabat publik yang berwenang bahwa "
             "penyakit tersebut tidak dapat disembuhkan dalam enam bulan, serta setelah dua pemberitahuan tertulis; keduanya "
             "tidak dipenuhi. Mahkamah memberikan upah untuk seluruh sisa masa kontrak (NT$102.528), bukan hanya tiga bulan, "
             "sesuai dengan putusan sebelumnya dalam perkara Serrano dan Sameer. Mahkamah menaikkan ganti rugi immateriil dan "
             "ganti rugi yang bersifat menghukum (exemplary damages) menjadi masing-masing P200.000, dengan menyatakan bahwa "
             "kenaikan tersebut disengaja, serta memberikan bantuan keuangan P500.000 karena pekerja tersebut tidak memperoleh "
             "asuransi kesehatan dan asuransi ketenagakerjaan yang dijanjikan dalam kontraknya. Agen, majikan di Taiwan, dan "
             "pimpinan agen tersebut bertanggung jawab secara tanggung renteng atas seluruh jumlah tersebut."),
            ("Mengapa penting",
             "Putusan ini meletakkan kewajiban untuk peduli pada agen yang mengirim pekerja ke luar negeri, bukan hanya pada "
             "majikan yang jauh. Hukum Filipina menjadikan agen penempatan bertanggung jawab secara tanggung renteng dengan "
             "majikan asing atas setiap tuntutan uang, dan Mahkamah membaca ketentuan tersebut sebagai kewajiban untuk "
             "menolong pekerja yang sedang kesulitan. Menurut pembacaan kami, hal tersebut yang menjadikan perkara ini penting "
             "melampaui satu keluarga: pengadilan di negara asal dapat menjangkau majikan asing melalui agen yang dipakainya. "
             "Taiwan merupakan negara tujuan yang sama bagi banyak warga Indonesia. Data koridor kami mencatat 314.751 pekerja "
             "Indonesia dengan izin kerja yang sah di sana pada September 2026, dan basis data kami memuat perkara Mahkamah "
             "Agung sebelumnya, yakni Sameer (2014), tentang seorang pekerja pabrik asal Filipina di Taiwan yang juga "
             "dipulangkan sebelum kontraknya berakhir."),
            ("Yang perlu dicermati",
             "Dua hal merupakan pelajaran praktis. Tuntutan pengembalian biaya penempatan ditolak karena pekerja tersebut "
             "tidak memiliki kuitansi, sehingga pekerja dan pendampingnya perlu menyimpan bukti setiap pembayaran. Selain itu, "
             "karena tidak satu pihak pun membuktikan isi hukum Taiwan, Mahkamah menerapkan hukum Filipina. Masih perlu "
             "dicermati apakah pengadilan yang lebih rendah akan mengikuti ganti rugi yang lebih tinggi yang ditetapkan "
             "Mahkamah sebagai peringatan bagi agen. Kami akan mencatat perkembangannya, termasuk apakah putusan tersebut "
             "telah dibayar, pada kolom tindak lanjut putusan ini."),
        ],
        "links": [
            ("/court-decisions/d/c-l-ph-gr-230211-2021/", "The decision in our database", "Putusan ini dalam basis data kami"),
            ("/countries/philippines/dismissal-and-repatriation/", "Philippines: more rulings on workers dismissed or sent home", "Filipina: putusan lain tentang pekerja yang dipecat atau dipulangkan"),
            ("/corridors/indonesia-to-taiwan/", "Indonesian workers in Taiwan: law, decisions and legal assistance", "Pekerja Indonesia di Taiwan: hukum, putusan, dan bantuan hukum"),
        ],
        "post_en": "Case of the month: fell ill in Taiwan, was flown home, was turned away by his agency. The Philippine "
                   "Supreme Court said that was an unlawful dismissal and made the agency pay with the employer. "
                   "theimr.org/court-decisions/highlights/2027-01/",
        "post_id": "Putusan bulan ini: sakit di Taiwan, dipulangkan, lalu diusir agennya. Mahkamah Agung Filipina menyatakan "
                   "itu pemecatan yang tidak sah dan agen wajib membayar bersama majikan. "
                   "theimr.org/court-decisions/highlights/2027-01/",
    },
    {
        "month": "2026-12",
        "id": "my-fice-2022",
        "title_en": "No permit does not mean no wages",
        "title_id": "Tanpa izin kerja bukan berarti tanpa upah",
        "court_en": "Court of Appeal, Malaysia, Fice Fransina Nenobais v. Lee Hee Chooi, 2022, affirming the High Court, [2020] 3 ILR 440 (HC)",
        "court_id": "Mahkamah Rayuan (Pengadilan Banding) Malaysia, Fice Fransina Nenobais v. Lee Hee Chooi, 2022, menguatkan putusan Mahkamah Tinggi, [2020] 3 ILR 440 (HC)",
        "basis": "S",
        "body_en": [
            ("What the courts decided",
             "An Indonesian domestic worker, who also served as a shop assistant in her employer's shop in Klang, was not paid "
             "from 2012 to 2017. In 2018 she claimed more than RM30,000 in unpaid wages before the Labour Court. The presiding "
             "labour officer raised, on his own motion, whether he could hear the claim at all, since she had no work permit as "
             "section 5(1)(a) of the Employment (Restriction) Act 1968 requires, and dismissed it for want of jurisdiction. "
             "The High Court (Azizah Nawawi J) set that ruling aside. Once a contract of service is shown, the Labour Court must "
             "inquire into a wage claim under sections 69 and 70 of the Employment Act 1955; the permit question was raised "
             "prematurely, and whether an employer relies on it as a defence is for the end of the inquiry. The case went back "
             "to the Labour Court, and the Court of Appeal dismissed the employer's appeal."),
            ("Why it matters",
             "The High Court stressed that the duty to obtain the permit lay with the employer, who could not take the worker's "
             "unpaid labour and then use the permit rule to defeat her claim. In our reading, the ruling keeps open one of the "
             "few routes a domestic worker in Malaysia has. Our Domestic Workers data code Malaysia's Employment Act as covering "
             "domestic employees only in part: the Minimum Wages Order excludes them, the hours, weekly rest and annual leave "
             "provisions do not apply, and there is no labour inspection of households. The main channel our data record for "
             "these workers is a wage claim before the Labour Court, and this ruling means that channel does not close when a "
             "worker has no papers."),
            ("What to watch",
             "The ruling settles who must hear the claim, not whether the wages are owed: the employer may still raise the "
             "permit defence at the end of the Labour Court inquiry. We will record the outcome of the rehearing in the "
             "decision's follow-up field. We have not yet opened the written judgments; the reasoning above follows the "
             "decision as summarised by the law firm Zul Rafique & Partners (28 October 2022), a secondary source, and the "
             "Court of Appeal's case number is still to be added."),
        ],
        "body_id": [
            ("Putusan pengadilan",
             "Seorang pekerja rumah tangga Indonesia, yang juga bekerja sebagai pelayan toko milik majikannya di Klang, tidak "
             "menerima upah sejak 2012 hingga 2017. Pada 2018 ia menuntut upah yang belum dibayar lebih dari RM30.000 di "
             "Pengadilan Perburuhan (Labour Court). Pejabat perburuhan yang memimpin pemeriksaan atas prakarsanya sendiri "
             "mempersoalkan apakah ia berwenang memeriksa tuntutan tersebut, karena pekerja tersebut tidak memiliki izin kerja "
             "sebagaimana disyaratkan Pasal 5 ayat (1) huruf a Employment (Restriction) Act 1968, lalu menolaknya karena tidak "
             "berwenang. Mahkamah Tinggi (Hakim Azizah Nawawi) membatalkan putusan tersebut. Apabila terbukti terdapat hubungan "
             "kerja, Pengadilan Perburuhan wajib memeriksa tuntutan upah menurut Pasal 69 dan 70 Employment Act 1955; soal izin "
             "kerja diangkat terlalu dini, dan apakah majikan memakainya sebagai pembelaan merupakan soal yang diputus pada akhir "
             "pemeriksaan. Perkara tersebut dikembalikan ke Pengadilan Perburuhan, dan Mahkamah Rayuan menolak banding majikan."),
            ("Mengapa penting",
             "Mahkamah Tinggi menegaskan bahwa kewajiban mengurus izin kerja berada pada majikan, yang tidak boleh menikmati "
             "tenaga pekerja tanpa membayarnya lalu memakai aturan izin kerja untuk menggugurkan tuntutannya. Menurut pembacaan "
             "kami, putusan ini menjaga tetap terbukanya salah satu dari sedikit jalur yang dimiliki pekerja rumah tangga di "
             "Malaysia. Data Pekerja Rumah Tangga kami mencatat bahwa Employment Act Malaysia hanya sebagian berlaku bagi pekerja "
             "rumah tangga: Minimum Wages Order mengecualikan mereka, ketentuan jam kerja, istirahat mingguan, dan cuti tahunan "
             "tidak berlaku, serta tidak terdapat pengawasan ketenagakerjaan di rumah tangga. Saluran utama yang kami catat bagi "
             "pekerja tersebut merupakan tuntutan upah di Pengadilan Perburuhan, dan putusan ini berarti saluran tersebut tidak "
             "tertutup ketika pekerja tidak memiliki dokumen."),
            ("Yang perlu dicermati",
             "Putusan ini menetapkan siapa yang wajib memeriksa tuntutan, bukan apakah upah tersebut terutang: majikan masih "
             "dapat mengajukan pembelaan soal izin kerja pada akhir pemeriksaan di Pengadilan Perburuhan. Kami akan mencatat "
             "hasil pemeriksaan ulang tersebut pada kolom tindak lanjut putusan ini. Kami belum membuka naskah putusan; uraian "
             "pertimbangan di atas mengikuti ringkasan kantor hukum Zul Rafique & Partners (28 Oktober 2022), yakni sumber "
             "sekunder, dan nomor perkara di Mahkamah Rayuan masih akan ditambahkan."),
        ],
        "links": [
            ("/court-decisions/d/my-fice-2022/", "The decision in our database", "Putusan ini dalam basis data kami"),
            ("/domestic-workers/", "Domestic workers: how Malaysia's law covers them", "Pekerja rumah tangga: cakupan hukum Malaysia"),
            ("/legal-help/", "Free legal assistance near you, including Malaysia", "Bantuan hukum gratis di dekat anda, termasuk di Malaysia"),
        ],
        "post_en": "Case of the month: unpaid for five years, an Indonesian domestic worker in Malaysia was told she could not "
                   "claim because she had no permit. The courts disagreed: the Labour Court must hear her wage claim. "
                   "theimr.org/court-decisions/highlights/2026-12/",
        "post_id": "Putusan bulan ini: lima tahun tidak digaji, seorang PRT Indonesia di Malaysia ditolak menuntut karena tidak "
                   "memiliki izin kerja. Pengadilan menyatakan Pengadilan Perburuhan wajib memeriksa tuntutan upahnya. "
                   "theimr.org/court-decisions/highlights/2026-12/",
    },
    {
        "month": "2026-11",
        "id": "mk-127-2023",
        "title_en": "Fishing crew are still migrant workers",
        "title_id": "Awak kapal perikanan tetap pekerja migran",
        "court_en": "Constitutional Court of Indonesia, Decision 127/PUU-XXI/2023, 29 November 2024",
        "court_id": "Mahkamah Konstitusi Republik Indonesia, Putusan Nomor 127/PUU-XXI/2023, 29 November 2024",
        "basis": "S",
        "body_en": [
            ("What the Court decided",
             "A petition asked the Constitutional Court to take ship crew and fishers out of Law 18/2017 on the Protection of "
             "Indonesian Migrant Workers. The Court rejected it. Indonesians who work on foreign fishing and merchant vessels "
             "remain migrant workers under Article 4(1)(c) of the Law, with the protection the Law gives before departure, "
             "while working abroad and after return."),
            ("Why it matters",
             "For many crew the law of their own country is the protection most within reach. Our East Asia data show how thin "
             "the destination side can be: in Taiwan, distant-water fishing crew sit outside the Labor Standards Act, under "
             "fisheries regulations with a separate wage floor well below the national minimum wage. The Court kept in place "
             "the home-state duties that the 2017 Law attaches to every migrant worker, such as a contract signed before "
             "departure, pre-departure orientation and enrolment in social security."),
            ("What to watch",
             "A ruling that keeps a law in force is only the start. Researchers and advocates may ask how the placement and "
             "protection of crew is organised under the Law after the ruling, whether the duties reach crew recruited "
             "outside the official placement system, and how complaints by crew are handled in practice. We will record what "
             "follows in the decision's follow-up field."),
        ],
        "body_id": [
            ("Putusan Mahkamah",
             "Sebuah permohonan meminta Mahkamah Konstitusi mengeluarkan awak kapal dan pelaut perikanan dari Undang-Undang "
             "Nomor 18 Tahun 2017 tentang Pelindungan Pekerja Migran Indonesia. Mahkamah menolak permohonan tersebut. Warga "
             "Indonesia yang bekerja di kapal ikan dan kapal niaga asing tetap merupakan pekerja migran menurut Pasal 4 ayat "
             "(1) huruf c undang-undang tersebut, dengan pelindungan yang diberikannya sebelum bekerja, selama bekerja, dan "
             "setelah bekerja."),
            ("Mengapa penting",
             "Bagi banyak awak kapal, hukum negaranya sendiri merupakan pelindungan yang paling dapat dijangkau. Data Asia Timur "
             "kami menunjukkan betapa tipisnya pelindungan di negara tujuan: di Taiwan, awak kapal perikanan laut lepas berada "
             "di luar Labor Standards Act, yakni di bawah peraturan perikanan dengan batas upah tersendiri yang jauh di bawah "
             "upah minimum nasional. Mahkamah mempertahankan kewajiban negara asal yang dilekatkan UU 2017 pada setiap pekerja "
             "migran, antara lain perjanjian kerja yang ditandatangani sebelum berangkat, orientasi pra pemberangkatan, dan "
             "kepesertaan jaminan sosial."),
            ("Yang perlu dicermati",
             "Putusan yang mempertahankan suatu undang-undang barulah permulaan. Peneliti dan pendamping dapat menelaah "
             "bagaimana penempatan dan pelindungan awak kapal diatur menurut undang-undang tersebut setelah putusan ini, "
             "apakah kewajiban itu menjangkau awak kapal yang direkrut di luar jalur penempatan resmi, dan bagaimana pengaduan "
             "awak kapal ditangani dalam praktik. Kami akan mencatat perkembangannya pada kolom tindak lanjut putusan ini."),
        ],
        "links": [
            ("/court-decisions/d/mk-127-2023/", "The decision in our database", "Putusan ini dalam basis data kami"),
            ("/east-asia/", "East Asia: rules for fishing crew in Taiwan and Korea", "Asia Timur: aturan bagi awak kapal di Taiwan dan Korea"),
            ("/rights-checklist/?c=TW&g=TW-DWF", "Rights checklist: distant-water crew, Taiwan", "Daftar periksa hak: awak kapal laut lepas, Taiwan"),
        ],
        "post_en": "Case of the month: Indonesia's Constitutional Court refused to take ship crew and fishers out of the migrant "
                   "worker protection law (Decision 127/PUU-XXI/2023). Crew on foreign vessels stay protected. "
                   "theimr.org/court-decisions/highlights/2026-11/",
        "post_id": "Putusan bulan ini: MK menolak mengeluarkan awak kapal dan pelaut perikanan dari UU Pelindungan Pekerja Migran "
                   "Indonesia (Putusan 127/PUU-XXI/2023). Awak kapal di kapal asing tetap dilindungi. "
                   "theimr.org/court-decisions/highlights/2026-11/",
    },
]
