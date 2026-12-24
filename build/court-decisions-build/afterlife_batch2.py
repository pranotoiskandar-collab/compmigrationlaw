# Batch 2 of decision stories (22 Dec 2026): the next 15 decisions by importance.
# Same rules as afterlife_entries.py (read its header). Imported there; do not run alone.
# Facts come from searches on 22 Dec 2026. Where only a news or secondary page confirmed a
# fact, the reference is marked so. What we could not confirm is left out and listed in GAPS2.

IMR = "https://theimr.org/court-decisions/d/%s/"


def imr(i, name):
    return dict(t="%s (entry in this collection)" % name, u=IMR % i, kind="imr")


E2 = []

E2.append(dict(
    id="kav-laoved-2006", checked="2026-12-22",
    hook_en="A visa that tied a worker to one boss, and a court that untied it.",
    hook_id="Visa yang mengikat pekerja pada satu majikan, dan pengadilan yang melepaskan ikatan itu.",
    why_en="It is one of the very few top-court rulings anywhere that struck down the 'binding' of migrant workers to a single employer, the feature at the heart of kafala and of many guest-worker schemes in Asia.",
    why_id="Inilah salah satu dari sedikit putusan pengadilan tertinggi di dunia yang membatalkan 'pengikatan' pekerja migran pada satu majikan, ciri yang menjadi inti sistem kafala dan banyak skema pekerja tamu di Asia.",
    story_en=[
        "In Israel in the early 2000s, a foreign worker's permit to stay named one employer. Leave that employer, for any reason, and the worker lost the right to be in the country. Kav LaOved, a workers' hotline, took the policy to the High Court of Justice in 2002 [1][2].",
        "On 30 March 2006 a panel of President Barak, Vice-President Emeritus Cheshin and Justice Levy granted the petition. Justice Levy, writing the main opinion, held that the arrangement violated the workers' dignity and liberty under the Basic Law, and that it failed the test of proportionality: there was no rational link between binding workers and the state's stated aim of keeping track of them, and gentler means existed [1][2].",
        "The state was told to design a new system that did not bind workers to a single employer [3]. The ruling did not end the story. A year later a majority of the same court let a different scheme for Turkish construction workers stand, over Justice Levy's dissent, and a 2020 report found the government relying more on contractor arrangements in which workers still cannot change employer [4].",
    ],
    story_id=[
        "Di Israel pada awal 2000-an, izin tinggal pekerja asing mencantumkan satu majikan. Jika pekerja meninggalkan majikan itu, apa pun alasannya, ia kehilangan hak untuk berada di negara itu. Kav LaOved, sebuah layanan pengaduan pekerja, membawa kebijakan itu ke Mahkamah Agung yang bersidang sebagai Pengadilan Tinggi Keadilan (High Court of Justice) pada 2002 [1][2].",
        "Pada 30 Maret 2006 majelis yang terdiri atas Ketua Barak, mantan Wakil Ketua (Vice-President Emeritus) Cheshin, dan Hakim Levy mengabulkan permohonan. Hakim Levy, yang menulis pendapat utama, berpendapat bahwa pengaturan itu melanggar martabat dan kebebasan pekerja menurut Undang-Undang Dasar (Basic Law), dan tidak lolos uji proporsionalitas: tidak ada kaitan rasional antara mengikat pekerja dan tujuan negara untuk mengawasi mereka, dan tersedia cara yang lebih ringan [1][2].",
        "Negara diperintahkan merancang sistem baru yang tidak mengikat pekerja pada satu majikan [3]. Putusan ini tidak mengakhiri cerita. Setahun kemudian, mayoritas hakim di pengadilan yang sama membiarkan skema lain untuk pekerja konstruksi asal Turki tetap berlaku, dengan Hakim Levy berbeda pendapat, dan sebuah laporan tahun 2020 menemukan bahwa pemerintah makin mengandalkan pengaturan melalui kontraktor yang pekerjanya tetap tidak dapat berganti majikan [4].",
    ],
    path=[
        dict(d="2002", kind="origin", en="Kav LaOved challenges the binding arrangement.", id="Kav LaOved menggugat pengaturan pengikatan.", refs=[1]),
        dict(d="2006-03-30", kind="decision", en="The High Court of Justice holds the binding arrangement unconstitutional.", id="Pengadilan Tinggi Keadilan menyatakan pengaturan pengikatan inkonstitusional.", refs=[1, 2]),
        dict(d="2007", kind="resisted", en="A majority upholds a separate scheme for Turkish construction workers; Justice Levy dissents.", id="Mayoritas hakim menguatkan skema terpisah untuk pekerja konstruksi asal Turki; Hakim Levy berbeda pendapat.", refs=[4]),
        dict(d="2020", kind="unenforced", en="A report finds the state relying more on contractor schemes in which workers cannot change employer.", id="Sebuah laporan menemukan negara makin mengandalkan skema kontraktor yang pekerjanya tidak dapat berganti majikan.", refs=[4]),
    ],
    trivia=[
        dict(en="The judge who wrote the main opinion in 2006, Justice Levy, found himself in the minority a year later when the same question came back in a different form [4].",
             id="Hakim yang menulis pendapat utama pada 2006, Hakim Levy, menjadi minoritas setahun kemudian ketika pertanyaan yang sama kembali dalam bentuk lain [4].", refs=[4]),
    ],
    refs=[
        dict(t="HCJ 4542/02 Kav LaOved v. Government of Israel, 30 March 2006 (Hebrew text, Supreme Court of Israel)", u="https://supremedecisions.court.gov.il/Home/Download?path=HebrewVerdicts/02/420/045/O28&fileName=02045420_o28.txt&type=2", kind="official"),
        dict(t="English translation, Versa: Opinions of the Supreme Court of Israel (Cardozo School of Law)", u="https://versa.cardozo.yu.edu/sites/default/files/upload/opinions/Kav%20LaOved%20Worker%27s%20Hotline%20v.%20Government%20of%20Israel.pdf", kind="scholarly"),
        dict(t="Association for Civil Rights in Israel, 'Court orders cancellation of migrant worker binding arrangement'", u="https://law.acri.org.il/en/?p=310", kind="secondary"),
        dict(t="Hotline for Refugees and Migrants, report on the Yilmazlar construction workers (2020)", u="https://hotline.org.il/wp-content/uploads/2020/03/Yilmazlar-Report-Final-English-Version-for-Web.pdf", kind="secondary"),
    ],
))

E2.append(dict(
    id="za-khosa-2004", checked="2026-12-22",
    hook_en="Poor, old and settled in South Africa for years, but 'not citizens', so no pension. Until 2004.",
    hook_id="Miskin, lanjut usia, dan sudah bertahun-tahun menetap di Afrika Selatan, tetapi 'bukan warga negara', sehingga tanpa pensiun. Sampai 2004.",
    why_en="It is a leading ruling that a social right written for 'everyone' really does reach people who are not citizens, and it shows a court repairing a statute rather than simply striking it down.",
    why_id="Inilah putusan utama bahwa hak sosial yang ditulis untuk 'setiap orang' benar-benar menjangkau orang yang bukan warga negara, dan memperlihatkan pengadilan memperbaiki undang-undang alih-alih sekadar membatalkannya.",
    story_en=[
        "The applicants were Mozambican citizens with permanent residence in South Africa, and they were poor. The Social Assistance Act reserved the old-age grant, the child-support grant and the care-dependency grant for South African citizens [1][2].",
        "On 4 March 2004 the Constitutional Court, by seven votes to two, held the exclusion unconstitutional. Justice Mokgoro wrote that the Constitution gives the right of access to social security to 'everyone', and permanent residents are part of 'everyone'. The exclusion also broke the right to equality [1][2].",
        "Instead of leaving a gap, the Court read the words 'or permanent resident' into the Act, so the grants were open to permanent residents too [1].",
    ],
    story_id=[
        "Para pemohon adalah warga negara Mozambik yang memiliki izin tinggal tetap di Afrika Selatan, dan mereka miskin. Undang-Undang Bantuan Sosial (Social Assistance Act) membatasi tunjangan hari tua, tunjangan anak, dan tunjangan perawatan bagi warga negara Afrika Selatan [1][2].",
        "Pada 4 Maret 2004 Mahkamah Konstitusi, dengan tujuh suara berbanding dua, menyatakan pengecualian itu inkonstitusional. Hakim Mokgoro menulis bahwa Konstitusi memberikan hak atas jaminan sosial kepada 'setiap orang', dan penduduk tetap termasuk 'setiap orang'. Pengecualian itu juga melanggar hak atas kesetaraan [1][2].",
        "Alih-alih meninggalkan kekosongan, Mahkamah membaca kata-kata 'atau penduduk tetap' ke dalam undang-undang, sehingga tunjangan juga terbuka bagi penduduk tetap [1].",
    ],
    path=[
        dict(d="2004-03-04", kind="decision", en="Constitutional Court reads 'or permanent resident' into the Social Assistance Act.", id="Mahkamah Konstitusi membaca 'atau penduduk tetap' ke dalam Undang-Undang Bantuan Sosial.", refs=[1, 2]),
    ],
    trivia=[
        dict(en="Justice Mokgoro also wrote the 1997 Larbi-Odam judgment on foreign teachers: the same judge, seven years apart, opening a door for permanent residents [1][3].",
             id="Hakim Mokgoro juga menulis putusan Larbi-Odam 1997 tentang guru asing: hakim yang sama, berselang tujuh tahun, membuka pintu bagi penduduk tetap [1][3].", refs=[1, 3]),
    ],
    refs=[
        dict(t="Khosa v. Minister of Social Development [2004] ZACC 11, 4 March 2004 (SAFLII)", u="https://www.saflii.org/za/cases/ZACC/2004/11.html", kind="official"),
        dict(t="Constitutional Court of South Africa, case record (Constitutional Court collections)", u="https://collections.concourt.org.za/handle/20.500.12144/2211", kind="official"),
        imr("za-larbi-odam-1997", "Larbi-Odam v. MEC for Education (North-West Province)"),
    ],
))

