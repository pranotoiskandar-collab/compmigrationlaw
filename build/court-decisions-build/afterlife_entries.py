# Context and afterlife of decisions: the story behind each decision, why it is in the
# collection, what happened to it afterwards, and a little trivia, with a link for every
# reference. Run this file to write data/court-decisions/afterlife.json.
#
# How to write an entry (oto, 22 Dec 2026):
# - Tell it like a story: people first, then the court, then what came after. Plain words.
# - Every fact carries a reference number [n] that points to an entry in "refs", and
#   every reference has a working link. Official texts (judgments, statutes, court
#   records) come first; scholarly works next; news and other secondary pages are
#   marked kind "news" or "secondary" and shown as such.
# - "why": the reason the decision is in the collection, said plainly.
# - "path": the afterlife, in date order. kind is one of
#   origin, decision, appeal, law, struck, followed, cited, enforced, unenforced, people, resisted.
#   These drive the small illustrated path on the decision page.
# - If something could not be confirmed, leave it out rather than guess.
# - Readers' contributions (Netlify form "decision-rating": rating, correction or another
#   reading) are reviewed by IMR. An accepted alternative reading goes in
#   "readings": [dict(by=, affiliation=, en=, id=, refs=[...])]; everyone whose
#   contribution is used AND who ticked "credit me" goes in
#   "contributors": [dict(name=, affiliation=, kind=rating|correction|reading|gap, what_en=, what_id=, date=)].
#   Readers who help this way are a third kind of helper, beside staff and volunteers:
#   they are credited on the decision page and under "Readers who helped" on /court-decisions/web/.
# - "gaps": what we searched for and could not find; shown with an invitation to help. Never credit
#   someone who did not tick the box; never publish an email address.
# - Indonesian (_id) follows the site's translation rules: "kami" voice, lowercase
#   "anda", law titles translated with English in brackets.
import json
import pathlib

E = []

E.append(dict(
    id="serrano-2009", checked="2026-12-22",
    hook_en="A sailor sent home early, and a three-month rule that would not stay dead.",
    hook_id="Seorang pelaut dipulangkan lebih awal, dan aturan tiga bulan yang tak mau mati.",
    why_en="It is the clearest case in Asia of a court telling a lawmaker that migrant workers cannot be paid less compensation simply because they work abroad, and of the lawmaker answering back.",
    why_id="Inilah perkara paling jelas di Asia ketika pengadilan menegaskan kepada pembentuk undang-undang bahwa pekerja migran tidak boleh menerima ganti rugi lebih kecil hanya karena bekerja di luar negeri, dan pembentuk undang-undang membalasnya.",
    story_en=[
        "In 1998 Antonio Serrano, a Filipino seafarer, signed on as chief officer of a ship for twelve months, at US$1,400 a month. On the day he left, 19 March 1998, he was made to accept a lower contract as second officer, at US$1,000, on a promise that he would be made chief officer by the end of April. The promise was not kept. He refused to stay on as second officer and was sent home on 26 May 1998, after two months and seven days [1].",
        "The law said a worker fired without cause abroad could recover his salary for the rest of the contract, or three months for each year left, whichever was less. For Serrano that meant three months instead of more than nine [1]. Workers fired at home had no such ceiling.",
        "On 24 March 2009 the Supreme Court struck the clause down. It held that singling out overseas workers for a smaller remedy broke the guarantee of equal protection, and it used its strictest test to do so [1].",
    ],
    story_id=[
        "Pada 1998 Antonio Serrano, pelaut asal Filipina, dikontrak sebagai mualim satu (chief officer) selama dua belas bulan, dengan gaji US$1.400 per bulan. Pada hari keberangkatannya, 19 Maret 1998, ia terpaksa menerima kontrak yang lebih rendah sebagai mualim dua, dengan gaji US$1.000, dengan janji akan diangkat menjadi mualim satu pada akhir April. Janji itu tidak ditepati. Ia menolak terus bekerja sebagai mualim dua dan dipulangkan pada 26 Mei 1998, setelah dua bulan tujuh hari [1].",
        "Undang-undang menyatakan bahwa pekerja yang diberhentikan tanpa alasan di luar negeri dapat menuntut gaji untuk sisa masa kontrak, atau tiga bulan untuk setiap tahun yang tersisa, mana yang lebih kecil. Bagi Serrano, itu berarti tiga bulan, bukan lebih dari sembilan [1]. Pekerja yang diberhentikan di dalam negeri tidak dibatasi seperti itu.",
        "Pada 24 Maret 2009 Mahkamah Agung membatalkan klausul itu. Mahkamah berpendapat bahwa memberi pekerja di luar negeri ganti rugi lebih kecil melanggar jaminan perlakuan yang sama (equal protection), dan menggunakan ujinya yang paling ketat [1].",
    ],
    path=[
        dict(d="2009-03-24", kind="decision", en="Supreme Court strikes the three-month cap down.", id="Mahkamah Agung membatalkan batas tiga bulan.", refs=[1]),
        dict(d="2010-03-08", kind="law", en="Congress puts the same words back into the law, in Republic Act 10022.", id="Kongres memasukkan kembali kata-kata yang sama ke dalam undang-undang, melalui Undang-Undang Republik 10022.", refs=[2]),
        dict(d="2014-08-05", kind="struck", en="The Supreme Court strikes the re-enacted cap down again, in Sameer Overseas Placement Agency v. Cabiles, and says nothing has changed to justify it.", id="Mahkamah Agung membatalkan lagi batas yang dimasukkan kembali itu, dalam perkara Sameer Overseas Placement Agency v. Cabiles, dan menyatakan tidak ada perubahan keadaan yang membenarkannya.", refs=[3], link="sameer-2014"),
        dict(d="2014-02-19", kind="law", en="A bill is filed in the House to delete the clause for good.", id="Rancangan undang-undang diajukan di DPR untuk menghapus klausul itu untuk selamanya.", refs=[4]),
    ],
    trivia=[
        dict(en="The same twelve words were struck down twice in five years: a rare case of a legislature re-enacting a clause its own Supreme Court had just voided [2][3].", id="Rumusan yang sama dibatalkan dua kali dalam lima tahun: contoh langka pembentuk undang-undang memberlakukan lagi klausul yang baru saja dibatalkan Mahkamah Agungnya sendiri [2][3].", refs=[2, 3]),
    ],
    refs=[
        dict(t="Serrano v. Gallant Maritime Services, G.R. No. 167614, 24 March 2009 (full text, Lawphil)", u="https://lawphil.net/judjuris/juri2009/mar2009/gr_167614_2009.html", kind="official"),
        dict(t="Republic Act No. 10022 (2010), section 7 (Lawphil)", u="https://lawphil.net/statutes/repacts/ra2010/ra_10022_2010.html", kind="official"),
        dict(t="Sameer Overseas Placement Agency v. Cabiles, G.R. No. 170139, 5 August 2014 (Lawphil)", u="https://lawphil.net/judjuris/juri2014/aug2014/gr_170139_2014.html", kind="official"),
        dict(t="House Bill No. 3971, 16th Congress (Senate Legislative Reference record)", u="https://ldr.senate.gov.ph/bills/house-bill-no-3971-16th-congress-republic", kind="official"),
    ],
))

E.append(dict(
    id="vallejos-2013", checked="2026-12-22",
    hook_en="Twenty-five years in Hong Kong, and still not 'ordinarily resident'.",
    hook_id="Dua puluh lima tahun di Hong Kong, tetapi tetap tidak 'biasa bertempat tinggal'.",
    why_en="It decides whether long service can turn a temporary migrant worker into a resident. Hong Kong has hundreds of thousands of migrant domestic workers, many from Indonesia and the Philippines, so the answer touches a very large group.",
    why_id="Perkara ini menjawab apakah masa kerja yang panjang dapat mengubah pekerja migran sementara menjadi penduduk tetap. Hong Kong mempekerjakan ratusan ribu pekerja rumah tangga migran, banyak dari Indonesia dan Filipina, sehingga jawabannya menyentuh kelompok yang sangat besar.",
    story_en=[
        "Evangeline Banao Vallejos came from the Philippines to work in Hong Kong homes in 1986 [1]. Anyone else who lives in Hong Kong for seven years can ask for permanent residence. Domestic helpers cannot: the Immigration Ordinance says their time there does not count as being 'ordinarily resident' [2].",
        "She challenged that rule under the Basic Law. In 2011 a High Court judge agreed with her. In 2012 the Court of Appeal disagreed. On 25 March 2013 the Court of Final Appeal, five judges together, ruled against her: helpers' stays are tied to one employer and one contract, and they are expected to go home, so the rule is lawful [2]. The court also declined the government's request to ask Beijing for an interpretation, because it did not need one [2].",
    ],
    story_id=[
        "Evangeline Banao Vallejos datang dari Filipina untuk bekerja di rumah tangga Hong Kong pada 1986 [1]. Siapa pun yang tinggal di Hong Kong selama tujuh tahun dapat mengajukan izin tinggal tetap. Pekerja rumah tangga tidak bisa: Ordonansi Imigrasi menyatakan masa tinggal mereka tidak dihitung sebagai 'biasa bertempat tinggal' (ordinarily resident) [2].",
        "Ia menggugat aturan itu berdasarkan Basic Law. Pada 2011 seorang hakim Pengadilan Tinggi sependapat dengannya. Pada 2012 Pengadilan Banding berpendapat lain. Pada 25 Maret 2013 Pengadilan Banding Akhir, dengan lima hakim bulat, memutus ia kalah: tinggalnya pekerja rumah tangga terikat pada satu majikan dan satu kontrak, dan mereka diharapkan pulang, sehingga aturan itu sah [2]. Pengadilan juga menolak permintaan pemerintah untuk meminta tafsir dari Beijing, karena tidak diperlukan [2].",
    ],
    path=[
        dict(d="2011-09-30", kind="decision", en="Court of First Instance: the exclusion breaks the Basic Law.", id="Pengadilan tingkat pertama: pengecualian itu melanggar Basic Law.", refs=[2]),
        dict(d="2012-03-28", kind="appeal", en="Court of Appeal reverses.", id="Pengadilan Banding membatalkan putusan itu.", refs=[2]),
        dict(d="2013-03-25", kind="decision", en="Court of Final Appeal: the exclusion stands. The law is unchanged today.", id="Pengadilan Banding Akhir: pengecualian tetap berlaku. Hukumnya tidak berubah hingga kini.", refs=[2]),
        dict(d="2020-09-21", kind="followed", en="The same logic shapes a later loss: a challenge to the rule that helpers must live with their employer fails.", id="Logika yang sama membentuk kekalahan berikutnya: gugatan terhadap aturan bahwa pekerja rumah tangga wajib tinggal di rumah majikan ditolak.", refs=[3], link="lubiano-2020"),
    ],
    trivia=[
        dict(en="The government had asked the court to refer the case to the Standing Committee of the National People's Congress in Beijing. The court said it was 'not necessary', so no referral was made [2].", id="Pemerintah sempat meminta pengadilan merujuk perkara ini ke Komite Tetap Kongres Rakyat Nasional di Beijing. Pengadilan menyatakan hal itu 'tidak perlu', sehingga tidak ada rujukan [2].", refs=[2]),
    ],
    refs=[
        dict(t="Vallejos v. Commissioner of Registration (Wikipedia overview of the case and its parties)", u="https://en.wikipedia.org/wiki/Vallejos_v_Commissioner_of_Registration", kind="secondary"),
        dict(t="Vallejos Evangeline Banao v. Commissioner of Registration, FACV 19 & 20/2012, [2013] HKCFA 17 (HKLII)", u="https://www.hklii.hk/en/cases/hkcfa/2013/17", kind="official"),
        dict(t="Lubiano v. Director of Immigration (entry in this collection)", u="https://theimr.org/court-decisions/d/lubiano-2020/", kind="imr"),
    ],
))

