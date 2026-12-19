"""Case of the month: the write-ups. One entry per month, newest first. Each entry must point at a decision in
data/court-decisions/decisions.csv (field "id"), say on what it rests ("basis"), and carry a short social post in
English and Indonesian. Facts come only from the decision entry and the official judgment; analysis is ours and is
labelled as such. After adding an entry run:  python3 build/feature-pages/highlights.py
"""

HIGHLIGHTS = [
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