E2.append(dict(
    id="za-larbi-odam-1997", checked="2026-12-22",
    hook_en="Ghanaian teachers in a South African classroom, and a rule that said they could never be permanent.",
    hook_id="Guru-guru asal Ghana di ruang kelas Afrika Selatan, dan aturan yang menyatakan mereka tidak pernah boleh menjadi pegawai tetap.",
    why_en="It is an early ruling in which South Africa's new Constitutional Court treated citizenship as a ground of unfair discrimination, though the Constitution does not list it, and it gave reasons other courts still quote: non-citizens have little political power and cannot easily change their status.",
    why_id="Inilah putusan awal ketika Mahkamah Konstitusi Afrika Selatan yang baru memperlakukan kewarganegaraan sebagai dasar diskriminasi yang tidak adil, meskipun Konstitusi tidak mencantumkannya, dengan alasan yang masih dikutip: orang bukan warga negara memiliki sedikit kekuatan politik dan tidak mudah mengubah statusnya.",
    story_en=[
        "Charles Kweku Larbi-Odam, Gabriel Kofi Tuglo and other teachers from abroad were working in schools in the North West Province. A 1995 regulation said no one could hold a permanent teaching post unless they were a South African citizen [1][2].",
        "The High Court upheld the rule. On 26 November 1997 the Constitutional Court, in a unanimous judgment by Justice Mokgoro, reversed it. Citizenship is not on the list of grounds in the equality clause, but the Court found the discrimination unfair all the same: non-citizens are a minority with little political voice, and citizenship is a personal attribute that is hard to change [1][2].",
        "The Court extended permanent posts to permanent residents, leaving the state free to treat temporary residents differently [1].",
    ],
    story_id=[
        "Charles Kweku Larbi-Odam, Gabriel Kofi Tuglo, dan guru-guru lain dari luar negeri bekerja di sekolah-sekolah di Provinsi Barat Laut. Sebuah peraturan tahun 1995 menyatakan tidak seorang pun boleh menduduki jabatan guru tetap kecuali warga negara Afrika Selatan [1][2].",
        "Pengadilan Tinggi menguatkan aturan itu. Pada 26 November 1997 Mahkamah Konstitusi, dalam putusan bulat yang ditulis Hakim Mokgoro, membatalkannya. Kewarganegaraan tidak tercantum dalam daftar dasar diskriminasi pada klausul kesetaraan, tetapi Mahkamah tetap menilai diskriminasi itu tidak adil: orang bukan warga negara adalah minoritas dengan suara politik yang kecil, dan kewarganegaraan adalah sifat pribadi yang sulit diubah [1][2].",
        "Mahkamah membuka jabatan tetap bagi penduduk tetap, dan tetap membolehkan negara memperlakukan penduduk sementara secara berbeda [1].",
    ],
    path=[
        dict(d="1995", kind="origin", en="A regulation reserves permanent teaching posts for citizens.", id="Sebuah peraturan menyediakan jabatan guru tetap hanya bagi warga negara.", refs=[1]),
        dict(d="1996", kind="appeal", en="The High Court upholds the rule.", id="Pengadilan Tinggi menguatkan aturan itu.", refs=[2]),
        dict(d="1997-11-26", kind="decision", en="The Constitutional Court holds the rule unfairly discriminatory against permanent residents.", id="Mahkamah Konstitusi menyatakan aturan itu mendiskriminasi penduduk tetap secara tidak adil.", refs=[1, 2]),
    ],
    trivia=[
        dict(en="The appeal came up from the Bophuthatswana Provincial Division, a court that still bore the name of an apartheid-era 'homeland' folded back into South Africa only a few years before [2].",
             id="Banding ini berasal dari Divisi Provinsi Bophuthatswana, pengadilan yang masih menyandang nama salah satu 'tanah air' (homeland) era apartheid yang baru beberapa tahun sebelumnya dikembalikan ke dalam Afrika Selatan [2].", refs=[2]),
    ],
    refs=[
        dict(t="Larbi-Odam v. MEC for Education (North-West Province) [1997] ZACC 16, 26 November 1997 (SAFLII)", u="https://www.saflii.org/za/cases/ZACC/1997/16.html", kind="official"),
        dict(t="Constitutional Court of South Africa, case record CCT 2/97", u="https://collections.concourt.org.za/handle/20.500.12144/2030", kind="official"),
    ],
))

E2.append(dict(
    id="kr-mtu-2015", checked="2026-12-22",
    hook_en="A union of migrant workers, a ten-year lawsuit, and a sit-in that won the last word.",
    hook_id="Serikat pekerja migran, gugatan sepuluh tahun, dan aksi duduk yang memenangkan kata terakhir.",
    why_en="Korea's Supreme Court held that a worker is anyone who lives on wages, whatever their visa. It is the clearest top-court ruling in Asia that undocumented migrants can form and join a union.",
    why_id="Mahkamah Agung Korea berpendapat bahwa pekerja adalah siapa saja yang hidup dari upah, apa pun visanya. Inilah putusan pengadilan tertinggi paling jelas di Asia bahwa migran tanpa dokumen boleh membentuk dan bergabung dengan serikat pekerja.",
    story_en=[
        "In 2005 migrant workers in Seoul, Gyeonggi and Incheon set up their own union and asked the Ministry of Labor to register it. On 3 June 2005 the Seoul regional labour office refused, after asking for a list of members to check their immigration status. The union sued [1][2].",
        "It lost in the first court in 2006 and won in the Seoul High Court in February 2007, and the case reached the Supreme Court in 2007. There it waited. Meanwhile several of the union's leaders were arrested and deported [3][4]. On 25 June 2015 the Supreme Court upheld the lower court: anyone who lives on wages is a worker under the Trade Union Act, and immigration status does not change that [1][2].",
        "The ministry still did not register the union. It asked for changes to the bylaws and turned the union down again. The union began a sit-in outside the ministry on 27 July, and on 20 August 2015 it finally received its registration [5][6].",
    ],
    story_id=[
        "Pada 2005 pekerja migran di Seoul, Gyeonggi, dan Incheon mendirikan serikat pekerja sendiri dan meminta Kementerian Tenaga Kerja mencatatkannya. Kementerian menolak dengan alasan banyak anggotanya tidak memiliki status hukum. Serikat itu menggugat [1][2].",
        "Serikat menang di Pengadilan Tinggi, dan perkara sampai ke Mahkamah Agung pada 2007. Di sana perkara itu menunggu. Sementara itu beberapa pemimpin serikat ditangkap dan dideportasi [3][4]. Pada 25 Juni 2015 Mahkamah Agung menguatkan putusan sebelumnya: setiap orang yang hidup dari upah adalah pekerja menurut Undang-Undang Serikat Pekerja (Trade Union Act), dan status imigrasi tidak mengubahnya [1][2].",
        "Kementerian tetap tidak mencatatkan serikat itu. Kementerian meminta perubahan anggaran dasar dan kembali menolak. Serikat memulai aksi duduk di depan kementerian pada 27 Juli, dan pada 20 Agustus 2015 akhirnya menerima pencatatan [5][6].",
    ],
    path=[
        dict(d="2005", kind="origin", en="The ministry refuses to register the new migrants' union; the union sues.", id="Kementerian menolak mencatat serikat migran yang baru; serikat menggugat.", refs=[2]),
        dict(d="2007", kind="appeal", en="After the union wins in the High Court, the ministry appeals to the Supreme Court.", id="Setelah serikat menang di Pengadilan Tinggi, kementerian mengajukan kasasi ke Mahkamah Agung.", refs=[1]),
        dict(d="2011-09", kind="people", en="A court rules against the deportation order for one of the union's leaders.", id="Pengadilan memutus melawan perintah deportasi terhadap salah satu pemimpin serikat.", refs=[4]),
        dict(d="2015-06-25", kind="decision", en="The Supreme Court holds that migrant workers, documented or not, can form a union.", id="Mahkamah Agung menyatakan pekerja migran, berdokumen atau tidak, boleh membentuk serikat.", refs=[1, 2]),
        dict(d="2015-07-27", kind="resisted", en="The ministry rejects the registration again; the union begins a sit-in.", id="Kementerian kembali menolak pencatatan; serikat memulai aksi duduk.", refs=[5]),
        dict(d="2015-08-20", kind="enforced", en="The union receives its registration.", id="Serikat menerima pencatatan.", refs=[6]),
    ],
    trivia=[
        dict(en="The case number 2007Du4995 tells the story: filed at the Supreme Court in 2007, decided in 2015, eight years later [1].",
             id="Nomor perkara 2007Du4995 sudah bercerita: didaftarkan di Mahkamah Agung pada 2007, diputus pada 2015, delapan tahun kemudian [1].", refs=[1]),
    ],
    refs=[
        dict(t="Seoul High Court, 2006Nu6774, 1 February 2007, the judgment the Supreme Court upheld in 2007Du4995 on 25 June 2015 (National Law Information Center)", u="https://www.law.go.kr/LSW/precInfoP.do?precSeq=70668", kind="official"),
        dict(t="The Korea Times, 'Illegal aliens will be allowed to set up unions', 25 June 2015", u="https://www.koreatimes.co.kr/southkorea/20150625/illegal-aliens-will-be-allowed-to-set-up-unions", kind="news"),
        dict(t="Amnesty International, Republic of Korea: migrant union leaders (ASA 25/009/2008)", u="https://www.amnesty.org/en/wp-content/uploads/2021/07/asa250092008en.pdf", kind="secondary"),
        dict(t="The Korea Times, 'Court rules against deportation order for leader of Migrants' Trade Union', 15 September 2011", u="https://www.koreatimes.co.kr/southkorea/20110915/court-rules-against-deportation-order-for-leader-of-migrants-trade-union", kind="news"),
        dict(t="The Korea Times, 'Migrant workers decry denial of labor union', 27 July 2015", u="https://www.koreatimes.co.kr/southkorea/20150727/migrant-workers-decry-denial-of-labor-union", kind="news"),
        dict(t="ITUC Survey of violations of trade union rights, 'Ministry repeatedly blocks migrant workers' union'", u="https://survey.ituc-csi.org/Ministry-repeatedly-blocks-migrant.html", kind="secondary"),
    ],
))

E2.append(dict(
    id="hoffman-2002", checked="2026-12-22",
    hook_en="Fired for backing a union, owed $66,951, and paid nothing, because of a borrowed birth certificate.",
    hook_id="Dipecat karena mendukung serikat, berhak atas $66.951, dan tidak dibayar sepeser pun, karena akta kelahiran pinjaman.",
    why_en="It is the best-known ruling on the other side of the global debate: a top court putting immigration control ahead of labour remedies. Courts and bodies across the Americas, and the ILO, answered it.",
    why_id="Inilah putusan paling terkenal di sisi lain perdebatan global: pengadilan tertinggi yang mendahulukan pengendalian imigrasi di atas pemulihan hak buruh. Pengadilan dan lembaga di seluruh Amerika, serta ILO, menjawabnya.",
    story_en=[
        "In May 1988 Jose Castro was hired at a plastics plant in California after showing a birth certificate that belonged to a friend born in Texas. When a union drive began that December, he supported it, and in January 1989 he was laid off with others who did [1].",
        "The National Labor Relations Board found the layoffs illegal and awarded Castro $66,951 in back pay, plus interest. On 27 March 2002 the Supreme Court, five votes to four, took the award away. Chief Justice Rehnquist wrote that paying wages for work not done to someone who could not lawfully work would run against immigration law. Justice Breyer, for the four dissenters, pointed out that the agencies in charge of immigration, the Justice Department among them, had said back pay would not get in the way of immigration policy [1].",
        "Within a year the Inter-American Court, in its advisory opinion on undocumented migrants, rejected this reasoning, and the ILO's Committee on Freedom of Association found that the remedies left were not enough to protect undocumented workers from anti-union discrimination [2][3][4].",
    ],
    story_id=[
        "Pada Mei 1988 Jose Castro diterima bekerja di sebuah pabrik plastik di California setelah menunjukkan akta kelahiran milik seorang teman yang lahir di Texas. Ketika upaya pembentukan serikat dimulai pada Desember tahun itu, ia mendukungnya, dan pada Januari 1989 ia diberhentikan bersama pekerja lain yang juga mendukung [1].",
        "Dewan Hubungan Perburuhan Nasional (National Labor Relations Board) menyatakan pemberhentian itu melanggar hukum dan memberi Castro upah tertunggak (back pay) $66.951 ditambah bunga. Pada 27 Maret 2002 Mahkamah Agung, dengan lima suara berbanding empat, membatalkan pemberian itu. Ketua Mahkamah Rehnquist menulis bahwa membayar upah untuk pekerjaan yang tidak dilakukan kepada orang yang tidak boleh bekerja secara sah bertentangan dengan hukum imigrasi. Hakim Breyer, mewakili empat hakim yang berbeda pendapat, menunjukkan bahwa lembaga yang mengurus imigrasi, termasuk Departemen Kehakiman, telah menyatakan upah tertunggak tidak akan menghambat kebijakan imigrasi [1].",
        "Dalam setahun, Mahkamah HAM Antar-Amerika, dalam pendapat nasihatnya tentang migran tanpa dokumen, menolak penalaran ini, dan Komite Kebebasan Berserikat ILO menilai pemulihan yang tersisa tidak cukup untuk melindungi pekerja tanpa dokumen dari diskriminasi anti-serikat [2][3][4].",
    ],
    path=[
        dict(d="1988-12", kind="origin", en="Castro backs a union drive and is laid off.", id="Castro mendukung pembentukan serikat dan diberhentikan.", refs=[1]),
        dict(d="2002-03-27", kind="decision", en="The Supreme Court strikes out the back-pay award, 5 to 4.", id="Mahkamah Agung membatalkan pemberian upah tertunggak, 5 lawan 4.", refs=[1]),
        dict(d="2003-09-17", kind="resisted", en="The Inter-American Court's Advisory Opinion OC-18 says labour rights belong to every worker, whatever their status.", id="Pendapat Nasihat OC-18 Mahkamah HAM Antar-Amerika menyatakan hak buruh dimiliki setiap pekerja, apa pun statusnya.", refs=[2], link="oc-18-2003"),
        dict(d="2003-11", kind="resisted", en="The ILO Committee on Freedom of Association finds the remaining remedies inadequate.", id="Komite Kebebasan Berserikat ILO menilai pemulihan yang tersisa tidak memadai.", refs=[3], link="ilo-cfa-2227-2003"),
        dict(d="2011", kind="followed", en="The Labor Board holds that Hoffman bars back pay even where the employer knew the worker's status when hiring (Mezonos Maven Bakery).", id="Dewan Hubungan Perburuhan menyatakan Hoffman menutup upah tertunggak bahkan bila majikan mengetahui status pekerja saat merekrut (Mezonos Maven Bakery).", refs=[5]),
    ],
    trivia=[
        dict(en="The back pay covered three and a half years: from the layoff until the day the company learned that Castro was undocumented, which it found out at the hearing itself [1].",
             id="Upah tertunggak itu mencakup tiga setengah tahun: dari pemberhentian sampai hari perusahaan mengetahui Castro tidak berdokumen, yang baru diketahuinya dalam persidangan itu sendiri [1].", refs=[1]),
    ],
    refs=[
        dict(t="Hoffman Plastic Compounds, Inc. v. NLRB, 535 U.S. 137 (2002) (Legal Information Institute, Cornell Law School)", u="https://www.law.cornell.edu/supct/html/00-1595.ZO.html", kind="official"),
        imr("oc-18-2003", "Advisory Opinion OC-18/03, Juridical Condition and Rights of Undocumented Migrants"),
        imr("ilo-cfa-2227-2003", "ILO Committee on Freedom of Association, Case No. 2227 (United States)"),
        dict(t="Human Rights Watch, Blood, Sweat, and Fear (2005), chapter on international standards and Hoffman", u="https://www.hrw.org/reports/2005/usa0105/8.htm", kind="secondary"),
        dict(t="NLRB, 'Board holds that Supreme Court decision forecloses backpay remedy for undocumented workers' (Mezonos Maven Bakery)", u="https://www.nlrb.gov/news-outreach/news-story/board-holds-that-supreme-court-decision-forecloses-backpay-remedy-for", kind="official"),
    ],
))