E.append(dict(
    id="brasil-verde-2016", checked="2026-12-22",
    hook_en="A farm in the Amazon, and the first time the Inter-American Court found a country responsible for slavery.",
    hook_id="Sebuah perkebunan di Amazon, dan pertama kalinya Mahkamah HAM Inter-Amerika menyatakan sebuah negara bertanggung jawab atas perbudakan.",
    why_en="It is the first judgment of the Inter-American Court on slavery, and it ties modern forced labour to poverty and internal migration: the workers were recruited from poorer states to work far from home.",
    why_id="Inilah putusan pertama Mahkamah HAM Inter-Amerika tentang perbudakan, dan putusan ini mengaitkan kerja paksa modern dengan kemiskinan dan migrasi di dalam negeri: para pekerja direkrut dari negara bagian yang lebih miskin untuk bekerja jauh dari rumah.",
    story_en=[
        "Fazenda Brasil Verde is a large farm in the state of Pará, in the Brazilian Amazon. A labour broker, a 'gato', recruited men from poorer states with promises of good pay, transport, food and lodging. They arrived already owing money for the journey and their tools, had their work papers taken, and worked under orders, threats and armed watch. Complaints reached the federal police from 1988, and labour inspectors visited in 1996 and 1997. On 15 March 2000 an inspection rescued 85 workers [1].",
        "Nobody was punished. Sixteen years later, on 20 October 2016, the Inter-American Court found Brazil responsible for failing to prevent slavery and to investigate it, and it said the workers were targets because they were poor: a 'structural historical discrimination' [1]. It ordered Brazil to reopen the investigation and to pay the workers [1].",
    ],
    story_id=[
        "Fazenda Brasil Verde adalah sebuah perkebunan besar di negara bagian Pará, di Amazon Brasil. Seorang calo tenaga kerja, 'gato', merekrut para pria dari negara bagian yang lebih miskin dengan janji gaji yang baik, transportasi, makan, dan tempat tinggal. Mereka tiba dalam keadaan sudah berutang untuk perjalanan dan peralatan, dokumen kerja mereka diambil, dan mereka bekerja di bawah perintah, ancaman, dan penjagaan bersenjata. Pengaduan sampai ke polisi federal sejak 1988, dan pengawas ketenagakerjaan datang pada 1996 dan 1997. Pada 15 Maret 2000 sebuah pemeriksaan membebaskan 85 pekerja [1].",
        "Tidak ada yang dihukum. Enam belas tahun kemudian, pada 20 Oktober 2016, Mahkamah Inter-Amerika menyatakan Brasil bertanggung jawab karena gagal mencegah dan menyelidiki perbudakan, dan menyatakan para pekerja menjadi sasaran karena mereka miskin: sebuah 'diskriminasi struktural historis' [1]. Mahkamah memerintahkan Brasil membuka kembali penyidikan dan membayar ganti rugi kepada para pekerja [1].",
    ],
    path=[
        dict(d="2000-03", kind="people", en="Inspection rescues 85 workers.", id="Pemeriksaan membebaskan 85 pekerja.", refs=[1]),
        dict(d="2016-10-20", kind="decision", en="Judgment: Brazil responsible for slavery and trafficking (Article 6 of the American Convention).", id="Putusan: Brasil bertanggung jawab atas perbudakan dan perdagangan orang (Pasal 6 Konvensi Amerika).", refs=[1]),
        dict(d="2017-08-22", kind="appeal", en="The Court explains its judgment at Brazil's request (interpretation judgment).", id="Mahkamah menjelaskan putusannya atas permintaan Brasil (putusan penafsiran).", refs=[2]),
        dict(d="2019-11-22", kind="enforced", en="First compliance review: some measures done, others open.", id="Pemeriksaan kepatuhan pertama: sebagian langkah dijalankan, sebagian belum.", refs=[2]),
        dict(d="2023-10-18", kind="enforced", en="Review of the order to investigate: partial compliance. Brazil reopened the criminal investigation in 2017 and set up a Brasil Verde working group in the federal prosecution service.", id="Pemeriksaan atas perintah penyidikan: kepatuhan sebagian. Brasil membuka kembali penyidikan pidana pada 2017 dan membentuk kelompok kerja Brasil Verde di kejaksaan federal.", refs=[2]),
        dict(d="2020", kind="followed", en="At home, Brazil's Supreme Court upholds the public 'dirty list' of employers caught using slave labour.", id="Di dalam negeri, Mahkamah Agung Federal Brasil menguatkan 'daftar hitam' publik pemberi kerja yang terbukti memakai kerja perbudakan.", refs=[3], link="br-stf-adpf-509-2020"),
    ],
    trivia=[
        dict(en="Brazil's prosecutors answered the judgment by setting up a team named after the farm, the Brasil Verde working group, to reopen a case that had been closed for years [2].", id="Kejaksaan Brasil menjawab putusan ini dengan membentuk tim yang dinamai sesuai perkebunan itu, kelompok kerja Brasil Verde, untuk membuka kembali perkara yang sudah bertahun-tahun ditutup [2].", refs=[2]),
    ],
    refs=[
        dict(t="Workers of the Hacienda Brasil Verde v. Brazil, Series C No. 318, judgment of 20 October 2016 (official summary, Spanish)", u="https://www.corteidh.or.cr/docs/casos/articulos/resumen_318_esp.pdf", kind="official"),
        dict(t="Inter-American Court, resolution on compliance with the order to investigate, 18 October 2023 (Spanish)", u="https://www.corteidh.or.cr/docs/supervisiones/trab_fazBras_18_10_23_es.pdf", kind="official"),
        dict(t="Brazil Supreme Federal Court, ADPF 509 (entry in this collection)", u="https://theimr.org/court-decisions/d/br-stf-adpf-509-2020/", kind="imr"),
    ],
))

E.append(dict(
    id="za-mahlangu-2020", checked="2026-12-22",
    hook_en="A worker drowned in her employer's pool, and the law said she was not an 'employee'.",
    hook_id="Seorang pekerja tenggelam di kolam renang majikannya, dan hukum menyatakan ia bukan 'pekerja'.",
    why_en="Domestic work is one of the main jobs migrant women do, in South Africa and abroad. This judgment shows a court ending a household-work exclusion, and making the fix reach back 26 years.",
    why_id="Pekerjaan rumah tangga adalah salah satu pekerjaan utama perempuan migran, di Afrika Selatan maupun di negara lain. Putusan ini menunjukkan pengadilan mengakhiri pengecualian pekerjaan rumah tangga, dan membuat perbaikannya berlaku surut 26 tahun.",
    story_en=[
        "Maria Mahlangu worked for the same family in Pretoria for 22 years. In 2012 she drowned in their swimming pool while at work [1][2]. Her daughter Sylvia asked the Department of Labour about compensation. She was told no: the compensation law left out 'domestic employees employed as such in a private household' [2][3].",
        "With a domestic workers' union beside her, Sylvia went to court. The High Court declared the exclusion invalid in May 2019, and on 19 November 2020 the Constitutional Court confirmed it. Because most domestic workers are Black women, it found, the rule discriminated against them on grounds of race, sex and gender. It let claims go back to 27 April 1994, the day of South Africa's first democratic election [2][3][6].",
    ],
    story_id=[
        "Maria Mahlangu bekerja pada satu keluarga yang sama di Pretoria selama 22 tahun. Pada 2012 ia tenggelam di kolam renang mereka saat bekerja [1][2]. Putrinya, Sylvia, menanyakan kompensasi kepada Departemen Tenaga Kerja. Permintaannya ditolak: undang-undang kompensasi mengecualikan 'pekerja domestik yang dipekerjakan di rumah tangga pribadi' [2].",
        "Bersama sebuah serikat pekerja rumah tangga, Sylvia menggugat ke pengadilan. Pengadilan Tinggi menyatakan pengecualian itu tidak sah pada Mei 2019, dan pada 19 November 2020 Mahkamah Konstitusi menguatkannya. Karena sebagian besar pekerja rumah tangga adalah perempuan kulit hitam, menurut Mahkamah, aturan itu mendiskriminasi mereka atas dasar ras, jenis kelamin, dan gender. Mahkamah mengizinkan klaim berlaku surut hingga 27 April 1994, hari pemilu demokratis pertama Afrika Selatan [2][3][6].",
    ],
    path=[
        dict(d="2012", kind="people", en="Maria Mahlangu dies at work; the claim is refused.", id="Maria Mahlangu meninggal saat bekerja; klaim ditolak.", refs=[2]),
        dict(d="2020-11-19", kind="decision", en="Constitutional Court: the exclusion is invalid, back to 1994.", id="Mahkamah Konstitusi: pengecualian tidak sah, berlaku surut hingga 1994.", refs=[3]),
        dict(d="2022", kind="law", en="Parliament writes domestic workers into the Act's definition of 'employee' (COIDA Amendment Act 10 of 2022).", id="Parlemen memasukkan pekerja rumah tangga ke dalam definisi 'pekerja' dalam undang-undang itu (COIDA Amendment Act 10 of 2022).", refs=[4]),
        dict(d="2022-11", kind="unenforced", en="Two years on, fewer than ten domestic workers' claims have been processed, advocates say.", id="Dua tahun kemudian, menurut para pendamping, kurang dari sepuluh klaim pekerja rumah tangga yang diproses.", refs=[5]),
    ],
    trivia=[
        dict(en="The cut-off date the Court chose, 27 April 1994, is Freedom Day, a public holiday in South Africa [3][6].", id="Tanggal batas yang dipilih Mahkamah, 27 April 1994, adalah Hari Kebebasan (Freedom Day), hari libur nasional di Afrika Selatan [3][6].", refs=[3, 6]),
    ],
    refs=[
        dict(t="Daily Maverick, 'Victory: ConCourt finally upholds domestic workers' right to compensation and dignity', 19 November 2020", u="https://www.dailymaverick.co.za/article/2020-11-19-victory-concourt-finally-upholds-domestic-workers-right-to-compensation-and-dignity", kind="news"),
        dict(t="Oxford Human Rights Hub, note on the judgment", u="https://ohrh.law.ox.ac.uk/south-african-constitutional-court-declares-exclusion-of-domestic-workers-from-occupational-injury-legislation-to-be-unconstitutional/", kind="secondary"),
        dict(t="Mahlangu and Another v. Minister of Labour and Others [2020] ZACC 24 (SAFLII)", u="https://www.saflii.org/za/cases/ZACC/2020/24.html", kind="official"),
        dict(t="Mondaq, 'Compensation for Occupational Injuries and Diseases Amendment Act 10 of 2022'", u="https://webiis08.mondaq.com/southafrica/employee-rights-labour-relations/1737092/compensation-for-occupational-injuries-and-diseases-amendment-act-10-of-2022", kind="secondary"),
        dict(t="Nelson Mandela Foundation, media statement two years after the judgment", u="https://www.nelsonmandela.org/news/entry/media-statement-two-years-after-constitutional-court-victory-domestic-workers-are-yet-to-attain-justice", kind="secondary"),
        dict(t="South African Government, Public holidays (27 April: Freedom Day)", u="https://www.gov.za/about-sa/public-holidays", kind="official"),
    ],
))

