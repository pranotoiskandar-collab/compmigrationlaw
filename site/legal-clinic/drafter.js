/* Legal Clinic drafting tool (/legal-clinic/, stage 3 "Draft and send").
   Turns the visitor's answers into a draft that follows the official format of the body chosen:
   - UN treaty committees: the OHCHR "Submission form of individual communications to treaty bodies" and its
     Guidance (Treaty Body Online Submission Portal, complaints.ohchr.org; email ohchr-petitions@un.org only if
     the portal cannot be used), with each field's character limit;
   - UN Special Procedures: the sections of the online form at spsubmission.ohchr.org (victims, submitter,
     disclosure consent, case information, perpetrators) and the criteria of Human Rights Council resolution 5/2;
   - Working Group on Arbitrary Detention: its model questionnaire and consent form;
   - Human Rights Council Complaint Procedure: the admissibility criteria of resolution 5/1;
   - regional and national bodies: a structured communication with the rights of the regional treaty.
   It pre-fills from IMR data: the State's acceptance of each procedure (procedures.js), ILO and ICRMW
   ratifications, national laws and court decisions (/features/c/<ISO2>.json), decisions of international
   bodies and the international standards tags (drafter-data.json, built by tools/publish/39_clinic_drafter.py).
   Privacy: everything stays in the browser. Nothing is stored or sent unless the visitor presses "Send".
   Official sources checked 7 December 2026. */