E2.append(dict(
    id="in-migrants-2021", checked="2026-12-22",
    hook_en="The long walk home in 2020, and a court that asked: why does no one know who these workers are?",
    hook_id="Perjalanan pulang berjalan kaki pada 2020, dan pengadilan yang bertanya: mengapa tidak ada yang tahu siapa para pekerja ini?",
    why_en="It turned a humanitarian crisis into lasting duties: a national register of informal workers and food rations that travel with the worker. It is a rare case of a court tackling internal migrants, who are most of the world's migrant workers.",
    why_id="Putusan ini mengubah krisis kemanusiaan menjadi kewajiban yang bertahan: daftar nasional pekerja informal dan jatah pangan yang ikut berpindah bersama pekerja. Inilah contoh langka pengadilan yang menangani migran dalam negeri, yang merupakan sebagian besar pekerja migran di dunia.",
    story_en=[
        "When India locked down in March 2020, millions of migrant workers lost their work overnight and set off for their home villages, many on foot. In May 2020 the Supreme Court opened a case on its own motion: In Re Problems and Miseries of Migrant Labourers [1][2].",
        "On 29 June 2021 Justices Ashok Bhushan and M.R. Shah gave judgment. Every state had to put 'One Nation One Ration Card' in place by 31 July 2021, so that a worker could draw subsidised grain wherever they were. The central government had to build, with the National Informatics Centre, a portal to register unorganised and migrant workers, and states had to run community kitchens while the pandemic lasted. The Court called the Labour Ministry's delay in registering workers unpardonable [2][3].",
        "The portal, called e-Shram, went live on 26 August 2021. By April 2023 about 28.9 crore (289 million) workers had registered, and the Court ordered states to give ration cards within three months to registered workers who still lacked one [4][5].",
    ],
    story_id=[
        "Ketika India memberlakukan karantina wilayah pada Maret 2020, jutaan pekerja migran kehilangan pekerjaan dalam semalam dan berangkat pulang ke desa, banyak di antaranya berjalan kaki. Pada Mei 2020 Mahkamah Agung membuka perkara atas prakarsanya sendiri (suo motu): In Re Problems and Miseries of Migrant Labourers [1][2].",
        "Pada 29 Juni 2021 Hakim Ashok Bhushan dan M.R. Shah menjatuhkan putusan. Setiap negara bagian wajib menerapkan 'Satu Bangsa Satu Kartu Jatah' (One Nation One Ration Card) paling lambat 31 Juli 2021, sehingga pekerja dapat mengambil beras bersubsidi di mana pun ia berada. Pemerintah pusat wajib membangun, bersama Pusat Informatika Nasional (National Informatics Centre), portal pendaftaran pekerja informal dan migran, dan negara bagian wajib menjalankan dapur umum selama pandemi berlangsung. Mahkamah menyebut kelambatan Kementerian Tenaga Kerja dalam mendaftar pekerja tidak dapat dimaafkan [2][3].",
        "Portal itu, bernama e-Shram, mulai berjalan pada 26 Agustus 2021. Pada April 2023 sekitar 28,9 crore (289 juta) pekerja telah terdaftar, dan Mahkamah memerintahkan negara bagian memberikan kartu jatah dalam tiga bulan kepada pekerja terdaftar yang belum memilikinya [4][5].",
    ],
    path=[
        dict(d="2020-05", kind="origin", en="The Supreme Court opens a case on its own motion as migrant workers walk home.", id="Mahkamah Agung membuka perkara atas prakarsa sendiri ketika pekerja migran berjalan pulang.", refs=[1]),
        dict(d="2021-06-29", kind="decision", en="Judgment: ration cards that travel, a national register, community kitchens.", id="Putusan: kartu jatah yang dapat dibawa pindah, daftar nasional, dapur umum.", refs=[2, 3]),
        dict(d="2021-08-26", kind="enforced", en="The Labour Ministry launches the e-Shram portal.", id="Kementerian Tenaga Kerja meluncurkan portal e-Shram.", refs=[4]),
        dict(d="2023-04-20", kind="enforced", en="The Court orders ration cards within three months for e-Shram registrants without one.", id="Mahkamah memerintahkan kartu jatah dalam tiga bulan bagi pendaftar e-Shram yang belum memilikinya.", refs=[4, 5]),
        dict(d="2024-11", kind="enforced", en="States hold special camps to issue the cards; Nagaland cites a further Supreme Court order of 4 October 2024.", id="Negara bagian mengadakan layanan khusus untuk menerbitkan kartu; Nagaland merujuk perintah Mahkamah Agung lebih lanjut tanggal 4 Oktober 2024.", refs=[6]),
    ],
    trivia=[
        dict(en="The case is still open: it began in 2020 as a suo motu petition, and the Court has kept giving orders in it years after the pandemic [5][6].",
             id="Perkara ini masih terbuka: dimulai pada 2020 sebagai permohonan suo motu, dan Mahkamah terus memberi perintah di dalamnya bertahun-tahun setelah pandemi [5][6].", refs=[5, 6]),
    ],
    refs=[
        dict(t="Supreme Court of India, Suo Motu Writ Petition (Civil) No. 6 of 2020 (Indian Kanoon search)", u="https://indiankanoon.org/search/?formInput=In+Re%3A+Problems+and+Miseries+of+Migrant+Labourers", kind="official"),
        dict(t="SCC Online, 'One Nation One Ration Card scheme to be a reality in all states by July 31st: read Supreme Court directions', 29 June 2021", u="https://www.scconline.com/blog/post/2021/06/29/migrant-labourers-one-nation-one-ration-card-scheme-to-be-a-reality-in-all-states-by-july-31st-read-supreme-court-directions/", kind="secondary"),
        dict(t="The Leaflet, 'SC asks states to implement one nation one ration scheme by July 31'", u="https://theleaflet.in/sc-asks-states-to-implement-one-nation-one-ration-scheme-by-july-31-centre-to-develop-portal-for-registration-of-unorganized-labour-migrant-workers/", kind="news"),
        dict(t="Supreme Court order of 20 April 2023 (copy at LiveLaw)", u="https://www.livelaw.in/pdf_upload/332-in-re-problems-and-miseries-of-migrant-labourers-20-apr-2023-469618.pdf", kind="official"),
        dict(t="SCC Online, 'Register all migrants on eShram portal for ration card within 3 months: Supreme Court', 24 April 2023", u="https://www.scconline.com/blog/post/2023/04/24/register-all-migrants-on-eshram-portal-for-ration-card-within-3-months-supreme-court-migrant-labourers-welfare-law-national-food-security-legal-updates-research-news/", kind="secondary"),
        dict(t="Government of Nagaland, Department of Information and Public Relations, notice on ration-card camps for e-Shram registrants (November 2024)", u="https://ipr.nagaland.gov.in/node/15152", kind="official"),
    ],
))