E.append(dict(
    id="sg-parti-liyani-2020", checked="2026-12-22",
    hook_en="A domestic worker accused by a powerful family, a DVD player that did not work, and an acquittal that shook a country.",
    hook_id="Seorang pekerja rumah tangga dituduh keluarga berpengaruh, pemutar DVD yang tidak berfungsi, dan pembebasan yang mengguncang sebuah negara.",
    why_en="It shows how a migrant domestic worker's word can be weighed against an employer's, and what it takes to win. The worker is Indonesian, so the case matters directly to Indonesian workers and their families.",
    why_id="Perkara ini menunjukkan bagaimana keterangan pekerja rumah tangga migran ditimbang terhadap keterangan majikan, dan apa yang dibutuhkan untuk menang. Pekerjanya orang Indonesia, sehingga perkara ini langsung penting bagi pekerja Indonesia dan keluarganya.",
    story_en=[
        "Parti Liyani, from East Java, worked for the family of Liew Mun Leong, then chairman of Changi Airport Group, for about nine years. When she was dismissed in 2016 the family accused her of stealing clothes, bags, watches and a DVD player [1][2].",
        "In 2019 she was convicted and sentenced to 26 months in prison. Shelter workers and volunteers stood by her and she appealed. On 4 September 2020 the High Court acquitted her on every charge, finding the evidence unsafe and that the family may have had an improper motive: she had been made to clean another house, which is illegal for a domestic worker [1].",
    ],
    story_id=[
        "Parti Liyani, asal Jawa Timur, bekerja pada keluarga Liew Mun Leong, saat itu ketua Changi Airport Group, selama sekitar sembilan tahun. Ketika ia diberhentikan pada 2016, keluarga itu menuduhnya mencuri pakaian, tas, jam tangan, dan sebuah pemutar DVD [1][2].",
        "Pada 2019 ia dinyatakan bersalah dan dijatuhi hukuman 26 bulan penjara. Pendamping dan relawan rumah singgah tetap mendampinginya, dan ia mengajukan banding. Pada 4 September 2020 Pengadilan Tinggi membebaskannya dari semua dakwaan, karena bukti tidak dapat diandalkan dan keluarga itu mungkin punya motif tidak patut: ia pernah disuruh membersihkan rumah lain, yang dilarang bagi pekerja rumah tangga [1].",
    ],
    path=[
        dict(d="2019-03", kind="decision", en="Convicted in the State Courts; 26 months' jail.", id="Dinyatakan bersalah di State Courts; 26 bulan penjara.", refs=[2]),
        dict(d="2020-09-04", kind="appeal", en="High Court acquits her of all charges.", id="Pengadilan Tinggi membebaskannya dari semua dakwaan.", refs=[1]),
        dict(d="2021-06-21", kind="unenforced", en="Her claim for compensation from the prosecution is dismissed: misconduct was not 'frivolous or vexatious'.", id="Tuntutan ganti ruginya kepada penuntut umum ditolak: kesalahan penuntut tidak tergolong 'sembrono atau menyusahkan'.", refs=[3]),
        dict(d="2022", kind="unenforced", en="A disciplinary tribunal finds no cause of sufficient gravity for action against the two prosecutors.", id="Majelis disiplin tidak menemukan alasan yang cukup berat untuk menindak kedua penuntut umum.", refs=[4]),
        dict(d="2023-04-14", kind="people", en="The employer's son is jailed for two weeks for giving false information in her trial.", id="Putra majikan dipenjara dua minggu karena memberikan keterangan palsu dalam persidangannya.", refs=[5]),
    ],
    trivia=[
        dict(en="The DVD player became the symbol of the case: the prosecution showed it working in court, but the High Court found it did not play discs properly [1][4].", id="Pemutar DVD menjadi simbol perkara ini: penuntut umum memperagakannya berfungsi di sidang, tetapi Pengadilan Tinggi menemukan alat itu tidak dapat memutar cakram dengan benar [1][4].", refs=[1, 4]),
    ],
    refs=[
        dict(t="Parti Liyani v. Public Prosecutor [2020] SGHC 187 (Singapore Courts eLitigation)", u="https://www.elitigation.sg/gd/s/2020_SGHC_187", kind="official"),
        dict(t="Malay Mail, 'Ex-domestic worker seeks compensation from Singapore AGC over theft acquittal', 28 October 2020", u="https://www.malaymail.com/amp/news/singapore/2020/10/28/ex-domestic-worker-seeks-compensation-from-singapore-agc-over-theft-acquitt/1917013", kind="news"),
        dict(t="The Star, 'Singapore court dismisses domestic worker's bid against AGC for S$10,000 compensation', 21 June 2021", u="https://www.thestar.com.my/aseanplus/aseanplus-news/2021/06/21/singapore-court-dismisses-domestic-worker039s-bid-against-agc-for-s10-000-compensation", kind="news"),
        dict(t="The Independent Singapore, report on the disciplinary tribunal's finding", u="https://theindependent.sg/?p=413170", kind="news"),
        dict(t="The Star, 'Parti Liyani case: son of ex-Changi Airport Group chairman gets two weeks' jail for lying to judge', 14 April 2023", u="https://thestar.com.my/aseanplus/aseanplus-news/2023/04/14/parti-liyani-case-son-of-ex-changi-airport-group-chairman-gets-two-weeks-jail-for-lying-to-judge", kind="news"),
    ],
))

E.append(dict(
    id="hk-erwiana-2015", checked="2026-12-22",
    hook_en="She was sent home with almost nothing. Her photographs went around the world.",
    hook_id="Ia dipulangkan nyaris tanpa apa-apa. Foto-fotonya menyebar ke seluruh dunia.",
    why_en="It is one of the few abuse cases against a migrant domestic worker that ended in a long prison term and full civil damages, and it changed how Hong Kong and Indonesia talk about the risks of live-in work.",
    why_id="Inilah salah satu dari sedikit perkara kekerasan terhadap pekerja rumah tangga migran yang berakhir dengan hukuman penjara panjang dan ganti rugi perdata penuh, dan mengubah cara Hong Kong dan Indonesia membicarakan risiko kerja yang tinggal di rumah majikan.",
    story_en=[
        "Erwiana Sulistyaningsih, from Ngawi in East Java, went to Hong Kong as a domestic worker in 2013. Eight months later, in January 2014, her employer put her on a plane home, badly injured. Pictures of her injuries spread online and people marched in Hong Kong [1].",
        "On 10 February 2015 the District Court convicted the employer, Law Wan-tung, on 18 charges, and later sentenced her to six years in prison [2]. Erwiana then sued for damages and won all she asked for [3].",
    ],
    story_id=[
        "Erwiana Sulistyaningsih, asal Ngawi, Jawa Timur, berangkat ke Hong Kong sebagai pekerja rumah tangga pada 2013. Delapan bulan kemudian, pada Januari 2014, majikannya memulangkannya dengan pesawat dalam keadaan luka parah. Foto luka-lukanya menyebar di internet dan warga berunjuk rasa di Hong Kong [1].",
        "Pada 10 Februari 2015 Pengadilan Distrik menyatakan majikannya, Law Wan-tung, bersalah atas 18 dakwaan, lalu menjatuhkan hukuman enam tahun penjara [2]. Erwiana kemudian menggugat ganti rugi dan dikabulkan seluruhnya [3].",
    ],
    path=[
        dict(d="2014-01", kind="people", en="Sent home to Indonesia, injured.", id="Dipulangkan ke Indonesia dalam keadaan luka.", refs=[1]),
        dict(d="2015-02-10", kind="decision", en="Employer convicted on 18 charges; six years' prison.", id="Majikan dinyatakan bersalah atas 18 dakwaan; enam tahun penjara.", refs=[2]),
        dict(d="2016", kind="appeal", en="The employer's appeal against conviction and sentence is dismissed.", id="Banding majikan atas putusan dan hukuman ditolak.", refs=[4]),
        dict(d="2017-12-21", kind="enforced", en="Civil court awards Erwiana HK$809,430 in damages.", id="Pengadilan perdata mengabulkan ganti rugi HK$809.430 untuk Erwiana.", refs=[3]),
    ],
    trivia=[
        dict(en="In 2014, months before the trial, TIME magazine named her one of the 100 most influential people in the world [1].", id="Pada 2014, beberapa bulan sebelum sidang, majalah TIME memasukkannya ke dalam daftar 100 orang paling berpengaruh di dunia [1].", refs=[1]),
    ],
    refs=[
        dict(t="TIME, 'Erwiana Sulistyaningsih: Hong Kong domestic helper and migrant worker'", u="https://time.com/3702548/erwiana-sulistyaningsih-domestic-helper-hong-kong-migrant-worker", kind="news"),
        dict(t="HKSAR v. Law Wan-tung, District Court, 2015: the judgment is not on HKLII; search the Judiciary's legal reference system by party name (case number not confirmed)", u="https://legalref.judiciary.hk/", kind="official"),
        dict(t="The Jakarta Post, 'Hong Kong woman ordered to pay abused Indonesian maid $100,000', 21 December 2017", u="https://www.thejakartapost.com/news/2017/12/21/hong-kong-woman-ordered-to-pay-abused-indonesian-maid-100000-.html", kind="news"),
        dict(t="South China Morning Post, report on the employer's appeal and the second victim's damages", u="https://www.scmp.com/print/news/hong-kong/law-crime/article/2134786/hong-kong-woman-jailed-torturing-domestic-helper-erwiana", kind="news"),
    ],
))