(function () {
  'use strict';

  // ---------- the bodies ----------
  // Treaty committees: basis of competence, time limit after the last national decision, and the rule on the
  // same matter before another international body (Guidance for submitting an individual communication, OHCHR).
  var COM = {
    ccpr: {n: 'Human Rights Committee', ni: 'Komite Hak Asasi Manusia (Human Rights Committee)', s: 'CCPR', tr: 'International Covenant on Civil and Political Rights', ti: 'Kovenan Internasional tentang Hak-Hak Sipil dan Politik', b: 'the Optional Protocol to the International Covenant on Civil and Political Rights', lim: 60, same: 'pending'},
    cescr: {n: 'Committee on Economic, Social and Cultural Rights', ni: 'Komite Hak Ekonomi, Sosial dan Budaya', s: 'CESCR', tr: 'International Covenant on Economic, Social and Cultural Rights', ti: 'Kovenan Internasional tentang Hak-Hak Ekonomi, Sosial dan Budaya', b: 'the Optional Protocol to the International Covenant on Economic, Social and Cultural Rights', lim: 12, same: 'any'},
    cerd: {n: 'Committee on the Elimination of Racial Discrimination', ni: 'Komite Penghapusan Diskriminasi Rasial', s: 'CERD', tr: 'International Convention on the Elimination of All Forms of Racial Discrimination', ti: 'Konvensi Internasional tentang Penghapusan Segala Bentuk Diskriminasi Rasial', b: 'a declaration under article 14 of the International Convention on the Elimination of All Forms of Racial Discrimination', lim: 6, same: 'none'},
    cedaw: {n: 'Committee on the Elimination of Discrimination against Women', ni: 'Komite Penghapusan Diskriminasi terhadap Perempuan', s: 'CEDAW', tr: 'Convention on the Elimination of All Forms of Discrimination against Women', ti: 'Konvensi Penghapusan Segala Bentuk Diskriminasi terhadap Perempuan', b: 'the Optional Protocol to the Convention on the Elimination of All Forms of Discrimination against Women', lim: 0, same: 'any'},
    cat: {n: 'Committee against Torture', ni: 'Komite Menentang Penyiksaan', s: 'CAT', tr: 'Convention against Torture and Other Cruel, Inhuman or Degrading Treatment or Punishment', ti: 'Konvensi Menentang Penyiksaan dan Perlakuan atau Hukuman Lain yang Kejam, Tidak Manusiawi atau Merendahkan Martabat', b: 'a declaration under article 22 of the Convention against Torture', lim: 0, same: 'any'},
    crc: {n: 'Committee on the Rights of the Child', ni: 'Komite Hak Anak', s: 'CRC', tr: 'Convention on the Rights of the Child', ti: 'Konvensi Hak Anak', b: 'the Optional Protocol to the Convention on the Rights of the Child on a communications procedure', lim: 12, same: 'any'},
    crpd: {n: 'Committee on the Rights of Persons with Disabilities', ni: 'Komite Hak Penyandang Disabilitas', s: 'CRPD', tr: 'Convention on the Rights of Persons with Disabilities', ti: 'Konvensi Hak Penyandang Disabilitas', b: 'the Optional Protocol to the Convention on the Rights of Persons with Disabilities', lim: 0, same: 'any'},
    ced: {n: 'Committee on Enforced Disappearances', ni: 'Komite Penghilangan Paksa', s: 'CED', tr: 'International Convention for the Protection of All Persons from Enforced Disappearance', ti: 'Konvensi Internasional untuk Perlindungan Semua Orang dari Penghilangan Paksa', b: 'a declaration under article 31 of the International Convention for the Protection of All Persons from Enforced Disappearance', lim: 0, same: 'pending'}
  };
  var COM_ORDER = ['ccpr', 'cat', 'cedaw', 'cerd', 'cescr', 'crc', 'crpd', 'ced'];
  // Which committee fits which issue best (first wins)
  var FIT = {torture: ['cat', 'ccpr'], 'return': ['cat', 'ccpr'], detention: ['ccpr', 'cat'], forced: ['ccpr', 'cedaw', 'cescr'], work: ['cescr', 'cerd', 'ccpr'], discrim: ['cerd', 'ccpr', 'cescr'], women: ['cedaw'], child: ['crc'], civil: ['ccpr'], esc: ['cescr', 'cerd'], refugee: ['ccpr', 'cat'], passport: ['ccpr', 'cescr']};

  // Articles, by committee and issue: [article, what it protects (EN, ID), how the facts violate it (EN, ID)]
  function R(a, w, wi, h, hi) { return {a: a, w: w, wi: wi, h: h, hi: hi}; }
  var NOPROTECT = ['the authorities knew or should have known of the risk, but did not prevent it, did not investigate it promptly and effectively, did not punish those responsible and did not give the victim an effective remedy', 'pihak berwenang mengetahui atau seharusnya mengetahui risikonya, tetapi tidak mencegahnya, tidak menyelidikinya dengan segera dan efektif, tidak menghukum pelakunya, dan tidak memberikan pemulihan yang efektif kepada korban'];
  var ART = {
    ccpr: {
      torture: [R('article 7', 'freedom from torture and cruel, inhuman or degrading treatment', 'bebas dari penyiksaan dan perlakuan yang kejam, tidak manusiawi atau merendahkan martabat', 'the victim was ill-treated, and ' + NOPROTECT[0], 'korban diperlakukan dengan buruk, dan ' + NOPROTECT[1])],
      detention: [R('article 9', 'liberty and security of person', 'kebebasan dan keamanan pribadi', 'the victim was detained without a decision that was lawful, necessary and proportionate in the individual case, and could not have a court promptly review the detention', 'korban ditahan tanpa keputusan yang sah, perlu dan proporsional untuk kasusnya, dan tidak bisa segera meminta pengadilan menguji penahanan itu'),
        R('article 10', 'humane treatment in detention', 'perlakuan yang manusiawi dalam tahanan', 'the conditions and treatment in detention did not respect the victim\'s dignity', 'kondisi dan perlakuan dalam tahanan tidak menghormati martabat korban')],
      'return': [R('articles 6 and 7', 'protection against return to a risk of death, torture or ill-treatment (non-refoulement)', 'perlindungan dari pemulangan ke tempat yang berisiko kematian, penyiksaan atau perlakuan buruk (non-refoulement)', 'the State party removed, or is about to remove, the victim to a country where there are substantial grounds to believe there is a real risk of irreparable harm, without a proper individual assessment', 'negara pihak telah atau akan memulangkan korban ke negara yang memiliki alasan kuat untuk diyakini menimbulkan risiko nyata bahaya yang tidak dapat dipulihkan, tanpa penilaian individual yang layak'),
        R('article 13', 'procedural guarantees against expulsion', 'jaminan prosedural terhadap pengusiran', 'the expulsion was not decided in accordance with law, and the victim could not submit reasons against it or have it reviewed', 'pengusiran tidak diputuskan sesuai hukum, dan korban tidak bisa menyampaikan alasan untuk menolaknya atau meminta peninjauan')],
      refugee: [R('article 13', 'procedural guarantees against expulsion', 'jaminan prosedural terhadap pengusiran', 'the victim\'s claim for protection was not examined in a fair procedure with the possibility of review', 'permohonan perlindungan korban tidak diperiksa dalam prosedur yang adil dengan kemungkinan peninjauan')],
      forced: [R('article 8', 'freedom from slavery, servitude and forced labour', 'bebas dari perbudakan, penghambaan dan kerja paksa', 'the victim was made to work under threat and without being free to leave, and ' + NOPROTECT[0], 'korban dipaksa bekerja di bawah ancaman dan tanpa kebebasan untuk pergi, dan ' + NOPROTECT[1])],
      work: [R('article 8(3)', 'freedom from forced or compulsory labour', 'bebas dari kerja paksa atau wajib', 'the victim was compelled to work, including by the withholding of wages or documents, and the authorities did not act', 'korban dipaksa bekerja, termasuk dengan ditahannya upah atau dokumen, dan pihak berwenang tidak bertindak')],
      passport: [R('article 12(2)', 'freedom to leave any country', 'kebebasan untuk meninggalkan negara mana pun', 'the victim\'s passport or identity papers were kept against the victim\'s will, so the victim could not leave the country or the job, and ' + NOPROTECT[0], 'paspor atau dokumen identitas korban ditahan di luar kehendaknya, sehingga korban tidak bisa meninggalkan negara itu atau pekerjaannya, dan ' + NOPROTECT[1]),
        R('article 8(3)', 'freedom from forced or compulsory labour', 'bebas dari kerja paksa atau wajib', 'keeping the victim\'s documents was used to keep the victim at work', 'penahanan dokumen korban digunakan untuk memaksa korban tetap bekerja')],
      discrim: [R('articles 2(1) and 26', 'equality and non-discrimination', 'kesetaraan dan non-diskriminasi', 'the victim was treated less favourably because of nationality, race, religion or migration status, without a reasonable and objective justification', 'korban diperlakukan lebih buruk karena kewarganegaraan, ras, agama atau status migrasi, tanpa alasan yang wajar dan objektif')],
      women: [R('articles 3 and 26', 'equal rights of women and men', 'persamaan hak perempuan dan laki-laki', 'the victim, as a woman, was not protected against violence and discrimination to the same extent as others', 'korban, sebagai perempuan, tidak dilindungi dari kekerasan dan diskriminasi setara dengan orang lain')],
      child: [R('article 24', 'protection of children', 'perlindungan anak', 'the State party did not take the measures of protection required for the child', 'negara pihak tidak mengambil langkah perlindungan yang diperlukan bagi anak')],
      civil: [R('article 14', 'a fair hearing', 'peradilan yang adil', 'the victim did not have a fair hearing, including an interpreter and legal assistance', 'korban tidak mendapatkan pemeriksaan yang adil, termasuk penerjemah dan bantuan hukum'),
        R('articles 17 and 23', 'family life', 'kehidupan keluarga', 'the measures separated the victim from their family without justification', 'tindakan tersebut memisahkan korban dari keluarganya tanpa alasan yang sah')],
      esc: [R('article 26', 'equal protection of the law', 'perlindungan hukum yang setara', 'the victim was denied access to health care, housing or education on a discriminatory basis', 'korban ditolak mendapatkan layanan kesehatan, perumahan atau pendidikan secara diskriminatif')],
      _: [R('article 2(3)', 'an effective remedy', 'pemulihan yang efektif', 'no effective remedy was available to the victim for these violations', 'tidak ada pemulihan efektif yang tersedia bagi korban atas pelanggaran tersebut')]
    },
    cat: {
      torture: [R('articles 2(1) and 16', 'prevention of torture and ill-treatment', 'pencegahan penyiksaan dan perlakuan buruk', 'public officials inflicted, instigated, consented to or acquiesced in the ill-treatment of the victim', 'pejabat publik melakukan, menghasut, menyetujui atau membiarkan perlakuan buruk terhadap korban'),
        R('articles 12 and 13', 'a prompt and impartial investigation, and the right to complain', 'penyelidikan yang segera dan tidak memihak, serta hak untuk mengadu', 'the authorities did not investigate promptly and impartially although there were reasonable grounds to believe ill-treatment had occurred', 'pihak berwenang tidak menyelidiki dengan segera dan tidak memihak meskipun ada alasan kuat bahwa perlakuan buruk telah terjadi'),
        R('article 14', 'redress and compensation', 'ganti rugi dan kompensasi', 'the victim received no redress or rehabilitation', 'korban tidak menerima ganti rugi atau rehabilitasi')],
      'return': [R('article 3', 'protection against return to a risk of torture (non-refoulement)', 'perlindungan dari pemulangan ke tempat yang berisiko penyiksaan (non-refoulement)', 'there are substantial grounds for believing that the victim would be in personal, present and real danger of torture in the country of return', 'ada alasan kuat untuk meyakini bahwa korban akan menghadapi bahaya penyiksaan yang nyata, pribadi dan saat ini di negara tujuan pemulangan')],
      detention: [R('article 16', 'freedom from cruel, inhuman or degrading treatment in detention', 'bebas dari perlakuan kejam, tidak manusiawi atau merendahkan martabat dalam tahanan', 'the conditions and treatment in detention amounted to cruel, inhuman or degrading treatment', 'kondisi dan perlakuan dalam tahanan merupakan perlakuan yang kejam, tidak manusiawi atau merendahkan martabat')],
      refugee: [R('article 3', 'protection against return to a risk of torture (non-refoulement)', 'perlindungan dari pemulangan ke tempat yang berisiko penyiksaan (non-refoulement)', 'the risk of torture on return was not assessed individually', 'risiko penyiksaan saat dipulangkan tidak dinilai secara individual')]
    },
    cedaw: {
      women: [R('article 2', 'elimination of discrimination against women, including by private persons and employers (article 2(e))', 'penghapusan diskriminasi terhadap perempuan, termasuk oleh perorangan dan majikan (pasal 2(e))', 'the State party did not act with due diligence to prevent, investigate and punish discrimination and violence against the victim, read with General Recommendation No. 26 on women migrant workers', 'negara pihak tidak bertindak dengan uji tuntas untuk mencegah, menyelidiki dan menghukum diskriminasi dan kekerasan terhadap korban, dibaca bersama Rekomendasi Umum No. 26 tentang pekerja migran perempuan'),
        R('article 11', 'equality in employment', 'kesetaraan dalam pekerjaan', 'the victim was denied equal pay, safe working conditions and protection at work', 'korban tidak mendapatkan upah yang setara, kondisi kerja yang aman dan perlindungan di tempat kerja')],
      forced: [R('article 6', 'suppression of trafficking and exploitation of women', 'pemberantasan perdagangan dan eksploitasi perempuan', 'the victim was trafficked or exploited and the State party did not protect her, read with General Recommendation No. 38 on trafficking in the context of global migration', 'korban diperdagangkan atau dieksploitasi dan negara pihak tidak melindunginya, dibaca bersama Rekomendasi Umum No. 38 tentang perdagangan perempuan dalam konteks migrasi global')],
      work: [R('article 11', 'equality in employment', 'kesetaraan dalam pekerjaan', 'the victim was denied fair wages and safe conditions of work', 'korban tidak mendapatkan upah yang layak dan kondisi kerja yang aman')],
      esc: [R('article 12', 'equal access to health care', 'akses yang setara terhadap layanan kesehatan', 'the victim was denied health care', 'korban tidak mendapatkan layanan kesehatan')],
      detention: [R('articles 2 and 15', 'equality before the law', 'kesetaraan di hadapan hukum', 'the victim was detained or punished in a way that discriminated against her as a woman', 'korban ditahan atau dihukum dengan cara yang mendiskriminasi dia sebagai perempuan')]
    },
    cerd: {
      discrim: [R('article 5(e)(i) read with article 2(1)', 'equality in the right to work and to just conditions of work', 'kesetaraan dalam hak atas pekerjaan dan kondisi kerja yang adil', 'the victim was treated less favourably because of national or ethnic origin, and the State party did not prohibit or stop it', 'korban diperlakukan lebih buruk karena asal kebangsaan atau etnis, dan negara pihak tidak melarang atau menghentikannya'),
        R('article 6', 'an effective remedy against racial discrimination', 'pemulihan yang efektif terhadap diskriminasi rasial', 'the authorities did not examine the complaint of discrimination effectively', 'pihak berwenang tidak memeriksa pengaduan diskriminasi secara efektif')],
      work: [R('article 5(e)(i)', 'equality in the right to work, fair pay and just conditions of work', 'kesetaraan dalam hak atas pekerjaan, upah yang adil dan kondisi kerja yang adil', 'workers of the victim\'s national origin were paid less or protected less than nationals', 'pekerja dengan asal kebangsaan seperti korban dibayar atau dilindungi lebih rendah daripada warga negara')],
      esc: [R('article 5(e)(iii) to (v)', 'equality in housing, health care and education', 'kesetaraan dalam perumahan, layanan kesehatan dan pendidikan', 'the victim was denied these services because of national or ethnic origin', 'korban ditolak layanan tersebut karena asal kebangsaan atau etnis')],
      detention: [R('article 5(b)', 'equal security of person', 'kesetaraan dalam keamanan pribadi', 'the victim was arrested or ill-treated because of national or ethnic origin', 'korban ditangkap atau diperlakukan buruk karena asal kebangsaan atau etnis')]
    },
    cescr: {
      work: [R('article 7', 'just and favourable conditions of work: fair wages, safe and healthy working conditions, rest and limits on working hours', 'kondisi kerja yang adil dan menyenangkan: upah yang adil, kondisi kerja yang aman dan sehat, istirahat dan batas jam kerja', 'the victim was not paid, worked excessive hours or in unsafe conditions, and the State party did not enforce labour protections', 'korban tidak dibayar, bekerja melebihi jam kerja atau dalam kondisi tidak aman, dan negara pihak tidak menegakkan perlindungan ketenagakerjaan'),
        R('article 9', 'social security, including after injury at work', 'jaminan sosial, termasuk setelah kecelakaan kerja', 'the victim had no access to social security or compensation for injury', 'korban tidak memiliki akses ke jaminan sosial atau kompensasi atas cedera')],
      forced: [R('articles 6 and 7', 'freely chosen work and just conditions of work', 'pekerjaan yang dipilih secara bebas dan kondisi kerja yang adil', 'the victim could not leave the job and was exploited, and ' + NOPROTECT[0], 'korban tidak bisa meninggalkan pekerjaan dan dieksploitasi, dan ' + NOPROTECT[1])],
      passport: [R('articles 6 and 7', 'freely chosen work and just conditions of work', 'pekerjaan yang dipilih secara bebas dan kondisi kerja yang adil', 'the victim could not leave the job because the employer or agency kept the victim\'s passport, and ' + NOPROTECT[0], 'korban tidak bisa meninggalkan pekerjaan karena majikan atau agensi menahan paspornya, dan ' + NOPROTECT[1])],
      discrim: [R('article 2(2)', 'non-discrimination in economic, social and cultural rights', 'non-diskriminasi dalam hak ekonomi, sosial dan budaya', 'the victim was excluded from protection because of nationality or migration status', 'korban dikecualikan dari perlindungan karena kewarganegaraan atau status migrasi')],
      esc: [R('articles 11, 12 and 13', 'housing, health and education', 'perumahan, kesehatan dan pendidikan', 'the victim was denied adequate housing, health care or education', 'korban tidak mendapatkan perumahan yang layak, layanan kesehatan atau pendidikan')],
      women: [R('articles 3 and 7(a)(i)', 'equal rights of women and equal pay', 'persamaan hak perempuan dan upah yang setara', 'the victim, as a woman, was paid less or protected less at work', 'korban, sebagai perempuan, dibayar atau dilindungi lebih rendah di tempat kerja')],
      child: [R('article 10(3)', 'protection of children from economic exploitation', 'perlindungan anak dari eksploitasi ekonomi', 'the child was made to work in harmful conditions', 'anak dipekerjakan dalam kondisi yang membahayakan')]
    },
    crc: {
      child: [R('articles 2 and 3', 'non-discrimination and the best interests of the child', 'non-diskriminasi dan kepentingan terbaik anak', 'the best interests of the child were not a primary consideration in the decisions taken', 'kepentingan terbaik anak tidak menjadi pertimbangan utama dalam keputusan yang diambil')],
      forced: [R('articles 32, 35 and 36', 'protection from economic exploitation and trafficking', 'perlindungan dari eksploitasi ekonomi dan perdagangan anak', 'the child was exploited and the State party did not protect the child', 'anak dieksploitasi dan negara pihak tidak melindunginya')],
      work: [R('article 32', 'protection from economic exploitation and hazardous work', 'perlindungan dari eksploitasi ekonomi dan pekerjaan berbahaya', 'the child did work that was hazardous or harmful', 'anak melakukan pekerjaan yang berbahaya atau merugikan')],
      detention: [R('article 37', 'protection against arbitrary detention of children', 'perlindungan dari penahanan sewenang-wenang terhadap anak', 'the child was detained for immigration reasons, which is never in the best interests of the child', 'anak ditahan karena alasan keimigrasian, yang tidak pernah sesuai dengan kepentingan terbaik anak')],
      torture: [R('articles 19 and 37(a)', 'protection from violence and ill-treatment', 'perlindungan dari kekerasan dan perlakuan buruk', 'the child suffered violence and was not protected', 'anak mengalami kekerasan dan tidak dilindungi')],
      refugee: [R('article 22', 'protection of refugee and asylum-seeking children', 'perlindungan anak pengungsi dan pencari suaka', 'the child did not receive appropriate protection and assistance', 'anak tidak mendapatkan perlindungan dan bantuan yang layak')],
      'return': [R('articles 3, 9 and 10', 'best interests and family unity', 'kepentingan terbaik dan kesatuan keluarga', 'the removal separated the child from family without assessing the child\'s best interests', 'pemulangan memisahkan anak dari keluarganya tanpa menilai kepentingan terbaik anak')],
      esc: [R('articles 24 and 28', 'health care and education', 'layanan kesehatan dan pendidikan', 'the child was denied health care or schooling', 'anak tidak mendapatkan layanan kesehatan atau sekolah')]
    },
    crpd: {_: [R('articles 5 and 27', 'equality and work and employment', 'kesetaraan serta pekerjaan', 'the victim was discriminated against on the basis of disability', 'korban didiskriminasi atas dasar disabilitas')]},
    ced: {_: [R('articles 1, 2, 12 and 24', 'protection against enforced disappearance, and investigation', 'perlindungan dari penghilangan paksa, dan penyelidikan', 'the victim was deprived of liberty by or with the acquiescence of State agents, followed by a refusal to acknowledge it or to reveal the person\'s fate or whereabouts', 'korban dirampas kebebasannya oleh atau dengan persetujuan aparat negara, lalu negara menolak mengakuinya atau mengungkap nasib atau keberadaannya')]}
  };
  // Universal Declaration of Human Rights, for Special Procedures and the HRC Complaint Procedure (any State)
  var UDHR = {torture: 'article 5', detention: 'article 9', 'return': 'articles 5 and 14', refugee: 'article 14', forced: 'article 4', passport: 'articles 4 and 13(2)', work: 'article 23', discrim: 'articles 2 and 7', women: 'articles 2 and 7', child: 'article 25(2)', civil: 'articles 10, 12 and 19', esc: 'articles 25 and 26'};
  var UDHR_W = {torture: ['freedom from torture', 'bebas dari penyiksaan'], detention: ['freedom from arbitrary detention', 'bebas dari penahanan sewenang-wenang'], 'return': ['protection from return to danger, and asylum', 'perlindungan dari pemulangan ke tempat berbahaya, dan suaka'], refugee: ['seeking asylum', 'mencari suaka'], forced: ['freedom from slavery and servitude', 'bebas dari perbudakan dan penghambaan'], passport: ['freedom from servitude and the freedom to leave any country', 'bebas dari penghambaan dan kebebasan untuk meninggalkan negara mana pun'], work: ['just and favourable conditions of work and fair pay', 'kondisi kerja yang adil dan upah yang layak'], discrim: ['equality and non-discrimination', 'kesetaraan dan non-diskriminasi'], women: ['equality of women', 'kesetaraan perempuan'], child: ['special protection of children', 'perlindungan khusus bagi anak'], civil: ['fair trial, family life and expression', 'peradilan yang adil, kehidupan keluarga dan berekspresi'], esc: ['health, housing and education', 'kesehatan, perumahan dan pendidikan']};
  // Regional treaties (the officer refines these)
  var REG = {
    echr: {torture: 'European Convention on Human Rights, article 3', 'return': 'European Convention on Human Rights, article 3 and Protocol No. 4, article 4', detention: 'European Convention on Human Rights, article 5', forced: 'European Convention on Human Rights, article 4', passport: 'European Convention on Human Rights, article 4 and Protocol No. 4, article 2(2)', work: 'European Convention on Human Rights, article 4', civil: 'European Convention on Human Rights, articles 6, 8 and 10', discrim: 'European Convention on Human Rights, article 14'},
    achr: {torture: 'American Convention on Human Rights, article 5', detention: 'American Convention on Human Rights, article 7', 'return': 'American Convention on Human Rights, article 22(8)', forced: 'American Convention on Human Rights, article 6', passport: 'American Convention on Human Rights, articles 6 and 22(2)', discrim: 'American Convention on Human Rights, article 24', civil: 'American Convention on Human Rights, articles 8, 11 and 13', child: 'American Convention on Human Rights, article 19', refugee: 'American Convention on Human Rights, article 22(7)', work: 'American Declaration of the Rights and Duties of Man, article XIV'},
    achpr: {torture: 'African Charter on Human and Peoples\' Rights, article 5', detention: 'African Charter on Human and Peoples\' Rights, article 6', 'return': 'African Charter on Human and Peoples\' Rights, article 12(4) and (5)', discrim: 'African Charter on Human and Peoples\' Rights, articles 2 and 3', work: 'African Charter on Human and Peoples\' Rights, article 15', forced: 'African Charter on Human and Peoples\' Rights, article 5', passport: 'African Charter on Human and Peoples\' Rights, articles 5 and 12(2)', civil: 'African Charter on Human and Peoples\' Rights, articles 7 and 9', esc: 'African Charter on Human and Peoples\' Rights, articles 16 and 17'},
    uu: {torture: 'Undang-Undang No. 39 Tahun 1999 tentang Hak Asasi Manusia, Pasal 33', detention: 'Undang-Undang No. 39 Tahun 1999, Pasal 34', forced: 'Undang-Undang No. 39 Tahun 1999, Pasal 20; Undang-Undang No. 21 Tahun 2007 tentang Pemberantasan Tindak Pidana Perdagangan Orang', passport: 'Undang-Undang No. 39 Tahun 1999, Pasal 20 dan 27; Undang-Undang No. 18 Tahun 2017 tentang Pelindungan Pekerja Migran Indonesia', work: 'Undang-Undang No. 18 Tahun 2017 tentang Pelindungan Pekerja Migran Indonesia', discrim: 'Undang-Undang No. 39 Tahun 1999, Pasal 3(3)', women: 'Undang-Undang No. 39 Tahun 1999, Pasal 45-51', child: 'Undang-Undang No. 39 Tahun 1999, Pasal 52-66', civil: 'Undang-Undang No. 39 Tahun 1999, Pasal 17-18', esc: 'Undang-Undang No. 39 Tahun 1999, Pasal 40-42', refugee: 'Peraturan Presiden No. 125 Tahun 2016 tentang Penanganan Pengungsi dari Luar Negeri', 'return': 'Peraturan Presiden No. 125 Tahun 2016'}
  };
  // WGAD categories (Methods of work, A/HRC/36/38, para. 8, as set out in the model questionnaire)
  var WCAT = [
    ['I', 'Category I: no legal basis for the detention', 'Kategori I: penahanan tanpa dasar hukum', 'it is clearly impossible to invoke any legal basis justifying the deprivation of liberty'],
    ['II', 'Category II: detained for using a right (expression, religion, assembly, association)', 'Kategori II: ditahan karena menggunakan haknya (berekspresi, beragama, berkumpul, berserikat)', 'the deprivation of liberty results from the exercise of rights or freedoms guaranteed by articles 7, 13, 14, 18, 19, 20 and 21 of the Universal Declaration and, for States parties, articles 12, 18, 19, 21, 22, 25, 26 and 27 of the Covenant'],
    ['III', 'Category III: no fair trial', 'Kategori III: tanpa peradilan yang adil', 'the non-observance of the international norms relating to the right to a fair trial is of such gravity as to give the deprivation of liberty an arbitrary character'],
    ['IV', 'Category IV: migrant, asylum seeker or refugee held for a long time with no review by a court', 'Kategori IV: migran, pencari suaka atau pengungsi ditahan lama tanpa peninjauan pengadilan', 'the victim, a migrant, asylum seeker or refugee, has been subjected to prolonged administrative custody without the possibility of administrative or judicial review or remedy'],
    ['V', 'Category V: detained because of nationality, origin, religion or other status', 'Kategori V: ditahan karena kewarganegaraan, asal, agama atau status lain', 'the deprivation of liberty constitutes a violation of international law on the grounds of discrimination based on birth, national, ethnic or social origin, language, religion, economic condition, political or other opinion, gender, sexual orientation, disability or any other status']
  ];
  var ASKS = [
    ['pay', 'Pay all wages and other money owed', 'Bayar semua upah dan uang lain yang terutang', 'pay the victim all wages and other sums owed, with interest'],
    ['comp', 'Compensation for the harm suffered', 'Ganti rugi atas kerugian yang diderita', 'provide the victim with full reparation, including adequate compensation for material and moral damage'],
    ['care', 'Medical and psychological care', 'Perawatan medis dan psikologis', 'provide medical and psychological rehabilitation'],
    ['invest', 'Investigate, and punish those responsible', 'Selidiki, dan hukum para pelaku', 'conduct a prompt, effective and impartial investigation, and prosecute and punish those responsible'],
    ['stop', 'Do not deport (return) the person while the case is examined', 'Jangan deportasi (pulangkan) orang tersebut selama kasus diperiksa', 'refrain from removing the victim to the country of return while the communication is under consideration'],
    ['release', 'Release from detention', 'Bebaskan dari tahanan', 'release the victim immediately'],
    ['docs', 'Give back the passport and documents', 'Kembalikan paspor dan dokumen', 'ensure that the victim\'s passport and identity documents are returned'],
    ['status', 'Let the person stay and work legally, or change employer', 'Izinkan orang tersebut tinggal dan bekerja secara sah, atau berganti majikan', 'allow the victim to remain lawfully and to change employer while remedies are pursued'],
    ['law', 'Change the law or practice so this does not happen again', 'Ubah hukum atau praktik agar hal ini tidak terulang', 'take measures to prevent similar violations in the future, including by bringing the laws and practice concerned into line with the treaty']
  ];
  var ANNEX = [
    ['id', 'Passport or identity document', 'Paspor atau dokumen identitas', 'Passport or identity document of the alleged victim'],
    ['auth', 'Signed authorization from the person affected', 'Surat kuasa yang ditandatangani orang yang terdampak', 'Authorization signed by the alleged victim'],
    ['contract', 'Employment contract or job offer', 'Kontrak kerja atau tawaran kerja', 'Employment contract or job offer'],
    ['pay', 'Pay slips, bank transfers, records of hours', 'Slip gaji, bukti transfer bank, catatan jam kerja', 'Pay slips, bank records and records of hours worked'],
    ['agency', 'Receipts or messages from the agency (fees, debts)', 'Kuitansi atau pesan dari agen (biaya, utang)', 'Receipts and correspondence from the recruitment agency'],
    ['msgs', 'Messages, photos, audio or video', 'Pesan, foto, rekaman suara atau video', 'Messages, photographs and recordings'],
    ['medical', 'Medical reports', 'Laporan medis', 'Medical reports'],
    ['police', 'Police reports or complaints to the authorities', 'Laporan polisi atau pengaduan ke pihak berwenang', 'Police reports and complaints to the authorities'],
    ['decisions', 'Court or authority decisions', 'Putusan pengadilan atau keputusan instansi', 'Decisions of the national courts and authorities'],
    ['orders', 'Detention or deportation orders', 'Perintah penahanan atau deportasi', 'Detention and deportation orders'],
    ['witness', 'Statements of witnesses', 'Keterangan saksi', 'Statements of witnesses'],
    ['transl', 'Translations of documents', 'Terjemahan dokumen', 'Translations into English of the documents not in an official working language']
  ];
  // IMR data words for each issue (court decision issues and situations) and standards codes that address it
  var DISS = {torture: ['abuse', 'violence', 'torture'], detention: ['detention'], 'return': ['nonrefoulement', 'expulsion', 'extradition'], refugee: ['asylum', 'status', 'nonrefoulement'], forced: ['forced', 'trafficking', 'passport'], passport: ['passport', 'forced'], work: ['wages', 'injury', 'hours', 'contract', 'dismissal', 'fees', 'recruitment', 'welfare'], discrim: ['equality', 'discrimination'], women: ['abuse', 'violence', 'equality'], child: ['children'], civil: ['family', 'expression', 'criminal'], esc: ['health', 'welfare', 'access']};
  var DSTD = {torture: ['ICRMW-10'], detention: ['ICRMW-16', 'ICRMW-17', 'GCM-13'], 'return': ['ICRMW-22', 'GCM-21', 'CSR51'], refugee: ['CSR51'], forced: ['ILO-C029', 'ILO-P029', 'ICRMW-11', 'GCM-10', 'TIP'], passport: ['ICRMW-21', 'ILO-C029', 'ILO-C189', 'GCM-4'], work: ['ILO-C095', 'ILO-C097', 'ILO-C181', 'ILO-C184', 'ILO-C189', 'ICRMW-25', 'GCM-6'], discrim: ['ILO-C111', 'ICRMW-7', 'GCM-17'], women: ['ILO-C189', 'ILO-C190', 'GCM-7'], child: ['GCM-7', 'ICRMW-29', 'ICRMW-30'], civil: ['ICRMW-18', 'ICRMW-44'], esc: ['ICRMW-27', 'ICRMW-28', 'ICRMW-43']};
  var MAND = {torture: 'Special Rapporteur on torture and other cruel, inhuman or degrading treatment or punishment', 'return': 'Special Rapporteur on the human rights of migrants', refugee: 'Special Rapporteur on the human rights of migrants', detention: 'Working Group on Arbitrary Detention', work: 'Special Rapporteur on the human rights of migrants', passport: 'Special Rapporteur on the human rights of migrants; Special Rapporteur on contemporary forms of slavery', forced: 'Special Rapporteur on trafficking in persons, especially women and children; Special Rapporteur on contemporary forms of slavery', discrim: 'Special Rapporteur on contemporary forms of racism, racial discrimination, xenophobia and related intolerance', women: 'Special Rapporteur on violence against women and girls', child: 'Special Rapporteur on the sale, sexual exploitation and sexual abuse of children', civil: 'Special Rapporteur on the independence of judges and lawyers (or the mandate for the right concerned)', esc: 'Special Rapporteurs on the right to health, adequate housing and education'};
  var LIMIT = {facts: 21600, remedies: 3000, claims: 8000, interim: 2800, other: 900, comments: 900, annexes: 3000};

  window.ClinicDrafter = function (core) {
    var $ = function (s) { return document.querySelector(s); };
    function L() { return core.lang(); }
    function ID() { return L() === 'id'; }
    function H(en, id) { return ID() ? id : en; }
    function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
    function val(id) { var e = document.getElementById(id); return e ? String(e.value || '').trim() : ''; }
    function A() { return core.A(); }
    function has(i) { return (A().issue || []).indexOf(i) >= 0; }
    function issues() { return A().issue && A().issue.length ? A().issue : ['work']; }

    var DATA = null, CDATA = null, LAWT = null, CC = '', REF = '', dpos = 1, DN = 9, MECH = null, KIND = 'tb', COMK = '';
    var S = {rights: {}, precs: {}, asks: {}, annexes: {}, wcats: {}};
    var EV = [{}], RM = [];

    // ---------- data (static files; nothing about the visitor is sent) ----------
    function getJSON(u, cb) { try { var x = new XMLHttpRequest(); x.open('GET', u); x.onload = function () { try { cb(x.status === 200 ? JSON.parse(x.responseText) : null); } catch (e) { cb(null); } }; x.onerror = function () { cb(null); }; x.send(); } catch (e) { cb(null); } }
    function loadData() {
      if (!DATA) getJSON('/legal-clinic/drafter-data.json', function (d) { DATA = d || {iso: {}, prec: [], std: [], rat: {}}; countryData(); refresh(); });
      else countryData();
    }
    function stateName() { return val('statefield') || stateGuess(); }
    function stateGuess() { var a = A(); return a.where === 'id' ? 'Indonesia' : (a.country && a.country !== 'unsure' ? a.country : core.PRESTATE()); }
    function countryData() {
      if (!DATA) return;
      var n = stateGuess(), c = n === 'Indonesia' ? 'ID' : (DATA.iso[n] || '');
      if (c === CC) return; CC = c; CDATA = null;
      if (!c) return;
      getJSON('/features/c/' + c + '.json', function (d) { if (CC === c) { CDATA = d; refresh(); } });
      if (!LAWT) getJSON('/legal-clinic/drafter-laws.json', function (d) { LAWT = d || {}; refresh(); });
    }

    // ---------- which body ----------
    function kindOf(name) {
      var n = (name || '').toLowerCase();
      if (n.indexOf('treaty committees') >= 0) return 'tb';
      if (n.indexOf('special procedures') >= 0) return 'sp';
      if (n.indexOf('arbitrary detention') >= 0) return 'wgad';
      if (n.indexOf('complaint procedure') >= 0) return 'hrccp';
      return 'reg';
    }
    function proc() { return core.procOf(stateGuess()); }
    function rankedCommittees() {
      var order = [];
      issues().forEach(function (i) { (FIT[i] || []).forEach(function (k) { if (order.indexOf(k) < 0) order.push(k); }); });
      COM_ORDER.forEach(function (k) { if (order.indexOf(k) < 0) order.push(k); });
      var p = proc();
      if (p) order.sort(function (a, b) { return (p[b] ? 1 : 0) - (p[a] ? 1 : 0); });
      return order;
    }
    function drawTargets() {
      var last = core.LAST();
      $('#target').innerHTML = last.map(function (m) { return '<option>' + esc(m.name) + '</option>'; }).join('');
      $('#targets').innerHTML = last.map(function (m, i) { return '<label class="mopt"><input type="radio" name="target_pick" value="' + i + '"><span>' + esc(m.name) + '<small>' + esc(core.ST[m.status][0]) + '</small></span></label>'; }).join('');
    }
    function drawCommittees() {
      var p = proc(), ks = rankedCommittees(), rel = [];
      issues().forEach(function (i) { (FIT[i] || []).forEach(function (k) { if (rel.indexOf(k) < 0) rel.push(k); }); });
      if (!COMK || (p && !p[COMK])) COMK = ks.filter(function (k) { return !p || p[k]; })[0] || ks[0];
      $('#committees').innerHTML = ks.filter(function (k) { return rel.indexOf(k) >= 0 || !p || p[k]; }).map(function (k) {
        var c = COM[k], ok = !p ? null : p[k];
        var note = ok ? H('Accepted by ', 'Diterima oleh ') + esc(stateGuess()) + H(' since ', ' sejak ') + ok : ok === null ? H('Not checked for this country', 'Belum diperiksa untuk negara ini') : H('Not accepted by ', 'Tidak diterima oleh ') + esc(stateGuess()) + H(': cannot be used', ': tidak bisa digunakan');
        return '<label class="mopt' + (ok === undefined || ok === false ? ' off' : '') + '"><input type="radio" name="com_pick" value="' + k + '"' + (k === COMK ? ' checked' : '') + (p && !ok ? ' disabled' : '') + '><span>' + esc(H(c.n, c.ni)) + ' (' + c.s + ')<small>' + note + '</small></span></label>';
      }).join('');
    }
    function pickTarget(i) {
      var m = core.LAST()[i]; if (!m) return; MECH = m; KIND = kindOf(m.name); $('#target').value = m.name;
      var r = document.querySelector('#targets input[value="' + i + '"]'); if (r) r.checked = true;
      document.querySelectorAll('#draftstage [data-for]').forEach(function (e) { e.hidden = e.getAttribute('data-for').split(' ').indexOf(KIND) < 0; });
      if (KIND === 'tb') drawCommittees();
      S.rights = {}; S.precs = {};
      refresh();
    }

    // ---------- repeatable rows ----------
    function evRow(e, i) {
      return '<div class="drow" data-i="' + i + '"><span class="dnum">' + (i + 1) + '</span><div class="grid3">' +
        '<label>' + H('Date', 'Tanggal') + ' <input type="date" data-ev="d" value="' + esc(e.d || '') + '"></label>' +
        '<label>' + H('Place', 'Tempat') + ' <input data-ev="p" value="' + esc(e.p || '') + '"></label>' +
        '<label>' + H('Who did it', 'Siapa pelakunya') + ' <input data-ev="w" value="' + esc(e.w || '') + '"></label></div>' +
        '<label>' + H('What happened', 'Apa yang terjadi') + ' <textarea rows="2" data-ev="t">' + esc(e.t || '') + '</textarea></label>' +
        (i ? '<button type="button" class="linkbtn" data-delev="' + i + '">' + H('Remove', 'Hapus') + '</button>' : '') + '</div>';
    }
    function rmRow(e, i) {
      return '<div class="drow" data-i="' + i + '"><span class="dnum">' + (i + 1) + '</span><div class="grid2">' +
        '<label>' + H('Date you went', 'Tanggal anda mengajukan') + ' <input type="date" data-rm="d" value="' + esc(e.d || '') + '"></label>' +
        '<label>' + H('Court, office or authority', 'Pengadilan, kantor atau instansi') + ' <input data-rm="a" value="' + esc(e.a || '') + '"></label>' +
        '<label>' + H('What you asked for', 'Apa yang anda minta') + ' <input data-rm="q" value="' + esc(e.q || '') + '"></label>' +
        '<label>' + H('Date of the decision', 'Tanggal keputusan') + ' <input type="date" data-rm="dd" value="' + esc(e.dd || '') + '"></label></div>' +
        '<label>' + H('What they decided, and why', 'Apa keputusannya, dan alasannya') + ' <input data-rm="r" value="' + esc(e.r || '') + '"></label>' +
        '<button type="button" class="linkbtn" data-delrm="' + i + '">' + H('Remove', 'Hapus') + '</button></div>';
    }
    function drawRows() {
      $('#events').innerHTML = EV.map(evRow).join('');
      $('#remedies').innerHTML = RM.length ? RM.map(rmRow).join('') : '<p class="small">' + H('No steps listed yet. Add one for each court, labour office, police report or complaint.', 'Belum ada langkah. Tambahkan satu untuk setiap pengadilan, kantor ketenagakerjaan, laporan polisi atau pengaduan.') + '</p>';
    }

    // ---------- suggestions from the answers and IMR data ----------
    function rightsList() {
      var out = [], seen = {};
      function add(key, label, labelId, how, howId, src) { if (seen[key]) return; seen[key] = 1; out.push({k: key, l: label, li: labelId, h: how, hi: howId, src: src}); }
      if (KIND === 'tb') {
        var c = COM[COMK], set = ART[COMK] || {};
        issues().forEach(function (i) { (set[i] || []).forEach(function (r) { add(COMK + r.a, c.s + ' ' + r.a + ': ' + r.w, c.s + ' ' + r.a + ': ' + r.wi, r.h, r.hi, r); }); });
        (set._ || []).forEach(function (r) { add(COMK + r.a, c.s + ' ' + r.a + ': ' + r.w, c.s + ' ' + r.a + ': ' + r.wi, r.h, r.hi, r); });
        if (!out.length) { var any = set[Object.keys(set)[0]] || []; any.forEach(function (r) { add(COMK + r.a, c.s + ' ' + r.a + ': ' + r.w, c.s + ' ' + r.a + ': ' + r.wi, r.h, r.hi, r); }); }
      } else if (KIND === 'reg') {
        var nm = (MECH && MECH.name || '').toLowerCase(), set2 = nm.indexOf('european') >= 0 ? REG.echr : nm.indexOf('inter-american') >= 0 ? REG.achr : nm.indexOf('komnas') >= 0 ? REG.uu : (nm.indexOf('african') >= 0 || nm.indexOf('ecowas') >= 0 || nm.indexOf('east african') >= 0) ? REG.achpr : null;
        issues().forEach(function (i) { if (set2 && set2[i]) add('r' + i, set2[i], set2[i], '', '', null); });
        if (!set2) issues().forEach(function (i) { add('u' + i, 'Universal Declaration of Human Rights, ' + UDHR[i] + ' (' + UDHR_W[i][0] + ')', 'Deklarasi Universal Hak Asasi Manusia, ' + UDHR[i].replace('articles', 'pasal').replace('article', 'pasal').replace(' and ', ' dan ') + ' (' + UDHR_W[i][1] + ')', '', '', null); });
      } else if (KIND !== 'wgad') {
        issues().forEach(function (i) { add('u' + i, 'Universal Declaration of Human Rights, ' + UDHR[i] + ' (' + UDHR_W[i][0] + ')', 'Deklarasi Universal Hak Asasi Manusia, ' + UDHR[i].replace('articles', 'pasal').replace('article', 'pasal').replace(' and ', ' dan ') + ' (' + UDHR_W[i][1] + ')', '', '', null); });
      }
      out.forEach(function (r) { if (S.rights[r.k] == null) S.rights[r.k] = true; });
      return out;
    }
    function bodyMatch(court) {
      var c = (court || '').toLowerCase(), n = (MECH && MECH.name || '').toLowerCase();
      if (KIND === 'tb') { var s = {ccpr: 'human rights committee', cat: 'against torture', cerd: 'racial', cedaw: 'cedaw', cescr: 'economic, social', crc: 'rights of the child'}[COMK]; return s && c.indexOf(s) >= 0 && c.indexOf('african') < 0; }
      if (n.indexOf('european court') >= 0) return c.indexOf('european court of human rights') >= 0;
      if (n.indexOf('inter-american') >= 0) return c.indexOf('inter-american') >= 0;
      if (n.indexOf('african commission') >= 0 || n.indexOf('african court') >= 0) return c.indexOf('african commission') >= 0 || c.indexOf('african court') >= 0;
      if (n.indexOf('ecowas') >= 0) return c.indexOf('ecowas') >= 0;
      if (n.indexOf('east african') >= 0) return c.indexOf('east african') >= 0;
      return false;
    }
    function precList() {
      if (!DATA) return [];
      var want = []; issues().forEach(function (i) { (DISS[i] || []).forEach(function (w) { if (want.indexOf(w) < 0) want.push(w); }); });
      var rows = DATA.prec.map(function (p) {
        var iss = (p[6] || '').split(';'), hit = iss.filter(function (x) { return want.indexOf(x) >= 0; }).length;
        return {p: p, same: bodyMatch(p[2]), hit: hit, score: (bodyMatch(p[2]) ? 10 : 0) + hit * 3 + (p[7] === 'won' ? 2 : 0) + (p[3] === CC ? 2 : 0)};
      }).filter(function (r) { return r.hit > 0; }).sort(function (a, b) { return b.score - a.score; });
      return rows.slice(0, 8);
    }
    function stdLabel(code) { if (!DATA) return null; for (var i = 0; i < DATA.std.length; i++) if (DATA.std[i][0] === code) return DATA.std[i]; return null; }
    function wantStd() { var w = []; issues().forEach(function (i) { (DSTD[i] || []).forEach(function (c) { if (w.indexOf(c) < 0) w.push(c); }); }); return w; }
    function lawsList() {
      if (!CDATA || !CDATA.laws) return [];
      var w = wantStd(), idx = {};
      if (DATA) DATA.std.forEach(function (s, i) { idx[i] = s[0]; });
      return CDATA.laws.map(function (l) {
        var t = (LAWT && LAWT[l.k]) || [], hit = t.filter(function (i) { return w.indexOf(idx[i]) >= 0; }).length;
        return {l: l, hit: hit};
      }).sort(function (a, b) { return b.hit - a.hit || (+b.l.y || 0) - (+a.l.y || 0); }).slice(0, 10).map(function (x) { return x.l; });
    }
    function decList() {
      if (!CDATA || !CDATA.dec) return [];
      var want = []; issues().forEach(function (i) { (DISS[i] || []).forEach(function (w) { want.push(w); }); });
      return CDATA.dec.slice().sort(function (a, b) {
        var ha = (a.si || []).filter(function (x) { return want.indexOf(x) >= 0; }).length, hb = (b.si || []).filter(function (x) { return want.indexOf(x) >= 0; }).length;
        return hb - ha || (b.o === 'won') - (a.o === 'won');
      }).slice(0, 6);
    }
    function ratLines() {
      var out = [], p = proc();
      if (p) {
        var acc = COM_ORDER.filter(function (k) { return p[k]; }).map(function (k) { return COM[k].s + ' (' + p[k] + ')'; });
        out.push(['UN individual communications accepted: ' + (acc.length ? acc.join(', ') : 'none') + '. Source: UN Treaty Collection and OHCHR, checked ' + (window.CLINIC_PROC_DATE || '') + '.', 'Prosedur pengaduan individual PBB yang diterima: ' + (acc.length ? acc.join(', ') : 'tidak ada') + '. Sumber: UN Treaty Collection dan OHCHR, diperiksa ' + (window.CLINIC_PROC_DATE || '').replace('October', 'Oktober') + '.']);
      }
      out.push(['Migrant Workers Convention (ICRMW), article 77: the individual communications procedure is not yet in force. Only five States (Ecuador, El Salvador, Guatemala, Mexico and Uruguay) have made the declaration; ten are needed (UN Treaty Collection, checked 7 December 2026).', 'Konvensi Pekerja Migran (ICRMW), pasal 77: prosedur pengaduan individual belum berlaku. Baru lima negara (Ekuador, El Salvador, Guatemala, Meksiko dan Uruguay) yang membuat deklarasi; diperlukan sepuluh (UN Treaty Collection, diperiksa 7 Desember 2026).']);
      var r = DATA && DATA.rat[CC];
      if (r && r.length) { var t = r.map(function (x) { return x[0] + ' ' + x[1] + (x[2] ? ' ' + x[2] : ''); }).join('; '); out.push(['ILO migrant worker conventions and ICRMW: ' + t + '.', 'Konvensi ILO tentang pekerja migran dan ICRMW: ' + t.replace(/ratified/g, 'diratifikasi').replace(/signed/g, 'ditandatangani') + '.']); }
      if (CDATA && CDATA.treaties && CDATA.treaties.length) { var u = CDATA.treaties.map(function (x) { return x.i + (x.d ? ' (' + String(x.d).slice(-4) + ')' : ''); }).join(', '); out.push(['Other instruments ratified (IMR data): ' + u + '.', 'Instrumen lain yang diratifikasi (data IMR): ' + u + '.']); }
      return out;
    }
    function iloRatified() {
      var out = [], seen = {}, want = wantStd();
      function add(code, en, id) { if (!seen[code]) { seen[code] = 1; out.push([en, id]); } }
      ((DATA && DATA.rat[CC]) || []).forEach(function (x) {
        if (x[1] !== 'ratified') return;
        var code = x[0] === 'ICRMW' ? 'ICRMW' : 'ILO-' + x[0];
        if (want.indexOf(code) < 0 && !(x[0] === 'C189' && (has('work') || has('women')))) return;
        if (x[0] === 'ICRMW') add(code, 'the International Convention on the Protection of the Rights of All Migrant Workers and Members of Their Families', 'Konvensi Internasional tentang Perlindungan Hak Semua Pekerja Migran dan Anggota Keluarganya');
        else add(code, 'ILO Convention No. ' + (+x[0].slice(1)), 'Konvensi ILO No. ' + (+x[0].slice(1)));
      });
      if (CDATA && CDATA.treaties) CDATA.treaties.forEach(function (t) {
        var m = /^([CP])(\d+)$/.exec(t.i); if (!m) return;
        var code = 'ILO-' + m[1] + ('00' + m[2]).slice(-3);
        if (want.indexOf(code) < 0) return;
        if (m[1] === 'P') add(code, 'the Protocol of 2014 to the ILO Forced Labour Convention', 'Protokol 2014 atas Konvensi Kerja Paksa ILO');
        else add(code, 'ILO Convention No. ' + (+m[2]), 'Konvensi ILO No. ' + (+m[2]));
      });
      return out;
    }

    // ---------- drawing the choice lists ----------
    function chk(group, key, label, extra) { return '<label class="chk"><input type="checkbox" data-g="' + group + '" value="' + esc(key) + '"' + (S[group][key] ? ' checked' : '') + '> ' + label + (extra || '') + '</label>'; }
    function drawLists() {
      var rs = rightsList();
      $('#rights').innerHTML = rs.length ? rs.map(function (r) { return chk('rights', r.k, esc(H(r.l, r.li)), r.h ? '<small class="why">' + esc(H('Because ', 'Karena ') + H(r.h, r.hi)) + '</small>' : ''); }).join('') : '<p class="hint">' + H('The Clinic officer will identify the rights.', 'Petugas Klinik akan menentukan hak-haknya.') + '</p>';
      if (KIND === 'wgad') {
        WCAT.forEach(function (c) { if (S.wcats[c[0]] == null) S.wcats[c[0]] = c[0] === 'IV' && (has('return') || has('refugee') || has('detention')) || c[0] === 'V' && has('discrim'); });
        $('#wcats').innerHTML = WCAT.map(function (c) { return chk('wcats', c[0], esc(H(c[1], c[2]))); }).join('');
      }
      var ps = precList(), box = $('#precbox');
      box.hidden = !ps.length || KIND === 'sp' || KIND === 'wgad';
      ps.forEach(function (r, i) { if (S.precs[r.p[0]] == null) S.precs[r.p[0]] = r.same && i < 3 && r.p[7] === 'won'; });
      $('#precs').innerHTML = ps.map(function (r) {
        var p = r.p, sum = H(p[9], p[10] || p[9]);
        return chk('precs', p[0], '<b>' + esc(p[1]) + '</b> <span class="small">' + esc(p[2]) + (p[4] ? ', ' + p[4] : '') + (r.same ? ' · ' + H('same body', 'badan yang sama') : '') + '</span>', '<small class="why">' + esc(sum) + (p[11] ? ' <a href="' + esc(p[11]) + '" target="_blank" rel="noopener">' + H('Official text', 'Teks resmi') + ' ↗</a>' : '') + '</small>');
      }).join('');
      ASKS.forEach(function (a) { if (S.asks[a[0]] == null) S.asks[a[0]] = (a[0] === 'pay' && (has('work') || has('forced'))) || (a[0] === 'docs' && has('passport')) || a[0] === 'comp' || (a[0] === 'invest' && (has('torture') || has('forced') || has('women'))) || (a[0] === 'stop' && (has('return') || has('refugee'))) || (a[0] === 'release' && has('detention')); });
      $('#asks').innerHTML = ASKS.map(function (a) { return chk('asks', a[0], esc(H(a[1], a[2]))); }).join('');
      ANNEX.forEach(function (a) { if (S.annexes[a[0]] == null) S.annexes[a[0]] = a[0] === 'id' || (a[0] === 'auth' && val('isvictim') === 'no') || (a[0] === 'decisions' && RM.length > 0); });
      $('#annexes').innerHTML = ANNEX.map(function (a) { return chk('annexes', a[0], esc(H(a[1], a[2]))); }).join('');
    }

    // ---------- the checks ----------
    function monthsSince(d) { if (!d) return null; var t = new Date(d + 'T00:00:00'); if (isNaN(t)) return null; var n = new Date(); return (n.getFullYear() - t.getFullYear()) * 12 + n.getMonth() - t.getMonth() - (n.getDate() < t.getDate() ? 1 : 0); }
    function firstEventYear() { var ys = EV.map(function (e) { return e.d ? +e.d.slice(0, 4) : 0; }).filter(Boolean); return ys.length ? Math.min.apply(null, ys) : null; }
    function lastDecision() { if (val('r_last')) return val('r_last'); var ds = RM.map(function (r) { return r.dd; }).filter(Boolean).sort(); return ds.length ? ds[ds.length - 1] : ''; }
    function checks() {
      var out = [], a = A(), st = stateGuess(), p = proc();
      function add(ok, en, id) { out.push({ok: ok, t: H(en, id)}); }
      var exhausted = a.domestic === 'done' || RM.some(function (r) { return r.dd; }), blocked = a.domestic === 'blocked' || val('r_why') || document.querySelector('#r_whys input:checked');
      if (KIND === 'tb') {
        var c = COM[COMK];
        if (!c) return out;
        if (st === 'Indonesia') add(false, 'Indonesia has not accepted any UN committee\'s individual communications procedure. Choose another body.', 'Indonesia belum menerima prosedur pengaduan individual komite PBB mana pun. Pilih badan lain.');
        else if (p && p[COMK]) add(true, st + ' accepted the ' + c.n + '\'s competence through ' + c.b + ' in ' + p[COMK] + '.', st + ' menerima kewenangan ' + c.ni + ' pada tahun ' + p[COMK] + '.');
        else if (p) add(false, st + ' has not accepted individual communications to the ' + c.n + '. The committee cannot receive this case.', st + ' belum menerima pengaduan individual kepada ' + c.ni + '. Komite tidak bisa menerima kasus ini.');
        else add(false, 'Check that ' + (st || 'the State') + ' has accepted this committee\'s procedure (indicators.ohchr.org).', 'Periksa apakah ' + (st || 'negara tersebut') + ' telah menerima prosedur komite ini (indicators.ohchr.org).');
        var fy = firstEventYear();
        if (p && p[COMK] && fy) { if (fy >= +p[COMK]) add(true, 'The events (from ' + fy + ') happened after the State accepted the procedure.', 'Peristiwa (sejak ' + fy + ') terjadi setelah negara menerima prosedur ini.'); else add(false, 'Some events (' + fy + ') happened before the State accepted the procedure (' + p[COMK] + '). Explain how the violation continued after that date.', 'Sebagian peristiwa (' + fy + ') terjadi sebelum negara menerima prosedur ini (' + p[COMK] + '). Jelaskan bagaimana pelanggaran berlanjut setelah tanggal itu.'); }
        if (exhausted) add(true, 'National remedies: a final decision is reported. Attach every decision.', 'Upaya hukum nasional: ada putusan akhir. Lampirkan setiap putusan.');
        else if (blocked) add(false, 'National remedies were not used. Explain in detail why they were unavailable or ineffective; doubts alone are not enough.', 'Upaya hukum nasional tidak digunakan. Jelaskan secara rinci mengapa tidak tersedia atau tidak efektif; keraguan saja tidak cukup.');
        else add(false, 'National remedies must normally be used up first, up to the highest court.', 'Upaya hukum nasional biasanya harus ditempuh dulu sampai pengadilan tertinggi.');
        var ms = monthsSince(lastDecision());
        if (c.lim) { if (ms == null) add(null, 'Time limit: ' + (c.lim === 60 ? '5 years' : c.lim === 12 ? '1 year' : '6 months') + ' after the last national decision. Enter its date in step 5.', 'Batas waktu: ' + (c.lim === 60 ? '5 tahun' : c.lim === 12 ? '1 tahun' : '6 bulan') + ' setelah putusan nasional terakhir. Isi tanggalnya di langkah 5.'); else if (ms <= c.lim) add(true, 'Time limit met: ' + ms + ' months since the last decision (limit ' + c.lim + ').', 'Batas waktu terpenuhi: ' + ms + ' bulan sejak putusan terakhir (batas ' + c.lim + ').'); else add(false, ms + ' months since the last decision: over the ' + c.lim + '-month limit. Explain the delay; the committee may reject the case.', ms + ' bulan sejak putusan terakhir: melewati batas ' + c.lim + ' bulan. Jelaskan keterlambatannya; komite bisa menolak kasus ini.'); }
        else add(true, 'No fixed time limit for this committee, but send it as soon as possible after the last decision.', 'Tidak ada batas waktu tetap untuk komite ini, tetapi kirimkan secepat mungkin setelah putusan terakhir.');
        var oth = val('o_yes') === 'yes' || a.elsewhere === 'pending' || a.elsewhere === 'decided';
        if (!oth) add(true, 'Not sent to another international body.', 'Tidak dikirim ke badan internasional lain.');
        else if (c.same === 'none') add(true, 'CERD can examine a case already sent elsewhere; give the details.', 'CERD dapat memeriksa kasus yang sudah dikirim ke tempat lain; berikan rinciannya.');
        else if (c.same === 'pending') add(a.elsewhere === 'pending' ? false : null, 'This committee cannot examine the case while another international body is examining it. A finished case may be possible unless the State made a reservation.', 'Komite ini tidak dapat memeriksa kasus selama badan internasional lain masih memeriksanya. Kasus yang sudah selesai mungkin bisa, kecuali negara membuat reservasi.');
        else add(false, 'This committee cannot examine a case that another international body has examined or is examining.', 'Komite ini tidak dapat memeriksa kasus yang sudah atau sedang diperiksa badan internasional lain.');
        add(true, 'The draft is in English, a working language of the Secretariat. Documents in other languages need a translation (it does not have to be official).', 'Draf dalam bahasa Inggris, bahasa kerja Sekretariat. Dokumen dalam bahasa lain perlu diterjemahkan (tidak harus resmi).');
      } else if (KIND === 'sp' || KIND === 'wgad') {
        add(true, 'Open for every country: no treaty ratification and no use of national courts are needed.', 'Terbuka untuk semua negara: tidak perlu ratifikasi perjanjian dan tidak perlu menempuh pengadilan nasional.');
        add(true, 'Write facts only, with no insults or political slogans, and not only from news reports.', 'Tulis fakta saja, tanpa hinaan atau slogan politik, dan bukan hanya dari berita.');
        if (KIND === 'wgad') add(null, 'At most 20 pages, including annexes, in English, French or Spanish.', 'Paling banyak 20 halaman, termasuk lampiran, dalam bahasa Inggris, Prancis atau Spanyol.');
        else add(true, 'English, French or Spanish only. The draft is in English.', 'Hanya bahasa Inggris, Prancis atau Spanyol. Draf dalam bahasa Inggris.');
        if (a.urgent === 'yes') add(null, 'Urgent: ask for an urgent appeal and say what harm is expected, and when.', 'Mendesak: minta seruan mendesak (urgent appeal) dan sebutkan bahaya yang diperkirakan, serta kapan.');
      } else if (KIND === 'hrccp') {
        add(null, 'Only for a consistent pattern of gross violations, not a single case. Show that many people are affected.', 'Hanya untuk pola pelanggaran berat yang terus-menerus, bukan satu kasus. Tunjukkan bahwa banyak orang terdampak.');
        add(exhausted ? true : false, exhausted ? 'National remedies: reported as used.' : 'National remedies must be used first, unless they are ineffective or unreasonably prolonged.', exhausted ? 'Upaya hukum nasional: dilaporkan sudah ditempuh.' : 'Upaya hukum nasional harus ditempuh dulu, kecuali tidak efektif atau berlarut-larut.');
        add(a.elsewhere === 'pending' ? false : true, 'Not under examination by a special procedure, treaty body or regional procedure.', 'Tidak sedang diperiksa oleh prosedur khusus, badan perjanjian atau prosedur regional.');
        add(true, 'Any of the six UN official languages; submit online (email is no longer accepted) or by post.', 'Salah satu dari enam bahasa resmi PBB; kirim secara daring (email tidak lagi diterima) atau lewat pos.');
      } else if (MECH) {
        add(MECH.status === 'likely' || MECH.status === 'possible' ? true : null, MECH.why, MECH.why);
      }
      return out;
    }
    function drawChecks() {
      var cs = checks();
      $('#dchecks').innerHTML = cs.map(function (c) { return '<li class="' + (c.ok === true ? 'ok' : c.ok === false ? 'warn' : 'mid') + '">' + esc(c.t) + '</li>'; }).join('');
      $('#langnote').textContent = KIND === 'reg' ? '' : H('The draft is written in English because the UN accepts communications only in its working languages. ' + (ID() ? '' : '') + 'Your own words stay as you wrote them, marked for translation.', 'Draf ditulis dalam bahasa Inggris karena PBB hanya menerima pengaduan dalam bahasa kerjanya. Kata-kata anda sendiri tetap seperti yang anda tulis, dengan tanda untuk diterjemahkan. Salinan dalam bahasa Indonesia ada di unduhan.');
    }

    // ---------- the document ----------
    // Each block: {k: kind, e: English, i: Indonesian}. Kinds: title, stamp, meta, h, p, li, box, sig, page, small.
    var OWN = '⁣'; // marks the visitor's own words (kept in their language, flagged for translation)
    function B(k, e, i) { return {k: k, e: e, i: i == null ? e : i}; }
    function miss(e, i) { return '⟦' + (ID() ? (i || e) : e) + '⟧'; }
    function M(e, i) { return '⟦' + e + '|' + (i || e) + '⟧'; }
    function own(s) { return s ? OWN + s + OWN : ''; }
    function dot(s) { var t = String(s).split(OWN).join('').replace(/⟧$/, '').trim(); return /[.!?]$/.test(t) ? s : s + '.'; }
    function or(v, e, i) { return v ? own(v) : M(e || 'not yet given', i || 'belum diisi'); }
    function plain(v, e, i) { return v ? v : M(e || 'not yet given', i || 'belum diisi'); }
    function fmtDate(d) { if (!d) return ''; var t = new Date(d + 'T00:00:00'); if (isNaN(t)) return d; return t.getDate() + ' ' + ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][t.getMonth()] + ' ' + t.getFullYear(); }
    function fmtDateId(d) { if (!d) return ''; var t = new Date(d + 'T00:00:00'); if (isNaN(t)) return d; return t.getDate() + ' ' + ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'][t.getMonth()] + ' ' + t.getFullYear(); }
    function andList(a, w) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' ' + w + ' ' + a[a.length - 1]; }
    function author() { return (val('f_first') + ' ' + val('f_last')).trim(); }
    function self() { return val('isvictim') !== 'no'; }
    function victim() { return self() ? author() : (val('v_first') + ' ' + val('v_last')).trim(); }
    function vref() { return self() ? 'the author' : 'the alleged victim'; }
    function facts() {
      var ev = EV.filter(function (e) { return e.d || e.t || e.p; }).slice().sort(function (a, b) { return (a.d || '9999') < (b.d || '9999') ? -1 : 1; });
      return ev;
    }
    function selected(group, list) { return list.filter(function (x) { return S[group][x[0]]; }); }
    function annexList() {
      var out = [], n = 0;
      selected('annexes', ANNEX).forEach(function (a) {
        if (a[0] === 'decisions' && RM.some(function (r) { return r.dd; })) RM.forEach(function (r) { if (r.dd) out.push(['Decision of ' + (r.a || 'the national authority') + ' of ' + fmtDate(r.dd), 'Putusan ' + (r.a || 'instansi nasional') + ' tanggal ' + fmtDateId(r.dd)]); });
        else out.push([a[3], a[2]]);
      });
      val('ann_other').split(/\n+/).forEach(function (l) { if (l.trim()) out.push([own(l.trim()), own(l.trim())]); });
      return out.map(function (x) { n++; return ['Annex ' + n + ': ' + x[0], 'Lampiran ' + n + ': ' + x[1]]; });
    }
    function precCites() { return precList().filter(function (r) { return S.precs[r.p[0]]; }).map(function (r) { var p = r.p; return p[1] + ' (' + p[2] + (p[5] ? ', ' + p[5] : '') + (p[4] ? ', ' + p[4] : '') + ')'; }); }

    function build() {
      var D = [], a = A(), st = stateName() || M('State concerned', 'Negara yang bersangkutan'), today = new Date().toISOString().slice(0, 10);
      var c = KIND === 'tb' ? COM[COMK] : null, ev = facts(), rs = rightsList().filter(function (r) { return S.rights[r.k]; });
      var n = 0; function para(e, i) { n++; D.push(B('p', n + '. ' + e, n + '. ' + (i == null ? e : i))); return n; }
      var title = {tb: ['SUBMISSION FORM: INDIVIDUAL COMMUNICATION TO THE ' + (c ? c.n.toUpperCase() : 'TREATY BODY'), 'FORMULIR PENGADUAN INDIVIDUAL KEPADA ' + (c ? c.ni.toUpperCase() : 'BADAN PERJANJIAN')],
        sp: ['SUBMISSION OF INFORMATION TO THE SPECIAL PROCEDURES OF THE HUMAN RIGHTS COUNCIL', 'PENYAMPAIAN INFORMASI KEPADA PROSEDUR KHUSUS DEWAN HAK ASASI MANUSIA'],
        wgad: ['QUESTIONNAIRE: ALLEGED ARBITRARY ARREST OR DETENTION, TO THE WORKING GROUP ON ARBITRARY DETENTION', 'KUESIONER: DUGAAN PENANGKAPAN ATAU PENAHANAN SEWENANG-WENANG, KEPADA KELOMPOK KERJA PENAHANAN SEWENANG-WENANG'],
        hrccp: ['COMMUNICATION UNDER THE COMPLAINT PROCEDURE OF THE HUMAN RIGHTS COUNCIL (RESOLUTION 5/1)', 'PENGADUAN MELALUI PROSEDUR PENGADUAN DEWAN HAK ASASI MANUSIA (RESOLUSI 5/1)'],
        reg: ['COMMUNICATION TO THE ' + String(MECH && MECH.name || 'BODY').replace(/ \(.*$/, '').toUpperCase(), 'PENGADUAN KEPADA ' + String(MECH && MECH.name || 'BADAN').replace(/ \(.*$/, '').toUpperCase()]}[KIND];
      D.push(B('stamp', 'Draft prepared with the IMR Legal Clinic tool. Not yet submitted. Check every part before filing.', 'Draf disusun dengan alat Klinik Hukum IMR. Belum diajukan. Periksa setiap bagian sebelum diajukan.'));
      D.push(B('title', title[0], title[1]));
      D.push(B('meta', 'Date: ' + fmtDate(today), 'Tanggal: ' + fmtDateId(today)));
      D.push(B('meta', 'IMR reference: ' + (REF || ''), 'Nomor referensi IMR: ' + (REF || '')));
      var nameV = victim(), anon = $('#f_anon').checked;
      function personBlock(pre, first, last, gender, nat, dob, extra) {
        D.push(B('li', 'First name: ' + or(first) + '; last name: ' + or(last), 'Nama depan: ' + or(first) + '; nama belakang: ' + or(last)));
        D.push(B('li', 'Gender: ' + plain(gender) + '; nationality: ' + or(nat) + '; date of birth: ' + plain(fmtDate(dob)), 'Jenis kelamin: ' + plain({Female: 'Perempuan', Male: 'Laki-laki', Other: 'Lainnya', 'Prefer not to say': 'Tidak ingin menyebutkan'}[gender] || gender) + '; kewarganegaraan: ' + or(nat) + '; tanggal lahir: ' + plain(fmtDateId(dob))));
        (extra || []).forEach(function (x) { D.push(B('li', x[0], x[1])); });
      }
      var authorExtra = [['Organization: ' + (val('f_org') ? own(val('f_org')) : 'none'), 'Organisasi: ' + (val('f_org') ? own(val('f_org')) : 'tidak ada')],
        ['Email: ' + plain(val('f_email')) + '; phone: ' + plain(val('f_phone'), 'not given', 'tidak diisi'), 'Email: ' + plain(val('f_email')) + '; telepon: ' + plain(val('f_phone'), 'not given', 'tidak diisi')],
        ['Address: ' + or(val('f_addr')) + '; country: ' + or(val('f_country')), 'Alamat: ' + or(val('f_addr')) + '; negara: ' + or(val('f_country'))]];
      var victimExtra = [['Present location: ' + or(val('v_loc')), 'Lokasi saat ini: ' + or(val('v_loc'))], ['Relationship to the author: ' + or(val('v_rel')), 'Hubungan dengan pengirim: ' + or(val('v_rel'))]];
      var consentE = {yes: 'The alleged victim has given written consent to this communication (see annexes).', will: 'The written consent of the alleged victim will be attached before submission.', cannot: 'The alleged victim cannot give consent because: '}, consentI = {yes: 'Korban telah memberikan persetujuan tertulis atas pengaduan ini (lihat lampiran).', will: 'Persetujuan tertulis korban akan dilampirkan sebelum pengajuan.', cannot: 'Korban tidak dapat memberikan persetujuan karena: '};
      var cs = val('v_consent') || 'yes', consentLine = [consentE[cs] + (cs === 'cannot' ? or(val('v_why'), 'explain why', 'jelaskan alasannya') : ''), consentI[cs] + (cs === 'cannot' ? or(val('v_why'), 'explain why', 'jelaskan alasannya') : '')];
      var remedyLines = function () {
        var out = [];
        RM.forEach(function (r) { if (r.a || r.q || r.r || r.d) out.push(['On ' + plain(fmtDate(r.d), 'date', 'tanggal') + ', ' + (self() ? 'the author' : 'the alleged victim') + ' applied to ' + or(r.a, 'authority', 'instansi') + ', asking for ' + or(r.q, 'what was asked', 'apa yang diminta') + '. On ' + plain(fmtDate(r.dd), 'date of decision', 'tanggal keputusan') + ', it decided: ' + dot(or(r.r, 'outcome and reasons', 'hasil dan alasannya')), 'Pada ' + plain(fmtDateId(r.d), 'date', 'tanggal') + ', ' + (self() ? 'pengirim' : 'korban') + ' mengajukan ke ' + or(r.a, 'authority', 'instansi') + ', meminta ' + or(r.q, 'what was asked', 'apa yang diminta') + '. Pada ' + plain(fmtDateId(r.dd), 'date of decision', 'tanggal keputusan') + ', diputuskan: ' + dot(or(r.r, 'outcome and reasons', 'hasil dan alasannya'))]); });
        var whys = Array.prototype.map.call(document.querySelectorAll('#r_whys input:checked'), function (x) { return x.value; });
        if (whys.length || val('r_why')) out.push([(out.length ? 'Further remedies are not available or effective: ' : 'Domestic remedies were not exhausted because they are not available or effective in this case: ') + whys.join(' ') + (val('r_why') ? ' ' + own(val('r_why')) : ''), (out.length ? 'Upaya hukum lain tidak tersedia atau tidak efektif: ' : 'Upaya hukum nasional tidak ditempuh karena tidak tersedia atau tidak efektif dalam kasus ini: ') + whys.join(' ') + (val('r_why') ? ' ' + own(val('r_why')) : '')]);
        if (!out.length) out.push([M('List each court or authority approached, with dates, or explain why remedies were not available', 'Sebutkan setiap pengadilan atau instansi yang didatangi, dengan tanggal, atau jelaskan mengapa upaya hukum tidak tersedia'), M('List each court or authority approached, with dates, or explain why remedies were not available', 'Sebutkan setiap pengadilan atau instansi yang didatangi, dengan tanggal, atau jelaskan mengapa upaya hukum tidak tersedia')]);
        return out;
      };
      function factParas() {
        var first = 0;
        ev.forEach(function (e) {
          var k = para('On ' + plain(fmtDate(e.d), 'date', 'tanggal') + (e.p ? ', in ' + own(e.p) : '') + ': ' + dot(or(e.t, 'what happened', 'apa yang terjadi')) + (e.w ? ' Responsible: ' + dot(own(e.w)) : ''), 'Pada ' + plain(fmtDateId(e.d), 'date', 'tanggal') + (e.p ? ', di ' + own(e.p) : '') + ': ' + dot(or(e.t, 'what happened', 'apa yang terjadi')) + (e.w ? ' Pelaku: ' + dot(own(e.w)) : ''));
          if (!first) first = k;
        });
        if (!ev.length) first = para(M('Describe the events in date order', 'Jelaskan peristiwa sesuai urutan tanggal'));
        if (val('facts')) para(own(val('facts')));
        if (core.voice()) para('The author also recorded an account in a voice message, which the Clinic will transcribe and translate.', 'Pengirim juga merekam keterangan dalam pesan suara, yang akan ditranskripsi dan diterjemahkan oleh Klinik.');
        if (val('p_agency') || val('p_employer')) para('Recruitment agency: ' + dot(or(val('p_agency'), 'not named', 'tidak disebutkan')) + ' Employer: ' + dot(or(val('p_employer'), 'not named', 'tidak disebutkan')), 'Agen perekrut: ' + dot(or(val('p_agency'), 'not named', 'tidak disebutkan')) + ' Majikan: ' + dot(or(val('p_employer'), 'not named', 'tidak disebutkan')));
        if (val('p_officials')) para('Officials involved: ' + dot(own(val('p_officials'))), 'Pejabat yang terlibat: ' + dot(own(val('p_officials'))));
        if (val('p_state')) para('The authorities\' knowledge and response: ' + own(val('p_state')), 'Pengetahuan dan tanggapan pihak berwenang: ' + own(val('p_state')));
        return [first, n];
      }
      function claimParas(range) {
        var cites = precCites(), ref = range[0] ? (range[0] === range[1] ? 'paragraph ' + range[0] : 'paragraphs ' + range[0] + ' to ' + range[1]) : 'the facts', refI = range[0] ? (range[0] === range[1] ? 'paragraf ' + range[0] : 'paragraf ' + range[0] + ' sampai ' + range[1]) : 'fakta';
        if (!rs.length) para(M('State which rights were violated and how', 'Sebutkan hak apa yang dilanggar dan bagaimana'));
        rs.forEach(function (r) {
          if (KIND === 'tb' && r.src) para('Article ' + r.src.a.replace(/^articles? /, '') + ' of the ' + c.tr + ' (' + r.src.w + '). The facts set out in ' + ref + ' show that ' + r.src.h + '. The State party has therefore violated ' + vref() + '\'s rights under ' + r.src.a + (r.src.a.indexOf('2(3)') < 0 && COMK === 'ccpr' ? ', read alone and in conjunction with article 2(3)' : '') + '.',
            r.src.a.replace(/^articles? /, 'Pasal ') + ' ' + c.ti + ' (' + r.src.wi + '). Fakta dalam ' + refI + ' menunjukkan bahwa ' + r.src.hi + '. Karena itu negara pihak telah melanggar hak ' + (self() ? 'pengirim' : 'korban') + ' berdasarkan ' + r.src.a.replace(/^articles? /, 'pasal ') + '.');
          else para(r.l + '. ' + 'The facts set out in ' + ref + ' disclose a violation of this provision.', r.li + '. Fakta dalam ' + refI + ' menunjukkan pelanggaran atas ketentuan ini.');
        });
        var ilo = iloRatified();
        if (ilo.length && KIND !== 'wgad') para('These obligations should be read in the light of ' + andList(ilo.map(function (x) { return x[0]; }), 'and') + ', which ' + st + ' has ratified.', 'Kewajiban ini harus dibaca dengan memperhatikan ' + andList(ilo.map(function (x) { return x[1]; }), 'dan') + ', yang telah diratifikasi oleh ' + st + '.');
        if (cites.length) para('See, among others, ' + cites.join('; ') + '.', 'Lihat, antara lain, ' + cites.join('; ') + '.');
        if (val('claims_own')) para(own(val('claims_own')));
      }
      function askParas() {
        var asks = selected('asks', ASKS);
        var t = asks.map(function (x) { return x[3]; });
        if (val('ask_other')) t.push(own(val('ask_other')));
        para((KIND === 'sp' ? 'The source asks the mandate holders to request the authorities to: ' : 'The author asks the ' + (c ? 'Committee' : KIND === 'wgad' ? 'Working Group' : 'body') + ' to find the violations set out above and to request the State to: ') + (t.length ? t.join('; ') : M('remedies sought', 'pemulihan yang diminta')) + '.', (KIND === 'sp' ? 'Pengirim meminta pemegang mandat untuk meminta pihak berwenang agar: ' : 'Pengirim meminta ' + (c ? 'Komite' : KIND === 'wgad' ? 'Kelompok Kerja' : 'badan ini') + ' untuk menyatakan pelanggaran di atas dan meminta negara agar: ') + (t.length ? asks.map(function (x) { return x[2].toLowerCase(); }).concat(val('ask_other') ? [own(val('ask_other'))] : []).join('; ') : M('remedies sought', 'pemulihan yang diminta')) + '.');
      }
      function interim() {
        var on = $('#interim').checked;
        D.push(B('p', (KIND === 'sp' ? 'Urgent appeal requested? ' : 'Interim measures requested? ') + (on ? 'Yes.' : 'No.'), (KIND === 'sp' ? 'Meminta seruan mendesak? ' : 'Meminta tindakan sementara? ') + (on ? 'Ya.' : 'Tidak.')));
        if (on) {
          D.push(B('p', 'The ' + (self() ? 'author' : 'alleged victim') + ' faces a real, personal and imminent risk of irreparable harm. Measures requested: ' + or(val('i_text'), 'what the State should do now, and why it is urgent', 'apa yang harus dilakukan negara sekarang, dan mengapa mendesak'), (self() ? 'Pengirim' : 'Korban') + ' menghadapi risiko nyata, pribadi dan segera atas bahaya yang tidak dapat dipulihkan. Tindakan yang diminta: ' + or(val('i_text'), 'what the State should do now, and why it is urgent', 'apa yang harus dilakukan negara sekarang, dan mengapa mendesak')));
          D.push(B('p', 'Date the harm is expected: ' + plain(fmtDate(val('i_date')), 'date, if known', 'tanggal, jika diketahui'), 'Tanggal bahaya diperkirakan terjadi: ' + plain(fmtDateId(val('i_date')), 'date, if known', 'tanggal, jika diketahui')));
        }
      }
      function annexBlock() { var al = annexList(); if (!al.length) D.push(B('p', M('List the supporting documents', 'Sebutkan dokumen pendukung'))); al.forEach(function (x) { D.push(B('li', x[0], x[1])); }); }
      function otherBlock() {
        var yes = val('o_yes') === 'yes';
        D.push(B('p', 'Has the same matter been submitted under another procedure of international investigation or settlement? ' + (yes ? 'Yes. ' + or(val('o_text'), 'body, date, claims and decision', 'badan, tanggal, tuntutan dan keputusan') : 'No.'), 'Apakah perkara yang sama telah diajukan melalui prosedur penyelidikan atau penyelesaian internasional lain? ' + (yes ? 'Ya. ' + or(val('o_text'), 'body, date, claims and decision', 'badan, tanggal, tuntutan dan keputusan') : 'Tidak.')));
      }
      function signature() {
        D.push(B('h', 'Declaration', 'Pernyataan'));
        D.push(B('p', 'I hereby declare that I am the undersigned and the information submitted is true to the best of my knowledge.', 'Dengan ini saya menyatakan bahwa saya adalah yang bertanda tangan di bawah ini dan informasi yang disampaikan benar sepanjang pengetahuan saya.'));
        D.push(B('p', 'Date: ' + fmtDate(today) + '     Place: ' + or(val('f_place'), 'town and country', 'kota dan negara'), 'Tanggal: ' + fmtDateId(today) + '     Tempat: ' + or(val('f_place'), 'town and country', 'kota dan negara')));
        D.push(B('sig', 'Signature of the complainant' + (self() ? '' : ' and of the alleged victim (if able to sign)') + ': ____________________', 'Tanda tangan pengirim' + (self() ? '' : ' dan korban (jika dapat menandatangani)') + ': ____________________'));
      }

      if (KIND === 'tb') {
        D.push(B('h', '1. General information', '1. Informasi umum'));
        D.push(B('li', 'Submission language: English', 'Bahasa pengajuan: Inggris'));
        D.push(B('li', 'Committee: ' + c.n + ' (' + c.s + ')', 'Komite: ' + c.ni + ' (' + c.s + ')'));
        var p = proc();
        D.push(B('li', 'State party: ' + st + (p && p[COMK] ? ', which recognized the competence of the Committee through ' + c.b + ' (' + p[COMK] + ')' : ''), 'Negara pihak: ' + st + (p && p[COMK] ? ', yang menerima kewenangan Komite pada tahun ' + p[COMK] : '')));
        D.push(B('h', '2. Main correspondent (complainant)', '2. Pengirim utama (pengadu)'));
        D.push(B('li', 'Is the complainant an alleged victim? ' + (self() ? 'Yes' : 'No'), 'Apakah pengadu adalah korban? ' + (self() ? 'Ya' : 'Tidak')));
        personBlock('', val('f_first'), val('f_last'), val('f_gender'), val('f_nat'), val('f_dob'), authorExtra);
        D.push(B('li', 'Request to anonymize this person: ' + (anon ? 'Yes' : 'No'), 'Permintaan agar identitas disamarkan: ' + (anon ? 'Ya' : 'Tidak')));
        if (!self()) {
          D.push(B('h', '3. Alleged victim', '3. Korban'));
          personBlock('', val('v_first'), val('v_last'), val('v_gender'), val('v_nat'), val('v_dob'), victimExtra);
          D.push(B('li', 'Anonymous: ' + (anon ? 'Yes, the victim asks that their identity not be disclosed in the Committee\'s decision' : 'No'), 'Disamarkan: ' + (anon ? 'Ya, korban meminta identitasnya tidak diungkap dalam keputusan Komite' : 'Tidak')));
          D.push(B('li', consentLine[0], consentLine[1]));
          if (val('v_others')) D.push(B('li', 'Other alleged victims: ' + own(val('v_others')) + ' (details in an attached document)', 'Korban lain: ' + own(val('v_others')) + ' (rincian dalam dokumen terlampir)'));
        }
        D.push(B('h', '4. Another international investigation or settlement', '4. Penyelidikan atau penyelesaian internasional lain'));
        otherBlock();
        D.push(B('h', '5. Facts', '5. Fakta'));
        var range = factParas();
        D.push(B('h', '6. Domestic remedies', '6. Upaya hukum nasional'));
        var exh = a.domestic === 'done' || RM.some(function (r) { return r.dd; });
        D.push(B('p', 'Have all domestic remedies been exhausted? ' + (exh ? 'Yes.' : 'No.'), 'Apakah semua upaya hukum nasional telah ditempuh? ' + (exh ? 'Ya.' : 'Tidak.')));
        remedyLines().forEach(function (x) { para(x[0], x[1]); });
        D.push(B('p', 'Date of adoption or notification of the last decision by domestic authorities: ' + plain(fmtDate(lastDecision()), 'date', 'tanggal'), 'Tanggal putusan atau pemberitahuan putusan terakhir oleh otoritas nasional: ' + plain(fmtDateId(lastDecision()), 'date', 'tanggal')));
        D.push(B('h', '7. Claims', '7. Tuntutan'));
        claimParas(range);
        D.push(B('p', 'Remedies sought', 'Pemulihan yang diminta'));
        askParas();
        D.push(B('h', '8. Interim measures', '8. Tindakan sementara'));
        interim();
        D.push(B('h', '9. Additional comments', '9. Komentar tambahan'));
        D.push(B('p', 'This communication was prepared with the help of the IMR International Legal Clinic (theimr.org).', 'Pengaduan ini disusun dengan bantuan Klinik Hukum Internasional IMR (theimr.org).'));
        D.push(B('h', '10. Annexes', '10. Lampiran'));
        annexBlock();
        signature();
      } else if (KIND === 'sp') {
        D.push(B('h', '1. Type of submission', '1. Jenis penyampaian'));
        D.push(B('li', 'Allegation concerning ' + (val('v_others') ? 'a group of individuals' : 'an individual') + ' in ' + st + (a.urgent === 'yes' || $('#interim').checked ? '. Urgent appeal requested.' : '.'), 'Dugaan pelanggaran terhadap ' + (val('v_others') ? 'sekelompok orang' : 'seorang individu') + ' di ' + st + (a.urgent === 'yes' || $('#interim').checked ? '. Meminta seruan mendesak.' : '.')));
        var md = []; issues().forEach(function (i) { if (MAND[i] && md.indexOf(MAND[i]) < 0) md.push(MAND[i]); });
        D.push(B('li', 'Mandates concerned: ' + md.join('; '), 'Mandat terkait: ' + md.join('; ')));
        D.push(B('h', '2. Alleged victim(s)', '2. Korban'));
        if (self()) personBlock('', val('f_first'), val('f_last'), val('f_gender'), val('f_nat'), val('f_dob'), [['Present location: ' + or(val('f_country')), 'Lokasi saat ini: ' + or(val('f_country'))]]);
        else personBlock('', val('v_first'), val('v_last'), val('v_gender'), val('v_nat'), val('v_dob'), victimExtra);
        if (val('v_others')) D.push(B('li', 'Other victims: ' + own(val('v_others')), 'Korban lain: ' + own(val('v_others'))));
        D.push(B('li', 'Migrant worker; ' + (has('women') ? 'woman; ' : '') + (has('child') ? 'child; ' : '') + 'sector: ' + or(val('p_employer') ? '' : '', 'sector of work (for example agriculture, domestic work)', 'sektor kerja (misalnya pertanian, pekerjaan rumah tangga)'), 'Pekerja migran; ' + (has('women') ? 'perempuan; ' : '') + (has('child') ? 'anak; ' : '') + 'sektor: ' + or('', 'sector of work (for example agriculture, domestic work)', 'sektor kerja (misalnya pertanian, pekerjaan rumah tangga)')));
        D.push(B('h', '3. Submitter (confidential)', '3. Pengirim (dirahasiakan)'));
        personBlock('', val('f_first'), val('f_last'), val('f_gender'), val('f_nat'), val('f_dob'), authorExtra);
        D.push(B('li', self() ? 'The submitter is the alleged victim.' : consentLine[0], self() ? 'Pengirim adalah korban.' : consentLine[1]));
        D.push(B('h', '4. Disclosure', '4. Pengungkapan identitas'));
        D.push(B('li', 'Consent to disclose the name of the victim in the communication to the Government: ' + (val('c_gov') === 'no' ? 'No. There are concerns for the safety of the victim.' : 'Yes.'), 'Persetujuan mengungkap nama korban dalam surat kepada pemerintah: ' + (val('c_gov') === 'no' ? 'Tidak. Ada kekhawatiran atas keselamatan korban.' : 'Ya.')));
        D.push(B('li', 'Consent to the name of the victim appearing in a public report to the Human Rights Council: ' + (val('c_pub') === 'yes' ? 'Yes.' : 'No.'), 'Persetujuan nama korban muncul dalam laporan publik kepada Dewan HAM: ' + (val('c_pub') === 'yes' ? 'Ya.' : 'Tidak.')));
        D.push(B('h', '5. Case information', '5. Informasi kasus'));
        var r2 = factParas();
        D.push(B('p', 'Action taken at the national level:', 'Langkah yang diambil di tingkat nasional:'));
        remedyLines().forEach(function (x) { para(x[0], x[1]); });
        D.push(B('h', '6. Alleged perpetrators', '6. Dugaan pelaku'));
        D.push(B('li', 'Recruitment agency: ' + or(val('p_agency'), 'name', 'nama') + '; employer: ' + or(val('p_employer'), 'name', 'nama'), 'Agen perekrut: ' + or(val('p_agency'), 'name', 'nama') + '; majikan: ' + or(val('p_employer'), 'name', 'nama')));
        D.push(B('li', 'State agents involved: ' + or(val('p_officials'), 'none known, or name, rank and office', 'tidak diketahui, atau nama, pangkat dan kantor'), 'Aparat negara yang terlibat: ' + or(val('p_officials'), 'none known, or name, rank and office', 'tidak diketahui, atau nama, pangkat dan kantor')));
        D.push(B('li', 'Where non-State actors are responsible, the State\'s responsibility arises from its failure to prevent, investigate, punish and redress the abuse.', 'Jika pelakunya bukan aparat negara, tanggung jawab negara timbul dari kegagalannya mencegah, menyelidiki, menghukum dan memulihkan pelanggaran tersebut.'));
        D.push(B('h', '7. Human rights concerned and action requested', '7. Hak asasi yang terkait dan tindakan yang diminta'));
        claimParas(r2);
        askParas();
        interim();
        D.push(B('h', '8. Documents', '8. Dokumen'));
        annexBlock();
      } else if (KIND === 'wgad') {
        D.push(B('h', 'I. Identity of the alleged victim of arbitrary detention', 'I. Identitas korban penahanan sewenang-wenang'));
        if (self()) personBlock('', val('f_first'), val('f_last'), val('f_gender'), val('f_nat'), val('f_dob'), [['Address of usual residence: ' + or(val('f_addr')), 'Alamat tempat tinggal: ' + or(val('f_addr'))]]);
        else personBlock('', val('v_first'), val('v_last'), val('v_gender'), val('v_nat'), val('v_dob'), [['Address of usual residence: ' + or(val('v_loc')), 'Alamat tempat tinggal: ' + or(val('v_loc'))]]);
        D.push(B('li', 'Identity document number and issuing authority: ' + M('passport number and issuing State', 'nomor paspor dan negara penerbit'), 'Nomor dokumen identitas dan instansi penerbit: ' + M('passport number and issuing State', 'nomor paspor dan negara penerbit')));
        D.push(B('li', 'Profession and/or activity: migrant worker' + (val('p_employer') ? ', employed by ' + own(val('p_employer')) : ''), 'Pekerjaan dan/atau kegiatan: pekerja migran' + (val('p_employer') ? ', bekerja pada ' + own(val('p_employer')) : '')));
        D.push(B('h', 'II. Details of the arrest or detention', 'II. Rincian penangkapan atau penahanan'));
        var r3 = factParas();
        [['Date of arrest or detention', 'Tanggal penangkapan atau penahanan', fmtDate(val('w_date')), fmtDateId(val('w_date'))], ['Place of arrest or detention', 'Tempat penangkapan atau penahanan', val('w_place')], ['Forces that carried it out', 'Aparat yang melakukannya', val('w_forces')], ['Warrant or decision shown, and the authority that issued it', 'Surat perintah atau keputusan yang ditunjukkan, dan instansi penerbitnya', val('w_warrant')], ['Reason given for the arrest or detention, and when', 'Alasan penangkapan atau penahanan, dan kapan disampaikan', val('w_reason')], ['National law cited as the legal basis', 'Undang-undang nasional yang dijadikan dasar hukum', val('w_law')], ['Duration of detention', 'Lama penahanan', val('w_duration')], ['Authority responsible for the detention', 'Instansi yang bertanggung jawab atas penahanan', val('w_auth')], ['Places of deprivation of liberty and transfers', 'Tempat perampasan kebebasan dan pemindahan', val('w_places')]].forEach(function (x) {
          D.push(B('li', x[0] + ': ' + (x[2] ? (x[3] ? x[2] : own(x[2])) : M('not yet given', 'belum diisi')), x[1] + ': ' + (x[2] ? (x[3] ? x[3] : own(x[2])) : M('not yet given', 'belum diisi'))));
        });
        D.push(B('p', 'Domestic remedies (not required by the Working Group, but relevant):', 'Upaya hukum nasional (tidak diwajibkan oleh Kelompok Kerja, tetapi relevan):'));
        remedyLines().forEach(function (x) { para(x[0], x[1]); });
        D.push(B('h', 'III. Further details concerning the arrest or detention', 'III. Rincian lebih lanjut tentang penangkapan atau penahanan'));
        D.push(B('li', 'Access to a lawyer, family and consular assistance: ' + or(val('w_access')), 'Akses ke pengacara, keluarga dan bantuan konsuler: ' + or(val('w_access'))));
        D.push(B('li', 'Conditions of detention, treatment and health: ' + or(val('w_cond')), 'Kondisi penahanan, perlakuan dan kesehatan: ' + or(val('w_cond'))));
        D.push(B('li', 'Legal proceedings: first appearance before a judge, review and challenges to the detention: ' + or(val('w_court')), 'Proses hukum: pertama kali dihadapkan ke hakim, peninjauan dan upaya menggugat penahanan: ' + or(val('w_court'))));
        D.push(B('h', 'IV. How does this amount to arbitrary detention?', 'IV. Mengapa ini merupakan penahanan sewenang-wenang?'));
        var cats = WCAT.filter(function (x) { return S.wcats[x[0]]; });
        if (!cats.length) para(M('Choose the categories that apply and explain', 'Pilih kategori yang berlaku dan jelaskan'));
        cats.forEach(function (x) { para('Category ' + x[0] + ': ' + x[3] + '. ' + M('Explain with reference to the facts above', 'Jelaskan dengan merujuk pada fakta di atas'), x[2] + '. ' + M('Explain with reference to the facts above', 'Jelaskan dengan merujuk pada fakta di atas')); });
        if (has('return') || has('refugee') || has('detention')) para('Under the Working Group\'s Revised Deliberation No. 5 on deprivation of liberty of migrants, immigration detention must be exceptional, necessary and proportionate, decided individually and subject to judicial review, and children should never be detained for immigration reasons.', 'Berdasarkan Revised Deliberation No. 5 Kelompok Kerja tentang perampasan kebebasan migran, penahanan keimigrasian harus bersifat pengecualian, perlu dan proporsional, diputuskan secara individual dan dapat diuji pengadilan, dan anak tidak boleh ditahan karena alasan keimigrasian.');
        if (val('claims_own')) para(own(val('claims_own')));
        askParas();
        interim();
        D.push(B('h', 'V. Consent of the alleged victim', 'V. Persetujuan korban'));
        D.push(B('p', self() ? 'The alleged victim is the person submitting this questionnaire.' : 'Do you have the consent of the alleged victim? ' + (cs === 'yes' ? 'Yes; the consent form is attached.' : cs === 'will' ? 'It will be attached.' : 'No. ' + consentLine[0]), self() ? 'Korban adalah orang yang mengirim kuesioner ini.' : 'Apakah anda memiliki persetujuan korban? ' + (cs === 'yes' ? 'Ya; formulir persetujuan terlampir.' : cs === 'will' ? 'Akan dilampirkan.' : 'Tidak. ' + consentLine[1])));
        D.push(B('h', 'VI. Details of the person(s) submitting', 'VI. Rincian pengirim'));
        personBlock('', val('f_first'), val('f_last'), val('f_gender'), val('f_nat'), val('f_dob'), authorExtra);
        D.push(B('h', 'Annexes', 'Lampiran'));
        annexBlock();
        D.push(B('p', 'Date: ' + fmtDate(today), 'Tanggal: ' + fmtDateId(today)));
        D.push(B('sig', 'Signature: ____________________', 'Tanda tangan: ____________________'));
      } else {
        D.push(B('meta', 'To: ' + (MECH ? MECH.name : ''), 'Kepada: ' + (MECH ? MECH.name : '')));
        D.push(B('h', 'I. Author', 'I. Pengirim'));
        personBlock('', val('f_first'), val('f_last'), val('f_gender'), val('f_nat'), val('f_dob'), authorExtra);
        D.push(B('li', 'Confidentiality requested: ' + (anon ? 'Yes' : 'No'), 'Meminta kerahasiaan: ' + (anon ? 'Ya' : 'Tidak')));
        D.push(B('h', 'II. Alleged victim', 'II. Korban'));
        if (self()) D.push(B('p', 'The author is the alleged victim.', 'Pengirim adalah korban.'));
        else { personBlock('', val('v_first'), val('v_last'), val('v_gender'), val('v_nat'), val('v_dob'), victimExtra); D.push(B('li', consentLine[0], consentLine[1])); }
        D.push(B('h', 'III. State concerned', 'III. Negara yang bersangkutan'));
        D.push(B('p', st));
        D.push(B('h', 'IV. Facts', 'IV. Fakta'));
        var r4 = factParas();
        D.push(B('h', 'V. Rights violated', 'V. Hak yang dilanggar'));
        claimParas(r4);
        D.push(B('h', 'VI. Domestic remedies', 'VI. Upaya hukum nasional'));
        remedyLines().forEach(function (x) { para(x[0], x[1]); });
        D.push(B('h', 'VII. Other international procedures', 'VII. Prosedur internasional lain'));
        otherBlock();
        D.push(B('h', 'VIII. Remedies sought', 'VIII. Pemulihan yang diminta'));
        askParas();
        interim();
        D.push(B('h', 'IX. Annexes', 'IX. Lampiran'));
        annexBlock();
        signature();
      }
      return D;
    }
    // Supporting pages: how to submit, authorization letter, IMR research notes
    function extras() {
      var D = [], c = KIND === 'tb' ? COM[COMK] : null, st = stateName();
      D.push(B('page', ''));
      D.push(B('title', 'HOW TO SUBMIT, AND WHAT IS STILL TO DO', 'CARA MENGAJUKAN, DAN YANG MASIH HARUS DILAKUKAN'));
      var how = {tb: [['Submit through the Treaty Body Online Submission Portal: complaints.ohchr.org.', 'Ajukan melalui Treaty Body Online Submission Portal: complaints.ohchr.org.'], ['Only if the portal cannot be used: email the form to ohchr-petitions@un.org, with a signed scan or photo AND an unsigned Word version, and explain why the portal could not be used.', 'Hanya jika portal tidak bisa digunakan: kirim formulir ke ohchr-petitions@un.org, dengan pindaian atau foto yang ditandatangani DAN versi Word tanpa tanda tangan, dan jelaskan mengapa portal tidak bisa digunakan.'], ['Character limits of the official form: facts 21,600; domestic remedies 3,000; claims 8,000; interim measures 2,800; other procedures 900; additional comments 900; annexes list 3,000.', 'Batas karakter formulir resmi: fakta 21.600; upaya hukum nasional 3.000; tuntutan 8.000; tindakan sementara 2.800; prosedur lain 900; komentar tambahan 900; daftar lampiran 3.000.'], ['Copies of every national decision, with a full translation into English if needed, must be attached, or the Secretariat will not process the complaint.', 'Salinan setiap putusan nasional, dengan terjemahan lengkap ke bahasa Inggris jika perlu, harus dilampirkan; jika tidak, Sekretariat tidak akan memproses pengaduan.']],
        sp: [['Submit online at spsubmission.ohchr.org (in English, French or Spanish). The online form follows the same sections as this draft: type, victims, submitter, disclosure, case information, perpetrators.', 'Ajukan secara daring di spsubmission.ohchr.org (dalam bahasa Inggris, Prancis atau Spanyol). Formulir daring mengikuti bagian yang sama dengan draf ini: jenis, korban, pengirim, pengungkapan, informasi kasus, pelaku.'], ['The online submission must be finished within 24 hours of starting it, so prepare the text first.', 'Pengajuan daring harus diselesaikan dalam 24 jam sejak dimulai, jadi siapkan teksnya terlebih dahulu.']],
        wgad: [['Email the questionnaire and the signed consent form to hrc-wg-ad@un.org (or post it to OHCHR, United Nations Office at Geneva, 8-14 Avenue de la Paix, 1211 Geneva 10, Switzerland). Urgent appeals can also be requested at spsubmission.ohchr.org.', 'Kirim kuesioner dan formulir persetujuan yang ditandatangani ke hrc-wg-ad@un.org (atau melalui pos ke OHCHR, United Nations Office at Geneva, 8-14 Avenue de la Paix, 1211 Geneva 10, Swiss). Seruan mendesak juga bisa diminta di spsubmission.ohchr.org.'], ['At most 20 pages including annexes; the consent form does not count.', 'Paling banyak 20 halaman termasuk lampiran; formulir persetujuan tidak dihitung.']],
        hrccp: [['Submit with the online form at complaints.ohchr.org, or by post to the Complaint Procedure Unit, Human Rights Council Branch, OHCHR, Palais Wilson, United Nations Office at Geneva, CH-1211 Geneva 10, Switzerland. Email is no longer accepted.', 'Ajukan dengan formulir daring di complaints.ohchr.org, atau melalui pos ke Complaint Procedure Unit, Human Rights Council Branch, OHCHR, Palais Wilson, United Nations Office at Geneva, CH-1211 Geneva 10, Swiss. Email tidak lagi diterima.']],
        reg: [['Check the official page of the body for its form and address' + (MECH && MECH.link ? ': ' + MECH.link : '') + '. ' + (MECH && /european court/i.test(MECH.name) ? 'The European Court accepts only its official application form, which must be complete.' : ''), 'Periksa halaman resmi badan tersebut untuk formulir dan alamatnya' + (MECH && MECH.link ? ': ' + MECH.link : '') + '. ' + (MECH && /european court/i.test(MECH.name) ? 'Pengadilan HAM Eropa hanya menerima formulir permohonan resminya, yang harus diisi lengkap.' : '')]]}[KIND] || [];
      how.forEach(function (x) { D.push(B('li', x[0], x[1])); });
      todo().forEach(function (x) { D.push(B('li', 'To do: ' + x[0], 'Harus dilakukan: ' + x[1])); });
      if (!self() || KIND === 'wgad') {
        D.push(B('page', ''));
        if (KIND === 'wgad' || KIND === 'sp') {
          D.push(B('title', KIND === 'wgad' ? 'WORKING GROUP ON ARBITRARY DETENTION: CONSENT FORM' : 'CONSENT TO SUBMIT INFORMATION TO THE SPECIAL PROCEDURES', KIND === 'wgad' ? 'KELOMPOK KERJA PENAHANAN SEWENANG-WENANG: FORMULIR PERSETUJUAN' : 'PERSETUJUAN PENYAMPAIAN INFORMASI KEPADA PROSEDUR KHUSUS'));
          D.push(B('p', 'By signing below, I, ' + (self() ? or(author()) : or(victim(), 'name of the person affected', 'nama orang yang terdampak')) + ', do hereby consent to (or have obtained the consent for):', 'Dengan menandatangani di bawah ini, saya, ' + (self() ? or(author()) : or(victim(), 'name of the person affected', 'nama orang yang terdampak')) + ', dengan ini menyetujui (atau telah memperoleh persetujuan untuk):'));
          D.push(B('li', '(a) the name of ' + or(victim(), 'the alleged victim', 'korban') + ' being mentioned in a letter to the Government: ' + (val('c_gov') === 'no' ? 'NO' : 'YES'), '(a) nama ' + or(victim(), 'the alleged victim', 'korban') + ' disebutkan dalam surat kepada pemerintah: ' + (val('c_gov') === 'no' ? 'TIDAK' : 'YA')));
          D.push(B('li', '(b) the name of ' + or(victim(), 'the alleged victim', 'korban') + ' being published in an official public document and named in a public report to the Human Rights Council: ' + (val('c_pub') === 'yes' ? 'YES' : 'NO'), '(b) nama ' + or(victim(), 'the alleged victim', 'korban') + ' dimuat dalam dokumen resmi publik dan laporan publik kepada Dewan HAM: ' + (val('c_pub') === 'yes' ? 'YA' : 'TIDAK')));
          D.push(B('p', 'Date: ____________     Signature: ____________________', 'Tanggal: ____________     Tanda tangan: ____________________'));
        } else {
          D.push(B('title', 'AUTHORIZATION', 'SURAT KUASA'));
          D.push(B('p', 'I, ' + or(victim(), 'name of the person affected', 'nama orang yang terdampak') + ', born on ' + plain(fmtDate(val('v_dob')), 'date of birth', 'tanggal lahir') + ', nationality: ' + or(val('v_nat'), 'nationality', 'kewarganegaraan') + ', authorize ' + or(author()) + (val('f_org') ? ' (' + own(val('f_org')) + ')' : '') + ' to submit on my behalf a communication to the ' + (c ? c.n : (MECH ? MECH.name : 'body concerned')) + ' concerning violations of my rights by ' + (st || 'the State concerned') + ', and to act for me in all matters relating to it.', 'Saya, ' + or(victim(), 'name of the person affected', 'nama orang yang terdampak') + ', lahir pada ' + plain(fmtDateId(val('v_dob')), 'date of birth', 'tanggal lahir') + ', kewarganegaraan ' + or(val('v_nat'), 'nationality', 'kewarganegaraan') + ', memberi kuasa kepada ' + or(author()) + (val('f_org') ? ' (' + own(val('f_org')) + ')' : '') + ' untuk mengajukan atas nama saya pengaduan kepada ' + (c ? c.ni : (MECH ? MECH.name : 'badan terkait')) + ' tentang pelanggaran hak saya oleh ' + (st || 'negara yang bersangkutan') + ', dan untuk mewakili saya dalam segala hal yang berkaitan dengannya.'));
          D.push(B('p', 'Place and date: ____________________     Signature: ____________________', 'Tempat dan tanggal: ____________________     Tanda tangan: ____________________'));
        }
      }
      // Research notes
      D.push(B('page', ''));
      D.push(B('title', 'RESEARCH NOTES FROM THE IMR DATABASES', 'CATATAN RISET DARI BASIS DATA IMR'));
      D.push(B('small', 'For the person preparing the communication. Not part of the submission. From theimr.org; check every source before relying on it.', 'Untuk orang yang menyusun pengaduan. Bukan bagian dari pengajuan. Dari theimr.org; periksa setiap sumber sebelum mengandalkannya.'));
      D.push(B('h', 'The State\'s commitments', 'Komitmen negara'));
      ratLines().forEach(function (x) { D.push(B('li', x[0], x[1])); });
      var laws = lawsList();
      if (laws.length) { D.push(B('h', 'National laws that may apply', 'Undang-undang nasional yang mungkin berlaku')); laws.forEach(function (l) { D.push(B('li', l.t + (l.y ? ' (' + l.y + (l.am ? ', amended ' + l.am : '') + ')' : '') + (l.tp ? ': ' + l.tp : '') + (l.u ? ' ' + l.u : ''), l.t + (l.y ? ' (' + l.y + (l.am ? ', diubah ' + l.am : '') + ')' : '') + (l.s2 ? ': ' + l.s2 : l.tp ? ': ' + l.tp : '') + (l.u ? ' ' + l.u : ''))); }); }
      var dl = decList();
      if (dl.length) { D.push(B('h', 'Decisions of courts in ' + st, 'Putusan pengadilan di ' + st)); dl.forEach(function (d) { D.push(B('li', d.n + ', ' + d.ct + ', ' + (d.d || '').slice(0, 4) + '. ' + (d.pe || '') + ' theimr.org/court-decisions/d/' + d.id + '/', d.n + ', ' + d.ct + ', ' + (d.d || '').slice(0, 4) + '. ' + (d.pi || d.pe || '') + ' theimr.org/court-decisions/d/' + d.id + '/')); }); }
      var pl = precList();
      if (pl.length) { D.push(B('h', 'Similar decisions of international bodies', 'Putusan serupa dari badan internasional')); pl.forEach(function (r) { var p = r.p; D.push(B('li', p[1] + ' (' + p[2] + (p[5] ? ', ' + p[5] : '') + ', ' + p[4] + '). ' + (p[8] || p[9]) + (p[11] ? ' ' + p[11] : ''), p[1] + ' (' + p[2] + (p[5] ? ', ' + p[5] : '') + ', ' + p[4] + '). ' + (p[10] || p[8] || p[9]) + (p[11] ? ' ' + p[11] : ''))); }); }
      var ws = wantStd().map(stdLabel).filter(Boolean);
      if (ws.length) { D.push(B('h', 'International standards that address the issue', 'Standar internasional yang mengatur masalah ini')); ws.forEach(function (s) { D.push(B('li', s[1] + (s[3] ? ' ' + s[3] : ''), s[2] + (s[3] ? ' ' + s[3] : ''))); }); D.push(B('small', 'The Global Compact for Migration (GCM) is not a treaty. It can support an argument but cannot be the basis of a claim.', 'Global Compact for Migration (GCM) bukan perjanjian internasional. GCM dapat mendukung argumen tetapi tidak dapat menjadi dasar tuntutan.')); }
      return D;
    }

    // ---------- completeness ----------
    function req() {
      var r = [];
      function q(ok, step, en, id) { r.push({ok: !!ok, s: step, t: H(en, id), e: en, i: id}); }
      q(MECH, 1, 'Choose a body', 'Pilih badan');
      if (KIND === 'tb') { var p = proc(); q(COMK && (!p || p[COMK]), 1, 'Choose a committee the State has accepted', 'Pilih komite yang diterima negara'); }
      q(val('f_first') && val('f_last'), 2, 'Your full name', 'Nama lengkap anda');
      q(val('f_email') || val('f_phone'), 2, 'Email or phone', 'Email atau telepon');
      q(val('f_addr'), 2, 'Address for letters', 'Alamat surat');
      q(val('f_nat'), 2, 'Your nationality', 'Kewarganegaraan anda');
      if (KIND === 'tb') { q(val('f_dob'), 2, 'Your date of birth', 'Tanggal lahir anda'); q(val('f_gender'), 2, 'Your gender', 'Jenis kelamin anda'); }
      if (!self()) { q(val('v_first') && val('v_last'), 3, 'Name of the person affected', 'Nama orang yang terdampak'); q(val('v_nat'), 3, 'Their nationality', 'Kewarganegaraan mereka'); q(val('v_consent') !== 'cannot' || val('v_why'), 3, 'Why they cannot sign', 'Alasan mereka tidak bisa menandatangani'); }
      var ev = facts();
      q(ev.length || val('facts') || core.voice(), 4, 'What happened', 'Apa yang terjadi');
      q(ev.length && ev.every(function (e) { return e.d; }), 4, 'A date for each event', 'Tanggal untuk setiap peristiwa');
      q(ev.length && ev.every(function (e) { return e.p; }), 4, 'A place for each event', 'Tempat untuk setiap peristiwa');
      q(val('p_state') || val('p_officials'), 4, 'What the authorities did or failed to do', 'Apa yang dilakukan atau tidak dilakukan pihak berwenang');
      if (KIND === 'wgad') { q(val('w_date') && val('w_place'), 4, 'Date and place of arrest', 'Tanggal dan tempat penangkapan'); q(val('w_auth'), 4, 'Authority holding the person', 'Instansi yang menahan'); q(val('w_law') || val('w_reason'), 4, 'Reason or law given for the detention', 'Alasan atau dasar hukum penahanan'); }
      if (KIND !== 'sp' && KIND !== 'wgad') q(RM.some(function (x) { return x.a; }) || val('r_why') || document.querySelector('#r_whys input:checked'), 5, 'National steps taken, or why none', 'Langkah nasional yang ditempuh, atau alasannya');
      if (KIND === 'tb' && COM[COMK] && COM[COMK].lim) q(lastDecision() || !RM.length, 5, 'Date of the last decision', 'Tanggal putusan terakhir');
      q(val('o_yes') === 'no' || val('o_text'), 5, 'Other international bodies', 'Badan internasional lain');
      if (KIND === 'wgad') q(WCAT.some(function (x) { return S.wcats[x[0]]; }), 6, 'Why the detention is arbitrary', 'Mengapa penahanan sewenang-wenang');
      else q(rightsList().some(function (x) { return S.rights[x.k]; }), 6, 'Rights violated', 'Hak yang dilanggar');
      q(ASKS.some(function (x) { return S.asks[x[0]]; }) || val('ask_other'), 7, 'What you ask for', 'Apa yang anda minta');
      if ($('#interim').checked) q(val('i_text'), 7, 'Why the measures are urgent', 'Mengapa tindakan mendesak');
      q(annexList().length, 8, 'List of documents', 'Daftar dokumen');
      q(val('f_place'), 9, 'Place where you sign', 'Tempat anda menandatangani');
      return r;
    }
    function todo() {
      var out = [];
      req().filter(function (x) { return !x.ok; }).forEach(function (x) { out.push([x.e, x.i]); });
      if (L() !== 'en' || /[^\x00-\x7F]/.test(EV.map(function (e) { return e.t; }).join(''))) out.push(['Translate your own words (marked) into English.', 'Terjemahkan kata-kata anda sendiri (yang ditandai) ke bahasa Inggris.']);
      out.push(['Have a lawyer check the draft; the IMR Clinic can help (secretariat@theimr.org).', 'Minta pengacara memeriksa draf; Klinik IMR dapat membantu (secretariat@theimr.org).']);
      out.push(['Sign and date it, and collect copies of the annexes.', 'Tandatangani dan beri tanggal, lalu kumpulkan salinan lampiran.']);
      return out;
    }
    function meter() {
      var r = req(), ok = r.filter(function (x) { return x.ok; }).length, pct = Math.round(ok / r.length * 100);
      $('#dmfill').style.width = pct + '%';
      $('#dmtext').textContent = H('Draft ' + pct + '% complete', 'Draf ' + pct + '% lengkap');
      var miss = r.filter(function (x) { return !x.ok; });
      $('#dmissing').innerHTML = miss.length ? '<p class="sub" style="margin-top:0">' + H('Still missing', 'Masih kurang') + '</p><ul>' + miss.map(function (x) { return '<li><button type="button" class="linkbtn" data-goto="' + x.s + '">' + esc(x.t) + '</button> <span class="small">(' + H('step', 'langkah') + ' ' + x.s + ')</span></li>'; }).join('') + '</ul>' : '<p class="okline">' + H('All the main parts are filled in.', 'Semua bagian utama sudah diisi.') + '</p>';
      return pct;
    }

    // ---------- rendering ----------
    function fill(s, idMode) {
      return esc(s).replace(/⟦([^|⟧]*)\|?([^⟧]*)⟧/g, function (m, e, i) { return '<span class="empty">' + esc(idMode ? (i || e) : e) + '</span>'; }).replace(new RegExp(OWN + '([^' + OWN + ']*)' + OWN, 'g'), function (m, x) { return '<span class="own">' + x + '</span>'; });
    }
    function html(blocks, idMode) {
      return blocks.map(function (b) {
        var t = idMode ? b.i : b.e;
        if (b.k === 'page') return '<hr class="pb">';
        if (b.k === 'title') return '<h4 class="dtitle">' + fill(t, idMode) + '</h4>';
        if (b.k === 'stamp') return '<span class="stamp">' + fill(t, idMode) + '</span>';
        if (b.k === 'meta') return '<p class="meta">' + fill(t, idMode) + '</p>';
        if (b.k === 'h') return '<h5>' + fill(t, idMode) + '</h5>';
        if (b.k === 'li') return '<p class="li">' + fill(t, idMode) + '</p>';
        if (b.k === 'sig') return '<p class="sig">' + fill(t, idMode) + '</p>';
        if (b.k === 'small') return '<p class="small">' + fill(t, idMode) + '</p>';
        return '<p>' + fill(t, idMode) + '</p>';
      }).join('');
    }
    function text(blocks) {
      return blocks.map(function (b) {
        var t = b.e.replace(/⟦([^|⟧]*)\|?[^⟧]*⟧/g, '[$1]').split(OWN).join('');
        return b.k === 'page' ? '\n------------------------------------------------------------\n' : b.k === 'h' || b.k === 'title' ? '\n' + t.toUpperCase() : b.k === 'li' ? '- ' + t : t;
      }).join('\n');
    }
    function lenCheck(blocks) {
      if (KIND !== 'tb') return '';
      var sec = {}, cur = '';
      blocks.forEach(function (b) { if (b.k === 'h') cur = b.e; else if (cur) sec[cur] = (sec[cur] || 0) + b.e.split(OWN).join('').length; });
      var map = {'5. Facts': LIMIT.facts, '6. Domestic remedies': LIMIT.remedies, '7. Claims': LIMIT.claims, '8. Interim measures': LIMIT.interim, '4. Another international investigation or settlement': LIMIT.other, '10. Annexes': LIMIT.annexes};
      var over = Object.keys(map).filter(function (k) { return sec[k] > map[k]; });
      return over.length ? '<p class="warnline">' + H('Too long for the official form: ', 'Terlalu panjang untuk formulir resmi: ') + over.map(function (k) { return esc(k) + ' (' + sec[k] + ' / ' + map[k] + ')'; }).join('; ') + '</p>' : '';
    }
    var LASTDOC = null;
    function paint() {
      if ($('#draftstage').hidden || !MECH) return;
      var D = build(), X = extras(), all = D.concat(X), idv = ID() && core.dv() === 'own';
      LASTDOC = all;
      $('#dtabs').hidden = !ID();
      $('#paper').innerHTML = html(idv ? all : all, idv);
      $('#paperfull').innerHTML = lenCheck(D) + '<div class="paper">' + html(all, false) + '</div>' + (ID() ? '<div class="paper" style="margin-top:18px">' + html(all, true) + '</div>' : '');
      $('#previewtarget').textContent = KIND === 'tb' && COM[COMK] ? COM[COMK].s : (MECH.name || '').replace(/:.*$/, '').replace(/ \(.*$/, '');
      var t = text(all) + (ID() ? '\n\n==================== Bahasa Indonesia ====================\n\n' + all.map(function (b) { return b.i.replace(/⟦[^|⟧]*\|?([^⟧]*)⟧/g, '[$1]').split(OWN).join(''); }).join('\n') : '');
      $('#draftfield').value = t; $('#draftlang').value = L();
      $('#rightsfield').value = rightsList().filter(function (r) { return S.rights[r.k]; }).map(function (r) { return r.l; }).join('; ');
      $('#authorname').value = author(); $('#contactfield').value = [val('f_email'), val('f_phone')].filter(Boolean).join(' / ');
      meter();
    }
    function refresh() { if ($('#draftstage').hidden) return; drawChecks(); drawLists(); paint(); }

    // ---------- step navigation ----------
    function drawD() {
      document.querySelectorAll('.dpart').forEach(function (f) { f.hidden = +f.dataset.d !== dpos; });
      document.querySelectorAll('#dsteps li').forEach(function (li, i) { li.classList.toggle('on', i < dpos); });
      $('#dstepno').textContent = 'Step ' + dpos + ' of ' + DN;
      document.querySelectorAll('.dpart').forEach(function (f) { if (core.CAN_SPEAK && !f.querySelector('.listen')) { var lg = f.querySelector('legend'); var w = document.createElement('div'); w.className = 'qhead'; w.style.marginBottom = '4px'; lg.parentNode.insertBefore(w, lg); w.appendChild(lg); w.insertAdjacentHTML('beforeend', core.listenBtn('d')); } });
      $('#dback').textContent = dpos === 1 ? '← Back to results' : 'Back';
      var last = dpos === DN; $('#dnext').hidden = last; $('#dsend').hidden = !last; $('#dldraft').hidden = !last; $('#printdraft').hidden = !last; $('#erase').hidden = !last;
      $('#selfnote').hidden = !self(); $('#victimpart').hidden = self();
      refresh();
    }
    function go(n) { dpos = Math.max(1, Math.min(DN, n)); drawD(); $('.formcard').scrollIntoView({block: 'start'}); var lg = document.querySelector('.dpart:not([hidden]) legend'); if (lg) { lg.tabIndex = -1; lg.focus({preventScroll: true}); } }

    // ---------- events ----------
    var form = $('#intake');
    var pt; form.addEventListener('input', function (e) {
      var t = e.target, row = t.closest && t.closest('.drow');
      if (t.dataset.ev && row) EV[+row.dataset.i][t.dataset.ev] = t.value;
      if (t.dataset.rm && row) RM[+row.dataset.i][t.dataset.rm] = t.value;
      clearTimeout(pt); pt = setTimeout(function () { drawChecks(); paint(); }, 150);
    });
    form.addEventListener('change', function (e) {
      var t = e.target;
      if (t.name === 'target_pick') { pickTarget(+t.value); return; }
      if (t.name === 'com_pick') { COMK = t.value; S.rights = {}; S.precs = {}; refresh(); return; }
      if (t.dataset.g) { S[t.dataset.g][t.value] = t.checked; paint(); return; }
      if (t.id === 'isvictim') { $('#victimpart').hidden = self(); $('#selfnote').hidden = !self(); S.annexes.auth = !self(); drawLists(); }
      if (t.id === 'v_consent') $('#v_whyrow').hidden = t.value !== 'cannot';
      if (t.id === 'o_yes') $('#o_row').hidden = t.value !== 'yes';
      if (t.id === 'interim') $('#interimbox').hidden = !t.checked;
      drawChecks(); paint();
    });
    form.addEventListener('click', function (e) {
      var t = e.target.closest('button'); if (!t) return;
      if (t.id === 'addevent') { EV.push({}); drawRows(); var r = $('#events').lastElementChild; if (r) r.querySelector('input').focus(); paint(); }
      else if (t.id === 'addremedy') { RM.push({}); drawRows(); S.annexes.decisions = true; drawLists(); paint(); }
      else if (t.dataset.delev) { EV.splice(+t.dataset.delev, 1); drawRows(); paint(); }
      else if (t.dataset.delrm) { RM.splice(+t.dataset.delrm, 1); drawRows(); paint(); }
      else if (t.dataset.goto) { go(+t.dataset.goto); }
    });
    $('#dnext').addEventListener('click', function () { if (dpos === 2 && !val('f_first')) { $('#f_first').reportValidity(); $('#f_first').focus(); return; } go(dpos + 1); });
    $('#dback').addEventListener('click', function () { if (dpos === 1) { core.setStage(2); $('#rail').scrollIntoView(); return; } go(dpos - 1); });
    $('#erase').addEventListener('click', function () { form.reset(); EV = [{}]; RM = []; S = {rights: {}, precs: {}, asks: {}, annexes: {}, wcats: {}}; core.clearVoice(); try { sessionStorage.clear(); } catch (x) {} location.href = location.pathname; });
    $('#dldraft').addEventListener('click', function () {
      paint();
      var css = 'body{font-family:"Times New Roman",serif;font-size:12pt;line-height:1.45}h4{font-size:13pt;text-align:center;margin:14pt 0 10pt}h5{font-size:11pt;text-transform:uppercase;letter-spacing:.5pt;border-bottom:1px solid #7A9488;margin:16pt 0 6pt}.stamp{color:#900;font-weight:bold;font-size:10pt}.meta{margin:0}.li{margin:2pt 0 2pt 18pt}.empty{color:#666;font-style:italic;background:#FFF3C4}.own{background:#E8F0FF}.small{font-size:10pt;color:#444}hr.pb{page-break-before:always;border:0}.sig{margin-top:24pt}';
      var body = html(LASTDOC, false) + (ID() ? '<hr class="pb">' + html(LASTDOC, true) : '');
      var doc = '<html><head><meta charset="utf-8"><title>' + esc(REF) + '</title><style>' + css + '</style></head><body>' + body + '</body></html>';
      var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['﻿', doc], {type: 'application/msword'})); a.download = (REF || 'imr-draft') + '-' + (KIND === 'tb' && COM[COMK] ? COM[COMK].s.toLowerCase() : KIND) + '-communication.doc'; document.body.appendChild(a); a.click(); a.remove();
    });
    $('#printdraft').addEventListener('click', function () { paint(); window.print(); });

    // ---------- public ----------
    function newRef() { var d = new Date(), c = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', s = ''; for (var i = 0; i < 5; i++) s += c[Math.floor(Math.random() * c.length)]; return 'IMR-' + d.toISOString().slice(0, 10).replace(/-/g, '') + '-' + s; }
    var hidden = document.createElement('input'); hidden.type = 'hidden'; hidden.id = 'statefield'; form.appendChild(hidden);
    return {
      setup: function () {
        drawTargets(); hidden.value = stateGuess() || '';
        $('#isvictim').value = A().who === 'self' ? 'yes' : 'no';
        $('#interim').checked = A().urgent === 'yes'; $('#interimbox').hidden = !$('#interim').checked;
        $('#o_yes').value = A().elsewhere === 'pending' || A().elsewhere === 'decided' ? 'yes' : 'no'; $('#o_row').hidden = $('#o_yes').value !== 'yes';
        if (A().where && A().where !== 'id' && !val('f_country')) {}
        S = {rights: {}, precs: {}, asks: {}, annexes: {}, wcats: {}}; COMK = '';
        drawRows();
        var last = core.LAST(), first = -1;
        last.forEach(function (m, i) { if (first < 0 && kindOf(m.name) === 'tb' && (m.status === 'possible' || m.status === 'likely')) first = i; });
        last.forEach(function (m, i) { if (first < 0 && m.name.indexOf('Komnas') < 0 && m.name.indexOf('UNHCR') < 0 && m.name.indexOf('Periodic') < 0 && m.name.indexOf('UPR') < 0) first = i; });
        CC = null; loadData();
        pickTarget(first < 0 ? 0 : first);
      },
      open: function (i) {
        if (!REF) { REF = newRef(); $('#reference').value = REF; $('#refshow').textContent = REF; }
        core.setStage(3); if (i != null) pickTarget(i); else if (!MECH) pickTarget(0);
        dpos = 1; drawRows(); drawD(); $('#rail').scrollIntoView();
        // Keyboard and screen-reader users start at the first question of the draft, not at the top of the page
        var lg = document.querySelector('.dpart:not([hidden]) legend'); if (lg) { lg.tabIndex = -1; lg.focus({preventScroll: true}); }
      },
      paint: function () { if (!$('#draftstage').hidden) { drawRows(); refresh(); } },
      ref: function () { return REF; },
      text: function () { paint(); return $('#draftfield').value; }
    };
  };
})();