E2.append(dict(
    id="expelled-dominicans-2014", checked="2026-12-22",
    hook_en="Six families put over the border, and a judgment the state answered by trying to leave the court.",
    hook_id="Enam keluarga diusir melewati perbatasan, dan putusan yang dijawab negara dengan mencoba keluar dari pengadilan.",
    why_en="It is the international court's answer to TC/0168/13, and the Dominican response is one of the starkest examples of a state resisting a regional human rights court.",
    why_id="Inilah jawaban pengadilan internasional atas TC/0168/13, dan tanggapan Republik Dominika adalah salah satu contoh paling tajam negara yang melawan pengadilan HAM kawasan.",
    story_en=[
        "In the 1990s and in 2000 Dominican officials rounded up members of six families of Haitian descent and expelled them to Haiti, within hours, with no hearing and no chance to appeal. Most of them were Dominican nationals; seven were Haitian nationals [1][2].",
        "In August 2014 the Inter-American Court found the expulsions arbitrary and collective. It went further: the 2013 Constitutional Tribunal ruling TC/0168/13 and the 2014 Law 169-14 breached the rights to nationality and equality, and the state had to make sure they stopped producing legal effects [1][3].",
        "On 4 November 2014 the Dominican Constitutional Tribunal, in TC/0256/14, declared that the country's acceptance of the Inter-American Court's jurisdiction had been unconstitutional. The Inter-American Commission said that ruling had no effect in international law, and in 2019 the Court said the same and noted that none of the reparations in this case had been carried out [4][5][6].",
    ],
    story_id=[
        "Pada 1990-an dan tahun 2000 aparat Dominika menangkap anggota enam keluarga keturunan Haiti dan mengusir mereka ke Haiti, dalam hitungan jam, tanpa pemeriksaan dan tanpa kesempatan banding. Sebagian besar dari mereka berkewarganegaraan Dominika; tujuh orang berkewarganegaraan Haiti [1][2].",
        "Pada Agustus 2014 Mahkamah HAM Antar-Amerika menyatakan pengusiran itu sewenang-wenang dan kolektif. Mahkamah melangkah lebih jauh: putusan Mahkamah Konstitusi 2013 TC/0168/13 dan Undang-Undang 169-14 tahun 2014 melanggar hak atas kewarganegaraan dan kesetaraan, dan negara wajib memastikan keduanya tidak lagi menimbulkan akibat hukum [1][3].",
        "Pada 4 November 2014 Mahkamah Konstitusi Dominika, dalam TC/0256/14, menyatakan bahwa penerimaan yurisdiksi Mahkamah HAM Antar-Amerika oleh negara itu inkonstitusional. Komisi HAM Antar-Amerika menyatakan putusan itu tidak berakibat apa pun menurut hukum internasional, dan pada 2019 Mahkamah menyatakan hal yang sama serta mencatat bahwa tidak satu pun pemulihan dalam perkara ini telah dilaksanakan [4][5][6].",
    ],
    path=[
        dict(d="1999", kind="origin", en="Members of six families are expelled to Haiti without a hearing (in 1999 and 2000, and earlier for one family).", id="Anggota enam keluarga diusir ke Haiti tanpa pemeriksaan (pada 1999 dan 2000, dan lebih awal untuk satu keluarga).", refs=[1, 2]),
        dict(d="2014-08-28", kind="decision", en="The Inter-American Court finds the expulsions arbitrary and orders TC/0168/13 and Law 169-14 left without effect.", id="Mahkamah HAM Antar-Amerika menyatakan pengusiran sewenang-wenang dan memerintahkan TC/0168/13 serta UU 169-14 tidak diberlakukan.", refs=[1], link="do-tc-168-2013"),
        dict(d="2014-11-04", kind="resisted", en="The Dominican Constitutional Tribunal declares the acceptance of the Court's jurisdiction unconstitutional (TC/0256/14).", id="Mahkamah Konstitusi Dominika menyatakan penerimaan yurisdiksi Mahkamah inkonstitusional (TC/0256/14).", refs=[4]),
        dict(d="2014-11", kind="resisted", en="The Inter-American Commission says TC/0256/14 has no effect in international law.", id="Komisi HAM Antar-Amerika menyatakan TC/0256/14 tidak berakibat menurut hukum internasional.", refs=[5]),
        dict(d="2019-04", kind="unenforced", en="The Court reaffirms its jurisdiction and records that no reparation in this case has been carried out.", id="Mahkamah menegaskan kembali yurisdiksinya dan mencatat tidak ada pemulihan dalam perkara ini yang dilaksanakan.", refs=[6]),
    ],
    trivia=[
        dict(en="The judgment is dated August 2014 but was only made public on 22 October 2014, which is why sources give different dates [3].",
             id="Putusan ini bertanggal Agustus 2014 tetapi baru diumumkan pada 22 Oktober 2014, sehingga sumber-sumber menyebut tanggal yang berbeda [3].", refs=[3]),
    ],
    refs=[
        dict(t="Inter-American Court of Human Rights, Expelled Dominicans and Haitians v. Dominican Republic, Series C No. 282 (2014)", u="https://www.corteidh.or.cr/docs/casos/articulos/seriec_282_ing.pdf", kind="official"),
        dict(t="Open Society Justice Initiative, Expelled Dominicans and Haitians v. Dominican Republic (case page)", u="https://www.justiceinitiative.org/litigation/expelled-dominicans-and-haitians-v-dominican-republic", kind="secondary"),
        dict(t="CEJIL, case page: Expelled Dominican and Haitian persons", u="https://cejil.org/en/case/expelled-dominican-and-haitian-persons-from-the-dominican-republic/", kind="secondary"),
        dict(t="Americas Quarterly, 'The solitude of the Dominican Republic' (on TC/0256/14)", u="https://americasquarterly.org/blog/the-solitude-of-the-dominican-republic/", kind="news"),
        dict(t="Inter-American Commission on Human Rights, press release 130/14 on TC/0256/14", u="https://www.oas.org/en/iachr/media_center/PReleases/2014/130.asp", kind="official"),
        dict(t="CEJIL, 'Inter-American Court maintains its competency to hear cases from Dominican Republic' (2019)", u="https://cejil.org/en/press-releases/inter-american-court-maintains-its-competency-to-hear-cases-from-dominican-republic", kind="secondary"),
    ],
))

E2.append(dict(
    id="velez-loor-2010", checked="2026-12-22",
    hook_en="An Ecuadorian traveller, a prison sentence for crossing a border, and the rule that migration is not a crime.",
    hook_id="Seorang pelancong asal Ekuador, hukuman penjara karena melintasi perbatasan, dan kaidah bahwa migrasi bukan kejahatan.",
    why_en="It is the Inter-American Court's leading ruling that a state may not jail people as punishment for irregular entry, and that detention of migrants must be the exception, in places separate from prisons.",
    why_id="Inilah putusan utama Mahkamah HAM Antar-Amerika bahwa negara tidak boleh memenjarakan orang sebagai hukuman atas masuk secara tidak teratur, dan bahwa penahanan migran harus menjadi pengecualian, di tempat yang terpisah dari penjara.",
    story_en=[
        "In November 2002 Jesús Tranquilino Vélez Loor, from Ecuador, was arrested in Panama's Darién region. He had entered without papers before and been expelled. Under a 1960 decree he was sentenced for breaking a deportation order and held in Panamanian prisons until he was deported in September 2003. He said he was tortured [1].",
        "On 23 November 2010 the Inter-American Court, accepting Panama's partial admission of responsibility, held that the state had breached his rights to personal liberty, a fair hearing and humane treatment, and the principle of legality. Prison sentences to punish irregular migration were incompatible with the American Convention, and migrants held for migration reasons had to be kept apart from people accused or convicted of crimes [1].",
        "Panama paid the compensation and gave the medical care the Court ordered. Two orders remained open years later: an investigation of the torture he reported, and suitable places for detained migrants [2][3].",
    ],
    story_id=[
        "Pada November 2002 Jesús Tranquilino Vélez Loor, asal Ekuador, ditangkap di wilayah Darién, Panama. Sebelumnya ia pernah masuk tanpa dokumen dan dideportasi. Berdasarkan dekret tahun 1960, ia dihukum karena melanggar perintah deportasi dan ditahan di penjara-penjara Panama sampai dideportasi pada September 2003. Ia menyatakan telah disiksa [1].",
        "Pada 23 November 2010 Mahkamah HAM Antar-Amerika, menerima pengakuan tanggung jawab sebagian dari Panama, menyatakan negara itu melanggar hak atas kebebasan pribadi, peradilan yang adil, dan perlakuan manusiawi, serta asas legalitas. Hukuman penjara untuk menghukum migrasi tidak teratur bertentangan dengan Konvensi Amerika, dan migran yang ditahan karena alasan migrasi harus dipisahkan dari orang yang disangka atau dihukum karena kejahatan [1].",
        "Panama membayar ganti rugi dan memberikan perawatan kesehatan yang diperintahkan Mahkamah. Dua perintah masih terbuka bertahun-tahun kemudian: penyelidikan atas penyiksaan yang dilaporkannya, dan tempat yang layak bagi migran yang ditahan [2][3].",
    ],
    path=[
        dict(d="2002-11", kind="origin", en="Vélez Loor is arrested in Darién and later sentenced to prison.", id="Vélez Loor ditangkap di Darién dan kemudian dijatuhi hukuman penjara.", refs=[1]),
        dict(d="2010-11-23", kind="decision", en="The Inter-American Court: no prison as punishment for irregular migration.", id="Mahkamah HAM Antar-Amerika: tidak boleh ada penjara sebagai hukuman atas migrasi tidak teratur.", refs=[1]),
        dict(d="2012-02", kind="people", en="Vélez Loor holds a hunger strike in Bolivia to press for compliance.", id="Vélez Loor melakukan mogok makan di Bolivia untuk mendesak pelaksanaan putusan.", refs=[4]),
        dict(d="2013-02-13", kind="enforced", en="The Court's first compliance review: compensation and care given, other orders open.", id="Tinjauan pelaksanaan pertama Mahkamah: ganti rugi dan perawatan telah diberikan, perintah lain masih terbuka.", refs=[2]),
        dict(d="2014-08-19", kind="followed", en="Advisory Opinion OC-21 on migrant children builds on the same principles.", id="Pendapat Nasihat OC-21 tentang anak migran dibangun di atas prinsip yang sama.", refs=[5], link="oc-21-2014"),
        dict(d="2019-09", kind="unenforced", en="The victim's lawyers report that the torture investigation and proper migrant detention facilities are still pending.", id="Kuasa hukum korban melaporkan bahwa penyelidikan penyiksaan dan fasilitas penahanan migran yang layak masih tertunda.", refs=[3]),
    ],
    trivia=[
        dict(en="The man at the centre of a landmark on migrant detention went on hunger strike in La Paz in 2012 to ask whether the judgment was being carried out [4].",
             id="Orang yang menjadi pusat putusan penting tentang penahanan migran ini melakukan mogok makan di La Paz pada 2012 untuk menanyakan apakah putusan sedang dilaksanakan [4].", refs=[4]),
    ],
    refs=[
        dict(t="Inter-American Court of Human Rights, Vélez Loor v. Panama, Series C No. 218, 23 November 2010", u="https://www.corteidh.or.cr/docs/casos/articulos/seriec_218_ing.pdf", kind="official"),
        dict(t="Inter-American Court, monitoring compliance resolution, 13 February 2013", u="https://www.corteidh.or.cr/docs/supervisiones/Velez_13_02_13.pdf", kind="official"),
        dict(t="CEJIL observations on compliance, 19 September 2019 (filed with the Court)", u="https://www.corteidh.or.cr/docs/supervisiones/escritos/velez_loor_vs_panama/obs_rep_19_sep_2019.pdf", kind="official"),
        dict(t="El Universo, 'Ecuatoriano cumple en Bolivia 40 días de huelga de hambre contra Panamá', 24 February 2012", u="https://www.eluniverso.com/2012/02/24/1/1360/ecuatoriano-cumple-bolivia-40-dias-huelga-hambre-contra-panama.html", kind="news"),
        imr("oc-21-2014", "Advisory Opinion OC-21/14, Rights and Guarantees of Children in the Context of Migration"),
    ],
))

E2.append(dict(
    id="tw-jy-708-2013", checked="2026-12-22",
    hook_en="Held for 'a reasonable time' with no judge in sight. Taiwan's Constitutional Court said: not any more.",
    hook_id="Ditahan 'selama waktu yang wajar' tanpa hakim yang memeriksa. Mahkamah Konstitusi Taiwan berkata: tidak lagi.",
    why_en="It extended the constitution's guarantee of personal liberty to foreigners on the same terms as citizens, and it led directly to a new law putting immigration detention under judges.",
    why_id="Putusan ini memperluas jaminan konstitusi atas kebebasan pribadi kepada orang asing dengan syarat yang sama seperti warga negara, dan langsung melahirkan undang-undang baru yang menempatkan penahanan imigrasi di bawah pengawasan hakim.",
    story_en=[
        "Taiwan's Immigration Act let the National Immigration Agency hold a foreigner awaiting removal 'temporarily', and extend that detention, without any judge looking at it [1].",
        "On 6 February 2013 the Constitutional Court (then the Justices of the Judicial Yuan) held in Interpretation No. 708 that the guarantee of personal liberty in Article 8 of the Constitution protects foreigners just as it protects citizens. Detention without a prompt chance to go to court, and extensions without judicial review, were unconstitutional. The provision would lose effect within two years [1].",
        "Parliament amended the Immigration Act in January 2015, just before the deadline. Detention by the agency was cut to 15 days, and any longer detention now needs a judge, with an overall limit [2][3].",
    ],
    story_id=[
        "Undang-Undang Imigrasi Taiwan membolehkan Badan Imigrasi Nasional menahan orang asing yang menunggu pemulangan 'untuk sementara', dan memperpanjang penahanan itu, tanpa diperiksa hakim [1].",
        "Pada 6 Februari 2013 Mahkamah Konstitusi (saat itu Majelis Hakim Yuan Yudisial) menyatakan dalam Interpretasi No. 708 bahwa jaminan kebebasan pribadi dalam Pasal 8 Konstitusi melindungi orang asing sama seperti warga negara. Penahanan tanpa kesempatan segera menghadap pengadilan, dan perpanjangan tanpa pengujian oleh hakim, inkonstitusional. Ketentuan itu kehilangan kekuatan paling lambat dua tahun kemudian [1].",
        "Parlemen mengubah Undang-Undang Imigrasi pada Januari 2015, tepat sebelum batas waktu. Penahanan oleh badan imigrasi dipersingkat menjadi 15 hari, dan penahanan yang lebih lama kini memerlukan hakim, dengan batas keseluruhan [2][3].",
    ],
    path=[
        dict(d="2013-02-06", kind="decision", en="Interpretation No. 708: foreigners' detention must face a judge promptly.", id="Interpretasi No. 708: penahanan orang asing harus segera diperiksa hakim.", refs=[1]),
        dict(d="2013-07-05", kind="followed", en="Interpretation No. 710 applies the same reasoning to residents from mainland China.", id="Interpretasi No. 710 menerapkan penalaran yang sama pada penduduk dari Tiongkok daratan.", refs=[4], link="tw-jy-710-2013"),
        dict(d="2015-01-23", kind="law", en="The Immigration Act is amended: 15 days' detention by the agency, longer only with a judge.", id="Undang-Undang Imigrasi diubah: penahanan 15 hari oleh badan imigrasi, lebih lama hanya dengan hakim.", refs=[2, 3]),
    ],
    trivia=[
        dict(en="Five months later the Court decided a second detention case, No. 710, about people from mainland China, who are not 'foreigners' under Taiwan's law and so needed a ruling of their own [4].",
             id="Lima bulan kemudian Mahkamah memutus perkara penahanan kedua, No. 710, tentang orang dari Tiongkok daratan, yang menurut hukum Taiwan bukan 'orang asing' sehingga memerlukan putusan tersendiri [4].", refs=[4]),
    ],
    refs=[
        dict(t="J.Y. Interpretation No. 708, 6 February 2013 (Constitutional Court, English)", u="https://www2.judicial.gov.tw/FYDownload/EN/p03_01.asp?expno=708", kind="official"),
        dict(t="International Detention Coalition, visit to Taiwan (on the 2015 Immigration Act amendments)", u="https://idcoalition.org/es/idc_visit_taiwan/", kind="secondary"),
        dict(t="Judicial Reform Foundation, Taiwan shadow report 2016, point 62 (detention periods after the amendment)", u="https://jrf-tw.gitbooks.io/taiwan-cor-shadow-report-2016-en/content/cor-62.html", kind="secondary"),
        imr("tw-jy-710-2013", "J.Y. Interpretation No. 710"),
    ],
))