E.append(dict(
    id="th-andy-hall-2016", checked="2026-12-22",
    hook_en="A researcher talked to migrant workers in a pineapple factory. The factory sued him.",
    hook_id="Seorang peneliti mewawancarai pekerja migran di pabrik nanas. Pabrik itu menggugatnya.",
    why_en="It shows what can happen to people who report on migrant workers' conditions: defamation suits, used against researchers, can chill the reporting that labour protection depends on.",
    why_id="Perkara ini menunjukkan apa yang dapat menimpa orang yang melaporkan kondisi pekerja migran: gugatan pencemaran nama baik terhadap peneliti dapat membungkam pelaporan yang menjadi sandaran perlindungan pekerja.",
    story_en=[
        "In 2012 Andy Hall, a British researcher, interviewed workers from Myanmar at Natural Fruit, a pineapple processor in southern Thailand, for a report by the Finnish watchdog Finnwatch. The report described long hours, low pay and confiscated documents [1].",
        "The company brought criminal and civil cases against him. On 20 September 2016 the Bangkok South Criminal Court convicted him of criminal defamation and computer crimes and gave him a suspended prison term and a fine [1].",
    ],
    story_id=[
        "Pada 2012 Andy Hall, peneliti asal Inggris, mewawancarai pekerja asal Myanmar di Natural Fruit, pabrik pengolahan nanas di Thailand selatan, untuk laporan lembaga pemantau Finlandia, Finnwatch. Laporan itu menggambarkan jam kerja panjang, upah rendah, dan dokumen yang ditahan [1].",
        "Perusahaan itu mengajukan perkara pidana dan perdata terhadapnya. Pada 20 September 2016 Pengadilan Pidana Bangkok Selatan menyatakannya bersalah atas pencemaran nama baik dan kejahatan komputer, serta menjatuhkan hukuman penjara bersyarat dan denda [1].",
    ],
    path=[
        dict(d="2016-09-20", kind="decision", en="Convicted; suspended prison term and fine.", id="Dinyatakan bersalah; hukuman penjara bersyarat dan denda.", refs=[1]),
        dict(d="2018-03-26", kind="decision", en="In a separate civil case, a court orders him to pay 10 million baht in damages.", id="Dalam perkara perdata terpisah, pengadilan menghukumnya membayar ganti rugi 10 juta baht.", refs=[2]),
        dict(d="2018-05-31", kind="struck", en="Appeal Court overturns the 2016 criminal conviction.", id="Pengadilan Banding membatalkan putusan pidana 2016.", refs=[2]),
        dict(d="2020-06-30", kind="struck", en="Supreme Court upholds his acquittal.", id="Mahkamah Agung menguatkan pembebasannya.", refs=[2]),
        dict(d="2021-05", kind="struck", en="The Supreme Court clears him in the last remaining case, including the 10 million baht award.", id="Mahkamah Agung membebaskannya dalam perkara terakhir yang tersisa, termasuk ganti rugi 10 juta baht.", refs=[3]),
    ],
    trivia=[
        dict(en="An earlier criminal case over an interview he gave to Al Jazeera was thrown out because the interview was given in Myanmar, outside Thai jurisdiction [1].", id="Perkara pidana sebelumnya, terkait wawancaranya dengan Al Jazeera, gugur karena wawancara itu dilakukan di Myanmar, di luar yurisdiksi Thailand [1].", refs=[1]),
    ],
    refs=[
        dict(t="Business & Human Rights Resource Centre, Q&A on the criminal and civil prosecutions, Natural Fruit v. Andy Hall", u="https://www.business-humanrights.org/my/%E1%80%9E%E1%80%90%E1%80%84/qa-criminal-and-civil-prosecutions-natural-fruit-vs-andy-hall-2", kind="secondary"),
        dict(t="Business & Human Rights Resource Centre, case page on Natural Fruit's lawsuits against Andy Hall", u="https://www.business-humanrights.org/zh-hans/%E6%9C%80%E6%96%B0%E6%B6%88%E6%81%AF/natural-fruit-company-lawsuits-re-defamation-suits-against-andy-hall-thailand/", kind="secondary"),
        dict(t="Business & Human Rights Resource Centre, 'Supreme Court clears Andy Hall of all charges in last remaining case brought against him by Thai pineapple company Natural Fruit'", u="https://business-humanrights.org/en/latest-news/supreme-court-clears-andy-hall-of-all-charges-in-last-remaining-case-brought-against-him-by-thai-pineapple-company-natural-fruit", kind="secondary"),
    ],
))

E.append(dict(
    id="do-tc-168-2013", checked="2026-12-22",
    hook_en="One woman asked for an ID card. The answer reached back to 1929.",
    hook_id="Seorang perempuan meminta kartu identitas. Jawabannya menjangkau mundur hingga 1929.",
    why_en="It is the starkest example in the collection of a court using migration status to take away citizenship, from the children and grandchildren of migrant farm workers. It also shows a national court openly defying an international one.",
    why_id="Inilah contoh paling tajam dalam koleksi ini tentang pengadilan yang memakai status migrasi untuk mencabut kewarganegaraan, dari anak dan cucu buruh tani migran. Perkara ini juga menunjukkan pengadilan nasional yang terang-terangan menentang pengadilan internasional.",
    story_en=[
        "Juliana Deguis Pierre was born in the Dominican Republic in 1984 to Haitian parents who had come to work on the sugar plantations. When she asked for her national identity card, the electoral board kept her birth certificate and refused [1].",
        "On 23 September 2013 the Constitutional Tribunal ruled against her. It held that children of foreigners 'in transit', which it read to include migrants without papers, were never Dominican, and it applied this to everyone born since 1929. It ordered the civil registries to be audited [2].",
    ],
    story_id=[
        "Juliana Deguis Pierre lahir di Republik Dominika pada 1984 dari orang tua asal Haiti yang datang untuk bekerja di perkebunan tebu. Ketika ia meminta kartu identitas nasional, badan pemilu menahan akta kelahirannya dan menolak permintaannya [1].",
        "Pada 23 September 2013 Mahkamah Konstitusi memutus ia kalah. Mahkamah berpendapat bahwa anak dari orang asing yang 'sedang transit', yang ditafsirkannya mencakup migran tanpa dokumen, tidak pernah menjadi warga Dominika, dan menerapkannya kepada semua orang yang lahir sejak 1929. Mahkamah memerintahkan audit atas catatan sipil [2].",
    ],
    path=[
        dict(d="2013-09-23", kind="decision", en="Ruling issued; registries ordered audited back to 1929.", id="Putusan dijatuhkan; catatan sipil diperintahkan diaudit hingga 1929.", refs=[2]),
        dict(d="2014-05", kind="law", en="Law 169-14 opens a partial route back to documents.", id="Undang-Undang 169-14 membuka jalan sebagian untuk memperoleh kembali dokumen.", refs=[1]),
        dict(d="2014-08-28", kind="struck", en="Inter-American Court: the approach breaches the American Convention.", id="Mahkamah Inter-Amerika: pendekatan itu melanggar Konvensi Amerika.", refs=[3], link="expelled-dominicans-2014"),
        dict(d="2014-11-04", kind="resisted", en="The Tribunal declares the country's acceptance of the Inter-American Court's jurisdiction invalid (TC/0256/14).", id="Mahkamah Konstitusi menyatakan penerimaan yurisdiksi Mahkamah Inter-Amerika oleh negara itu tidak sah (TC/0256/14).", refs=[3]),
        dict(d="2021-03", kind="people", en="The Supreme Court rejects Juliana's appeal against the annulment of her original 1984 birth certificate.", id="Mahkamah Agung menolak banding Juliana atas pembatalan akta kelahirannya yang asli dari 1984.", refs=[4]),
    ],
    trivia=[
        dict(en="No official count of how many people the ruling affected has been published; estimates by rights groups and agencies differ widely [1].", id="Belum ada angka resmi tentang berapa banyak orang yang terdampak putusan ini; perkiraan lembaga HAM dan badan internasional sangat berbeda-beda [1].", refs=[1]),
    ],
    refs=[
        dict(t="Juliana Deguis (Wikipedia overview)", u="https://en.wikipedia.org/wiki/Juliana_Deguis", kind="secondary"),
        dict(t="Tribunal Constitucional de la República Dominicana, Sentencia TC/0168/13 (court website; the ruling is also summarised in the Inter-American Court's judgment in Expelled Dominicans and Haitians, Series C No. 282)", u="https://www.tribunalconstitucional.gob.do/", kind="official"),
        dict(t="Expelled Dominicans and Haitians v. Dominican Republic (entry in this collection)", u="https://theimr.org/court-decisions/d/expelled-dominicans-2014/", kind="imr"),
        dict(t="Dominican Today / DR1, 'Supreme Court rejects appeal by Juliana Deguis Pierre', 22 March 2021", u="https://dr1.com/news/2021/03/22/supreme-court-rejects-appeal-by-juliana-deguis-pierre", kind="news"),
    ],
))

E.append(dict(
    id="pk-darshan-masih-1990", checked="2026-12-22",
    hook_en="Twenty brick-kiln workers sent a telegram to the Chief Justice.",
    hook_id="Dua puluh pekerja tungku bata mengirim telegram kepada Ketua Mahkamah Agung.",
    why_en="Debt bondage is how many internal and cross-border migrants are trapped at work. This case shows a court acting on a telegram, and a parliament following the court's lead with a new law.",
    why_id="Jeratan utang adalah cara banyak migran, di dalam negeri maupun lintas negara, terperangkap dalam pekerjaan. Perkara ini menunjukkan pengadilan bertindak atas dasar sebuah telegram, dan parlemen mengikuti arahan pengadilan dengan undang-undang baru.",
    story_en=[
        "In 1988 Darshan Masih and about twenty other brick-kiln workers, who had fled with their families, sent a telegram straight to the Chief Justice of Pakistan. They were bound to the kilns by 'peshgi', advance loans that could never be paid off [1].",
        "The Supreme Court treated the telegram as a petition. It held that forcing people, women and children included, to work off such debts breached the Constitution, and it asked the legislature to define bonded labour and outlaw it [1].",
    ],
    story_id=[
        "Pada 1988 Darshan Masih dan sekitar dua puluh pekerja tungku bata lainnya, yang telah melarikan diri bersama keluarga mereka, mengirim telegram langsung kepada Ketua Mahkamah Agung Pakistan. Mereka terikat pada tungku bata karena 'peshgi', pinjaman di muka yang tidak pernah bisa lunas [1].",
        "Mahkamah Agung memperlakukan telegram itu sebagai permohonan. Mahkamah berpendapat bahwa memaksa orang, termasuk perempuan dan anak, bekerja untuk melunasi utang semacam itu melanggar Konstitusi, dan meminta pembentuk undang-undang mendefinisikan kerja ijon dan melarangnya [1].",
    ],
    path=[
        dict(d="1988", kind="people", en="Telegram to the Chief Justice.", id="Telegram kepada Ketua Mahkamah Agung.", refs=[1]),
        dict(d="1990", kind="decision", en="Judgment reported as PLD 1990 SC 513.", id="Putusan dimuat sebagai PLD 1990 SC 513.", refs=[1]),
        dict(d="1992-03", kind="law", en="Bonded Labour System (Abolition) Act: bonded debts cancelled, forcing work for a debt made a crime.", id="Undang-Undang Penghapusan Sistem Kerja Ijon (Bonded Labour System (Abolition) Act): utang ijon dihapus, memaksa kerja karena utang dijadikan tindak pidana.", refs=[2]),
        dict(d="2020s", kind="unenforced", en="Commentators say enforcement remains weak and bonded labour persists in kilns.", id="Para pengamat menyatakan penegakannya masih lemah dan kerja ijon masih ada di tungku bata.", refs=[3]),
    ],
    trivia=[
        dict(en="It is one of the founding cases of public interest litigation in Pakistan, begun not by a lawyer's petition but by a telegram [1].", id="Inilah salah satu perkara perintis gugatan kepentingan umum di Pakistan, yang dimulai bukan dengan permohonan pengacara, melainkan dengan sebuah telegram [1].", refs=[1]),
    ],
    refs=[
        dict(t="Record of Law, 'Darshan Masih versus The State' (case summary)", u="https://recordoflaw.in/darshan-masih-versus-the-state/", kind="secondary"),
        dict(t="Bonded Labour System (Abolition) Act, 1992 (Pakistan Code)", u="https://pakistancode.gov.pk/english/UY2FqaJw1-apaUY2Fqa-apaUY2Fvbpw%3D-sg-jjjjjjjjjjjjj", kind="official"),
        dict(t="The News on Sunday, 'Combating bonded labour'", u="https://www.thenews.com.pk/tns/detail/1037450-combating-bonded-labour", kind="news"),
    ],
))

