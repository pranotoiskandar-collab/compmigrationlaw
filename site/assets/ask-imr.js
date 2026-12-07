/* Ask IMR (Tanya IMR): a question box on the Legal Clinic page.
   It does not use an AI model and sends nothing to any outside service. It reads the visitor's
   question in the browser, picks out a country and a topic, and shows the matching records from
   the IMR databases with their sources (index built by build/growth-pages/build_ask_index.py).
   Only the country code and topic are counted in GoatCounter, never the question itself.
   Everything shown is legal information from the databases, not legal advice. */
(function () {
  var box = document.getElementById('ask-imr');
  if (!box) return;
  var BASE = '/legal-clinic/ask/';
  var INDEX = null, CACHE = {}, LAST = null, INTL = null;

  var T = {
    en: {
      eyebrow: 'Ask IMR', title: 'Ask a question about your rights',
      sub: 'Write in your own words, for example the country where you work and what happened. The answer comes from the IMR databases, with links to the sources.',
      ph: 'Example: my salary has not been paid in Malaysia', ask: 'Ask', tryq: 'Try:',
      examples: ['What are my rights in Malaysia?', 'My wages are not paid in Hong Kong', 'My employer keeps my passport in Saudi Arabia', 'Can I change employer in Taiwan?', 'Agency fees for work in South Korea'],
      note: 'This is general legal information from our databases, not legal advice. Laws change: check the official source. For your own case, contact free legal help below or prepare a rights communication.',
      which: 'Which country do you mean? Tap one:', more: 'More countries', understood: 'Your question is about', anyTopic: 'all topics',
      changeTopic: 'Narrow it down:', loading: 'Looking in the databases…', failed: 'The databases could not be loaded. Check your connection and try again.',
      rules: 'What the law says', laws: 'Laws and regulations', decisions: 'Court decisions', help: 'Free legal help', next: 'What you can do next',
      showAll: 'Show all', details: 'Details (in English)', source: 'Source', official: 'Official text', page: 'See the database page',
      checked: 'Checked against the official text', notChecked: 'Not yet checked against the official text',
      won: 'The worker won', lost: 'The worker lost', advisory: 'Advisory opinion', unknown: 'Outcome not yet coded',
      unverified: 'Summary not yet verified', readDecision: 'Read the decision summary',
      none: 'We have no records on this topic for this country yet. Here is what we have for the country in general.',
      noneAtAll: 'We do not have records for this country yet. Free legal help that works across borders:',
      wiz: 'Prepare a rights communication with the Clinic', finder: 'All free legal help on the map', works: 'What works where (arguments courts accepted)',
      call: 'Call', site: 'Website', origin: 'country of origin',
      treaties: 'International treaties', joined: 'joined', signedOnly: 'signed, not yet ratified', notJoined: 'not joined', notYet: 'not yet binding',
      impl: 'How treaties are put into practice', dev: 'Recent changes in the law', intl: 'International rules on this',
      stds: 'International standards:', searchAll: 'Search the whole IMR site for your question', guide: 'Field guide for people helping migrant workers',
      stdPage: 'International standards and our records', ratPage: 'Who has joined which treaty', checklist: 'Rights checklist before you go',
      noRank: 'IMR does not rank countries as best or worst: a country can protect workers well on one point and badly on another, and our data does not cover everything. Below you can see, point by point, what the law in each country says, so you can compare what matters to you.',
      chances: 'Nobody can tell your chances from these numbers. Every case depends on its own facts and evidence. The counts below only show what happened in the decisions we have collected. For your own case, talk to free legal help.',
      notFound: 'We could not find this in our databases. Ask IMR answers questions about laws, court decisions, treaties and free legal help for migrant workers. Try naming a country and what happened, or contact free legal help.',
      about: 'Ask IMR is a free tool of the Institute for Migrant Rights. It looks up your question in our databases of laws, court decisions and treaties, and shows the records with their sources. It does not use artificial intelligence and does not keep your question. It gives legal information, not legal advice.',
      personal: 'Tell us which country you work in (or want to go to), so we can show what the law there says. If you need help now, these organisations work across borders:',
      urgent: 'If you are in danger now, call the local emergency number (police or ambulance) or one of the hotlines below. Your safety comes first; the law can wait.',
      method: 'How we worked this out:', aggTitle: 'Counts from our collection', aggCountries: 'countries',
      decIn: 'court decisions in our collection', fromN: 'from', byPeriod: 'By period', topTopics: 'Topics that come up most (a decision can have more than one)',
      perCountry: 'By country (in alphabetical order, not a ranking)', treatiesIn: 'Treaty ratifications in this group', ratBy: 'ratified by', ofThe: 'of the', states: 'states',
      rulesIn: 'What the coded rules say, country by country', coded: 'countries coded', amongRat: 'Among those that ratified',
      mDec: 'We counted the {n} court decisions in our collection from {where}{topic}, and for each one looked at who won, as recorded in the database. Decisions whose outcome is not yet coded are counted separately.',
      mTopic: ' on the topic "{t}"', mRat: 'We counted the countries in this group that the official ILO (NORMLEX) and UN Treaty Collection records list as having ratified each treaty.',
      mRule: 'For each rule, we took the countries our database has coded and counted how many fall at each level, using the database\'s own wording for the levels.',
      aggNote: 'Be careful with these numbers. They count only what IMR has collected and coded so far, not every case or law. Which cases reach a court, are published and reach our collection differs from country to country, so the share a worker won is not a chance of winning, and differences between countries or periods do not show why they differ. Topics are tagged from the database fields by a program and can be wrong.',
      world: 'all countries in our collection', these: 'the countries named',
      regions: {gulf: 'the Gulf states', middleeast: 'the Middle East', eastasia: 'East Asia', asean: 'Southeast Asia', southasia: 'South Asia', pacific: 'the Pacific', africa: 'Africa', americas: 'the Americas', europe: 'Europe'},
      figs: 'Figures', figsNote: 'Each figure comes from the source named, for the year shown. A figure describes the country; on its own it does not show the cause of anything, and figures from different sources or years may not be comparable.',
      ours: 'Counts from IMR\'s own records', oursNote: 'These counts cover only what IMR has collected and coded so far, not every case or law in the country. The share of decisions a worker won is not a chance of winning: which cases reach a court, get published and reach our collection varies.',
      nDec: 'court decisions', nDecTopic: 'court decisions on this topic', nLaw: 'laws and regulations', nRule: 'coded rules', nRuleChecked: 'of them checked against the official text',
      outcomes: 'Outcomes', other: 'other or not yet coded', years: 'Years covered', noFigs: 'We have no statistics for this country in our databases.',
      tr: {C097: 'ILO C97 Migration for Employment', C143: 'ILO C143 Migrant Workers (Supplementary Provisions)', C189: 'ILO C189 Domestic Workers',
        C190: 'ILO C190 Violence and Harassment', ICRMW: 'UN Migrant Workers Convention (ICRMW)', C181: 'ILO C181 Private Employment Agencies',
        P029: 'ILO Forced Labour Protocol (P29)', ICESCR: 'UN Covenant on Economic, Social and Cultural Rights'},
      topics: {wage: 'Wages', hours: 'Hours and rest', passport: 'Passport and documents', fees: 'Recruitment and fees', employer: 'Changing or losing a job',
        violence: 'Violence and abuse', trafficking: 'Trafficking and forced labor', status: 'Visa, arrest and deportation', union: 'Unions', health: 'Injury, sickness and insurance',
        complain: 'Complaints and legal help', family: 'Family', housing: 'Housing', domestic: 'Domestic work', farm: 'Farm and plantation work', fishing: 'Fishing and sea work',
        'return': 'Going home', equality: 'Equal treatment', coverage: 'Coverage by labor law'}
    },
    id: {
      eyebrow: 'Tanya IMR', title: 'Tanyakan hak anda',
      sub: 'Tulis dengan kata-kata anda sendiri, misalnya negara tempat anda bekerja dan apa yang terjadi. Jawaban diambil dari basis data IMR, lengkap dengan tautan ke sumbernya.',
      ph: 'Contoh: gaji saya tidak dibayar di Malaysia', ask: 'Tanya', tryq: 'Coba:',
      examples: ['Apa hak saya di Malaysia?', 'Gaji saya tidak dibayar di Hong Kong', 'Paspor saya ditahan majikan di Arab Saudi', 'Bolehkah saya pindah majikan di Taiwan?', 'Biaya agen untuk kerja di Korea Selatan'],
      note: 'Ini merupakan informasi hukum umum dari basis data kami, bukan nasihat hukum. Hukum bisa berubah, sehingga periksalah sumber resminya. Untuk kasus anda sendiri, hubungi bantuan hukum gratis di bawah atau siapkan pengaduan hak.',
      which: 'Negara mana yang anda maksud? Pilih salah satu:', more: 'Negara lain', understood: 'Pertanyaan anda tentang', anyTopic: 'semua topik',
      changeTopic: 'Persempit topiknya:', loading: 'Sedang mencari di basis data…', failed: 'Basis data tidak bisa dimuat. Periksa sambungan internet anda lalu coba lagi.',
      rules: 'Apa kata aturannya', laws: 'Undang-undang dan peraturan', decisions: 'Putusan pengadilan', help: 'Bantuan hukum gratis', next: 'Langkah yang bisa anda ambil',
      showAll: 'Tampilkan semua', details: 'Rincian (bahasa Inggris)', source: 'Sumber', official: 'Teks resmi', page: 'Lihat halaman basis datanya',
      checked: 'Sudah diperiksa pada teks resmi', notChecked: 'Belum diperiksa pada teks resmi',
      won: 'Pekerja menang', lost: 'Pekerja kalah', advisory: 'Pendapat hukum (advisory)', unknown: 'Hasil putusan belum dikodekan',
      unverified: 'Ringkasan belum diverifikasi', readDecision: 'Baca ringkasan putusannya',
      none: 'Kami belum memiliki catatan tentang topik ini untuk negara tersebut. Berikut catatan umum yang kami miliki untuk negara itu.',
      noneAtAll: 'Kami belum memiliki catatan untuk negara ini. Bantuan hukum gratis yang bekerja lintas negara:',
      wiz: 'Siapkan pengaduan hak bersama Klinik', finder: 'Semua bantuan hukum gratis di peta', works: 'Apa yang berhasil di mana (argumen yang diterima pengadilan)',
      call: 'Telepon', site: 'Situs web', origin: 'negara asal',
      treaties: 'Perjanjian internasional', joined: 'sudah meratifikasi', signedOnly: 'sudah menandatangani, belum meratifikasi', notJoined: 'belum meratifikasi', notYet: 'belum mengikat',
      impl: 'Bagaimana perjanjian itu dijalankan', dev: 'Perubahan hukum terbaru', intl: 'Aturan internasional tentang hal ini',
      stds: 'Standar internasional:', searchAll: 'Cari pertanyaan anda di seluruh situs IMR', guide: 'Buku saku untuk pendamping pekerja migran',
      stdPage: 'Standar internasional dan catatan kami', ratPage: 'Negara mana meratifikasi perjanjian apa', checklist: 'Daftar periksa hak sebelum berangkat',
      noRank: 'IMR tidak memeringkat negara sebagai yang terbaik atau terburuk: sebuah negara bisa melindungi pekerja dengan baik pada satu hal dan buruk pada hal lain, dan data kami tidak mencakup segalanya. Di bawah ini anda bisa melihat, satu per satu, apa kata hukum di setiap negara, sehingga anda bisa membandingkan hal yang penting bagi anda.',
      chances: 'Tidak ada yang bisa menebak peluang anda dari angka-angka ini. Setiap perkara bergantung pada fakta dan buktinya sendiri. Hitungan di bawah hanya menunjukkan apa yang terjadi dalam putusan yang kami kumpulkan. Untuk kasus anda sendiri, hubungi bantuan hukum gratis.',
      notFound: 'Kami tidak menemukan hal ini dalam basis data kami. Tanya IMR menjawab pertanyaan tentang hukum, putusan pengadilan, perjanjian internasional, dan bantuan hukum gratis bagi pekerja migran. Coba sebutkan negara dan apa yang terjadi, atau hubungi bantuan hukum gratis.',
      about: 'Tanya IMR adalah alat gratis dari Institute for Migrant Rights. Alat ini mencari pertanyaan anda dalam basis data kami tentang hukum, putusan pengadilan, dan perjanjian internasional, lalu menampilkan catatannya beserta sumbernya. Alat ini tidak memakai kecerdasan buatan dan tidak menyimpan pertanyaan anda. Isinya informasi hukum, bukan nasihat hukum.',
      personal: 'Sebutkan negara tempat anda bekerja (atau yang ingin anda tuju), agar kami bisa menunjukkan apa kata hukum di sana. Jika anda butuh bantuan sekarang, lembaga berikut bekerja lintas negara:',
      urgent: 'Jika anda dalam bahaya sekarang, hubungi nomor darurat setempat (polisi atau ambulans) atau salah satu nomor bantuan di bawah. Keselamatan anda yang utama; urusan hukum bisa menyusul.',
      method: 'Cara kami menghitungnya:', aggTitle: 'Hitungan dari kumpulan data kami', aggCountries: 'negara',
      decIn: 'putusan pengadilan dalam kumpulan kami', fromN: 'dari', byPeriod: 'Menurut periode', topTopics: 'Topik yang paling sering muncul (satu putusan bisa memiliki lebih dari satu topik)',
      perCountry: 'Menurut negara (urut abjad, bukan peringkat)', treatiesIn: 'Ratifikasi perjanjian dalam kelompok ini', ratBy: 'diratifikasi oleh', ofThe: 'dari', states: 'negara',
      rulesIn: 'Apa kata aturan yang dikodekan, negara demi negara', coded: 'negara yang dikodekan', amongRat: 'Di antara yang meratifikasi',
      mDec: 'Kami menghitung {n} putusan pengadilan dalam kumpulan kami dari {where}{topic}, lalu melihat siapa yang menang pada setiap putusan, sebagaimana tercatat dalam basis data. Putusan yang hasilnya belum dikodekan dihitung terpisah.',
      mTopic: ' tentang topik "{t}"', mRat: 'Kami menghitung negara dalam kelompok ini yang tercatat telah meratifikasi setiap perjanjian menurut catatan resmi ILO (NORMLEX) dan Koleksi Perjanjian PBB (UN Treaty Collection).',
      mRule: 'Untuk setiap aturan, kami mengambil negara yang sudah dikodekan dalam basis data kami lalu menghitung berapa negara pada setiap tingkat, memakai rumusan tingkat dari basis data itu sendiri.',
      aggNote: 'Berhati-hatilah dengan angka ini. Angka ini hanya menghitung apa yang sudah dikumpulkan dan dikodekan IMR, bukan seluruh perkara atau peraturan. Perkara yang sampai ke pengadilan, diterbitkan, dan masuk ke kumpulan kami berbeda-beda antarnegara, sehingga persentase kemenangan pekerja bukan peluang menang, dan perbedaan antarnegara atau antarperiode tidak menunjukkan penyebabnya. Topik ditandai dari kolom basis data oleh program komputer dan bisa keliru.',
      world: 'semua negara dalam kumpulan kami', these: 'negara-negara yang disebutkan',
      regions: {gulf: 'negara-negara Teluk', middleeast: 'Timur Tengah', eastasia: 'Asia Timur', asean: 'Asia Tenggara', southasia: 'Asia Selatan', pacific: 'Pasifik', africa: 'Afrika', americas: 'Benua Amerika', europe: 'Eropa'},
      figs: 'Angka', figsNote: 'Setiap angka berasal dari sumber yang disebutkan, untuk tahun yang tertera. Angka menggambarkan keadaan negara; angka itu sendiri tidak menunjukkan penyebab apa pun, dan angka dari sumber atau tahun yang berbeda belum tentu bisa dibandingkan.',
      ours: 'Hitungan dari catatan IMR sendiri', oursNote: 'Hitungan ini hanya mencakup apa yang sudah dikumpulkan dan dikodekan IMR, bukan seluruh perkara atau peraturan di negara itu. Persentase putusan yang dimenangkan pekerja bukan peluang menang, sebab perkara yang sampai ke pengadilan, yang diterbitkan, dan yang masuk ke kumpulan kami berbeda-beda.',
      nDec: 'putusan pengadilan', nDecTopic: 'putusan pengadilan tentang topik ini', nLaw: 'undang-undang dan peraturan', nRule: 'aturan yang dikodekan', nRuleChecked: 'di antaranya sudah diperiksa pada teks resmi',
      outcomes: 'Hasil putusan', other: 'lainnya atau belum dikodekan', years: 'Tahun yang tercakup', noFigs: 'Kami belum memiliki statistik untuk negara ini dalam basis data kami.',
      tr: {C097: 'Konvensi ILO No. 97 tentang Migrasi untuk Bekerja (Migration for Employment)', C143: 'Konvensi ILO No. 143 tentang Pekerja Migran (Ketentuan Tambahan)',
        C189: 'Konvensi ILO No. 189 tentang Pekerja Rumah Tangga (Domestic Workers)', C190: 'Konvensi ILO No. 190 tentang Kekerasan dan Pelecehan (Violence and Harassment)',
        ICRMW: 'Konvensi PBB tentang Pekerja Migran (ICRMW)', C181: 'Konvensi ILO No. 181 tentang Agen Penempatan Swasta (Private Employment Agencies)',
        P029: 'Protokol ILO tentang Kerja Paksa (P29)', ICESCR: 'Kovenan PBB tentang Hak Ekonomi, Sosial dan Budaya (ICESCR)'},
      topics: {wage: 'Gaji dan upah', hours: 'Jam kerja dan libur', passport: 'Paspor dan dokumen', fees: 'Perekrutan dan biaya', employer: 'Pindah atau kehilangan pekerjaan',
        violence: 'Kekerasan dan penganiayaan', trafficking: 'Perdagangan orang dan kerja paksa', status: 'Visa, penangkapan dan deportasi', union: 'Serikat pekerja', health: 'Kecelakaan, sakit dan asuransi',
        complain: 'Pengaduan dan bantuan hukum', family: 'Keluarga', housing: 'Tempat tinggal', domestic: 'Pekerja rumah tangga', farm: 'Pertanian dan perkebunan', fishing: 'Perikanan dan kerja di kapal',
        'return': 'Pulang ke tanah air', equality: 'Perlakuan yang setara', coverage: 'Cakupan hukum ketenagakerjaan'}
    }
  };

  // Words people use for each topic, in Indonesian and English (lower case). A word of five letters or
  // more also matches longer words that start with it ("salar" -> "salary"); a shorter word must match
  // whole, so "jam" does not catch "jaminan" and "pay" does not catch "payung". Words almost every
  // question has ("kerja", "pekerja", "majikan", "employer", "rumah", "hari") are left out; phrases
  // that need them are in PHRASES below.
  var TOPIC_WORDS = {
    wage: 'gaji gajinya upah dibayar digaji gajian lembur potongan dipotong pesangon thr umr ump umk salar wage wages pay paid unpaid underpaid overtime minimum payslip paying payment',
    hours: 'jam libur istirahat cuti lembur hour hours overtime holiday holidays leave',
    passport: 'paspor dokumen ktp identitas sita disita passport passports document documents confiscat',
    fees: 'biaya agen agensi calo sponsor p3mi ditipu tipu penipuan palsu scam scammed fake fraud cheated utang hutang perekrut perekrutan penempatan kontrak fee fees agent agency agencies recruiter recruitment debt contract broker placement',
    employer: 'pindah kabur kafala sponsorship dipecat phk diberhentikan resign abscond runaway fired dismissed dismissal terminated termination quit transfer',
    violence: 'kekerasan dipukul pukul disiksa siksa pelecehan dilecehkan diperkosa perkosaan dianiaya aniaya ancam diancam violence violent abuse abused beaten beat beats hit harassment harassed rape raped assault threat threatened',
    trafficking: 'perdagangan tppo trafficking trafficked traffick dijual paksa dipaksa forced slavery bonded',
    status: 'visa perpanjang perpanjangan renew renewal ditangkap tangkap razia deportasi dideportasi dipenjara penjara ilegal overstay imigrasi tahanan ditahan detention detained arrest arrested deport deported deportation immigration permit undocumented illegal jail prison asylum refugee pengungsi suaka',
    union: 'serikat union unions organize strike mogok',
    health: 'sakit kecelakaan cedera luka asuransi bpjs meninggal wafat kematian hamil sick injury injured accident insurance died death pregnant pregnancy maternity melahirkan medical hospital',
    complain: 'mengadu adu pengaduan lapor melapor laporan pengacara advokat gugat gugatan kbri kjri kedutaan konsulat complain complaint report lawyer sue claim embassy consulate hotline',
    family: 'keluarga anak istri suami family child children spouse wife husband',
    housing: 'asrama mes kamar privasi ponsel handphone housing dormitory accommodation privacy phone',
    domestic: 'prt pembantu domestic maid maids helper helpers housemaid nanny caregiver',
    farm: 'kebun perkebunan sawit pertanian ladang tani petani farm farms farmer farmworker plantation agricultur palm harvest',
    fishing: 'nelayan kapal abk ikan pelaut fishing fisher fishermen fishers vessel ship crew seafarer seafarers',
    'return': 'pulang kepulangan purna return returned returning home repatriation',
    equality: 'diskriminasi setara discrimination discriminated equal equality racism',
    coverage: 'cakupan dilindungi melindungi coverage covered excluded exclusion'
  };
  // Phrases checked before single words.
  var PHRASES = [[/pindah majikan|ganti majikan|change (my )?employers?|new employer|switch employer/, 'employer'],
    [/rumah tangga|domestic work|household work|live in/, 'domestic'], [/kerja paksa|forced labou?r/, 'trafficking'],
    [/tempat tinggal/, 'housing'], [/hari libur|hari minggu|day off|rest day|days off|jam kerja|working hours/, 'hours'],
    [/rumah sakit/, 'health'], [/hukum (ketenaga)?kerja(an)? (melindungi|berlaku)|labou?r laws? (covers?|protects?|appl)|covered by/, 'coverage'],
    [/serikat pekerja|trade union/, 'union'], [/off days?|no day off|no rest/, 'hours'], [/ponsel (disita|diambil|ditahan)|(phone|ponsel) (was )?(taken|confiscated)|(disita|ambil|took|take|takes|keep|keeps) (my )?(ponsel|phone)/, 'housing'], [/(change|transfer|ganti|pindah) (my )?(majikan|sponsor)|putus kontrak|break (my )?contract/, 'employer'], [/tiket pulang|ticket home|(fly|go|send me) home/, 'return'], [/kontrak (saya )?(habis|selesai|berakhir)|contract (ends|ended|expired|finished|is over)/, 'employer'],
    [/rumah lain|another house|other house|tempat lain|illegal deployment/, 'domestic'], [/tinggal di luar|live out|live in rule|live-in rule/, 'housing'],
    [/kecelakaan kerja|work accident|accident at work|injured at work/, 'health'], [/bantuan hukum|legal (help|aid)/, 'complain'], [/(beats?|hit|hits|hurt|hurts) me/, 'violence']];

  function lang() {
    var l = (document.documentElement.lang || 'en').slice(0, 2);
    return l === 'id' ? 'id' : 'en';
  }
  function t(k) { return T[lang()][k]; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]; }); }
  function norm(s) { return ' ' + String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim() + ' '; }
  // People write the way they talk: chat spellings ("sy blm dibyr"), regional words (Javanese
  // "durung", Sundanese "teu"), Tagalog ("sahod", "amo"), Gulf words ("huroob", "iqama"), broken
  // English ("boss no pay me") and city names instead of countries. casual() turns these into the
  // words the rest of Ask IMR knows, before anything else is matched.
  var CASUAL = {
    sy: 'saya', sya: 'saya', aq: 'saya', aku: 'saya', gw: 'saya', gue: 'saya', gua: 'saya', ane: 'saya', ak: 'saya',
    blm: 'belum', blum: 'belum', blom: 'belum', belom: 'belum', durung: 'belum', acan: 'belum', encan: 'belum',
    gk: 'tidak', ga: 'tidak', gak: 'tidak', nggak: 'tidak', ngga: 'tidak', enggak: 'tidak', engga: 'tidak', tdk: 'tidak', ndak: 'tidak', ora: 'tidak', ra: 'tidak', teu: 'tidak', hindi: 'tidak',
    udh: 'sudah', udah: 'sudah', sdh: 'sudah', dah: 'sudah', yg: 'yang', dgn: 'dengan', dg: 'dengan', karo: 'dengan', krn: 'karena', karna: 'karena',
    utk: 'untuk', tuk: 'untuk', tp: 'tapi', dr: 'dari', klo: 'kalau', kalo: 'kalau', neng: 'di', nang: 'di', sa: 'di',
    gmn: 'bagaimana', gimana: 'bagaimana', gmana: 'bagaimana', pripun: 'bagaimana', kumaha: 'bagaimana', knp: 'mengapa', napa: 'mengapa', kenapa: 'mengapa',
    brp: 'berapa', brapa: 'berapa', bln: 'bulan', thn: 'tahun', thun: 'tahun', hr: 'hari', jt: 'juta', ksh: 'beri', kasih: 'beri', dikasih: 'diberi', dibere: 'diberi', ngasih: 'beri',
    tlg: 'tolong', tolongin: 'tolong', tulong: 'tolong', saklolo: 'tolong', nmr: 'nomor', nomer: 'nomor',
    bos: 'majikan', boss: 'majikan', madam: 'majikan', maam: 'majikan', mam: 'majikan', mjkn: 'majikan', majkn: 'majikan', dunungan: 'majikan', juragan: 'majikan', amo: 'majikan', sir: 'majikan',
    gaj: 'gaji', gajih: 'gaji', gajine: 'gaji', gji: 'gaji', bayaran: 'gaji', sahod: 'gaji', sweldo: 'gaji', suweldo: 'gaji', sueldo: 'gaji', salry: 'salary', salery: 'salary', sallary: 'salary',
    dibyr: 'dibayar', dibyar: 'dibayar', dbayar: 'dibayar', byr: 'bayar', binabayaran: 'dibayar', pinapasahod: 'dibayar', pasahod: 'dibayar',
    pasbor: 'paspor', paspot: 'paspor', pasprt: 'paspor', pspr: 'paspor', pasporte: 'paspor', pasport: 'passport', passpot: 'passport', pasaporte: 'paspor',
    hp: 'ponsel', hape: 'ponsel', mulih: 'pulang', muleh: 'pulang', mudik: 'pulang', ngadu: 'mengadu', ngelapor: 'melapor',
    mukul: 'dipukul', mukulin: 'dipukul', dipukulin: 'dipukul', gebukin: 'dipukul', digebukin: 'dipukul', ditampar: 'dipukul', nampar: 'dipukul', ditendang: 'dipukul', nendang: 'dipukul',
    sinasaktan: 'dipukul', sinaktan: 'dipukul', binubugbog: 'dipukul', nyiksa: 'disiksa', nipu: 'ditipu', ketipu: 'ditipu', nahan: 'ditahan', motong: 'dipotong', mecat: 'dipecat',
    ketangkep: 'ditangkap', ketangkap: 'ditangkap', kecyduk: 'ditangkap', diciduk: 'ditangkap', nyekap: 'disekap', ngurung: 'dikurung',
    huroob: 'abscond', huroub: 'abscond', hurub: 'abscond', iqama: 'permit', iqamah: 'permit', akama: 'permit', kafeel: 'kafala', kafil: 'kafala',
    u: 'you', ur: 'your', pls: 'please', plz: 'please', wat: 'what', wht: 'what',
    riyad: 'saudi', riyadh: 'saudi', jeddah: 'saudi', jedah: 'saudi', jiddah: 'saudi', mekah: 'saudi', mekkah: 'saudi', makkah: 'saudi', mecca: 'saudi', madinah: 'saudi', medina: 'saudi', dammam: 'saudi', taif: 'saudi', abha: 'saudi', tabuk: 'saudi', ksa: 'saudi',
    sharjah: 'uae', ajman: 'uae', abudhabi: 'uae', alain: 'uae', salalah: 'oman', manama: 'bahrain',
    taichung: 'taiwan', kaohsiung: 'taiwan', taoyuan: 'taiwan', tainan: 'taiwan', hsinchu: 'taiwan', changhua: 'taiwan', kowloon: 'hongkong', malay: 'malaysia', msia: 'malaysia',
    tawau: 'malaysia', kinabalu: 'malaysia', kuching: 'malaysia', klang: 'malaysia', spore: 'singapore', singpore: 'singapore', nagoya: 'jepang', busan: 'korea', ansan: 'korea'
  };
  var DI_VERB = / di (bayar|byr|tahan|pukul|pukulin|potong|pecat|tipu|kunci|sita|siksa|perkosa|tangkap|deportasi|gaji|aniaya|ancam|lecehkan|jual|paksa|kurung|sekap|phk|kasih|usir) /g;
  function casual(q) {
    var n = norm(q).replace(/([a-z])\1{2,}/g, '$1').replace(/(\d)(bln|bulan|thn|tahun|hr|hari|jam|jt|juta|mo|months?|yrs?|years?|days?|hrs?|hours?|minggu|weeks?)\b/g, '$1 $2');
    n = n.replace(DI_VERB, ' di$1 ').replace(DI_VERB, ' di$1 ');
    var tk = n.trim().split(' ');
    n = ' ' + tk.map(function (w, i) { return Object.prototype.hasOwnProperty.call(CASUAL, w) && !(w === 'dr' && /^(congo|kongo)$/.test(tk[i + 1] || '')) ? CASUAL[w] : w; }).join(' ') + ' ';
    // On its own, "Arab" means Saudi Arabia to most Indonesian workers ("kerja di Arab").
    n = n.replace(/ arab /g, function (m, i) { return / (emirat|emirates|uni|united) $/.test(n.slice(0, i + 1)) || / saudi /.test(n.slice(i + 5, i + 12)) ? m : ' saudi '; });
    return n;
  }
  function count(path) { try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({path: path, title: path, event: true}); } catch (e) {} }

  function loadIndex() {
    if (INDEX) return Promise.resolve(INDEX);
    return fetch(BASE + 'ask-index.json').then(function (r) { if (!r.ok) throw r; return r.json(); }).then(function (j) { INDEX = j; return j; });
  }
  function loadCountry(c) {
    if (CACHE[c]) return Promise.resolve(CACHE[c]);
    return fetch(BASE + 'c/' + c + '.json').then(function (r) { if (!r.ok) throw r; return r.json(); }).then(function (j) { CACHE[c] = j; return j; });
  }

  // International rules (not tied to one country), loaded with the first answer. If it fails, the
  // answer is shown without them.
  function loadIntl() {
    if (INTL) return Promise.resolve(INTL);
    return fetch(BASE + 'intl.json').then(function (r) { if (!r.ok) throw r; return r.json(); })
      .then(function (j) { INTL = j; return j; }, function () { return {norms: [], standards: {}}; });
  }

  var AGG = null;
  function loadAgg() {
    if (AGG) return Promise.resolve(AGG);
    return fetch(BASE + 'agg.json').then(function (r) { if (!r.ok) throw r; return r.json(); }).then(function (j) { AGG = j; return j; });
  }
  var REGION_SETS = {gulf: 'AE BH KW OM QA SA', middleeast: 'AE BH KW OM QA SA JO LB IL IQ IR EG TR SY YE PS',
    eastasia: 'CN HK MO TW JP KR MN', asean: 'BN KH ID LA MY MM PH SG TH VN TL', southasia: 'IN BD PK NP LK BT MV AF',
    pacific: 'AU NZ FJ PG SB VU NR KI TO WS CK MH FM PW TV NU',
    africa: 'DZ AO BJ BW BF BI CV CM CF TD KM CG CD CI DJ EG GQ ER SZ ET GA GM GH GN GW KE LS LR LY MG MW ML MR MU MA MZ NA NE NG RW ST SN SC SL SO ZA SS SD TZ TG TN UG ZM ZW',
    americas: 'AR BO BR CL CO CR CU DO EC SV GT HT HN JM MX NI PA PY PE TT UY VE US CA BS BB BZ DM GD GY KN LC VC SR AG',
    europe: 'AL AD AT BE BA BG HR CY CZ DK EE FI FR DE GR HU IS IE IT LV LI LT LU MT MD MC ME NL MK NO PL PT RO SM RS SK SI ES SE CH UA GB'};
  // "Southeast Asia" is checked before "East Asia", which it contains.
  var REGION_WORDS = [[/ (gulf|gcc|teluk|khaleej) /, 'gulf'], [/ (middle east|timur tengah|arab states|negara arab) /, 'middleeast'],
    [/ (southeast asia|south east asia|asia tenggara|asean) /, 'asean'], [/ (east asia|asia timur) /, 'eastasia'], [/ (south asia|asia selatan) /, 'southasia'],
    [/ (pacific|pasifik) /, 'pacific'], [/ (africa|afrika|african) /, 'africa'], [/ (latin america|amerika latin|americas|benua amerika) /, 'americas'],
    [/ (europe|eropa|european) /, 'europe'], [/ (world|worldwide|global|all countries|every country|semua negara|seluruh dunia|dunia) /, 'world']];
  function findRegion(n) {
    for (var i = 0; i < REGION_WORDS.length; i++) if (REGION_WORDS[i][0].test(n)) return REGION_WORDS[i][1];
    return '';
  }
  // Every country a question names, for comparisons ("Malaysia and Singapore").
  function findCountries(q) {
    var n = norm(q), found = [];
    Object.keys(INDEX.countries).forEach(function (c) {
      var co = INDEX.countries[c];
      if (c === 'XB') return;
      [co.en, co.id].concat(co.a.split(' ').filter(function (w) { return GENERIC.indexOf(' ' + w + ' ') < 0; })).forEach(function (w) {
        w = norm(w).trim(); if (w.length >= 2 && n.indexOf(' ' + w + ' ') >= 0 && found.indexOf(c) < 0) found.push(c);
      });
    });
    return found;
  }
  // Questions that sound urgent: help comes first, before any law.
  var URGENT = /\b(?:tolong|darurat|urgent|emergency|help me|sos|dipukul|disiksa|dianiaya|diperkosa|dikurung|dikunci|disekap|locked|trapped|terjebak|beaten|raped|kabur|lari|melarikan|escape|run away|ran away|danger|bahaya|takut|afraid|scared|polisi|police|ambulance|ambulans|bunuh diri|suicide|sakit parah|tidak dikasih makan|tidak diberi makan|not given food|no food|lapar|hungry|detained|arrested|ditangkap)\b/;
  var RANKQ = /\b(?:best|worst|safest|safer|most dangerous|dangerous|better|worse|rank|ranking|ranked|terbaik|terburuk|paling aman|lebih aman|paling bahaya|berbahaya|lebih baik|peringkat|ranking)\b/;
  var CHANCEQ = /\b(?:chance|chances|likely|will i win|can i win|odds|peluang|kemungkinan|bisa menang|akan menang)\b/;
  var NUMBERS = /\b(?:how many|how often|number of|numbers|statistic|statistics|figures|percent|percentage|proportion|share of|success rate|win rate|rate of|trend|trends|most|most often|which topics|which countries|how many countries|terbanyak|paling banyak|negara mana saja|compare|comparison|compared|versus|vs|average|total|most common|berapa banyak|berapa jumlah|berapa orang|berapa putusan|berapa kasus|berapa perkara|berapa negara|berapa pekerja|berapa persen|seberapa sering|jumlah|statistik|angka|persen|persentase|tren|banding|bandingkan|dibandingkan|rata rata|paling sering|data on|population|penduduk|remittances?|remitansi|deaths|kematian)\b/;

  // Parts of longer names that are not names on their own ("south" in South Africa, "states" in United States).
  var GENERIC = ' south north east west new united states republic arab africa afrika america amerika selatan utara timur barat baru serikat guinea islands kepulauan democratic demokratik across lintas negara ';
  var HINTS = [[/ mahkamah (konstitusi|agung) | tki | tkw | kemenaker | disnaker /, 'ID'], [/ h 2a | h 2b /, 'US']];
  function findCountry(q, strict) {
    var n = norm(q), hits = [];
    Object.keys(INDEX.countries).forEach(function (c) {
      var co = INDEX.countries[c];
      var names = (co.a + ' ' + co.en + ' ' + co.id).toLowerCase().split(/\s{2,}|,/).join(' ');
      // aliases are space-separated; multi-word names are tried whole first
      if (c === 'XB') return;
      var cand = [co.en.toLowerCase(), co.id.toLowerCase()].concat(co.a.split(' ').filter(function (w) { return GENERIC.indexOf(' ' + w + ' ') < 0; }));
      cand.forEach(function (w) {
        w = norm(w).trim(); if (w.length < 2) return;
        var i = n.indexOf(' ' + w + ' ');
        // "Kenya workers in Saudi Arabia": the place after "in", "di", "ke" is where the question is about.
        if (i >= 0) hits.push({c: c, i: i, len: w.length, pre: / (in|di|ke|at|to|from|dari) $/.test(n.slice(0, i + 1)) ? 1 : 0});
      });
    });
    // Words for people ("Filipino", "Nepali") count less than the name of a place: in "Filipino helper
    // in Hong Kong" the question is about Hong Kong.
    Object.keys(INDEX.countries).forEach(function (c) {
      (INDEX.countries[c].dm || '').split(' ').forEach(function (w) {
        var i = w.length > 2 ? n.indexOf(' ' + w + ' ') : -1;
        if (i >= 0) hits.push({c: c, i: i, len: w.length, dm: 1});
      });
    });
    if (!hits.length && !strict) HINTS.forEach(function (h) { if (h[0].test(n) && INDEX.countries[h[1]]) hits.push({c: h[1], i: 0, len: 1}); });
    if (!hits.length) hits = fuzzy(n);
    if (!hits.length) return null;
    var places = hits.filter(function (h) { return !h.dm; });
    var pool = places.length ? places : hits;
    // Prefer a destination over Indonesia when both are named ("orang Indonesia di Malaysia").
    var other = pool.filter(function (h) { return h.c !== 'ID'; });
    pool = other.length ? other : pool;
    pool.sort(function (a, b) { return (b.pre || 0) - (a.pre || 0) || a.i - b.i || b.len - a.len; });
    return pool[0].c;
  }
  // Misspelt names ("malasia", "hongkon", "singapur"): one letter off for names of five letters or
  // more, two for names of eight or more.
  function dist(a, b) {
    if (Math.abs(a.length - b.length) > 2) return 9;
    var prev = [], cur, i, j;
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i];
      for (j = 1; j <= b.length; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      prev = cur;
    }
    return prev[b.length];
  }
  function fuzzy(n) {
    var toks = n.trim().split(' '), best = [];
    Object.keys(INDEX.countries).forEach(function (c) {
      var co = INDEX.countries[c];
      [co.en, co.id].concat(co.a.split(' ')).forEach(function (w) {
        w = norm(w).trim().replace(/ /g, ''); if (w.length < 5) return;
        toks.forEach(function (tk, k) {
          var two = tk + (toks[k + 1] || '');
          [tk, two].forEach(function (x) {
            if (x.length < 4) return;
            if (x[0] !== w[0]) return;
            var d = dist(x, w);
            if (d <= (w.length >= 8 ? 2 : 1)) best.push({c: c, i: n.indexOf(' ' + tk + ' '), len: w.length, d: d});
          });
        });
      });
    });
    best.sort(function (a, b) { return a.d - b.d; });
    return best.length ? best.filter(function (h) { return h.d === best[0].d; }) : [];
  }
  // Indonesian verbs carry prefixes ("memukul", "dipukul", "menahan"), so each word is also tried
  // without them: "memukul" also counts as "pukul", "menyiksa" as "siksa", "mengadu" as "adu".
  function stem(w) {
    var m;
    if ((m = /^meny([aiueo].{2,})$/.exec(w))) return 's' + m[1];
    if ((m = /^mem([aiueo].{2,})$/.exec(w))) return 'p' + m[1];
    if ((m = /^meng(.{3,})$/.exec(w))) return m[1];
    if ((m = /^men([aiueo].{2,})$/.exec(w))) return 't' + m[1];
    if ((m = /^nge(.{3,})$/.exec(w))) return m[1];
    if ((m = /^ng([aiueo].{2,})$/.exec(w))) return m[1];
    if ((m = /^(?:mem|men|me|di|ber|ter|per|ke)(.{3,})$/.exec(w))) return m[1];
    return '';
  }
  function withStems(n) {
    var extra = n.trim().split(' ').map(stem).filter(function (w) { return w; });
    return extra.length ? n + extra.join(' ') + ' ' : n;
  }
  // Country names are taken out before looking for the topic: "Amerika Serikat" is not about unions.
  function dropCountry(q, c) {
    var co = INDEX.countries[c], n = norm(q);
    [co.en, co.id].concat(co.a.split(' ')).forEach(function (w) {
      w = norm(w).trim(); if (w.length >= 2) n = n.split(' ' + w + ' ').join(' ');
    });
    return n;
  }
  function findTopics(q) {
    var n = withStems(norm(q)), found = {};
    PHRASES.forEach(function (p) { if (p[0].test(n)) found[p[1]] = (found[p[1]] || 0) + 3; });
    Object.keys(TOPIC_WORDS).forEach(function (k) {
      TOPIC_WORDS[k].split(' ').forEach(function (w) {
        if (w && n.indexOf(' ' + w + (w.length >= 5 ? '' : ' ')) >= 0) found[k] = (found[k] || 0) + 1;
      });
    });
    if (found.employer && /majikan/.test(n) && !/rumah tangga|prt|pembantu/.test(n)) delete found.domestic;
    return Object.keys(found).sort(function (a, b) { return found[b] - found[a]; });
  }
  // Words too common to say what a question is about.
  var STOP = ' what does have with from that this they there about would could should their when where which your will been were into than them what then also only same some such very just like want need help please '
    + 'saya yang untuk tidak bisa dengan dari pada sudah belum apakah bagaimana adalah apa tolong mohon kami kita mereka atau juga akan masih harus boleh bolehkah bisakah ' +
    'orang people country negara ';
  // Words that are in almost every record. They are left out when ranking records, but kept when
  // matching the names of international rules ("Migrant Workers Convention").
  var COMMON = ' kerja bekerja pekerja worker workers work working migrant migrants migran majikan employer law laws hukum ';
  function words(q, keepCommon) {
    return norm(q).trim().split(' ').filter(function (w) { return w.length > 3 && STOP.indexOf(' ' + w + ' ') < 0 && (keepCommon || COMMON.indexOf(' ' + w + ' ') < 0); });
  }
  function score(rec, topics, ws, text) {
    var s = 0, tg = rec.t || [];
    topics.forEach(function (tp, i) { if (tg.indexOf(tp) >= 0) s += i === 0 ? 10 : 5; });
    var low = norm(text);
    var hits = 0;
    ws.forEach(function (w) { if (low.indexOf(' ' + w) >= 0) { s += 1; hits++; } });
    // A record that matches two or more of the question's own words ("Employment Act 1955") is shown
    // even when its topic tags do not match.
    if (hits >= 2) s += 5;
    return s;
  }

  // ---------- rendering ----------
  function chip(label, attrs, on) { return '<button type="button" class="ai-chip' + (on ? ' on' : '') + '" ' + attrs + '>' + esc(label) + '</button>'; }
  function list(id, items, render, limit) {
    if (!items.length) return '';
    var head = items.slice(0, limit).map(render).join('');
    var rest = items.length > limit ? '<div class="ai-rest" hidden>' + items.slice(limit).map(render).join('') + '</div><button type="button" class="ai-all" data-all>' + esc(t('showAll')) + ' (' + items.length + ')</button>' : '';
    return '<h4 class="ai-h">' + esc(t(id)) + ' <span>' + items.length + '</span></h4><div class="ai-list">' + head + rest + '</div>';
  }
  function linkify(s) {
    return esc(s).replace(/https?:\/\/[^\s;,)]+/g, function (u) { return '<a href="' + u + '" target="_blank" rel="noopener">' + esc(t('official')) + ' ↗</a>'; });
  }
  function rRule(r) {
    var L = lang(), g = L === 'id' && r.gi ? r.gi : r.g;
    var f = L === 'id' && r.fi ? r.fi : r.f, v = L === 'id' && r.vi ? r.vi : r.v;
    var ev = r.e === 'P' ? '<span class="ai-ok">' + esc(t('checked')) + '</span>' : '<span class="ai-warn">' + esc(t('notChecked')) + '</span>';
    return '<article class="ai-card"><p class="ai-k">' + esc(g) + '</p><p class="ai-t"><b>' + esc(f) + ':</b> ' + esc(v) + '</p>' +
      '<details><summary>' + esc(t('details')) + '</summary><p>' + esc(r.n) + '</p><p class="ai-src">' + esc(t('source')) + ': ' + linkify(r.s) + '</p></details>' +
      '<p class="ai-m">' + ev + ' · <a href="' + esc(r.p) + '">' + esc(t('page')) + ' →</a></p></article>';
  }
  // "ILO-C111" -> "ILO C111", "ICRMW-25" -> "ICRMW 25", "GCM-6" -> "GCM 6"; the full name is in the tooltip.
  function stdLine(codes) {
    if (!codes || !codes.length) return '';
    var S = (INTL && INTL.standards) || {}, L = lang();
    return '<p class="ai-std">' + esc(t('stds')) + ' ' + codes.map(function (c) {
      var x = S[c], label = c.replace(/^ILO-/, 'ILO ').replace(/-/, ' ');
      return '<a href="/international-standards/" title="' + esc(x ? (L === 'id' ? x.id || x.en : x.en) : c) + '">' + esc(label) + '</a>';
    }).join(' · ') + '</p>';
  }
  function rLaw(r) {
    var u = r.u ? '<a href="' + esc(r.u) + '" target="_blank" rel="noopener">' + esc(t('official')) + ' ↗</a> · ' : '';
    var d = lang() === 'id' && r.pi ? r.pi : r.tp;
    return '<article class="ai-card"><p class="ai-t"><b>' + esc(r.ti) + '</b>' + (r.y ? ' (' + esc(r.y) + ')' : '') + '</p>' +
      (r.or_ && r.or_ !== r.ti ? '<p class="ai-k">' + esc(r.or_) + '</p>' : '') + (d ? '<p class="ai-d">' + esc(d) + '</p>' : '') +
      stdLine(r.sd) + '<p class="ai-m">' + u + '<a href="' + esc(r.p) + '">' + esc(t('page')) + ' →</a></p></article>';
  }
  function rDec(r) {
    var L = lang(), txt = L === 'id' ? (r.pi || r.pe) : (r.pe || r.pi);
    var head = '<article class="ai-card"><p class="ai-t"><b>' + esc(r.nm) + '</b></p><p class="ai-k">' + esc(r.ct) + (r.d ? ', ' + esc(r.d) : '') + '</p>' +
      (txt ? '<p class="ai-d">' + esc(txt) + '</p>' : '') + stdLine(r.sd);
    // International and foreign cases from the farmworker atlas have no page of their own: link to the court's.
    if (!r.id) return head + (r.u ? '<p class="ai-m"><a href="' + esc(r.u) + '" target="_blank" rel="noopener">' + esc(t('source')) + ' ↗</a></p>' : '') + '</article>';
    var oc = '<span class="ai-oc ai-' + esc(r.oc) + '">' + esc(t(r.oc) || r.oc) + '</span>';
    return head + '<p class="ai-m">' + oc + (r.st !== 'P' ? ' · <span class="ai-warn">' + esc(t('unverified')) + '</span>' : '') +
      ' · <a href="/court-decisions/d/' + esc(r.id) + '/">' + esc(t('readDecision')) + ' →</a></p></article>';
  }
  function rHelp(r) {
    var L = lang(), d = L === 'id' ? (r.di || r.de) : (r.de || r.di);
    var tel = (r.tel || []).map(function (x) { return '<a class="ai-tel" href="tel:' + esc(x.replace(/[^+0-9]/g, '')) + '">' + esc(t('call')) + ' ' + esc(x) + '</a>'; }).join(' ');
    return '<article class="ai-card"><p class="ai-t"><b>' + esc(r.nm) + '</b></p>' + (r.city ? '<p class="ai-k">' + esc(r.city) + '</p>' : '') +
      (d ? '<p class="ai-d">' + esc(d) + '</p>' : '') + '<p class="ai-m">' + tel + (r.web ? ' <a href="' + esc(r.web) + '" target="_blank" rel="noopener">' + esc(t('site')) + ' ↗</a>' : '') + '</p></article>';
  }
  function fmt(v, u) {
    var L = lang(), loc = L === 'id' ? 'id-ID' : 'en-US';
    if (u === 'pct') return v.toLocaleString(loc, {maximumFractionDigits: 1}) + '%';
    var n = v >= 1e9 ? (v / 1e9).toLocaleString(loc, {maximumFractionDigits: 1}) + (L === 'id' ? ' miliar' : ' billion')
      : v >= 1e6 ? (v / 1e6).toLocaleString(loc, {maximumFractionDigits: 1}) + (L === 'id' ? ' juta' : ' million')
      : Math.round(v).toLocaleString(loc);
    return (u === 'usd' ? '$' : '') + n;
  }
  // Statistics, only for questions that ask for numbers. Every figure shows its source and year.
  function statsBlock(data, topics, decs, c) {
    var L = lang(), st = (data.stats || []).slice(), qn = norm(LAST && LAST.q || '');
    // Put first the figures the question asks about.
    var want = /died|death|meninggal|kematian|wafat/.test(qn) ? /Death/ : /remit/.test(qn) ? /Remit/ : /population|penduduk/.test(qn) ? /Population/
      : /unemploy|pengangguran/.test(qn) ? /nemploy/ : /how many|berapa|jumlah/.test(qn) && /worker|pekerja|tki|tkw|pmi|people|orang|migrant|migran/.test(qn) ? /Workers|Migrants|leaving/ : null;
    if (want) st.sort(function (a, b) { return (want.test(b.en) ? 1 : 0) - (want.test(a.en) ? 1 : 0); });
    var figs = st.length ? '<ul class="ai-tr">' + st.slice(0, 12).map(function (r) {
      var src = r.url ? '<a href="' + esc(r.url) + '"' + (/^http/.test(r.url) ? ' target="_blank" rel="noopener"' : '') + '>' + esc(r.src) + '</a>' : esc(r.src);
      return '<li><b>' + esc(L === 'id' && r.id ? r.id : r.en) + ':</b> ' + esc(fmt(r.v, r.u)) + ' (' + esc(r.y) + '). <span class="ai-k">' + esc(t('source')) + ': ' + src + (r.n ? '. ' + esc(r.n) : '') + '</span></li>';
    }).join('') + '</ul><p class="ai-k">' + esc(t('figsNote')) + '</p>' : '<p class="ai-k">' + esc(t('noFigs')) + '</p>';
    // Counts from our own data, for the topic when there is one.
    var d = topics.length ? decs : data.decisions, oc = {won: 0, lost: 0}, yrs = [];
    d.forEach(function (r) { if (r.oc === 'won' || r.oc === 'lost') oc[r.oc]++; var y = parseInt(r.d, 10); if (y) yrs.push(y); });
    var other = d.length - oc.won - oc.lost, pct = function (x) { return d.length ? ' (' + Math.round(100 * x / d.length) + '%)' : ''; };
    var checked = data.rules.filter(function (r) { return r.e === 'P'; }).length;
    var ours = '<ul class="ai-tr"><li><b>' + d.length.toLocaleString() + '</b> ' + esc(t(topics.length ? 'nDecTopic' : 'nDec')) +
      (d.length ? '. ' + esc(t('outcomes')) + ': ' + esc(t('won')) + ' ' + oc.won + pct(oc.won) + ', ' + esc(t('lost')) + ' ' + oc.lost + pct(oc.lost) + ', ' + esc(t('other')) + ' ' + other + pct(other) : '') + '</li>' +
      (yrs.length ? '<li>' + esc(t('years')) + ': ' + Math.min.apply(null, yrs) + '–' + Math.max.apply(null, yrs) + '</li>' : '') +
      '<li><b>' + data.laws.length + '</b> ' + esc(t('nLaw')) + '</li>' +
      (data.rules.length ? '<li><b>' + data.rules.length + '</b> ' + esc(t('nRule')) + ', ' + checked + ' ' + esc(t('nRuleChecked')) + '</li>' : '') +
      '</ul>' + methodP(sub(t('mDec'), {n: d.length.toLocaleString(), where: nm(c), topic: topics[0] ? sub(t('mTopic'), {t: T[lang()].topics[topics[0]] || topics[0]}) : ''})) + '<p class="ai-k">' + esc(t('oursNote')) + '</p>';
    return '<h4 class="ai-h">' + esc(t('figs')) + '</h4>' + figs + '<h4 class="ai-h">' + esc(t('ours')) + '</h4>' + ours;
  }
  function nm(c) { var x = AGG && AGG.names[c]; return x ? x[lang() === 'id' ? 1 : 0] : (INDEX.countries[c] ? INDEX.countries[c][lang()] : c); }
  function sub(str, o) { return str.replace(/\{(\w+)\}/g, function (m, k) { return o[k] == null ? '' : o[k]; }); }
  function pctOf(x, n) { return n ? ' (' + Math.round(100 * x / n) + '%)' : ''; }
  function methodP(txt) { return '<p class="ai-k"><b>' + esc(t('method')) + '</b> ' + esc(txt) + '</p>'; }
  // Answers counted across many countries: a region, the countries a question names, or everything.
  function renderAgg(out, q, codes, where, topics, agg) {
    var L = lang(), tp = topics[0], tname = tp ? (T[L].topics[tp] || tp) : '';
    var n = 0, won = 0, lost = 0, per = {}, tags = {}, dec = {};
    codes.forEach(function (c) {
      var a = agg.dec[c]; if (!a) return;
      var x = tp ? (a.t[tp] || [0, 0, 0]) : [a.n, a.won, a.lost];
      if (!x[0]) return;
      n += x[0]; won += x[1]; lost += x[2]; per[c] = x[0];
      if (!tp) Object.keys(a.t).forEach(function (k) { tags[k] = (tags[k] || 0) + a.t[k][0]; });
      if (!tp) Object.keys(a.y).forEach(function (y) { var d = Math.floor(+y / 10) * 10; dec[d] = (dec[d] || 0) + a.y[y]; });
    });
    var other = n - won - lost, cs = Object.keys(per).sort(function (a, b) { return nm(a).localeCompare(nm(b)); });
    var h = '<p class="ai-q">' + esc(t('aggTitle')) + ': <b>' + esc(where) + '</b>' + (tp ? ' · <b>' + esc(tname) + '</b>' : '') + '</p>';
    h += '<h4 class="ai-h">' + esc(t('decisions')) + ' <span>' + n.toLocaleString() + '</span></h4><ul class="ai-tr"><li><b>' + n.toLocaleString() + '</b> ' + esc(t('decIn')) + ' ' + esc(t('fromN')) + ' ' + cs.length + ' ' + esc(t('aggCountries')) + '.</li>' +
      (n ? '<li>' + esc(t('outcomes')) + ': ' + esc(t('won')) + ' ' + won + pctOf(won, n) + ', ' + esc(t('lost')) + ' ' + lost + pctOf(lost, n) + ', ' + esc(t('other')) + ' ' + other + pctOf(other, n) + '.</li>' : '');
    var ds = Object.keys(dec).sort();
    if (ds.length) h += '<li>' + esc(t('byPeriod')) + ': ' + ds.map(function (d) { return d + '–' + (+d + 9) + ': ' + dec[d]; }).join(' · ') + '</li>';
    h += '</ul>';
    var tk = Object.keys(tags).sort(function (a, b) { return tags[b] - tags[a]; }).slice(0, 8);
    if (tk.length) h += '<p class="ai-k"><b>' + esc(t('topTopics')) + ':</b> ' + tk.map(function (k) { return esc(T[L].topics[k] || k) + ' ' + tags[k] + pctOf(tags[k], n); }).join(' · ') + '</p>';
    if (cs.length > 1) h += '<details class="ai-more"><summary>' + esc(t('perCountry')) + '</summary><p class="ai-k">' + cs.map(function (c) { return esc(nm(c)) + ' ' + per[c]; }).join(' · ') + '</p></details>';
    h += methodP(sub(t('mDec'), {n: n.toLocaleString(), where: where, topic: tp ? sub(t('mTopic'), {t: tname}) : ''}));
    // Between two or three named countries: the corridor figures that link them, first.
    if (codes.length <= 3) {
      var cf = (agg.st || []).filter(function (r) {
        return codes.indexOf(r.c) >= 0 && codes.some(function (o) { return o !== r.c && agg.names[o] && r.en.indexOf(agg.names[o][0]) >= 0; });
      });
      if (cf.length) h = h.replace('<h4', '<h4 class="ai-h">' + esc(t('figs')) + '</h4><ul class="ai-tr">' + cf.map(function (r) {
        return '<li><b>' + esc(nm(r.c)) + ' · ' + esc(L === 'id' && r.id ? r.id : r.en) + ':</b> ' + esc(fmt(r.v, 'persons')) + ' (' + esc(r.y) + '). <span class="ai-k">' + esc(t('source')) + ': ' + esc(r.src) + (r.n ? '. ' + esc(r.n) : '') + '</span></li>';
      }).join('') + '</ul>' + '<p class="ai-k">' + esc(t('figsNote')) + '</p><h4');
    }
    // Treaties
    var inGroup = codes.filter(function (c) { return agg.names[c]; }), isWorld = where === t('world');
    var treat = CORE_TREATIES.map(function (k) {
      var r = inGroup.filter(function (c) { return (agg.rat[c] || []).indexOf(k) >= 0; });
      // For the whole world there is no fixed list of states to divide by, so only the count is given.
      return '<li>' + esc(T[L].tr[k]) + ': ' + esc(t('ratBy')) + ' <b>' + r.length + '</b> ' + (isWorld ? '' : esc(t('ofThe')) + ' ' + inGroup.length + ' ') + esc(t('states')) +
        (r.length && r.length <= 15 ? ' <span class="ai-k">(' + r.map(nm).sort().map(esc).join(', ') + ')</span>' : '') + '</li>';
    }).join('');
    h += '<h4 class="ai-h">' + esc(t('treatiesIn')) + '</h4><ul class="ai-tr">' + treat + '</ul>' + methodP(t('mRat'));
    // Coded rules for the topic (or matching the question's words), with a treaty cross-check when one is named
    var nq = norm(q), ws = words(q);
    var inst = (nq.match(/ (c\d{2,3}|icrmw) /) || [])[1];
    var instKey = inst ? (inst === 'icrmw' ? 'ICRMW' : 'C' + ('000' + inst.slice(1)).slice(-3)) : '';
    var rules = (agg.rules || []).filter(function (f) {
      if (tp && f.t.indexOf(tp) < 0) return false;
      if (!tp && !score({}, [], ws, f.f + ' ' + f.fi + ' ' + f.g)) return false;
      return Object.keys(f.lv).some(function (v) { return f.lv[v].c.some(function (c) { return codes.indexOf(c) >= 0; }); });
    });
    // Rules whose names match the question first, then those coded for the most countries.
    var wq = words(q.replace(/labour/gi, 'labor')).filter(function (w) { return !tp || (TOPIC_WORDS[tp] || '').split(' ').indexOf(w) < 0; }), ncoded = function (f) { var k = 0; Object.keys(f.lv).forEach(function (v) { k += f.lv[v].c.filter(function (c) { return codes.indexOf(c) >= 0; }).length; }); return k; };
    rules = rules.map(function (f) { return {f: f, s: score({}, [], wq, f.f + ' ' + f.fi) * 100 + ncoded(f)}; })
      .sort(function (a, b) { return b.s - a.s; }).map(function (x) { return x.f; }).slice(0, 6);
    if (rules.length) {
      h += '<h4 class="ai-h">' + esc(t('rulesIn')) + '</h4>' + rules.map(function (f) {
        var lv = ['2', '1', '0'].filter(function (v) { return f.lv[v]; }), tot = 0;
        var line = function (filter) {
          return lv.map(function (v) {
            var cc = f.lv[v].c.filter(function (c) { return codes.indexOf(c) >= 0 && filter(c); });
            return cc.length ? '<li>' + esc(f.lv[v].l) + ': <b>' + cc.length + '</b> <span class="ai-k">(' + cc.map(nm).sort().map(esc).join(', ') + ')</span></li>' : '';
          }).join('');
        };
        lv.forEach(function (v) { tot += f.lv[v].c.filter(function (c) { return codes.indexOf(c) >= 0; }).length; });
        var cross = instKey ? '<p class="ai-k">' + esc(t('amongRat')) + ' ' + esc(instKey) + ':</p><ul class="ai-tr">' + (line(function (c) { return (agg.rat[c] || []).indexOf(instKey) >= 0; }) || '<li>0</li>') + '</ul>' : '';
        return '<article class="ai-card"><p class="ai-t"><b>' + esc(L === 'id' && f.fi ? f.fi : f.f) + '</b></p><p class="ai-k">' + esc(f.g) + ' · ' + tot + ' ' + esc(t('coded')) + '</p><ul class="ai-tr">' + line(function () { return true; }) + '</ul>' + cross +
          '<p class="ai-m"><a href="' + esc(f.db) + '">' + esc(t('page')) + ' →</a></p></article>';
      }).join('') + methodP(t('mRule'));
    }
    h += '<p class="ai-none">' + esc(t('aggNote')) + '</p>' + nextSteps(q);
    out.innerHTML = h;
  }
  function rImpl(r) {
    return '<article class="ai-card"><p class="ai-t"><b>' + esc(r.ins) + ':</b> ' + esc(r.st) + '</p>' + (r.dm ? '<p class="ai-k">' + esc(r.dm) + '</p>' : '') +
      (r.n ? '<details><summary>' + esc(t('details')) + '</summary><p>' + esc(r.n) + '</p></details>' : '') + '</article>';
  }
  function rDev(r) {
    var x = lang() === 'id' && r.xi ? r.xi : r.x;
    return '<article class="ai-card"><p class="ai-k">' + esc(r.d) + '</p><p class="ai-d">' + esc(x) + '</p><p class="ai-m"><a href="' + esc(r.p) + '">' + esc(t('page')) + ' →</a></p></article>';
  }
  function rNorm(r) {
    var u = r.u ? '<a href="' + esc(r.u) + '" target="_blank" rel="noopener">' + esc(t('official')) + ' ↗</a>' : '';
    var pg = r.p ? (u ? ' · ' : '') + '<a href="' + esc(r.p) + '">' + esc(t('page')) + ' →</a>' : '';
    return '<article class="ai-card"><p class="ai-t"><b>' + esc(r.nm) + '</b>' + (r.y ? ' (' + esc(r.y) + ')' : '') + '</p><p class="ai-k">' + esc(r.fa) + (r.ci ? ' · ' + esc(r.ci) : '') + '</p>' +
      (r.pv ? '<p class="ai-d">' + esc(r.pv) + '</p>' : '') + (u || pg ? '<p class="ai-m">' + u + pg + '</p>' : '') + '</article>';
  }
  // The core migrant-worker treaties are listed for every country, joined or not (the ratification
  // data lists every state that has joined them, so a missing row means "not joined").
  var CORE_TREATIES = ['ICRMW', 'C097', 'C143', 'C189', 'C190'];
  function treatyBlock(c, data) {
    var got = {}, L = lang();
    (data.treaties || []).forEach(function (r) { got[r.k] = r; });
    var keys = CORE_TREATIES.concat(Object.keys(got).filter(function (k) { return CORE_TREATIES.indexOf(k) < 0; }));
    var li = keys.map(function (k) {
      var r = got[k], name = T[L].tr[k] || k, st;
      if (!r) st = '<span class="ai-warn">' + esc(t('notJoined')) + '</span>';
      else if (r.st === 'signed') st = esc(t('signedOnly'));
      else st = '<span class="ai-ok">' + esc(t('joined')) + (r.d ? ' ' + esc(r.d) : '') + '</span>' + (r.b === 'no' ? ' (' + esc(t('notYet')) + ')' : '');
      return '<li>' + esc(name) + ': ' + st + (r && r.u ? ' <a href="' + esc(r.u) + '" target="_blank" rel="noopener">' + esc(t('source')) + ' ↗</a>' : '') + '</li>';
    }).join('');
    var rat = page('ratifications') ? '<p class="ai-m"><a href="/ratifications/">' + esc(t('ratPage')) + ' →</a></p>' : '';
    return '<h4 class="ai-h">' + esc(t('treaties')) + '</h4><ul class="ai-tr">' + li + '</ul>' + rat;
  }
  function page(p) { return INDEX && (INDEX.pages || []).indexOf(p) >= 0; }
  function nextSteps(q) {
    var more = '';
    if (page('search') && q) more += '<a href="/search/?q=' + encodeURIComponent(q) + '">' + esc(t('searchAll')) + ' →</a>';
    if (page('rights-checklist')) more += '<a href="/rights-checklist/">' + esc(t('checklist')) + ' →</a>';
    if (page('field-guide')) more += '<a href="/field-guide/">' + esc(t('guide')) + ' →</a>';
    if (page('international-standards')) more += '<a href="/international-standards/">' + esc(t('stdPage')) + ' →</a>';
    return '<h4 class="ai-h">' + esc(t('next')) + '</h4><p class="ai-next"><a href="#wiz">' + esc(t('wiz')) + ' →</a><a href="/legal-help/">' + esc(t('finder')) + ' →</a><a href="/legal-clinic/what-works/">' + esc(t('works')) + ' →</a>' + more + '</p>';
  }

  function rank(items, topics, ws, textOf, extra) {
    return items.map(function (r) { return {r: r, s: score(r, topics, ws, textOf(r)) + (extra ? extra(r) : 0)}; })
      .filter(function (x) { return !topics.length || x.s >= 5; })
      .sort(function (a, b) { return b.s - a.s; }).map(function (x) { return x.r; });
  }

  function answer(q, forceCountry, forceTopic) {
    var out = box.querySelector('.ai-out');
    out.innerHTML = '<p class="ai-wait">' + esc(t('loading')) + '</p>';
    q = casual(q);
    loadIndex().then(function () {
      var nq0 = norm(q);
      var isRank = RANKQ.test(nq0), isChance = CHANCEQ.test(nq0);
      var regionTreaty = findRegion(nq0) && /ratif|treaty|treaties|convention|konvensi|perjanjian/.test(nq0);
      var kafala = / (kafala|kafeel|sponsorship system) /.test(nq0) && !findCountry(q);
      if (!forceCountry && (NUMBERS.test(nq0) || isRank || isChance || regionTreaty || kafala)) {
        var rg = findRegion(nq0), named = findCountries(q).filter(function (c) { return c !== 'ID' || / indonesia /.test(nq0); });
        if (rg || named.length > 1 || !findCountry(q, true)) {
          var codes, where;
          if (named.length > 1 && !rg) { codes = named; where = named.map(function (c) { return INDEX.countries[c][lang()]; }).join(', '); }
          else if (rg && rg !== 'world') { codes = REGION_SETS[rg].split(' '); where = T[lang()].regions[rg]; }
          else if (kafala) { codes = REGION_SETS.gulf.split(' '); where = T[lang()].regions.gulf; rg = 'gulf'; }
          return loadAgg().then(function (agg) {
            if (!codes) { codes = Object.keys(agg.names); where = t('world'); }
            var tps = kafala ? ['employer'] : findTopics(nq0.replace(/ (gulf|teluk|africa|afrika|pacific|pasifik|europe|eropa) /g, ' '));
            LAST = {q: q, c: null, topic: undefined};
            count('event/ask/stats/' + (rg || 'set') + '/' + (tps[0] || 'general'));
            renderAgg(out, q, codes, where, tps, agg);
            if (isRank || isChance) out.insertAdjacentHTML('afterbegin', '<p class="ai-none">' + esc(t(isRank ? 'noRank' : 'chances')) + '</p>');
          });
        }
      }
      var c = forceCountry || findCountry(q);
      var topics = forceTopic === '' ? [] : forceTopic ? [forceTopic] : findTopics(c ? dropCountry(q, c) : q);
      LAST = {q: q, c: c, topic: forceTopic};
      if (!c) { return loadIntl().then(function (intl) { showCountryPicker(out, topics, q, intl); }); }
      count('event/ask/' + c + '/' + (topics[0] || 'general'));
      return Promise.all([loadCountry(c), loadIntl()]).then(function (x) { render(out, q, c, topics, x[0], x[1]); });
    }).catch(function () { out.innerHTML = '<p class="ai-wait">' + esc(t('failed')) + '</p>'; });
  }

  function showCountryPicker(out, topics, q, intl) {
    var main = ['MY', 'SG', 'HK', 'TW', 'KR', 'JP', 'SA', 'AE', 'QA', 'KW', 'BN', 'TH', 'ID'];
    var L = lang(), cs = INDEX.countries;
    var btn = function (c) { return cs[c] ? chip(cs[c][L], 'data-c="' + c + '"') : ''; };
    var others = Object.keys(cs).filter(function (c) { return main.indexOf(c) < 0; }).sort(function (a, b) { return cs[a][L].localeCompare(cs[b][L]); });
    out.innerHTML = '<p class="ai-q">' + esc(t('which')) + '</p><div class="ai-chips">' + main.map(btn).join('') + '</div>' +
      '<details class="ai-more"><summary>' + esc(t('more')) + '</summary><div class="ai-chips">' + others.map(btn).join('') + '</div></details>';
    // Without a country we can still show the international rules that match the question
    // ("what is C189", "konvensi pekerja migran").
    var ws = words(q || ''), qn0 = norm(q || '');
    var foundIntl = false;
    // About the tool itself
    if (/ (imr|who are you|siapa kamu|siapa anda|what is this|apa ini|tanya imr|ask imr) /.test(qn0)) {
      out.insertAdjacentHTML('afterbegin', '<p class="ai-none">' + esc(t('about')) + '</p>');
      out.dataset.topics = ''; return;
    }
    // A worker's own situation ("saya dipukul majikan", "I was not paid"): ask for the country and show
    // help that works across borders, not international treaties.
    var aboutIntl = /convention|konvensi|treaty|treaties|perjanjian|protocol|protokol|declaration|deklarasi|compact|charter|piagam| ilo | icrmw | gcm |international|internasional| un | pbb |standard|standar|asean| c\d{2,3} |kafala/.test(qn0);
    var personal = !aboutIntl && (topics.length > 0 || / (saya|aku|sy|ku|gue|gw|i|my|me|mine|kami|we|our|friend|teman|suami|istri|anak|keluarga|family) /.test(qn0) || / (hak|rights|help|tolong|bantuan) /.test(qn0) || (topics.length && ws.length <= 2));
    if (personal) {
      var cross = INDEX.cross || [];
      out.insertAdjacentHTML('afterbegin', (URGENT.test(qn0) ? '<p class="ai-none ai-urgent">' + esc(t('urgent')) + '</p>' : '') + '<p class="ai-none">' + esc(t('personal')) + '</p>' + (cross.length ? '<div class="ai-list">' + cross.map(rHelp).join('') + '</div>' : ''));
      out.insertAdjacentHTML('beforeend', nextSteps(q));
      out.dataset.topics = topics.join(','); return;
    }
    if (intl && aboutIntl && (topics.length || ws.length)) {
      var norms = rank(intl.norms || [], topics, ws, function (r) { return r.nm + ' ' + r.ci + ' ' + r.pv; }, function (r) { return r.w / 100 + 3 * score({}, [], words(q, true), r.nm + ' ' + (r.al || '')); })
        .filter(function (r) { return topics.length || score(r, [], ws, r.nm + ' ' + r.ci + ' ' + r.pv) > 0; });
      // ILO, ICRMW and GCM provisions whose names match the question ("ICRMW article 25", "GCM objective 6")
      var S = intl.standards || {}, L = lang();
      var qn = norm(q || ''), nums = qn.match(/ \d{1,3}(?= )/g) || [];
      var fams = {ilo: / ilo | c\d{2,3} /, icrmw: / icrmw |migrant workers convention|konvensi pekerja migran/, gcm: / gcm |global compact/};
      var stds = Object.keys(S).map(function (k) { return {k: k, x: S[k]}; }).filter(function (o) {
        var fam = o.k.split('-')[0].toLowerCase(), num = (o.k.match(/\d+/) || [''])[0].replace(/^0+/, '');
        if (fams[fam] && fams[fam].test(qn) && num && nums.some(function (x) { return x.trim() === num; })) return true;
        return ws.length > 1 && score({}, [], ws, o.k.replace(/-/g, ' ') + ' ' + o.x.en + ' ' + o.x.id) >= 2;
      }).slice(0, 8);
      var stdHtml = stds.length ? '<h4 class="ai-h">' + esc(t('stds').replace(/:$/, '')) + ' <span>' + stds.length + '</span></h4><ul class="ai-tr">' +
        stds.map(function (o) { return '<li><a href="/international-standards/">' + esc(o.k.replace(/^ILO-/, 'ILO ').replace(/-/, ' ')) + '</a>: ' + esc(L === 'id' ? o.x.id || o.x.en : o.x.en) + '</li>'; }).join('') + '</ul>' : '';
      foundIntl = norms.length > 0 || stds.length > 0;
      out.innerHTML += list('intl', norms, rNorm, 3) + stdHtml + nextSteps(q);
    }
    if (!topics.length && !foundIntl && q) out.insertAdjacentHTML('afterbegin', '<p class="ai-none">' + esc(t('notFound')) + '</p>' + nextSteps(q));
    out.dataset.topics = topics.join(',');
  }

  function render(out, q, c, topics, data, intl) {
    var L = lang(), co = INDEX.countries[c], ws = words(q);
    var cname = norm(co.en + ' ' + co.id + ' ' + co.a).trim().split(' ');
    ws = ws.filter(function (w) { return cname.indexOf(w) < 0; });
    var rules = rank(data.rules, topics, ws, function (r) { return r.g + ' ' + r.f + ' ' + r.fi + ' ' + r.n; }, function (r) { return r.e === 'P' ? 0.5 : 0; });
    var laws = rank(data.laws, topics, ws, function (r) { return r.ti + ' ' + r.tp; });
    var decs = rank(data.decisions, topics, ws, function (r) { return r.nm + ' ' + r.pe + ' ' + r.pi; },
      function (r) { return (r.oc === 'won' || r.oc === 'lost' ? 1 : 0) + (r.pe ? 0.5 : 0) + (parseInt(r.d, 10) || 0) / 10000; });
    var impl = rank(data.impl || [], topics, ws, function (r) { return r.ins + ' ' + r.n + ' ' + r.dm; });
    var dev = topics.length ? rank(data.dev || [], topics, ws, function (r) { return r.x + ' ' + r.xi; }) : (data.dev || []);
    var crg = co.rg || '';
    var norms = rank(((intl && intl.norms) || []).filter(function (r) { return !r.rg || r.rg === crg; }), topics, ws,
      function (r) { return r.nm + ' ' + r.ci + ' ' + r.pv; }, function (r) { return r.w / 100 + 3 * score({}, [], words(q, true), r.nm + ' ' + (r.al || '')); });
    if (!topics.length) norms = norms.slice(0, 10);  // without a topic, only the weightiest few
    var help = data.help.concat(INDEX.cross || []);
    var narrowed = topics.length > 0;
    var empty = narrowed && !rules.length && !laws.length && !decs.length && !impl.length && !dev.length;
    if (empty) {
      rules = rank(data.rules, [], ws, function (r) { return r.f; });
      laws = data.laws.slice(); decs = rank(data.decisions, [], [], function () { return ''; }, function (r) { return (r.pe ? 1 : 0) + (r.oc === 'won' ? 1 : 0); });
    }
    // topic chips available for this country
    var avail = {};
    data.rules.concat(data.laws, data.decisions, data.impl || [], data.dev || []).forEach(function (r) { (r.t || []).forEach(function (x) { avail[x] = (avail[x] || 0) + 1; }); });
    var tchips = chip(t('anyTopic'), 'data-t=""', !narrowed) + Object.keys(T[L].topics).filter(function (k) { return avail[k]; })
      .map(function (k) { return chip(T[L].topics[k], 'data-t="' + k + '"', topics[0] === k); }).join('');
    var head = '<p class="ai-q">' + esc(t('understood')) + ' <b>' + esc(co[L]) + '</b> · <b>' + esc(narrowed ? T[L].topics[topics[0]] || topics[0] : t('anyTopic')) + '</b></p>' +
      '<details class="ai-more"' + (narrowed ? '' : ' open') + '><summary>' + esc(t('changeTopic')) + '</summary><div class="ai-chips" data-for="' + c + '">' + tchips + '</div></details>';
    var body = '';
    if (!data.rules.length && !data.laws.length && !data.decisions.length && !(data.impl || []).length && !(data.dev || []).length) body = '<p class="ai-none">' + esc(t('noneAtAll')) + '</p>';
    else if (empty) body = '<p class="ai-none">' + esc(t('none')) + '</p>';
    // Questions about treaties, or about courts and cases, get that part first.
    var nq = norm(q);
    var aboutTreaty = /ratif|treaty|treaties|convention|konvensi|perjanjian|icrmw| c\d{2,3} /.test(nq);
    var aboutCourt = /court|judge|decision|ruling|judgment|case|putusan|pengadilan|hakim|kasus|perkara|mahkamah/.test(nq);
    var parts = [list('rules', rules, rRule, 3), list('laws', laws, rLaw, 3), list('decisions', decs, rDec, 3), treatyBlock(c, data)];
    // "How many", "berapa", "statistik", "percentage", "compare": numbers first, with their sources.
    var isChance = CHANCEQ.test(nq), isRank = RANKQ.test(nq);
    var aboutNumbers = isChance || NUMBERS.test(nq);
    if (aboutTreaty) parts.unshift(parts.pop());
    else if (aboutCourt) parts.unshift(parts.splice(2, 1)[0]);
    var urgent = URGENT.test(nq);
    var wantsHelp = /\b(?:nomor|number|hotline|phone|telepon|telpon|contact|kontak|alamat|address|where can i|di mana|dimana|kemana|ke mana|kbri|kjri|embassy|kedutaan|konsulat|lawyer|pengacara|bantuan hukum|legal aid|free legal)\b/.test(nq);
    if (urgent) {
      // Hotlines with a phone number first.
      var hl = help.slice().sort(function (a, b) { return ((b.tel || []).length ? 1 : 0) - ((a.tel || []).length ? 1 : 0); });
      parts.unshift('<p class="ai-none ai-urgent">' + esc(t('urgent')) + '</p>' + list('help', hl, rHelp, 4));
      help = [];
    }
    else if (wantsHelp && help.length) { parts.unshift(list('help', help, rHelp, 4)); help = []; }
    if (aboutNumbers && !urgent) parts.unshift(statsBlock(data, topics, decs, c));
    if (isChance) parts.unshift('<p class="ai-none">' + esc(t('chances')) + '</p>');
    else if (isRank) parts.unshift('<p class="ai-none">' + esc(t('noRank')) + '</p>');
    body += parts.join('') +
      list('impl', impl, rImpl, 2) + list('dev', dev, rDev, 3) + list('intl', norms, rNorm, 3) + list('help', help, rHelp, 3) + nextSteps(q);
    out.innerHTML = head + body;
    out.dataset.c = c;
  }

  // ---------- page shell ----------
  function shell() {
    var L = lang();
    box.innerHTML =
      '<div class="ai-in"><p class="ai-eb">' + esc(t('eyebrow')) + '</p><h2 id="ai-h2">' + esc(t('title')) + '</h2><p class="ai-sub">' + esc(t('sub')) + '</p>' +
      '<form class="ai-form" role="search"><label class="ai-sr" for="ai-q">' + esc(t('title')) + '</label><input id="ai-q" type="search" autocomplete="off" enterkeyhint="search" placeholder="' + esc(t('ph')) + '">' +
      '<button type="submit">' + esc(t('ask')) + '</button></form>' +
      '<p class="ai-try">' + esc(t('tryq')) + '</p><div class="ai-chips ai-ex">' + T[L].examples.map(function (e) { return chip(e, 'data-q="' + esc(e) + '"'); }).join('') + '</div>' +
      '<p class="ai-note">' + esc(t('note')) + '</p><div class="ai-out" aria-live="polite"></div></div>';
  }
  shell();
  box.addEventListener('submit', function (e) {
    e.preventDefault();
    var q = box.querySelector('#ai-q').value.trim(); if (q) answer(q);
  });
  box.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.hasAttribute('data-q')) { box.querySelector('#ai-q').value = b.dataset.q; answer(b.dataset.q); }
    else if (b.hasAttribute('data-c')) { var out = box.querySelector('.ai-out'); var tp = (out.dataset.topics || '').split(',')[0]; answer(LAST ? LAST.q : '', b.dataset.c, tp || ''); }
    else if (b.hasAttribute('data-t')) { answer(LAST ? LAST.q : '', b.closest('[data-for]').dataset.for, b.dataset.t); }
    else if (b.hasAttribute('data-all')) { var r = b.previousElementSibling; r.hidden = false; b.remove(); }
  });
  // Follow the page language (the Clinic's own buttons or the site switch change <html lang>).
  var cur = lang();
  new MutationObserver(function () {
    if (lang() === cur) return; cur = lang();
    var q = box.querySelector('#ai-q').value; shell(); box.querySelector('#ai-q').value = q;
    if (LAST) answer(LAST.q, LAST.c, LAST.topic);
  }).observe(document.documentElement, {attributes: true, attributeFilter: ['lang']});
})();