E2.append(dict(
    id="kr-eps-2011", checked="2026-12-22",
    hook_en="Three chances to change job in three years. Korea's Constitutional Court said that was fair.",
    hook_id="Tiga kesempatan berganti pekerjaan dalam tiga tahun. Mahkamah Konstitusi Korea menilai itu adil.",
    why_en="It is the main ruling upholding a guest-worker system's limits on changing employer, and it stands opposite the Israeli Kav LaOved ruling on the same question. The limits are still argued over today.",
    why_id="Inilah putusan utama yang menguatkan pembatasan sistem pekerja tamu dalam berganti majikan, dan berdiri berseberangan dengan putusan Kav LaOved di Israel atas pertanyaan yang sama. Pembatasan ini masih diperdebatkan hingga kini.",
    story_en=[
        "Under Korea's Employment Permit System, a migrant worker may change workplace only for listed reasons and only a set number of times, three within the first three years. In 2007 workers challenged the limit before the Constitutional Court [1][2].",
        "On 29 September 2011 the Court upheld it: the limit, it held, did not breach the workers' freedom to choose an occupation [1][2].",
        "Ten years later a new challenge to the system's restrictions failed again, in December 2021, by seven votes to two [3]. Reports of abuse of workers who could not leave their employers kept the question alive in 2025 [4].",
    ],
    story_id=[
        "Dalam Sistem Izin Kerja (Employment Permit System) Korea, pekerja migran hanya boleh berganti tempat kerja karena alasan tertentu dan dalam jumlah terbatas, tiga kali dalam tiga tahun pertama. Pada 2007 para pekerja menggugat pembatasan itu ke Mahkamah Konstitusi [1][2].",
        "Pada 29 September 2011 Mahkamah menguatkannya: menurut Mahkamah, pembatasan itu tidak melanggar kebebasan pekerja memilih pekerjaan [1][2].",
        "Sepuluh tahun kemudian, gugatan baru atas pembatasan sistem itu kembali gagal, pada Desember 2021, dengan tujuh suara berbanding dua [3]. Laporan penganiayaan terhadap pekerja yang tidak dapat meninggalkan majikannya membuat pertanyaan ini tetap hidup pada 2025 [4].",
    ],
    path=[
        dict(d="2011-09-29", kind="decision", en="The Constitutional Court upholds the limit on changing workplace.", id="Mahkamah Konstitusi menguatkan pembatasan berganti tempat kerja.", refs=[1, 2]),
        dict(d="2021-12-23", kind="followed", en="A second challenge fails, 7 to 2.", id="Gugatan kedua gagal, 7 lawan 2.", refs=[3], link="kr-eps-2021"),
        dict(d="2025-07", kind="people", en="Abuse cases reignite the debate over job-transfer rules.", id="Kasus penganiayaan menghidupkan kembali perdebatan tentang aturan pindah kerja.", refs=[4]),
    ],
    trivia=[
        dict(en="Four years before this ruling, the same Court had recognised that migrant workers share Korean citizens' rights at work; it drew the line at the freedom to change employer [2].",
             id="Empat tahun sebelum putusan ini, Mahkamah yang sama mengakui bahwa pekerja migran ikut memiliki hak-hak dalam bekerja seperti warga Korea; garisnya ditarik pada kebebasan berganti majikan [2].", refs=[2]),
    ],
    refs=[
        dict(t="Constitutional Court of Korea, 2007Hun-Ma1083, 29 September 2011 (English case search)", u="https://english.ccourt.go.kr/site/eng/decisions/casesearch/caseSearch.do?query2=foreigner&outmax=50#2007Hun-Ma1083", kind="official"),
        dict(t="Amnesty International, Republic of Korea: Constitutional Court ruling on the Employment Permit System (ASA 25/015/2011)", u="https://www.amnesty.org/en/wp-content/uploads/2021/07/asa250152011en.pdf", kind="secondary"),
        dict(t="New Straits Times, 'Groups say recent court ruling against international human rights norms', December 2021", u="https://nst.com.my/amp/world/region/2021/12/758340/groups-say-recent-court-ruling-against-international-human-rights-norms", kind="news"),
        dict(t="The Korea Times, 'No freedom to flee: Sri Lankan worker's abuse reignites debate over Korea's foreign labor system', 29 July 2025", u="https://www.koreatimes.co.kr/southkorea/society/20250729/no-freedom-to-flee-sri-lankan-workers-abuse-reignites-debate-over-koreas-foreign-labor-system", kind="news"),
    ],
))

E2.append(dict(
    id="hk-ga-2014", checked="2026-12-22",
    hook_en="Recognised refugees, stuck in Hong Kong for years, and not allowed to work.",
    hook_id="Pengungsi yang sudah diakui, terjebak bertahun-tahun di Hong Kong, dan tidak boleh bekerja.",
    why_en="It is Hong Kong's top ruling on whether people who cannot be sent home have a right to earn a living, and its answer, no right but a narrow discretion, shapes the lives of thousands waiting there.",
    why_id="Inilah putusan tertinggi Hong Kong tentang apakah orang yang tidak dapat dipulangkan berhak mencari nafkah, dan jawabannya, tidak ada hak tetapi ada diskresi yang sempit, menentukan hidup ribuan orang yang menunggu di sana.",
    story_en=[
        "Three of the appellants had been recognised as refugees by the UN refugee agency; the fourth had a torture claim accepted by Hong Kong. None could be sent back, none had been resettled, and none was allowed to work [1][2].",
        "They argued that the Basic Law's freedom to choose an occupation, and the right to work in international law, gave them a right to take a job. On 18 February 2014 the Court of Final Appeal, in a judgment by Chief Justice Ma, disagreed: people with no right to take up employment in Hong Kong cannot rely on the freedom to choose one [1][2].",
        "What is left is the Director of Immigration's discretion. The government told the legislature in 2015 that it may let someone work, exceptionally and case by case, when they have been stranded for a long time and departure looks unlikely [3].",
    ],
    story_id=[
        "Tiga dari para pemohon telah diakui sebagai pengungsi oleh badan pengungsi PBB; yang keempat klaim penyiksaannya diterima Hong Kong. Tidak seorang pun dapat dipulangkan, tidak seorang pun telah dimukimkan kembali, dan tidak seorang pun diizinkan bekerja [1][2].",
        "Mereka berpendapat bahwa kebebasan memilih pekerjaan dalam Basic Law, dan hak atas pekerjaan dalam hukum internasional, memberi mereka hak untuk bekerja. Pada 18 Februari 2014 Pengadilan Banding Akhir (Court of Final Appeal), dalam putusan yang ditulis Ketua Mahkamah Ma, tidak sependapat: orang yang tidak berhak bekerja di Hong Kong tidak dapat bersandar pada kebebasan memilih pekerjaan [1][2].",
        "Yang tersisa adalah diskresi Direktur Imigrasi. Pemerintah menyampaikan kepada Dewan Legislatif pada 2015 bahwa Direktur dapat mengizinkan seseorang bekerja, secara luar biasa dan kasus per kasus, bila ia telah terkatung-katung lama dan kepergiannya tampak tidak mungkin dalam waktu dekat [3].",
    ],
    path=[
        dict(d="2014-02-18", kind="decision", en="The Court of Final Appeal finds no right to work for refugees and torture claimants.", id="Pengadilan Banding Akhir menyatakan pengungsi dan pemohon klaim penyiksaan tidak berhak bekerja.", refs=[1, 2]),
        dict(d="2015-01-21", kind="followed", en="The government tells the legislature that work is permitted only exceptionally, case by case.", id="Pemerintah menyampaikan kepada Dewan Legislatif bahwa bekerja hanya diizinkan secara luar biasa, kasus per kasus.", refs=[3]),
    ],
    trivia=[
        dict(en="Hong Kong is not a party to the 1951 Refugee Convention, so recognition by the UN agency gave these refugees no status under Hong Kong law [1].",
             id="Hong Kong bukan pihak pada Konvensi Pengungsi 1951, sehingga pengakuan oleh badan PBB tidak memberi para pengungsi ini status apa pun menurut hukum Hong Kong [1].", refs=[1]),
    ],
    refs=[
        dict(t="GA v. Director of Immigration [2014] HKCFA 14, 18 February 2014 (HKLII)", u="https://www.hklii.hk/en/cases/hkcfa/2014/14", kind="official"),
        dict(t="Judgment text, UNHCR Refworld archive", u="https://webarchive.archive.unhcr.org/20211107094755mp_/https://www.refworld.org/cases,HK_CFA,536cb5744.html", kind="secondary"),
        dict(t="Hong Kong Government, LCQ9: Torture claims, Legislative Council reply, 21 January 2015", u="https://www.info.gov.hk/gia/general/201501/21/P201501210634.htm", kind="official"),
    ],
))