E.append(dict(
    id="oc-18-2003", checked="2026-12-22",
    hook_en="Mexico asked a question about every worker without papers in the Americas.",
    hook_id="Meksiko mengajukan pertanyaan tentang setiap pekerja tanpa dokumen di seluruh Amerika.",
    why_en="It is the most quoted statement anywhere that a migrant who works has a worker's rights, papers or not. Courts, lawyers and IMR's own coding of 'arguments' lean on it.",
    why_id="Inilah pernyataan yang paling sering dikutip di mana pun bahwa migran yang bekerja memiliki hak-hak pekerja, berdokumen atau tidak. Pengadilan, pengacara, dan pengodean 'argumen' oleh IMR sendiri bersandar padanya.",
    story_en=[
        "In March 2002 the United States Supreme Court decided in Hoffman Plastic that a worker without papers, fired for joining a union, could not get back pay. Weeks later, Mexico asked the Inter-American Court whether a state may give undocumented workers fewer labour rights than others [1][2][3].",
        "On 17 September 2003 the Court answered no. Equality and non-discrimination, it said, are peremptory norms that bind every state. Once a migrant is employed, they hold the labour rights of any worker, whatever their migration status [1].",
    ],
    story_id=[
        "Pada Maret 2002 Mahkamah Agung Amerika Serikat memutus dalam perkara Hoffman Plastic bahwa pekerja tanpa dokumen yang dipecat karena bergabung dengan serikat pekerja tidak berhak atas upah yang tertunda. Beberapa minggu kemudian, Meksiko bertanya kepada Mahkamah Inter-Amerika apakah suatu negara boleh memberi pekerja tanpa dokumen hak ketenagakerjaan yang lebih sedikit daripada pekerja lain [1][2][3].",
        "Pada 17 September 2003 Mahkamah menjawab tidak. Menurut Mahkamah, kesetaraan dan nondiskriminasi adalah norma yang memaksa (peremptory norms) yang mengikat setiap negara. Begitu seorang migran bekerja, ia memegang hak-hak ketenagakerjaan seperti pekerja mana pun, apa pun status migrasinya [1].",
    ],
    path=[
        dict(d="2002-03-27", kind="origin", en="US Supreme Court decides Hoffman Plastic.", id="Mahkamah Agung AS memutus perkara Hoffman Plastic.", refs=[3], link="hoffman-2002"),
        dict(d="2003-09-17", kind="decision", en="Advisory opinion: labour rights do not depend on migration status.", id="Pendapat nasihat: hak ketenagakerjaan tidak bergantung pada status migrasi.", refs=[1]),
        dict(d="2004", kind="cited", en="Scholars analyse it in the leading journals, including the American Journal of International Law and NYU's Review of Law and Social Change.", id="Para sarjana mengkajinya di jurnal-jurnal terkemuka, termasuk American Journal of International Law dan Review of Law and Social Change dari NYU.", refs=[2, 4]),
        dict(d="2010-11-23", kind="followed", en="The Court builds on it in a contentious case: Vélez Loor v. Panama.", id="Mahkamah mengembangkannya dalam perkara sengketa: Vélez Loor v. Panama.", refs=[5], link="velez-loor-2010"),
    ],
    trivia=[
        dict(en="An advisory opinion binds no one directly, and the United States has not ratified the American Convention. Yet this opinion is far better known than most judgments that do bind [1][4].", id="Pendapat nasihat tidak mengikat siapa pun secara langsung, dan Amerika Serikat belum meratifikasi Konvensi Amerika. Namun pendapat ini jauh lebih dikenal daripada kebanyakan putusan yang mengikat [1][4].", refs=[1, 4]),
    ],
    refs=[
        dict(t="Inter-American Court of Human Rights, Advisory Opinion OC-18/03, Juridical Condition and Rights of Undocumented Migrants (English)", u="https://www.corteidh.or.cr/docs/opiniones/seriea_18_ing.pdf", kind="official"),
        dict(t="Beth Lyon, 'The Inter-American Court of Human Rights Defines Unauthorized Migrant Workers' Rights for the Hemisphere: A Comment on Advisory Opinion 18', NYU Review of Law & Social Change 28 (2004)", u="https://socialchangenyu.com/wp-content/uploads/2017/12/BETH-LYON_RLSC_28.34.pdf", kind="scholarly"),
        dict(t="Hoffman Plastic Compounds, Inc. v. NLRB (entry in this collection)", u="https://theimr.org/court-decisions/d/hoffman-2002/", kind="imr"),
        dict(t="Case note, 'Legal Status and Rights of Undocumented Workers. Advisory Opinion OC-18/03', American Journal of International Law (Cambridge Core)", u="https://www.cambridge.org/core/journals/american-journal-of-international-law/article/legal-status-and-rights-of-undocumented-workers-advisory-opinion-oc1803/AFFE08D80B8C5346864C66153389F172", kind="scholarly"),
        dict(t="Vélez Loor v. Panama (entry in this collection)", u="https://theimr.org/court-decisions/d/velez-loor-2010/", kind="imr"),
    ],
))

E.append(dict(
    id="il-adam-2013", checked="2026-12-22",
    hook_en="Three times the court struck the law down. Three times the Knesset wrote a new one.",
    hook_id="Tiga kali pengadilan membatalkan undang-undang itu. Tiga kali Knesset menulis yang baru.",
    why_en="It is a textbook case of a long dialogue, or tug-of-war, between a court and a legislature over detaining people who crossed a border to find safety and work.",
    why_id="Inilah contoh klasik dialog panjang, atau tarik-menarik, antara pengadilan dan pembentuk undang-undang mengenai penahanan orang yang menyeberangi perbatasan untuk mencari keselamatan dan pekerjaan.",
    story_en=[
        "Between 2006 and 2012 tens of thousands of people from Eritrea and Sudan crossed from Egypt into Israel. In 2012 the Knesset allowed them to be held for up to three years [1].",
        "On 16 September 2013 a panel of nine justices struck that down as a disproportionate violation of liberty [1]. What followed was a long back-and-forth: a new law and a desert 'open' facility called Holot, another ruling, another law, another ruling [2][3][4].",
    ],
    story_id=[
        "Antara 2006 dan 2012 puluhan ribu orang dari Eritrea dan Sudan menyeberang dari Mesir ke Israel. Pada 2012 Knesset mengizinkan mereka ditahan hingga tiga tahun [1].",
        "Pada 16 September 2013 majelis sembilan hakim membatalkannya karena merupakan pelanggaran kebebasan yang tidak proporsional [1]. Yang menyusul adalah tarik-ulur panjang: undang-undang baru dan fasilitas 'terbuka' di gurun bernama Holot, putusan lain, undang-undang lain, putusan lain lagi [2][3][4].",
    ],
    path=[
        dict(d="2013-09-16", kind="decision", en="Three-year detention struck down.", id="Penahanan tiga tahun dibatalkan.", refs=[1]),
        dict(d="2013-12", kind="law", en="New law: one year in closed detention, then the Holot facility in the Negev.", id="Undang-undang baru: satu tahun penahanan tertutup, lalu fasilitas Holot di Negev.", refs=[2]),
        dict(d="2014-09-22", kind="struck", en="Eitan case: the court strikes the new law down and orders Holot closed within 90 days.", id="Perkara Eitan: pengadilan membatalkan undang-undang baru dan memerintahkan Holot ditutup dalam 90 hari.", refs=[2], link="il-eitan-2014"),
        dict(d="2014-12", kind="law", en="The Knesset passes a third version: up to 20 months at Holot.", id="Knesset mengesahkan versi ketiga: hingga 20 bulan di Holot.", refs=[3]),
        dict(d="2015-08", kind="struck", en="Desta case: 20 months is disproportionate; the limit becomes 12 months.", id="Perkara Desta: 20 bulan tidak proporsional; batasnya menjadi 12 bulan.", refs=[3], link="il-desta-2015"),
        dict(d="2018-03-14", kind="people", en="Holot closes.", id="Holot ditutup.", refs=[4]),
    ],
    trivia=[
        dict(en="Holot was called an 'open' facility, but residents had to report there and sleep there, far out in the Negev desert, near the Egyptian border [4].", id="Holot disebut fasilitas 'terbuka', tetapi penghuninya wajib melapor dan bermalam di sana, jauh di gurun Negev, dekat perbatasan Mesir [4].", refs=[4]),
    ],
    refs=[
        dict(t="HCJ 7146/12 Adam v. Knesset, judgment of 16 September 2013 (Supreme Court of Israel, Hebrew)", u="https://supremedecisions.court.gov.il/Home/Download?path=HebrewVerdicts/12/460/071/b24&fileName=12071460.B24&type=2", kind="official"),
        dict(t="JTA, 'Detention facility for African migrants ordered shut', September 2014", u="https://jta.org/?p=911622", kind="news"),
        dict(t="The Forward, 'Israel's Supreme Court limits illegal migrants' detention to 12 months', August 2015", u="https://forward.com/news/breaking-news/318956/israels-supreme-court-limits-illegal-migrants-detention-to-12-months", kind="news"),
        dict(t="+972 Magazine, 'In lead-up to mass deportation, Israel closes Holot detention facility', March 2018", u="https://www.972mag.com/israel-closes-holot-the-desert-detention-facility-for-african-asylum-seekers/", kind="news"),
    ],
))

E.append(dict(
    id="afct-anudo-2018", checked="2026-12-22",
    hook_en="A man told he was not Tanzanian, pushed into Kenya, and left in no-man's land.",
    hook_id="Seorang pria diberi tahu bahwa ia bukan warga Tanzania, didorong ke Kenya, dan terlantar di wilayah tak bertuan.",
    why_en="Losing one's nationality is the end point of many migration stories. This is a leading African judgment on arbitrary deprivation of nationality, and its aftermath shows how states can push back against a regional court.",
    why_id="Kehilangan kewarganegaraan adalah titik akhir banyak kisah migrasi. Inilah putusan Afrika terkemuka tentang pencabutan kewarganegaraan secara sewenang-wenang, dan kelanjutannya menunjukkan bagaimana negara dapat melawan pengadilan kawasan.",
    story_en=[
        "Anudo Ochieng Anudo was born in Tanzania in 1979. In 2012 the authorities took his passport, said he was not a Tanzanian, and in 2014 expelled him to Kenya. Kenya did not accept him either, and he ended up living in the border zone between the two countries [1].",
        "On 22 March 2018 the African Court found the deprivation of nationality arbitrary. Because Tanzania was questioning documents it had itself issued, the burden of proof was on Tanzania. The Court ordered Tanzania to change its law so that people can challenge such decisions before a judge [1].",
    ],
    story_id=[
        "Anudo Ochieng Anudo lahir di Tanzania pada 1979. Pada 2012 pihak berwenang menyita paspornya, menyatakan ia bukan warga Tanzania, dan pada 2014 mengusirnya ke Kenya. Kenya juga tidak menerimanya, dan ia akhirnya tinggal di zona perbatasan antara kedua negara [1].",
        "Pada 22 Maret 2018 Mahkamah Afrika menyatakan pencabutan kewarganegaraan itu sewenang-wenang. Karena Tanzania mempersoalkan dokumen yang diterbitkannya sendiri, beban pembuktian ada pada Tanzania. Mahkamah memerintahkan Tanzania mengubah undang-undangnya agar orang dapat menggugat keputusan semacam itu di hadapan hakim [1].",
    ],
    path=[
        dict(d="2014", kind="people", en="Expelled to Kenya; stranded at the border.", id="Diusir ke Kenya; terlantar di perbatasan.", refs=[1]),
        dict(d="2018-03-22", kind="decision", en="African Court: arbitrary deprivation of nationality and expulsion.", id="Mahkamah Afrika: pencabutan kewarganegaraan dan pengusiran yang sewenang-wenang.", refs=[1]),
        dict(d="2019-11", kind="resisted", en="Tanzania withdraws its declaration letting individuals and NGOs bring cases to the Court.", id="Tanzania mencabut deklarasinya yang mengizinkan individu dan LSM mengajukan perkara ke Mahkamah.", refs=[2]),
        dict(d="2019", kind="cited", en="Reported in the International Law Reports, the standard collection of international judgments.", id="Dimuat dalam International Law Reports, kumpulan baku putusan internasional.", refs=[3]),
    ],
    trivia=[
        dict(en="Tanzania hosts the African Court itself, in Arusha, yet became the second state, after Rwanda, to withdraw individual access to it [2].", id="Tanzania adalah tuan rumah Mahkamah Afrika itu sendiri, di Arusha, tetapi menjadi negara kedua, setelah Rwanda, yang mencabut akses individu ke mahkamah tersebut [2].", refs=[2]),
    ],
    refs=[
        dict(t="Anudo v. United Republic of Tanzania (Application No. 012/2015) [2018] AfCHPR 5 (AfricanLII)", u="https://africanlii.org/akn/aa-au/judgment/afchpr/2018/5/eng@2018-03-22", kind="official"),
        dict(t="Centre for Human Rights, University of Pretoria, press statement on Tanzania's withdrawal, 5 December 2019", u="https://www.chr.up.ac.za/images/centrenews/2019/files/Centre%20for%20Human%20Rights%20expresses%20concern%20about%20Tanzanias%20withdrawal%20of%20access%20to%20the%20African%20Court%20by%20individuals%20and%20NGOs.pdf", kind="scholarly"),
        dict(t="Anudo v. United Republic of Tanzania, International Law Reports (Cambridge Core)", u="https://cambridge.org/core/journals/international-law-reports/article/anudo-v-united-republic-of-tanzania/87E81CB5152519FAAF023D64A99A4518", kind="scholarly"),
    ],
))

E.append(dict(
    id="jp-mclean-1978", checked="2026-12-22",
    hook_en="An English teacher joined anti-war marches. Japan would not renew his visa.",
    hook_id="Seorang guru bahasa Inggris ikut demonstrasi antiperang. Jepang menolak memperpanjang visanya.",
    why_en="It is still the starting point for every question about foreigners' rights in Japan, including the technical interns and specified skilled workers who now make up much of Japan's migrant workforce.",
    why_id="Perkara ini masih menjadi titik awal setiap pertanyaan tentang hak orang asing di Jepang, termasuk peserta magang teknis dan pekerja berketerampilan khusus yang kini menjadi bagian besar tenaga kerja migran Jepang.",
    story_en=[
        "Ronald Alan McLean, an American, came to Japan in 1969 to teach English and soon joined protests against the Vietnam War. When he applied to extend his stay, the Ministry of Justice refused, pointing to a job change it had not approved and to his political activities [1].",
        "The Tokyo District Court sided with him. The High Court reversed. On 4 October 1978 the Grand Bench of the Supreme Court ruled against him: constitutional rights do reach foreigners, it said, but only 'within the framework of the system of residence', and the Minister has wide discretion over renewals [1][2].",
    ],
    story_id=[
        "Ronald Alan McLean, warga Amerika, datang ke Jepang pada 1969 untuk mengajar bahasa Inggris dan segera ikut berunjuk rasa menentang Perang Vietnam. Ketika ia mengajukan perpanjangan izin tinggal, Kementerian Kehakiman menolak, dengan alasan perpindahan kerja yang tidak disetujui dan kegiatan politiknya [1].",
        "Pengadilan Distrik Tokyo memenangkannya. Pengadilan Tinggi membatalkannya. Pada 4 Oktober 1978 Majelis Besar Mahkamah Agung memutus ia kalah: hak konstitusional memang berlaku bagi orang asing, kata Mahkamah, tetapi hanya 'dalam kerangka sistem izin tinggal', dan Menteri memiliki keleluasaan luas atas perpanjangan [1][2].",
    ],
    path=[
        dict(d="1973", kind="decision", en="Tokyo District Court rules for McLean.", id="Pengadilan Distrik Tokyo memenangkan McLean.", refs=[1]),
        dict(d="1975", kind="appeal", en="Tokyo High Court reverses.", id="Pengadilan Tinggi Tokyo membatalkannya.", refs=[1]),
        dict(d="1978-10-04", kind="decision", en="Supreme Court Grand Bench: rights 'within the framework of the residence system'.", id="Majelis Besar Mahkamah Agung: hak 'dalam kerangka sistem izin tinggal'.", refs=[2]),
        dict(d="2014-07-18", kind="followed", en="The same reasoning runs through later rulings on foreigners' entitlements, such as public assistance for permanent residents.", id="Penalaran yang sama mengalir dalam putusan-putusan kemudian tentang hak orang asing, seperti bantuan sosial bagi penduduk tetap.", refs=[3], link="jp-welfare-2014"),
    ],
    trivia=[
        dict(en="After about eight years in Japan, McLean left for Hawaii to study classical Japanese music [1].", id="Setelah sekitar delapan tahun di Jepang, McLean pindah ke Hawaii untuk mempelajari musik klasik Jepang [1].", refs=[1]),
    ],
    refs=[
        dict(t="Yosha Bunko, 'McLean v. Ministry of Justice (1978)', translation and commentary", u="https://www.yoshabunko.com/yoshabunko/citizenship/McLean_v_MOJ_1978.html", kind="secondary"),
        dict(t="Supreme Court of Japan, judgments in English (search 'McLean' or 1975 (Gyo-Tsu) No. 120)", u="https://www.courts.go.jp/app/hanrei_en/search", kind="official"),
        dict(t="Permanent residents and public assistance (entry in this collection)", u="https://theimr.org/court-decisions/d/jp-welfare-2014/", kind="imr"),
    ],
))

E.append(dict(
    id="in-asiad-1982", checked="2026-12-22",
    hook_en="Stadiums for the Asian Games, built by workers paid less than the legal minimum.",
    hook_id="Stadion untuk Asian Games, dibangun oleh pekerja yang diupah di bawah upah minimum.",
    why_en="The workers were internal migrants, brought to Delhi from other states through contractors. The judgment's idea, that paying below the minimum wage is forced labour, is one of the most borrowed ideas in migrant labour law.",
    why_id="Para pekerja adalah migran dalam negeri, dibawa ke Delhi dari negara bagian lain melalui kontraktor. Gagasan putusan ini, bahwa membayar di bawah upah minimum adalah kerja paksa, termasuk gagasan yang paling banyak dipinjam dalam hukum perburuhan migran.",
    story_en=[
        "Delhi hosted the Asian Games in 1982. Thousands of workers built the stadiums, flyovers and hotels, recruited from other states by contractors. The People's Union for Democratic Rights sent three social scientists to look, and then wrote to the Supreme Court about what they found: wages below the minimum, children at work, no basic facilities [1][2].",
        "On 18 September 1982 the Court, in a judgment by Justice P. N. Bhagwati, held that labour for less than the minimum wage is 'forced labour' under Article 23 of the Constitution, and that the state must make contractors obey labour law [1].",
    ],
    story_id=[
        "Delhi menjadi tuan rumah Asian Games pada 1982. Ribuan pekerja membangun stadion, jalan layang, dan hotel, direkrut dari negara bagian lain oleh kontraktor. Persatuan Rakyat untuk Hak-Hak Demokratis (People's Union for Democratic Rights) mengirim tiga ilmuwan sosial untuk meninjau, lalu menyurati Mahkamah Agung tentang temuan mereka: upah di bawah minimum, anak-anak bekerja, tanpa fasilitas dasar [1][2].",
        "Pada 18 September 1982 Mahkamah, dalam putusan yang ditulis Hakim P. N. Bhagwati, berpendapat bahwa kerja dengan upah di bawah minimum adalah 'kerja paksa' menurut Pasal 23 Konstitusi, dan negara wajib memaksa kontraktor menaati hukum ketenagakerjaan [1].",
    ],
    path=[
        dict(d="1982-09-18", kind="decision", en="Below-minimum pay is forced labour; the state must enforce labour law against contractors.", id="Upah di bawah minimum adalah kerja paksa; negara wajib menegakkan hukum ketenagakerjaan terhadap kontraktor.", refs=[1]),
        dict(d="1983-12-16", kind="followed", en="The Court builds on it to free bonded quarry workers in Bandhua Mukti Morcha.", id="Mahkamah mengembangkannya untuk membebaskan pekerja tambang batu yang terjerat ijon dalam perkara Bandhua Mukti Morcha.", refs=[3], link="in-bandhua-1983"),
        dict(d="1983", kind="followed", en="It becomes a founding case of India's public interest litigation, where a letter can start a case.", id="Perkara ini menjadi salah satu perkara perintis gugatan kepentingan umum di India, ketika sepucuk surat dapat memulai perkara.", refs=[2]),
    ],
    trivia=[
        dict(en="The Court also held that these rights bind private employers and contractors, not only the state [1].", id="Mahkamah juga berpendapat bahwa hak-hak ini mengikat pemberi kerja dan kontraktor swasta, bukan hanya negara [1].", refs=[1]),
    ],
    refs=[
        dict(t="People's Union for Democratic Rights v. Union of India, AIR 1982 SC 1473 (Indian Kanoon)", u="https://indiankanoon.org/doc/496663/", kind="official"),
        dict(t="Legal Vidhiya, case summary of PUDR v. Union of India", u="https://legalvidhiya.com/peoples-union-for-democratic-rights-and-ors-v-union-of-india-air-1982-sc-1473/?amp=1", kind="secondary"),
        dict(t="Bandhua Mukti Morcha v. Union of India (entry in this collection)", u="https://theimr.org/court-decisions/d/in-bandhua-1983/", kind="imr"),
    ],
))

E.append(dict(
    id="yean-bosico-2005", checked="2026-12-22",
    hook_en="Two girls, born in the country, refused birth certificates because of where their parents came from.",
    hook_id="Dua anak perempuan, lahir di negara itu, ditolak akta kelahirannya karena asal orang tua mereka.",
    why_en="It settles that a parent's migration status cannot be passed on to a child born in the country, a rule that matters to every family of migrant workers. Eight years later a national court went the other way.",
    why_id="Perkara ini menegaskan bahwa status migrasi orang tua tidak dapat diturunkan kepada anak yang lahir di negara itu, aturan yang penting bagi setiap keluarga pekerja migran. Delapan tahun kemudian pengadilan nasional memutus sebaliknya.",
    story_en=[
        "Dilcia Yean and Violeta Bosico were born in the Dominican Republic to mothers of Dominican nationality and fathers of Haitian origin. In 1997 the civil registry refused to register their births late, asking for papers families like theirs could not get [1].",
        "Without a birth certificate Violeta could not stay in the regular day school and had to study at night. On 8 September 2005 the Inter-American Court held that the refusal was discriminatory, left the girls stateless, and that the migration status of a parent cannot be passed on to the child [1].",
    ],
    story_id=[
        "Dilcia Yean dan Violeta Bosico lahir di Republik Dominika dari ibu berkewarganegaraan Dominika dan ayah keturunan Haiti. Pada 1997 kantor catatan sipil menolak mendaftarkan kelahiran mereka secara terlambat, dengan meminta dokumen yang tidak dapat diperoleh keluarga seperti mereka [1].",
        "Tanpa akta kelahiran, Violeta tidak dapat tetap bersekolah di sekolah siang biasa dan harus belajar di malam hari. Pada 8 September 2005 Mahkamah Inter-Amerika berpendapat bahwa penolakan itu diskriminatif, membuat kedua anak itu tanpa kewarganegaraan, dan bahwa status migrasi orang tua tidak dapat diturunkan kepada anaknya [1].",
    ],
    path=[
        dict(d="2005-09-08", kind="decision", en="Inter-American Court: discrimination and statelessness.", id="Mahkamah Inter-Amerika: diskriminasi dan tanpa kewarganegaraan.", refs=[1]),
        dict(d="2013-09-23", kind="resisted", en="The Dominican Constitutional Tribunal rules the other way for a much wider group (TC/0168/13).", id="Mahkamah Konstitusi Dominika memutus sebaliknya untuk kelompok yang jauh lebih luas (TC/0168/13).", refs=[2], link="do-tc-168-2013"),
        dict(d="2014-08-28", kind="followed", en="The Inter-American Court repeats the rule in Expelled Dominicans and Haitians.", id="Mahkamah Inter-Amerika menegaskan kembali aturan itu dalam perkara Expelled Dominicans and Haitians.", refs=[3], link="expelled-dominicans-2014"),
    ],
    trivia=[
        dict(en="Dilcia was ten months old when her mother first asked to register her birth; the case took eight years to reach judgment [1].", id="Dilcia berusia sepuluh bulan ketika ibunya pertama kali meminta pendaftaran kelahirannya; perkara ini butuh delapan tahun hingga putusan [1].", refs=[1]),
    ],
    refs=[
        dict(t="Case of the Girls Yean and Bosico v. Dominican Republic, Series C No. 130, 8 September 2005 (English)", u="https://www.corteidh.or.cr/docs/casos/articulos/seriec_130_ing.pdf", kind="official"),
        dict(t="Sentencia TC/0168/13 (entry in this collection)", u="https://theimr.org/court-decisions/d/do-tc-168-2013/", kind="imr"),
        dict(t="Expelled Dominicans and Haitians v. Dominican Republic (entry in this collection)", u="https://theimr.org/court-decisions/d/expelled-dominicans-2014/", kind="imr"),
    ],
))