E2.append(dict(
    id="jp-nationality-2008", checked="2026-12-22",
    hook_en="Ten children, Japanese fathers, Filipino mothers, and a marriage rule that kept them foreign.",
    hook_id="Sepuluh anak, ayah Jepang, ibu Filipina, dan aturan pernikahan yang membuat mereka tetap orang asing.",
    why_en="It is one of the few times Japan's Supreme Court has struck down a law, and the Diet changed the Nationality Act within six months. It is a landmark on children's nationality in migrant families.",
    why_id="Inilah salah satu dari sedikit kesempatan Mahkamah Agung Jepang membatalkan undang-undang, dan Parlemen (Diet) mengubah Undang-Undang Kewarganegaraan dalam enam bulan. Inilah tonggak tentang kewarganegaraan anak dalam keluarga migran.",
    story_en=[
        "The children were born in Japan to Filipino mothers and Japanese fathers who were not married to them. Their fathers acknowledged them, but only after birth. Under Article 3 of the Nationality Act, a child acknowledged after birth became Japanese only if the parents later married. A child acknowledged before birth did not need that [1][2].",
        "On 4 June 2008 the Grand Bench of the Supreme Court, by 12 of its 15 justices, held that the marriage condition broke the equality guarantee in Article 14 of the Constitution, and declared the children Japanese [1][2].",
        "The Diet acted fast. An amending law was promulgated on 12 December 2008 and came into force on 1 January 2009. It dropped the marriage condition and added a penalty for false acknowledgements [3][4].",
    ],
    story_id=[
        "Anak-anak itu lahir di Jepang dari ibu Filipina dan ayah Jepang yang tidak menikahi ibu mereka. Ayah mereka mengakui mereka, tetapi baru setelah lahir. Menurut Pasal 3 Undang-Undang Kewarganegaraan, anak yang diakui setelah lahir baru menjadi warga Jepang jika orang tuanya kemudian menikah. Anak yang diakui sebelum lahir tidak memerlukan syarat itu [1][2].",
        "Pada 4 Juni 2008 Majelis Besar (Grand Bench) Mahkamah Agung, dengan 12 dari 15 hakim, menyatakan syarat pernikahan itu melanggar jaminan kesetaraan dalam Pasal 14 Konstitusi, dan menyatakan anak-anak itu warga negara Jepang [1][2].",
        "Parlemen bergerak cepat. Undang-undang perubahan diundangkan pada 12 Desember 2008 dan berlaku sejak 1 Januari 2009. Undang-undang itu menghapus syarat pernikahan dan menambahkan sanksi bagi pengakuan palsu [3][4].",
    ],
    path=[
        dict(d="2008-06-04", kind="decision", en="Grand Bench strikes down the marriage condition, 12 to 3.", id="Majelis Besar membatalkan syarat pernikahan, 12 lawan 3.", refs=[1, 2]),
        dict(d="2008-12-12", kind="law", en="The Diet amends the Nationality Act; in force 1 January 2009.", id="Diet mengubah Undang-Undang Kewarganegaraan; berlaku 1 Januari 2009.", refs=[3, 4]),
    ],
    trivia=[
        dict(en="The children were aged between 8 and 14 when the Supreme Court ruled [2].",
             id="Anak-anak itu berusia antara 8 dan 14 tahun ketika Mahkamah Agung memutus [2].", refs=[2]),
    ],
    refs=[
        dict(t="Supreme Court of Japan, Grand Bench, Heisei 18 (Gyo-Tsu) No. 135, 4 June 2008 (court judgments database)", u="https://www.courts.go.jp/app/hanrei_en/search", kind="official"),
        dict(t="The Japan Times, 'Bar to kids' citizenship ruled illegal', 5 June 2008", u="https://www.japantimes.co.jp/news/2008/06/05/national/bar-to-kids-citizenship-ruled-illegal/", kind="news"),
        dict(t="Nationality Act (Act No. 147 of 1950, as amended), e-Gov law database", u="https://laws.e-gov.go.jp/law/325AC0000000147", kind="official"),
        dict(t="Yosha Bunko, 'The 2009 and 2022 Nationality Law revisions'", u="https://www.yoshabunko.com/yoshabunko/nationality/Nationality_law_2009.html", kind="secondary"),
    ],
))

E2.append(dict(
    id="mk-127-2023", checked="2026-12-22",
    hook_en="A manning company, a seafarer and a fishers' association asked the court to take ship crew out of the migrant worker law. The court said no.",
    hook_id="Sebuah perusahaan keagenan awak kapal, seorang pelaut, dan sebuah asosiasi pekerja perikanan meminta Mahkamah mengeluarkan awak kapal dari undang-undang pekerja migran. Mahkamah menolak.",
    why_en="Indonesia sends many of the fishers who work on foreign fishing fleets, where abuse is well documented. This ruling keeps them inside the protection law, and it is a rare case where a court defended a migrant protection law against a challenge brought partly by the recruitment industry.",
    why_id="Indonesia mengirim banyak nelayan yang bekerja di armada penangkap ikan asing, tempat penganiayaan terdokumentasi dengan baik. Putusan ini mempertahankan mereka di dalam undang-undang pelindungan, dan merupakan contoh langka pengadilan yang membela undang-undang pelindungan migran dari gugatan yang sebagian diajukan oleh industri penempatan.",
    story_en=[
        "Law 18 of 2017 on the Protection of Indonesian Migrant Workers counts ship crew and fishers among migrant workers (Article 4(1)(c)). Three petitioners asked the Constitutional Court to delete the clause: the Indonesian Fisheries Workers Association (AP2I), a seafarer, and a crew-manning company, PT Mirana Nusantara Indonesia. They said it overlapped with the shipping law and its regulations. The company said the clause had got it criminalised: lacking a migrant-worker recruitment licence, its director had been named a suspect and detained in a trafficking case [1][2].",
        "On 29 November 2024 the Court rejected the petition in full. Ship crew and fishers working abroad are migrant workers, it held, and being recognised as such is what lets them claim their constitutional rights to work and a decent living [1][3].",
        "Mongabay called it a historic ruling, and Greenpeace Indonesia welcomed it as confirming migrant fishers' rights [3][4].",
    ],
    story_id=[
        "Undang-Undang Nomor 18 Tahun 2017 tentang Pelindungan Pekerja Migran Indonesia memasukkan awak kapal dan pelaut perikanan sebagai pekerja migran (Pasal 4 ayat (1) huruf c). Tiga pemohon meminta Mahkamah Konstitusi menghapus klausul itu: Asosiasi Pekerja Perikanan Indonesia (AP2I), seorang pelaut, dan sebuah perusahaan keagenan awak kapal, PT Mirana Nusantara Indonesia. Mereka menyatakan klausul itu tumpang tindih dengan undang-undang pelayaran dan peraturan pelaksanaannya. Perusahaan itu menyatakan klausul tersebut membuatnya dikriminalisasi: karena tidak memiliki izin perekrutan pekerja migran (SIP2MI), direkturnya ditetapkan sebagai tersangka dan ditahan dalam perkara perdagangan orang [1][2].",
        "Pada 29 November 2024 Mahkamah menolak permohonan seluruhnya. Mahkamah berpendapat awak kapal dan pelaut perikanan yang bekerja di luar negeri adalah pekerja migran, dan pengakuan itulah yang memungkinkan mereka menuntut hak konstitusional atas pekerjaan dan penghidupan yang layak [1][3].",
        "Mongabay menyebutnya putusan bersejarah, dan Greenpeace Indonesia menyambutnya sebagai penegasan hak pelaut migran [3][4].",
    ],
    path=[
        dict(d="2017", kind="law", en="Law 18/2017 includes ship crew and fishers as migrant workers.", id="UU 18/2017 memasukkan awak kapal dan pelaut perikanan sebagai pekerja migran.", refs=[1]),
        dict(d="2023", kind="origin", en="A fisheries workers' association, a seafarer and a manning company ask the Court to remove the clause.", id="Asosiasi pekerja perikanan, seorang pelaut, dan perusahaan keagenan awak kapal meminta Mahkamah menghapus klausul itu.", refs=[2]),
        dict(d="2024-11-29", kind="decision", en="The Constitutional Court rejects the petition: fishers stay covered.", id="Mahkamah Konstitusi menolak permohonan: pelaut perikanan tetap dilindungi.", refs=[1, 2]),
    ],
    trivia=[
        dict(en="Workers stood on both sides: a fisheries workers' association and a seafarer joined the manning company in asking to take crew out of the law, while fishers' advocates welcomed the Court's refusal [1][3].",
             id="Pekerja berada di kedua sisi: sebuah asosiasi pekerja perikanan dan seorang pelaut ikut bersama perusahaan keagenan meminta awak kapal dikeluarkan dari undang-undang itu, sementara para pembela nelayan menyambut penolakan Mahkamah [1][3].", refs=[1, 3]),
    ],
    refs=[
        dict(t="Mahkamah Konstitusi, Putusan Nomor 127/PUU-XXI/2023, 29 November 2024", u="https://mkri.id/public/content/persidangan/putusan/putusan_mkri_11289_1732854126.pdf", kind="official"),
        dict(t="Mahkamah Konstitusi, siaran pers putusan 127/PUU-XXI/2023, 29 November 2024", u="https://mkri.id/public/content/infoumum/press/pdf/press_3835_29.11.24%20127.PUU.XXI.2023%20UU%20CIPTAKER%20-%20PUTUSAN%20-%20TIR.pdf", kind="official"),
        dict(t="Mongabay Indonesia, 'Putusan bersejarah MK: awak kapal dan pelaut perikanan tetap termasuk pekerja migran', 20 December 2024", u="https://mongabay.co.id/2024/12/20/putusan-bersejarah-mk-awak-kapal-dan-pelaut-perikanan-tetap-termasuk-pekerja-migran/", kind="news"),
        dict(t="Greenpeace Indonesia, 'Mahkamah Konstitusi kukuhkan posisi dan hak pelaut migran sebagai pekerja migran dalam UU PPMI'", u="https://www.greenpeace.org/indonesia/siaran-pers/61982/mahkamah-konstitusi-kukuhkan-posisi-dan-hak-pelaut-migran-sebagai-pekerja-migran-dalam-uu-ppmi/", kind="secondary"),
    ],
))

E2.append(dict(
    id="sameer-2014", checked="2026-12-22",
    hook_en="Hired for one job in Taiwan, given another, sent home, and a struck-down rule that Congress had put back.",
    hook_id="Direkrut untuk satu pekerjaan di Taiwan, diberi pekerjaan lain, lalu dipulangkan, dan aturan yang sudah dibatalkan tetapi dimasukkan kembali oleh Kongres.",
    why_en="It is the second act of the Serrano story: the Supreme Court striking down the same compensation cap a second time, after the legislature re-enacted it, and making the recruitment agency answer for the foreign employer.",
    why_id="Inilah babak kedua kisah Serrano: Mahkamah Agung membatalkan batas ganti rugi yang sama untuk kedua kalinya, setelah pembentuk undang-undang memberlakukannya kembali, dan membuat agen penempatan ikut bertanggung jawab atas majikan asing.",
    story_en=[
        "In 1997 Joy Cabiles went to Taiwan on a one-year contract to do quality control for a garment maker, at NT$15,360 a month. There she was put to work as a cutter instead, and in July 1997 she was told she was dismissed and sent home [1].",
        "Under the 2009 Serrano ruling she should have recovered her salary for the rest of the contract. But in 2010 Congress had put the same 'three months for every year' cap back into the law in Republic Act 10022 [2][3].",
        "On 5 August 2014 the Supreme Court, in a decision by Justice Leonen, struck the re-enacted clause down. Nothing had changed since Serrano to justify it. Cabiles was awarded her salary for the unexpired term of the contract, and the Philippine agency was held jointly liable with the foreign employer [1].",
    ],
    story_id=[
        "Pada 1997 Joy Cabiles berangkat ke Taiwan dengan kontrak satu tahun untuk bekerja di bagian pengendalian mutu sebuah produsen pakaian, dengan gaji NT$15.360 per bulan. Di sana ia justru dipekerjakan sebagai pemotong kain, dan pada Juli 1997 ia diberi tahu bahwa ia diberhentikan dan dipulangkan [1].",
        "Berdasarkan putusan Serrano 2009, seharusnya ia memperoleh gaji untuk sisa masa kontrak. Tetapi pada 2010 Kongres telah memasukkan kembali batas 'tiga bulan untuk setiap tahun' yang sama ke dalam Undang-Undang Republik 10022 [2][3].",
        "Pada 5 Agustus 2014 Mahkamah Agung, dalam putusan yang ditulis Hakim Leonen, membatalkan klausul yang dimasukkan kembali itu. Tidak ada yang berubah sejak Serrano yang dapat membenarkannya. Cabiles memperoleh gaji untuk sisa masa kontrak, dan agen penempatan Filipina dinyatakan bertanggung jawab secara tanggung renteng bersama majikan asing [1].",
    ],
    path=[
        dict(d="2009-03-24", kind="origin", en="Serrano strikes the cap down the first time.", id="Serrano membatalkan batas itu untuk pertama kalinya.", refs=[2], link="serrano-2009"),
        dict(d="2010-03-08", kind="law", en="Republic Act 10022 puts the same cap back.", id="Undang-Undang Republik 10022 memasukkan kembali batas yang sama.", refs=[3]),
        dict(d="2014-08-05", kind="struck", en="The Supreme Court strikes the re-enacted cap down.", id="Mahkamah Agung membatalkan batas yang dimasukkan kembali itu.", refs=[1]),
    ],
    trivia=[
        dict(en="Her case took seventeen years: dismissed in 1997, vindicated in 2014 [1].",
             id="Perkaranya memakan waktu tujuh belas tahun: diberhentikan pada 1997, dibenarkan pada 2014 [1].", refs=[1]),
    ],
    refs=[
        dict(t="Sameer Overseas Placement Agency v. Cabiles, G.R. No. 170139, 5 August 2014 (Lawphil)", u="https://lawphil.net/judjuris/juri2014/aug2014/gr_170139_2014.html", kind="official"),
        imr("serrano-2009", "Serrano v. Gallant Maritime Services"),
        dict(t="Republic Act No. 10022 (2010), section 7 (Lawphil)", u="https://lawphil.net/statutes/repacts/ra2010/ra_10022_2010.html", kind="official"),
    ],
))