# Where each decision sits in the comparative and international debate, the decisions it
# is linked to (these draw the "web of decisions"), and IMR's importance rating.
#
# Rating: five yes/no tests, one point each, shown as 1 to 5 stars (at least 1):
#   reach     - it affects a large group of migrants, not only the parties
#   force     - it binds or guides other courts (top court, regional court, or a rule others follow)
#   afterlife - something visibly happened after it: a law changed, it was followed, enforced or resisted
#   debate    - it is a reference point in comparative or international debate
#   attention - it drew wide public or media attention
# Readers can rate too (form on each decision page); IMR reviews those ratings at each monthly refresh.
#
# kin: (decision id, relation) where relation is one of
#   sequel (what came next in the same story), same (same question elsewhere),
#   contrast (same question, other answer), builds (relies on it or is relied on), compare (comparator).
X = {
    "serrano-2009": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="Can a state give its own citizens a smaller remedy because they work abroad? Most equality cases about migrants ask how destination states treat foreigners. Serrano asks the mirror question about an origin state and its emigrants, which is why it sits beside destination-state cases on equal pay and severance.",
        debate_id="Bolehkah negara memberi warganya sendiri pemulihan lebih kecil karena mereka bekerja di luar negeri? Kebanyakan perkara kesetaraan tentang migran mempersoalkan perlakuan negara tujuan terhadap orang asing. Serrano mengajukan pertanyaan cerminannya tentang negara asal dan warganya yang beremigrasi, sehingga perkara ini berdampingan dengan perkara negara tujuan tentang upah setara dan pesangon.",
        kin=[("sameer-2014", "sequel"), ("kr-severance-2016", "contrast"), ("za-larbi-odam-1997", "same"), ("oc-18-2003", "builds")]),
    "vallejos-2013": dict(
        rate=dict(reach=1, force=1, afterlife=0, debate=1, attention=1),
        debate_en="It is a leading answer to a worldwide question: does a 'temporary' worker who stays for decades ever become a member? Hong Kong said no, as do Korea's and Japan's systems built on residence status. It is often set against settlement routes in other places, and against the idea that long residence itself creates ties a state must respect.",
        debate_id="Perkara ini adalah jawaban utama atas pertanyaan sedunia: apakah pekerja 'sementara' yang tinggal puluhan tahun pada akhirnya menjadi anggota masyarakat? Hong Kong menjawab tidak, seperti juga sistem Korea dan Jepang yang dibangun di atas status izin tinggal. Perkara ini sering dibandingkan dengan jalur menetap di tempat lain, dan dengan gagasan bahwa tinggal lama itu sendiri menciptakan ikatan yang wajib dihormati negara.",
        kin=[("lubiano-2020", "sequel"), ("kr-eps-2011", "same"), ("jp-mclean-1978", "same")]),
    "brasil-verde-2016": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="It joins the European Court's trafficking and forced-labour cases in saying that states must prevent, protect and investigate, not only refrain from enslaving. What it adds from the South is the link to poverty: the Court named economic position as a ground of structural discrimination.",
        debate_id="Perkara ini bergabung dengan perkara perdagangan orang dan kerja paksa di Mahkamah HAM Eropa yang menyatakan bahwa negara wajib mencegah, melindungi, dan menyelidiki, bukan sekadar tidak memperbudak. Yang ditambahkannya dari Selatan adalah kaitan dengan kemiskinan: Mahkamah menyebut posisi ekonomi sebagai dasar diskriminasi struktural.",
        kin=[("siliadin-2005", "compare"), ("rantsev-2010", "compare"), ("chowdury-2017", "compare"), ("br-stf-adpf-509-2020", "sequel"), ("in-asiad-1982", "same")]),
    "za-mahlangu-2020": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="Labour laws around the world leave out domestic and farm workers, the jobs migrants most often do. Courts in Korea and Israel have upheld such exclusions; South Africa's court struck one down. That split is at the heart of the debate on ILO Convention 189 on domestic workers.",
        debate_id="Hukum ketenagakerjaan di banyak negara mengecualikan pekerja rumah tangga dan pekerja pertanian, pekerjaan yang paling sering dilakukan migran. Pengadilan di Korea dan Israel menguatkan pengecualian semacam itu; pengadilan Afrika Selatan membatalkannya. Perbedaan itulah inti perdebatan seputar Konvensi ILO 189 tentang pekerja rumah tangga.",
        kin=[("kr-farm-hours-2021", "contrast"), ("il-gloten-2009", "contrast"), ("za-discovery-2008", "same")]),
    "sg-parti-liyani-2020": dict(
        rate=dict(reach=0, force=0, afterlife=1, debate=1, attention=1),
        debate_en="Most court cases about domestic workers in Asia are criminal cases where the worker is the victim. Here she was the accused. It belongs to a wider debate about how much the word of a live-in worker counts against her employer's, and who pays when the system gets it wrong.",
        debate_id="Kebanyakan perkara pengadilan tentang pekerja rumah tangga di Asia adalah perkara pidana dengan pekerja sebagai korban. Di sini ia justru terdakwa. Perkara ini termasuk perdebatan lebih luas tentang seberapa besar bobot keterangan pekerja yang tinggal di rumah majikan dibandingkan keterangan majikannya, dan siapa yang menanggung akibat ketika sistem keliru.",
        kin=[("hk-erwiana-2015", "compare"), ("my-adelina-2019", "contrast"), ("sg-gaiyathiri-2021", "same")]),
    "hk-erwiana-2015": dict(
        rate=dict(reach=0, force=0, afterlife=1, debate=1, attention=1),
        debate_en="It is the best-known of a set of abuse prosecutions in Hong Kong, Malaysia and Singapore. Set side by side, they show very different results for similar facts, and they feed the debate on whether live-in rules and agency debts make abuse easier to hide.",
        debate_id="Inilah yang paling dikenal di antara sejumlah penuntutan kekerasan di Hong Kong, Malaysia, dan Singapura. Jika disandingkan, hasilnya sangat berbeda untuk fakta yang mirip, dan perkara-perkara ini memberi bahan perdebatan apakah kewajiban tinggal di rumah majikan dan utang kepada agen membuat kekerasan lebih mudah disembunyikan.",
        kin=[("hk-kartika-2013", "same"), ("my-nirmala-2008", "same"), ("my-adelina-2019", "contrast"), ("siliadin-2005", "compare")]),
    "th-andy-hall-2016": dict(
        rate=dict(reach=0, force=0, afterlife=1, debate=1, attention=1),
        debate_en="It is a reference case in the international debate on lawsuits used to silence critics, often called SLAPPs, and on what buyers and brands owe to workers in their supply chains.",
        debate_id="Inilah perkara rujukan dalam perdebatan internasional tentang gugatan yang dipakai untuk membungkam pengkritik, sering disebut SLAPP, dan tentang kewajiban pembeli dan merek terhadap pekerja dalam rantai pasok mereka.",
        kin=[("th-thammakaset-2019", "same")]),
    "do-tc-168-2013": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=1),
        debate_en="It is the central example in the global debate on statelessness caused by migration status, and on what happens when a national court refuses a regional court's view. African bodies have faced similar questions about people whose parents or grandparents migrated.",
        debate_id="Inilah contoh utama dalam perdebatan global tentang ketiadaan kewarganegaraan akibat status migrasi, dan tentang apa yang terjadi ketika pengadilan nasional menolak pandangan pengadilan kawasan. Badan-badan HAM Afrika menghadapi pertanyaan serupa tentang orang yang orang tua atau kakek-neneknya bermigrasi.",
        kin=[("yean-bosico-2005", "contrast"), ("expelled-dominicans-2014", "sequel"), ("acerwc-nubian-2011", "same"), ("afct-anudo-2018", "same")]),
    "pk-darshan-masih-1990": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=0, attention=0),
        debate_en="With India's bonded-labour cases it forms a South Asian tradition in which top courts act on letters and telegrams from workers. The open question, then and now, is enforcement.",
        debate_id="Bersama perkara-perkara kerja ijon di India, perkara ini membentuk tradisi Asia Selatan ketika mahkamah agung bertindak atas surat dan telegram dari pekerja. Pertanyaan yang masih terbuka, dulu dan kini, adalah penegakannya.",
        kin=[("in-bandhua-1983", "same"), ("in-asiad-1982", "same"), ("brasil-verde-2016", "compare")]),
    "oc-18-2003": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=1),
        debate_en="It is the counterpoint to Hoffman Plastic in almost every comparison of undocumented workers' rights. It also sits alongside the ILO Committee on Freedom of Association and the courts of Korea and Japan, which reached similar status-blind answers on unions and injury compensation.",
        debate_id="Inilah tandingan Hoffman Plastic dalam hampir setiap perbandingan hak pekerja tanpa dokumen. Pendapat ini juga sejalan dengan Komite Kebebasan Berserikat ILO dan pengadilan Korea dan Jepang, yang sampai pada jawaban serupa tanpa memandang status untuk serikat pekerja dan ganti rugi kecelakaan.",
        kin=[("hoffman-2002", "contrast"), ("ilo-cfa-2121", "same"), ("kr-mtu-2015", "same"), ("jp-lost-earnings-1997", "same"), ("velez-loor-2010", "builds")]),
    "il-adam-2013": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="It is a leading example of courts limiting immigration detention. Courts in Korea and Taiwan later also demanded time limits and judicial review, so the debate is now about how long is too long, and who decides.",
        debate_id="Inilah contoh utama pengadilan membatasi penahanan imigrasi. Pengadilan di Korea dan Taiwan kemudian juga menuntut batas waktu dan pengujian oleh hakim, sehingga perdebatannya kini adalah berapa lama yang terlalu lama, dan siapa yang memutuskan.",
        kin=[("il-eitan-2014", "sequel"), ("il-desta-2015", "sequel"), ("kr-detention-2023", "same"), ("tw-jy-708-2013", "same")]),
    "afct-anudo-2018": dict(
        rate=dict(reach=0, force=1, afterlife=1, debate=1, attention=0),
        debate_en="It is part of the African human rights system's growing body of law on nationality and expulsion, and it is read together with the Americas' cases in the global campaign against statelessness.",
        debate_id="Perkara ini bagian dari kumpulan hukum sistem HAM Afrika yang terus berkembang tentang kewarganegaraan dan pengusiran, dan dibaca bersama perkara-perkara di Amerika dalam kampanye global melawan ketiadaan kewarganegaraan.",
        kin=[("acerwc-nubian-2011", "same"), ("achpr-good-2010", "same"), ("achpr-amnesty-zambia-1999", "same"), ("do-tc-168-2013", "compare")]),
    "jp-mclean-1978": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="Its formula, rights 'within the framework of the residence system', is the classic statement of a view shared well beyond Japan: that a state's control of entry and stay can limit the rights a foreigner holds. It is the opposite pole from OC-18's status-blind approach.",
        debate_id="Rumusannya, hak 'dalam kerangka sistem izin tinggal', adalah pernyataan klasik pandangan yang dianut jauh di luar Jepang: bahwa kendali negara atas masuk dan tinggal dapat membatasi hak yang dimiliki orang asing. Inilah kutub yang berlawanan dengan pendekatan OC-18 yang tidak memandang status.",
        kin=[("jp-welfare-2014", "builds"), ("jp-suffrage-1995", "builds"), ("jp-chong-2005", "builds"), ("vallejos-2013", "same"), ("oc-18-2003", "contrast")]),
    "in-asiad-1982": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="Its reading of forced labour, which includes work for less than the legal wage, is wider than the ILO's classic definition. It is cited in debates on whether economic pressure alone can make labour 'forced', and it began a line of Indian cases that ends, for now, with the Court's orders for migrant workers during the 2020 lockdown.",
        debate_id="Tafsirnya tentang kerja paksa, yang mencakup kerja dengan upah di bawah ketentuan, lebih luas daripada definisi klasik ILO. Perkara ini dikutip dalam perdebatan apakah tekanan ekonomi saja dapat membuat kerja menjadi 'paksa', dan memulai rangkaian perkara India yang, untuk sementara, berakhir dengan perintah Mahkamah bagi pekerja migran selama karantina wilayah 2020.",
        kin=[("in-bandhua-1983", "builds"), ("in-salal-1983", "builds"), ("in-migrants-2021", "builds"), ("pk-darshan-masih-1990", "same"), ("brasil-verde-2016", "same")]),
    "yean-bosico-2005": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="It is the leading regional ruling that a child's nationality cannot depend on a parent's migration status. It is read with Japan's 2008 nationality ruling and the African children's committee decision on Nubian children in Kenya.",
        debate_id="Inilah putusan kawasan utama bahwa kewarganegaraan anak tidak boleh bergantung pada status migrasi orang tuanya. Putusan ini dibaca bersama putusan kewarganegaraan Jepang 2008 dan keputusan komite anak Afrika tentang anak-anak Nubia di Kenya.",
        kin=[("do-tc-168-2013", "contrast"), ("expelled-dominicans-2014", "sequel"), ("jp-nationality-2008", "same"), ("acerwc-nubian-2011", "same")]),
}
# What we looked for and found after a first search (22 Dec 2026), added to the entries.
def _add(i, path=None, refs=None):
    e = next(x for x in E if x["id"] == i)
    base = len(e["refs"])
    for r in refs or []:
        e["refs"].append(r)
    for p in path or []:
        p["refs"] = [base + n for n in p["refs"]]
        e["path"].append(p)


_add("do-tc-168-2013",
     path=[dict(d="2015-02", kind="unenforced", en="When the deadline passed, only 8,755 of the roughly 110,000 people in 'Group B' (births never registered) had applied for the naturalisation route.",
                id="Ketika batas waktu berakhir, hanya 8.755 dari sekitar 110.000 orang di 'Kelompok B' (kelahiran yang tidak pernah dicatat) yang mendaftar untuk jalur naturalisasi.", refs=[1])],
     refs=[dict(t="Amnesty International, 'Without papers, I am no one': stateless people in the Dominican Republic (AMR 27/2755/2015)", u="https://www.amnesty.org/ar/wp-content/uploads/2021/05/AMR2719882015ENGLISH.pdf", kind="secondary")])
_add("za-mahlangu-2020",
     path=[dict(d="2023-11", kind="unenforced", en="Three years on, fewer than 20 domestic workers' claims have been submitted, a legal aid group reports; Maria Mahlangu's own family's claim was held up because her former employers would not fill in the forms.",
                id="Tiga tahun kemudian, menurut sebuah lembaga bantuan hukum, kurang dari 20 klaim pekerja rumah tangga yang diajukan; klaim keluarga Maria Mahlangu sendiri tertahan karena mantan majikannya tidak mau mengisi formulir.", refs=[1, 2])],
     refs=[dict(t="allAfrica (Daily Maverick), 'Three years after the landmark ConCourt ruling, very little has changed with their access to compensation', 28 November 2023", u="https://allafrica.com/stories/202311280019.html", kind="news"),
           dict(t="The Citizen, 'Domestic workers need more time to lodge compensation claims, say unions'", u="https://www.citizen.co.za/news/domestic-workers-need-more-time-to-lodge-compensation-claims-say-unions", kind="news")])
_add("afct-anudo-2018",
     path=[dict(d="2018-04", kind="people", en="His lawyers say the ruling means he can come back from the border zone; whether Tanzania has carried it out is not yet reported.",
                id="Para pengacaranya menyatakan putusan ini berarti ia dapat kembali dari zona perbatasan; apakah Tanzania telah menjalankannya belum dilaporkan.", refs=[1])],
     refs=[dict(t="Asylum Access, 'A man unlawfully deported can return from no man's land on border with Kenya; Tanzania must improve immigration laws', 2018", u="https://asylumaccess.org/?p=5160", kind="secondary")])

# Knowledge gaps: what we looked for and could not find. Shown with an invitation to help.
GAPS = {
    "serrano-2009": ("Have the struck-down words ever been removed from the printed law? A 2014 bill tried. We could not confirm whether any later law, such as the 2021 law that created the Department of Migrant Workers, did so.",
                     "Apakah kata-kata yang dibatalkan itu pernah dihapus dari teks undang-undang? Sebuah RUU 2014 mencobanya. Kami belum dapat memastikan apakah undang-undang berikutnya, seperti undang-undang 2021 yang membentuk Departemen Pekerja Migran, telah menghapusnya."),
    "vallejos-2013": ("What happened to Evangeline Vallejos after 2013? Did she stay in Hong Kong?",
                      "Apa yang terjadi pada Evangeline Vallejos setelah 2013? Apakah ia tetap di Hong Kong?"),
    "brasil-verde-2016": ("Has the criminal conviction of the ranch owner and manager become final, and have all the workers been paid?",
                          "Apakah putusan pidana terhadap pemilik dan pengelola peternakan sudah berkekuatan tetap, dan apakah semua pekerja sudah dibayar?"),
    "za-mahlangu-2020": ("How many domestic workers' claims has the Compensation Fund paid since 2023? Was the Mahlangu family's own claim finally paid?",
                         "Berapa banyak klaim pekerja rumah tangga yang telah dibayar Dana Kompensasi sejak 2023? Apakah klaim keluarga Mahlangu sendiri akhirnya dibayar?"),
    "sg-parti-liyani-2020": ("What changed in how police and prosecutors handle employers' complaints against domestic workers after this case?",
                             "Apa yang berubah dalam cara polisi dan penuntut umum menangani pengaduan majikan terhadap pekerja rumah tangga setelah perkara ini?"),
    "hk-erwiana-2015": ("Was the HK$809,430 award actually paid in full?", "Apakah ganti rugi HK$809.430 itu benar-benar dibayar penuh?"),
    "th-andy-hall-2016": ("How exactly did the 10 million baht civil case end? Some reports say the company withdrew it in October 2020; others describe a Supreme Court ruling in 2021.",
                          "Bagaimana tepatnya perkara perdata 10 juta baht itu berakhir? Sebagian laporan menyebut perusahaan mencabutnya pada Oktober 2020; laporan lain menyebut putusan Mahkamah Agung pada 2021."),
    "do-tc-168-2013": ("How many people lost their documents because of the ruling, and how many have them back? No official count has been published.",
                       "Berapa banyak orang yang kehilangan dokumen karena putusan ini, dan berapa yang sudah memperolehnya kembali? Belum ada angka resmi yang dipublikasikan."),
    "pk-darshan-masih-1990": ("On what date was the judgment delivered? It is reported in the 1990 volume, but some accounts date it to 1989.",
                              "Pada tanggal berapa putusan ini dibacakan? Putusan ini dimuat dalam jilid 1990, tetapi sebagian sumber menyebut 1989."),
    "oc-18-2003": ("Has a court in Asia, Africa or the Middle East relied on this opinion? We have not yet found one.",
                   "Apakah ada pengadilan di Asia, Afrika, atau Timur Tengah yang bersandar pada pendapat ini? Kami belum menemukannya."),
    "il-adam-2013": ("Where did the people held at Holot go after it closed in 2018?", "Ke mana orang-orang yang ditahan di Holot pergi setelah fasilitas itu ditutup pada 2018?"),
    "afct-anudo-2018": ("Has Tanzania restored Anudo's nationality and changed its law, as the Court ordered?", "Apakah Tanzania telah memulihkan kewarganegaraan Anudo dan mengubah undang-undangnya, sebagaimana diperintahkan Mahkamah?"),
    "jp-mclean-1978": ("Is the Supreme Court's own English translation of the judgment online? We could not find a stable link.",
                       "Apakah terjemahan bahasa Inggris resmi dari Mahkamah Agung untuk putusan ini tersedia daring? Kami belum menemukan tautan yang tetap."),
    "in-asiad-1982": ("Did the Asiad workers receive the wages owed to them after the judgment?", "Apakah para pekerja Asiad menerima upah yang menjadi hak mereka setelah putusan?"),
    "yean-bosico-2005": ("Did the Dominican Republic pay the compensation and give the two girls their documents?", "Apakah Republik Dominika membayar ganti rugi dan memberikan dokumen kepada kedua anak itu?"),
}

# Batch 2 (22 Dec 2026): the next 15 decisions, kept in their own file.
from afterlife_batch2 import E2, X2, GAPS2  # noqa: E402
E += E2
X.update(X2)
GAPS.update(GAPS2)

for e in E:
    e.update(X[e["id"]])
    e["gaps"] = [dict(en=GAPS[e["id"]][0], id=GAPS[e["id"]][1])]
    e["kin"] = [dict(id=k, rel=r) for k, r in e["kin"]]
    e["stars"] = max(1, sum(e["rate"].values()))

if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parents[2] / "data" / "court-decisions" / "afterlife.json"
    KINDS = {"origin", "decision", "appeal", "law", "struck", "followed", "cited", "enforced", "unenforced", "people", "resisted"}
    for e in E:
        n = len(e["refs"])
        for p in e["path"]:
            assert p["kind"] in KINDS, (e["id"], p["kind"])
            assert all(1 <= r <= n for r in p["refs"]), (e["id"], p)
        for t in e["trivia"]:
            assert all(1 <= r <= n for r in t["refs"]), (e["id"], t)
        for r in e["refs"]:
            assert r["u"].startswith("https://"), (e["id"], r)
        e["path"].sort(key=lambda p: p["d"])
    out.write_text(json.dumps({"version": "2026-12-22", "entries": E}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(E), "entries ->", out)