E2.append(dict(
    id="br-stf-adpf-509-2020", checked="2026-12-22",
    hook_en="Builders asked Brazil's top court to scrap the public list of employers caught using slave labour. It refused.",
    hook_id="Pengembang properti meminta pengadilan tertinggi Brasil menghapus daftar terbuka majikan yang tertangkap memakai kerja paksa. Pengadilan menolak.",
    why_en="Brazil's 'dirty list' is one of the best-known tools against forced labour anywhere, and this ruling secured it. It shows naming and shaming backed by a court as a lawful tool, not a punishment.",
    why_id="'Daftar kotor' Brasil adalah salah satu alat paling dikenal di dunia untuk melawan kerja paksa, dan putusan ini mengamankannya. Putusan ini menunjukkan bahwa mengumumkan nama pelanggar, dengan dukungan pengadilan, adalah alat yang sah, bukan hukuman.",
    story_en=[
        "Since the 2000s Brazil's labour ministry has published a register of employers found, after inspection and an administrative process, to have kept workers in conditions analogous to slavery. In January 2018 the Supreme Federal Court announced that Abrainc, the Brazilian association of real estate developers, had asked it to declare the 2016 rule behind the list invalid: a register with the effect of a sanction, it argued, could only be created by statute [2][5].",
        "In a virtual session ending on 14 September 2020 the Court, by majority, with Justice Marco Aurélio as rapporteur, rejected the claim. The list is not a sanction but active transparency about final administrative decisions, reached with a right of defence, and it rests on the Access to Information Law [1][2].",
        "The list goes on. An employer stays on it for two years, and the ministry keeps adding names: 82 new employers in October 2026 alone [3][4].",
    ],
    story_id=[
        "Sejak 2000-an kementerian tenaga kerja Brasil menerbitkan daftar majikan yang, setelah inspeksi dan proses administratif, terbukti mempekerjakan orang dalam kondisi serupa perbudakan. Pada Januari 2018 Mahkamah Agung Federal mengumumkan bahwa asosiasi pengembang properti Brasil, Abrainc, telah memintanya menyatakan aturan tahun 2016 yang menjadi dasar daftar itu tidak sah: menurutnya, daftar yang berakibat seperti sanksi hanya dapat dibuat dengan undang-undang [2][5].",
        "Dalam sidang virtual yang berakhir pada 14 September 2020 Mahkamah, dengan suara mayoritas dan Hakim Marco Aurélio sebagai pelapor, menolak gugatan itu. Daftar itu bukan sanksi melainkan keterbukaan aktif atas keputusan administratif yang sudah final, yang diambil dengan hak membela diri, dan berdasar pada Undang-Undang Akses Informasi [1][2].",
        "Daftar itu terus berjalan. Majikan tercantum selama dua tahun, dan kementerian terus menambah nama: 82 majikan baru pada Oktober 2026 saja [3][4].",
    ],
    path=[
        dict(d="2018-01", kind="origin", en="Abrainc challenges the rule behind the 'dirty list'.", id="Abrainc menggugat aturan yang mendasari 'daftar kotor'.", refs=[5]),
        dict(d="2020-09-14", kind="decision", en="The Supreme Federal Court upholds the list as transparency, not punishment.", id="Mahkamah Agung Federal menguatkan daftar itu sebagai keterbukaan, bukan hukuman.", refs=[1, 2]),
        dict(d="2024-09-13", kind="law", en="A new interministerial rule (Portaria 18/2024) now governs the list.", id="Aturan antarkementerian baru (Portaria 18/2024) kini mengatur daftar itu.", refs=[4]),
        dict(d="2026-10", kind="enforced", en="The labour ministry adds 82 new employers to the list.", id="Kementerian tenaga kerja menambahkan 82 majikan baru ke dalam daftar.", refs=[4]),
    ],
    trivia=[
        dict(en="An earlier challenge to the list, ADI 5209, was dropped as moot when the 2011 rule it attacked was replaced [3].",
             id="Gugatan sebelumnya terhadap daftar itu, ADI 5209, gugur karena aturan tahun 2011 yang digugatnya telah diganti [3].", refs=[3]),
    ],
    refs=[
        dict(t="Supremo Tribunal Federal, 'Lista suja do trabalho escravo é constitucional' (STF news)", u="https://portal.stf.jus.br/noticias/verNoticiaDetalhe.asp?idConteudo=451765&ori=1", kind="official"),
        dict(t="CBIC, 'Radar trabalhista: ministro do STF vota improcedente ADPF sobre lista suja', 15 September 2020", u="https://cbic.org.br/relacoestrabalhistas/radar-trabalhista-ministro-do-stf-vota-improcedente-adpf-sobre-lista-suja-2/", kind="secondary"),
        dict(t="Supremo Tribunal Federal, ADI 5209 (initial petition)", u="https://portal.stf.jus.br/peticaoInicial/verPeticaoInicial.asp?base=ADI&numProcesso=5209", kind="official"),
        dict(t="Ministério do Trabalho e Emprego, '\u201cLista Suja\u201d do trabalho análogo à escravidão é atualizada com 82 novos empregadores', October 2026", u="https://www.gov.br/trabalho-e-emprego/pt-br/noticias-e-conteudo/2026/outubro/201clista-suja201d-do-trabalho-analogo-a-escravidao-e-atualizada-com-82-novos-empregadores", kind="official"),
        dict(t="Supremo Tribunal Federal, 'Associação questiona portaria interministerial sobre trabalho análogo à escravidão' (STF news, 30 January 2018)", u="https://portal.stf.jus.br/noticias/verNoticiaDetalhe.asp?idConteudo=368104&ori=1", kind="official"),
    ],
))

X2 = {
    "kav-laoved-2006": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="Binding a migrant worker to one employer is the core of kafala in the Gulf and of guest-worker schemes in Korea, Taiwan and elsewhere. Kav LaOved is the strongest top-court ruling against it; Korea's Constitutional Court reached the opposite answer in 2011, and the ILO's Qatar complaint turned on the same question.",
        debate_id="Mengikat pekerja migran pada satu majikan adalah inti kafala di Teluk dan skema pekerja tamu di Korea, Taiwan, dan tempat lain. Kav LaOved adalah putusan pengadilan tertinggi yang paling tegas menentangnya; Mahkamah Konstitusi Korea sampai pada jawaban sebaliknya pada 2011, dan pengaduan ILO terhadap Qatar berporos pada pertanyaan yang sama.",
        kin=[("kr-eps-2011", "contrast"), ("ilo-qatar-art26-2017", "same"), ("kw-dw-contract-2021", "same"), ("lb-contract-2020", "contrast"), ("il-adam-2013", "compare")]),
    "za-khosa-2004": dict(
        rate=dict(reach=1, force=1, afterlife=0, debate=1, attention=0),
        debate_en="Can a welfare state keep its benefits for citizens? Khosa says not for permanent residents, joining the European Court's Gaygusuz line and the US Supreme Court in Graham v. Richardson. Taiwan and Japan have answered the other way for foreigners' welfare claims.",
        debate_id="Bolehkah negara kesejahteraan menyediakan tunjangan hanya bagi warga negara? Khosa menjawab tidak untuk penduduk tetap, sejalan dengan garis Gaygusuz di Mahkamah HAM Eropa dan Mahkamah Agung AS dalam Graham v. Richardson. Taiwan dan Jepang menjawab sebaliknya untuk klaim kesejahteraan orang asing.",
        kin=[("za-larbi-odam-1997", "builds"), ("echr-gaygusuz-1996", "same"), ("us-graham-1971", "same"), ("tw-jy-560-2003", "contrast"), ("jp-welfare-2014", "contrast")]),
    "za-larbi-odam-1997": dict(
        rate=dict(reach=1, force=1, afterlife=0, debate=1, attention=0),
        debate_en="Is citizenship a suspect ground, like race or sex? Larbi-Odam said yes in effect, for reasons close to those of the US Supreme Court in Graham v. Richardson: non-citizens are a political minority. It is a key text for anyone comparing how constitutions protect settled foreigners.",
        debate_id="Apakah kewarganegaraan merupakan dasar yang patut dicurigai, seperti ras atau jenis kelamin? Larbi-Odam pada intinya menjawab ya, dengan alasan yang dekat dengan Mahkamah Agung AS dalam Graham v. Richardson: orang bukan warga negara adalah minoritas politik. Inilah teks penting bagi siapa pun yang membandingkan cara konstitusi melindungi orang asing yang menetap.",
        kin=[("za-khosa-2004", "sequel"), ("us-graham-1971", "same"), ("serrano-2009", "compare")]),
    "kr-mtu-2015": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=1),
        debate_en="Do labour rights follow the work or the visa? Korea's Supreme Court said the work, in line with the ILO's freedom of association body (Spain, 2002) and the Inter-American Court's OC-18. The US Supreme Court's Hoffman ruling is the best-known answer the other way.",
        debate_id="Apakah hak buruh mengikuti pekerjaan atau visa? Mahkamah Agung Korea menjawab pekerjaan, sejalan dengan badan kebebasan berserikat ILO (Spanyol, 2002) dan OC-18 Mahkamah HAM Antar-Amerika. Putusan Hoffman dari Mahkamah Agung AS adalah jawaban sebaliknya yang paling dikenal.",
        kin=[("ilo-cfa-2121", "same"), ("oc-18-2003", "builds"), ("hoffman-2002", "contrast"), ("ilo-cfa-2227-2003", "compare")]),
    "hoffman-2002": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=1),
        debate_en="Hoffman is the reference point for the view that immigration control limits labour remedies. Much of the international debate since 2002, from OC-18 to the ILO's Case 2227 and Korea's union ruling, has been an answer to it.",
        debate_id="Hoffman adalah titik rujukan bagi pandangan bahwa pengendalian imigrasi membatasi pemulihan hak buruh. Sebagian besar perdebatan internasional sejak 2002, dari OC-18 hingga Kasus ILO 2227 dan putusan serikat pekerja Korea, merupakan jawaban terhadapnya.",
        kin=[("oc-18-2003", "contrast"), ("ilo-cfa-2227-2003", "sequel"), ("kr-mtu-2015", "contrast"), ("ilo-cfa-2121", "contrast")]),
    "in-migrants-2021": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=0, attention=1),
        debate_en="Most migration case law is about people crossing borders. This case is about internal migrants, and shows a court using structural orders (registers, portable rations) of the kind India's courts first used for bonded and construction workers.",
        debate_id="Sebagian besar putusan tentang migrasi menyangkut orang yang melintasi batas negara. Perkara ini tentang migran dalam negeri, dan memperlihatkan pengadilan memakai perintah struktural (pendaftaran, jatah pangan yang dapat dibawa pindah) seperti yang pertama kali dipakai pengadilan India untuk pekerja ijon dan pekerja konstruksi.",
        kin=[("in-construction-cess-2018", "builds"), ("in-asiad-1982", "builds"), ("in-bandhua-1983", "builds")]),
    "expelled-dominicans-2014": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=1),
        debate_en="It sits at the centre of the debate on mass denationalisation and on how far regional courts can push states that refuse. It is read with Yean and Bosico before it, and with the African Court's Anudo ruling on arbitrary loss of nationality.",
        debate_id="Putusan ini berada di pusat perdebatan tentang pencabutan kewarganegaraan massal dan seberapa jauh pengadilan kawasan dapat menekan negara yang menolak. Putusan ini dibaca bersama Yean dan Bosico sebelumnya, dan putusan Anudo dari Mahkamah Afrika tentang hilangnya kewarganegaraan secara sewenang-wenang.",
        kin=[("do-tc-168-2013", "contrast"), ("yean-bosico-2005", "builds"), ("afct-anudo-2018", "same"), ("echr-kuric-2012", "compare")]),
    "velez-loor-2010": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="Crimmigration, the use of criminal law against migration, is a worldwide trend. Vélez Loor is the Americas' clearest limit on it, close to what Taiwan's and Korea's courts later said about detention without a judge, and to the European Court's cases on detention conditions.",
        debate_id="Kriminalisasi migrasi (crimmigration), yaitu pemakaian hukum pidana terhadap migrasi, adalah kecenderungan sedunia. Vélez Loor adalah batas paling jelas di Amerika terhadapnya, dekat dengan apa yang kemudian dinyatakan pengadilan Taiwan dan Korea tentang penahanan tanpa hakim, dan dengan perkara-perkara Mahkamah HAM Eropa tentang kondisi penahanan.",
        kin=[("oc-21-2014", "sequel"), ("tw-jy-708-2013", "same"), ("kr-detention-2023", "same"), ("echr-khlaifia-2016", "compare"), ("us-zadvydas-2001", "compare")]),
    "tw-jy-708-2013": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=0, attention=0),
        debate_en="It is part of an East Asian wave of rulings bringing immigration detention under judges, with Korea's 2023 ruling and Hong Kong's Rbani, and it echoes Vélez Loor in the Americas.",
        debate_id="Putusan ini bagian dari gelombang putusan di Asia Timur yang menempatkan penahanan imigrasi di bawah hakim, bersama putusan Korea 2023 dan Rbani di Hong Kong, dan menggemakan Vélez Loor di Amerika.",
        kin=[("tw-jy-710-2013", "sequel"), ("velez-loor-2010", "same"), ("kr-detention-2023", "same"), ("hk-rbani-2014", "same"), ("us-zadvydas-2001", "compare")]),
    "kr-eps-2011": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="It is the leading defence by a court of tying migrant workers to employers, opposite Israel's Kav LaOved. It sits in the debate on kafala and its reforms, and on whether temporary labour schemes can ever respect free choice of employment.",
        debate_id="Inilah pembelaan utama oleh pengadilan atas pengikatan pekerja migran pada majikan, berseberangan dengan Kav LaOved di Israel. Putusan ini berada dalam perdebatan tentang kafala dan reformasinya, dan tentang apakah skema kerja sementara dapat menghormati kebebasan memilih majikan.",
        kin=[("kr-eps-2021", "sequel"), ("kav-laoved-2006", "contrast"), ("ilo-qatar-art26-2017", "compare"), ("vallejos-2013", "same")]),
    "hk-ga-2014": dict(
        rate=dict(reach=1, force=1, afterlife=0, debate=0, attention=0),
        debate_en="Whether people who cannot be removed may work is asked across Asia, where few states have joined the Refugee Convention. GA gives Hong Kong's answer; it can be read against Korea's union ruling, which tied rights to the fact of work rather than to permission.",
        debate_id="Apakah orang yang tidak dapat dipulangkan boleh bekerja adalah pertanyaan di seluruh Asia, tempat sedikit negara yang menjadi pihak Konvensi Pengungsi. GA memberi jawaban Hong Kong; putusan ini dapat dibaca berseberangan dengan putusan serikat pekerja Korea, yang mengaitkan hak dengan kenyataan bekerja, bukan dengan izin.",
        kin=[("hk-ubamaka-2012", "builds"), ("vallejos-2013", "same"), ("kr-mtu-2015", "contrast")]),
    "jp-nationality-2008": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=1),
        debate_en="Children of mixed and migrant families risk falling between nationality laws. This ruling stands with Yean and Bosico and the Nubian children decision in Africa, and against the Dominican TC/0168/13.",
        debate_id="Anak dari keluarga campuran dan migran berisiko terjatuh di antara undang-undang kewarganegaraan. Putusan ini sejalan dengan Yean dan Bosico serta keputusan tentang anak-anak Nubia di Afrika, dan berseberangan dengan TC/0168/13 di Republik Dominika.",
        kin=[("yean-bosico-2005", "same"), ("acerwc-nubian-2011", "same"), ("do-tc-168-2013", "contrast"), ("bw-unity-dow-1992", "same"), ("jp-mclean-1978", "compare")]),
    "mk-127-2023": dict(
        rate=dict(reach=1, force=1, afterlife=0, debate=0, attention=0),
        debate_en="Fishers at sea often fall between maritime law and migrant worker law. Indonesia's court kept them under both. It can be read beside the Philippine Serrano ruling, which also concerned a seafarer, and the ILO's Work in Fishing Convention.",
        debate_id="Nelayan di laut sering terjatuh di antara hukum maritim dan hukum pekerja migran. Mahkamah Indonesia mempertahankan mereka di bawah keduanya. Putusan ini dapat dibaca di samping putusan Serrano dari Filipina, yang juga menyangkut pelaut, dan Konvensi ILO tentang Pekerjaan dalam Penangkapan Ikan.",
        kin=[("serrano-2009", "compare"), ("mk-083-2019", "same"), ("mk-020-2020", "same")]),
    "sameer-2014": dict(
        rate=dict(reach=1, force=1, afterlife=0, debate=0, attention=0),
        debate_en="It shows a court and a legislature in dialogue, or in a quarrel, over migrant workers' remedies, and it fixes the agency's joint liability, a tool that origin states use to make recruiters answer for employers abroad.",
        debate_id="Putusan ini memperlihatkan pengadilan dan pembentuk undang-undang berdialog, atau berselisih, tentang pemulihan hak pekerja migran, dan menegaskan tanggung renteng agen, alat yang dipakai negara asal untuk membuat perekrut ikut bertanggung jawab atas majikan di luar negeri.",
        kin=[("serrano-2009", "builds"), ("kr-severance-2016", "compare"), ("mk-127-2023", "compare")]),
    "br-stf-adpf-509-2020": dict(
        rate=dict(reach=1, force=1, afterlife=1, debate=1, attention=0),
        debate_en="After Brasil Verde, the Inter-American Court's ruling against Brazil, the dirty list is one of the tools the country points to. Courts elsewhere have mostly dealt with forced labour through criminal cases; this is a rare top-court ruling on a public naming tool.",
        debate_id="Setelah Brasil Verde, putusan Mahkamah HAM Antar-Amerika terhadap Brasil, daftar kotor adalah salah satu alat yang ditunjukkan negara itu. Pengadilan di tempat lain umumnya menangani kerja paksa melalui perkara pidana; inilah putusan pengadilan tertinggi yang langka tentang alat pengumuman nama secara terbuka.",
        kin=[("brasil-verde-2016", "builds"), ("ecowas-koraou-2008", "compare"), ("echr-vcl-2021", "compare")]),
}

GAPS2 = {
    "kav-laoved-2006": ("What exactly did the state put in place after the six months the Court gave it, and do workers in Israel's farm and care sectors today change employers freely?",
                        "Apa tepatnya yang diberlakukan negara setelah enam bulan yang diberikan Mahkamah, dan apakah pekerja di sektor pertanian dan perawatan di Israel kini bebas berganti majikan?"),
    "za-khosa-2004": ("Does the Social Assistance Act of 2004, which replaced the old Act, name permanent residents expressly, and which later judgments rely on Khosa?",
                      "Apakah Undang-Undang Bantuan Sosial 2004, yang menggantikan undang-undang lama, menyebut penduduk tetap secara tegas, dan putusan mana saja yang kemudian bersandar pada Khosa?"),
    "za-larbi-odam-1997": ("Which later South African judgments cite Larbi-Odam on citizenship as a ground of discrimination? Did the teachers in the case get permanent posts?",
                           "Putusan Afrika Selatan mana saja yang kemudian mengutip Larbi-Odam tentang kewarganegaraan sebagai dasar diskriminasi? Apakah para guru dalam perkara ini memperoleh jabatan tetap?"),
    "kr-mtu-2015": ("How many members does the union have today, and has the ruling been used for migrant workers in other unions?",
                    "Berapa anggota serikat ini sekarang, dan apakah putusan ini dipakai bagi pekerja migran di serikat lain?"),
    "hoffman-2002": ("What happened to Jose Castro after the case?", "Apa yang terjadi pada Jose Castro setelah perkara ini?"),
    "in-migrants-2021": ("How many e-Shram registrants still have no ration card, and what did the Court order on 4 October 2024?",
                         "Berapa banyak pendaftar e-Shram yang masih belum memiliki kartu jatah, dan apa yang diperintahkan Mahkamah pada 4 Oktober 2024?"),
    "expelled-dominicans-2014": ("Where are the six families now, and has any of them received documents or compensation?",
                                 "Di mana keenam keluarga itu sekarang, dan apakah ada di antara mereka yang telah menerima dokumen atau ganti rugi?"),
    "velez-loor-2010": ("Has Panama changed its law so that irregular entry can no longer lead to prison, and has the Court closed its review of the case?",
                        "Apakah Panama telah mengubah undang-undangnya sehingga masuk secara tidak teratur tidak lagi dapat berujung penjara, dan apakah Mahkamah telah menutup peninjauan perkara ini?"),
    "tw-jy-708-2013": ("What are the exact detention limits in the Immigration Act today? Sources give different figures (45 or 100 days).",
                       "Berapa tepatnya batas penahanan dalam Undang-Undang Imigrasi sekarang? Sumber-sumber menyebut angka yang berbeda (45 atau 100 hari)."),
    "kr-eps-2011": ("Has Korea changed the job-change rules since the 2025 abuse cases?", "Apakah Korea telah mengubah aturan pindah kerja sejak kasus-kasus penganiayaan 2025?"),
    "hk-ga-2014": ("How many people have been given permission to work under the Director's discretion since 2014?",
                   "Berapa banyak orang yang telah diberi izin bekerja berdasarkan diskresi Direktur sejak 2014?"),
    "jp-nationality-2008": ("How many children have gained Japanese nationality through the amended Article 3 since 2009?",
                            "Berapa banyak anak yang memperoleh kewarganegaraan Jepang melalui Pasal 3 yang diubah sejak 2009?"),
    "mk-127-2023": ("Has the ruling changed how manning agencies are licensed, and has the government finished moving fishers' placement under the migrant worker system?",
                    "Apakah putusan ini mengubah perizinan agen awak kapal, dan apakah pemerintah telah menuntaskan pemindahan penempatan nelayan ke dalam sistem pekerja migran?"),
    "sameer-2014": ("Was Joy Cabiles actually paid? Has the clause been removed from the printed law?",
                    "Apakah Joy Cabiles benar-benar dibayar? Apakah klausul itu telah dihapus dari teks undang-undang?"),
    "br-stf-adpf-509-2020": ("How many employers have been on the list in total, and how many workers were freed in the cases behind it?",
                             "Berapa banyak majikan yang pernah tercantum dalam daftar itu, dan berapa banyak pekerja yang dibebaskan dalam perkara-perkara di baliknya?"),
}
