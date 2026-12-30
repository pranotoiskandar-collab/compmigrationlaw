/* "What brings you here?" — the site put in order for each kind of visitor.

   What it does, in plain words:
   - The homepage "Start here" box asks the visitor what brings them here: help with work
     abroad, casework, teaching or research, study, policy work, reporting, or supporting IMR.
   - Choosing opens the first of that visitor's places straight away (for example "I want to support
     IMR" opens /support/). A suggestion they accept while reading leaves them on their page.
   - After they choose, the homepage shows a short "desk" for that visitor (the three places
     most useful to them first, then more), and moves the homepage sections that matter most
     to them nearer the top. Nothing is hidden: every section and every page stays.
   - On every page, a small "Here for" switch sits in the main menu, the menu links meant
     for them get a small mark, and a "Next, for you" band before the footer suggests three
     more pages. On a few kinds of page a one-line note helps (for example, a worker reading a
     research page is pointed to free help).
   - The choice is saved only in this browser (localStorage "imr-role"). No account, no name.
     GoatCounter counts, without names, how many visitors pick each option (event/role/...).
   - A link can choose for the visitor: theimr.org/?for=academic (see ALIASES), so a flyer for
     lecturers can open the site already arranged for them.
   - If the visitor has not chosen, the site may suggest one, once: when they arrive from a
     university or government website, or after they have read several pages of one kind.
     It only asks; it never chooses for them.
   - On a first visit to the homepage, the question opens in a window over the page and the visitor
     answers before going on ("Just looking around" and "Get help now" count as answers). See askFirst().
   - English and Indonesian are both here; the text follows the site language switch.
   - Without JavaScript, the three original "Start here" doors stay as they were.

   Added by tools/visitor_roles.py at publish time (one <script> tag on every page). */
(function () {
  'use strict';
  var KEY = 'imr-role', SEEN = 'imr-role-seen', ASKED = 'imr-role-asked';
  var doc = document, root = doc.documentElement;
  var PATH = location.pathname.replace(/index\.html$/, '');
  var HOME = PATH === '/' || PATH === '/id/';

  function store(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} }
  function load(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lang() { return (root.getAttribute('lang') || 'en').slice(0, 2) === 'id' ? 'id' : 'en'; }
  function t(x) { return typeof x === 'string' ? x : (x[lang()] || x.en); }
  function low(s) { return s.charAt(0).toLowerCase() + s.slice(1); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]; }); }
  function count(path, title) {
    try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({path: path, title: title, event: true}); } catch (e) {}
  }

  /* ---------- The roles ----------
     For each role: who it is (label), what the desk is called (title), why the site matters to them
     (why), the three places to start (lead: href, name, what it gives them), more places (more),
     the homepage sections to bring up, in order (order: keys from SECTIONS below) and one-line
     notes for some kinds of page (notes: path pattern, text, link). */
  var L = function (en, id) { return {en: en, id: id}; };
  var ROLES = [
    {key: 'worker', mark: 'I',
      label: L('I need help with work abroad, for me or my family', 'Saya mencari bantuan untuk bekerja di luar negeri, bagi saya atau keluarga'),
      short: L('Help with work abroad', 'Bantuan kerja di luar negeri'),
      title: L('Help with work abroad, free of charge', 'Bantuan untuk bekerja di luar negeri, tanpa biaya'),
      why: L('Most problems abroad start small: a passport kept, wages late, a contract changed. Knowing your rights early, and knowing who to call, can stop them growing.',
        'Sebagian besar masalah di luar negeri berawal kecil: paspor ditahan, gaji terlambat, kontrak diubah. Mengetahui hak anda sejak awal, dan tahu siapa yang dapat dihubungi, dapat mencegah masalah itu membesar.'),
      lead: [
        ['/help/', L('Get help now', 'Dapatkan bantuan sekarang'), L('Emergency numbers by country, then free help.', 'Nomor darurat per negara, lalu bantuan gratis.')],
        ['/legal-help/', L('Find free legal assistance', 'Cari bantuan hukum gratis'), L('Organisations near you that help migrant workers, at no cost.', 'Lembaga di dekat anda yang membantu pekerja migran, tanpa biaya.')],
        ['/rights-checklist/', L('Know your rights before you go', 'Ketahui hak anda sebelum berangkat'), L('A short checklist for your destination country.', 'Daftar periksa singkat untuk negara tujuan anda.')]],
      more: [
        ['/legal-clinic/problems/', L('Common problems: what to do', 'Masalah umum: apa yang harus dilakukan')],
        ['/legal-clinic/#ask-imr', L('Ask IMR a question', 'Tanya IMR')],
        ['/laws/', L('Laws in plain words', 'Undang-undang dalam bahasa sederhana')],
        ['/legal-clinic/trafficking-check/', L('Could this be trafficking? Self-check', 'Apakah ini perdagangan orang? Periksa sendiri')],
        ['/legal-clinic/after-return.html', L('Getting your rights after you return', 'Memperoleh hak anda setelah pulang')],
        ['/app/', L('Use IMR on your phone, even without signal', 'Gunakan IMR di ponsel, bahkan tanpa sinyal')]],
      order: ['journey', 'questions', 'clinic', 'story', 'map'],
      notes: [[/^\/(court-decisions|migration-law|migration-policies|codebook|open-data|data-quality|ratifications|international-standards|government-hate-speech)\//,
        L('This page is written mainly for researchers. For help with your own situation, start here:', 'Halaman ini terutama ditulis untuk peneliti. Untuk bantuan atas situasi anda sendiri, mulailah dari sini:'),
        '/help/', L('Get help now', 'Dapatkan bantuan sekarang')]]},
    {key: 'helper', mark: 'II',
      label: L('I help migrant workers with their cases', 'Saya mendampingi pekerja migran dalam perkara mereka'),
      short: L('Casework', 'Pendampingan perkara'),
      title: L('Arguments, forums and tools for your cases', 'Argumen, forum, dan alat untuk perkara anda'),
      why: L('A court somewhere has probably met your client\u2019s problem before. Seeing what it accepted, and where else a case can go, saves weeks of searching.',
        'Kemungkinan besar sebuah pengadilan di suatu tempat pernah menghadapi masalah klien anda. Melihat apa yang diterimanya, dan ke mana lagi sebuah perkara dapat dibawa, menghemat waktu pencarian berminggu-minggu.'),
      lead: [
        ['/court-decisions/#argument', L('Arguments courts accepted or rejected', 'Argumen yang diterima atau ditolak pengadilan'), L('Grouped by issue, with the decisions behind each.', 'Dikelompokkan menurut isu, dengan putusan di balik masing-masing.')],
        ['/legal-clinic/', L('Prepare a rights communication', 'Siapkan komunikasi hak'), L('Draft a complaint to a UN or regional body, checked with our team.', 'Susun pengaduan ke badan PBB atau kawasan, diperiksa bersama tim kami.')],
        ['/legal-clinic/what-works/', L('What works where', 'Apa yang berhasil di mana'), L('Which routes have worked, country by country.', 'Jalur mana yang pernah berhasil, negara demi negara.')]],
      more: [
        ['/gcc/mechanisms/', L('Where to take a case: Gulf States', 'Ke mana membawa perkara: Negara-negara Teluk')],
        ['/east-asia/mechanisms/', L('Where to take a case: East Asia', 'Ke mana membawa perkara: Asia Timur')],
        ['/field-guide/', L('Field staff handbook', 'Buku saku pendamping lapangan')],
        ['/country-sheets/', L('Country sheets to print and share', 'Lembar negara untuk dicetak dan dibagikan')],
        ['/legal-help/', L('Refer someone to free legal assistance', 'Rujuk seseorang ke bantuan hukum gratis')],
        ['/support/#organisations', L('Work with IMR as a partner group', 'Bekerja sama dengan IMR sebagai lembaga mitra')]],
      order: ['questions', 'clinic', 'story', 'map', 'databases'],
      notes: [[/^\/court-decisions\/d\//,
        L('Building a case? See how courts treated the same argument elsewhere:', 'Sedang menyusun perkara? Lihat bagaimana pengadilan lain menanggapi argumen yang sama:'),
        '/court-decisions/#argument', L('Arguments courts accepted or rejected', 'Argumen yang diterima atau ditolak pengadilan')]]},
    {key: 'academic', mark: 'III',
      label: L('I teach or do research', 'Saya mengajar atau meneliti'),
      short: L('Teaching and research', 'Pengajaran dan penelitian'),
      title: L('Open data, methods and courses', 'Data terbuka, metode, dan mata kuliah'),
      why: L('Most comparative work on migration law still looks at a handful of Western courts. Here every figure traces back to a source you can check: cite it, teach with it, or question it.',
        'Sebagian besar kajian perbandingan hukum migrasi masih bertumpu pada segelintir pengadilan Barat. Di sini setiap angka dapat ditelusuri ke sumber yang dapat anda periksa: kutip, ajarkan, atau pertanyakan.'),
      lead: [
        ['/open-data/', L('Open data and API', 'Data terbuka dan API'), L('Every database as CSV and JSON, with a DOI to cite.', 'Setiap basis data dalam CSV dan JSON, dengan DOI untuk dikutip.')],
        ['/codebook/', L('The IMR Codebook', 'Buku Kode IMR'), L('How each decision is read and coded, field by field.', 'Bagaimana setiap putusan dibaca dan dikode, kolom demi kolom.')],
        ['/courses/coding-law-across-traditions/', L('Teach: Coding Law across Traditions', 'Mengajar: Coding Law across Traditions'), L('A sixteen-week open course you can adapt to any country.', 'Mata kuliah terbuka enam belas minggu yang dapat disesuaikan untuk negara mana pun.')]],
      more: [
        ['/court-decisions/', L('Court decisions', 'Putusan pengadilan')],
        ['/migration-law/', L('Migration Law Atlas', 'Atlas Hukum Migrasi')],
        ['/data-quality/', L('How we check our data', 'Cara kami memeriksa data')],
        ['/research/', L('Saved searches and reading list', 'Pencarian tersimpan dan daftar bacaan')],
        ['/support/#research', L('Research or teach with IMR', 'Meneliti atau mengajar bersama IMR')],
        ['/publications.html', L('Publications', 'Publikasi')]],
      order: ['databases', 'map', 'charts', 'teaching', 'ideas', 'story'],
      notes: [[/^\/court-decisions\/d\//,
        L('Citing or coding this decision? Each field is defined in the codebook, and the data can be downloaded whole:', 'Mengutip atau mengode putusan ini? Setiap kolom dijelaskan dalam buku kode, dan datanya dapat diunduh utuh:'),
        '/codebook/', L('IMR Codebook', 'Buku Kode IMR')],
        [/^\/(legal-help|rights-checklist|help)\//,
          L('Using this in teaching or research? Our open data shows how these problems end in court:', 'Menggunakan ini untuk pengajaran atau penelitian? Data terbuka kami menunjukkan bagaimana masalah ini berakhir di pengadilan:'),
          '/open-data/', L('Open data', 'Data terbuka')]]},
    {key: 'student', mark: 'IV',
      label: L('I am studying law or migration', 'Saya mempelajari hukum atau migrasi'),
      short: L('Study', 'Belajar'),
      title: L('Learn the law from real cases', 'Belajar hukum dari perkara nyata'),
      why: L('Textbooks tell you what the law says. Court decisions show what happens to people when it is used. Reading them closely is how a good lawyer, or a good researcher, starts.',
        'Buku teks menjelaskan apa bunyi hukum. Putusan pengadilan menunjukkan apa yang terjadi pada manusia ketika hukum itu dipakai. Membacanya dengan cermat adalah awal seorang ahli hukum, atau peneliti, yang baik.'),
      lead: [
        ['/court-decisions/highlights/', L('Case of the month', 'Perkara bulan ini'), L('One real decision, explained in plain words.', 'Satu putusan nyata, dijelaskan dengan bahasa sederhana.')],
        ['/courses/', L('Open courses', 'Mata kuliah terbuka'), L('Law beyond the West, and how to code court decisions.', 'Hukum di luar Barat, dan cara mengode putusan pengadilan.')],
        ['/support/volunteer/', L('Volunteer with IMR', 'Menjadi relawan IMR'), L('Read and code decisions with a small international team.', 'Membaca dan mengode putusan bersama tim internasional yang kecil.')]],
      more: [
        ['/laws/', L('Laws in plain words', 'Undang-undang dalam bahasa sederhana')],
        ['/timeline/', L('How the law changed, country by country', 'Bagaimana hukum berubah, negara demi negara')],
        ['/compare/', L('Compare two countries', 'Bandingkan dua negara')],
        ['/international-standards/', L('International standards', 'Standar internasional')],
        ['/research/', L('Saved searches and reading list', 'Pencarian tersimpan dan daftar bacaan')],
        ['/codebook/', L('The IMR Codebook', 'Buku Kode IMR')]],
      order: ['teaching', 'story', 'questions', 'map', 'databases', 'ideas'],
      notes: [[/^\/court-decisions\/d\//,
        L('Writing a paper on this? The reading list and saved searches keep your sources in one place:', 'Sedang menulis makalah tentang ini? Daftar bacaan dan pencarian tersimpan menyimpan sumber anda di satu tempat:'),
        '/research/', L('Reading list', 'Daftar bacaan')]]},
    {key: 'policy', mark: 'V',
      label: L('I work on policy, in government or an international organisation', 'Saya menangani kebijakan, di pemerintahan atau organisasi internasional'),
      short: L('Policy work', 'Kebijakan'),
      title: L('The law across countries, side by side', 'Hukum lintas negara, berdampingan'),
      why: L('Policy is easier to get right when you can see how other countries wrote the same rule, and what their courts later made of it.',
        'Kebijakan lebih mudah dirumuskan dengan tepat bila anda dapat melihat bagaimana negara lain menulis aturan yang sama, dan bagaimana pengadilannya kemudian menafsirkannya.'),
      lead: [
        ['/compare/', L('Compare two countries', 'Bandingkan dua negara'), L('Laws and rules for any two countries, side by side.', 'Undang-undang dan aturan dua negara, berdampingan.')],
        ['/ratifications/', L('Ratification tracker', 'Pelacak ratifikasi'), L('Which treaties each country has joined, and when.', 'Perjanjian mana yang telah diikuti setiap negara, dan kapan.')],
        ['/international-standards/', L('International standards', 'Standar internasional'), L('ILO, UN and regional standards, linked to the national law.', 'Standar ILO, PBB, dan kawasan, ditautkan ke hukum nasional.')]],
      more: [
        ['/countries-of-origin/', L('Countries of origin', 'Negara asal')],
        ['/migration-policies/', L('Migration policies (not law)', 'Kebijakan migrasi (bukan hukum)')],
        ['/timeline/', L('How the law changed, country by country', 'Bagaimana hukum berubah, negara demi negara')],
        ['/coverage/', L('How complete is our data?', 'Seberapa lengkap data kami?')],
        ['/support/#organisations', L('Ask IMR for a country brief or a training', 'Minta ringkasan negara atau pelatihan dari IMR')],
        ['/impact/', L('Who uses IMR data', 'Siapa yang menggunakan data IMR')]],
      order: ['map', 'charts', 'databases', 'story', 'journey'],
      notes: [[/^\/(countries|corridors|id\/negara|id\/koridor)\//,
        L('Comparing with another country? Put any two side by side:', 'Membandingkan dengan negara lain? Sandingkan dua negara mana pun:'),
        '/compare/', L('Compare two countries', 'Bandingkan dua negara')]]},
    {key: 'press', mark: 'VI',
      label: L('I am writing a story or report', 'Saya sedang menulis berita atau laporan'),
      short: L('Reporting', 'Peliputan'),
      title: L('Stories behind the news, with sources', 'Kisah di balik berita, dengan sumbernya'),
      why: L('A raid, a death or a new rule makes one day of news. The court record shows whether it was a one-off or a pattern, and every entry here links to the official source.',
        'Sebuah razia, kematian, atau aturan baru menjadi berita sehari. Catatan pengadilan menunjukkan apakah itu kejadian tunggal atau sebuah pola, dan setiap entri di sini ditautkan ke sumber resminya.'),
      lead: [
        ['/court-decisions/highlights/', L('Case of the month', 'Perkara bulan ini'), L('A real decision, told plainly, ready to follow up.', 'Putusan nyata, diceritakan dengan sederhana, siap ditindaklanjuti.')],
        ['/updates/', L('What\u2019s new in the databases', 'Kabar terbaru basis data'), L('New decisions and laws, month by month.', 'Putusan dan undang-undang baru, bulan demi bulan.')],
        ['/data-quality/', L('How we check our data', 'Cara kami memeriksa data'), L('What our figures can and cannot show, before you quote them.', 'Apa yang dapat dan tidak dapat ditunjukkan angka kami, sebelum anda mengutipnya.')]],
      more: [
        ['/timeline/', L('How the law changed, country by country', 'Bagaimana hukum berubah, negara demi negara')],
        ['/compare/', L('Compare two countries', 'Bandingkan dua negara')],
        ['/materials/', L('Materials to download and share', 'Materi untuk diunduh dan dibagikan')],
        ['/coverage/', L('How complete is our data?', 'Seberapa lengkap data kami?')],
        ['/publications.html', L('Publications', 'Publikasi')],
        ['/contact.html', L('Contact the team', 'Hubungi tim')]],
      order: ['story', 'map', 'charts', 'questions', 'ideas'],
      notes: [[/^\/(court-decisions|migration-law|coverage|timeline)\//,
        L('Quoting a figure from this page? Please read what it can and cannot show:', 'Mengutip angka dari halaman ini? Mohon baca apa yang dapat dan tidak dapat ditunjukkannya:'),
        '/data-quality/', L('How we check our data', 'Cara kami memeriksa data')]]},
    {key: 'supporter', mark: 'VII',
      label: L('I want to support IMR or volunteer', 'Saya ingin mendukung IMR atau menjadi relawan'),
      short: L('Supporting IMR', 'Mendukung IMR'),
      title: L('Where your time or support goes', 'Ke mana waktu atau dukungan anda mengalir'),
      why: L('Thousands of decisions are still unread, and each one is a person\u2019s story. A few hours, or a small grant, turns them into help someone can use.',
        'Ribuan putusan masih belum terbaca, dan setiap putusan adalah kisah seseorang. Beberapa jam, atau hibah kecil, mengubahnya menjadi bantuan yang dapat dipakai orang.'),
      lead: [
        ['/support/', L('Work with us', 'Bekerja sama dengan kami'), L('Six ways to take part, each with one short form and a small first step.', 'Enam cara untuk ikut serta, masing-masing dengan satu formulir singkat dan satu langkah awal yang kecil.')],
        ['/support/volunteer/', L('Volunteer with IMR', 'Menjadi relawan IMR'), L('Read decisions in a language you know, from anywhere.', 'Membaca putusan dalam bahasa yang anda kuasai, dari mana saja.')],
        ['/impact/', L('What IMR has built, and who uses it', 'Apa yang telah dibangun IMR, dan siapa penggunanya'), L('The databases, tools and the people they reach.', 'Basis data, alat, dan orang-orang yang dijangkaunya.')]],
      more: [
        ['/people.html', L('The people behind IMR', 'Orang-orang di balik IMR')],
        ['/partners/', L('Show and share IMR data', 'Tampilkan dan bagikan data IMR')],
        ['/materials/', L('Materials to download and share', 'Materi untuk diunduh dan dibagikan')],
        ['/court-decisions/highlights/', L('Case of the month', 'Perkara bulan ini')],
        ['/updates/', L('What\u2019s new in the databases', 'Kabar terbaru basis data')],
        ['/contact.html', L('Contact the team', 'Hubungi tim')]],
      order: ['support', 'story', 'map', 'ideas', 'teaching'],
      notes: []}
  ];
  var BY = {}; ROLES.forEach(function (r) { BY[r.key] = r; });
  // Other words a link may use in ?for= (English and Indonesian).
  var ALIASES = {lecturer: 'academic', researcher: 'academic', dosen: 'academic', peneliti: 'academic', research: 'academic',
    lawyer: 'helper', ngo: 'helper', advokat: 'helper', lsm: 'helper', paralegal: 'helper', union: 'helper',
    family: 'worker', pekerja: 'worker', keluarga: 'worker', pmi: 'worker',
    mahasiswa: 'student', government: 'policy', pemerintah: 'policy', gov: 'policy', io: 'policy',
    journalist: 'press', media: 'press', jurnalis: 'press', donor: 'supporter', volunteer: 'supporter', relawan: 'supporter'};

  var UI = {
    start: L('Start here', 'Mulai dari sini'),
    ask: L('What brings you here?', 'Apa yang membawa anda ke sini?'),
    askSub: L('Choose one, and we will put what you need first. Every page stays open to everyone, and you can change this at any time.',
      'Pilih salah satu, dan kami akan menaruh apa yang anda perlukan di depan. Setiap halaman tetap terbuka untuk semua orang, dan pilihan ini dapat anda ubah kapan saja.'),
    privacy: L('Your choice is saved only in this browser. We count, without names, how many visitors choose each option.',
      'Pilihan anda hanya disimpan di peramban ini. Kami menghitung, tanpa nama, berapa pengunjung yang memilih setiap pilihan.'),
    modalSub: L('Choose one, and we will put what you need first. You can change it at any time, and every page stays open to everyone.',
      'Pilih salah satu, dan kami akan menaruh apa yang anda perlukan di depan. Pilihan ini dapat anda ubah kapan saja, dan setiap halaman tetap terbuka untuk semua orang.'),
    browsing: L('Just looking around', 'Sekadar melihat-lihat'),
    browsingWhat: L('The site as it is, the same for everyone', 'Situs apa adanya, sama untuk semua orang'),
    everyone: L('Just looking around: the same site for everyone', 'Sekadar melihat-lihat: situs yang sama untuk semua orang'),
    visiting: L('Here for', 'Di sini untuk'),
    change: L('Change', 'Ubah'),
    reset: L('Show the site for everyone', 'Tampilkan situs untuk semua orang'),
    alsoFor: L('Also for you', 'Juga untuk anda'),
    nextFor: L('Next, for you', 'Selanjutnya, untuk anda'),
    tailor: L('Tailor this site', 'Sesuaikan situs ini'),
    forYou: L('Suggested for you', 'Disarankan untuk anda'),
    done: L('The site is now arranged for: ', 'Situs kini disusun untuk: '),
    undone: L('The site is now the same for everyone.', 'Situs kini sama untuk semua orang.'),
    hintPre: L('Here for ', 'Di sini untuk '),
    yes: L('Yes, arrange the site', 'Ya, susun situsnya'),
    no: L('No, thank you', 'Tidak, terima kasih'),
    sugUni: L('You came from a university website. Are you here for teaching or research?', 'Anda datang dari situs universitas. Apakah anda di sini untuk mengajar atau meneliti?'),
    sugGov: L('You came from a government website. Are you here for policy work?', 'Anda datang dari situs pemerintah. Apakah anda di sini untuk urusan kebijakan?'),
    sugRead: L('You have been reading several pages like this. Would you like the site arranged for: ', 'Anda telah membaca beberapa halaman seperti ini. Ingin situs ini disusun untuk: ')
  };

  /* ---------- The choice ---------- */
  function current() { var k = load(KEY); return BY[k] ? BY[k] : null; }
  function choose(key, how) {
    var before = load(KEY);
    if (key && BY[key]) store(KEY, key); else store(KEY, null);
    store(ASKED, '1');
    // Every answer in the welcome window is counted, "Just looking around" and closing too
    // (oto, 30 Dec 2026), so showings can be compared with answers. Elsewhere only a change counts.
    if (key !== before || /^welcome/.test(how || '')) count('event/role/' + (key || 'everyone') + '/' + (how || 'pick'), 'Visitor role: ' + (key || 'everyone') + ' (' + (how || 'pick') + ')');
    var go = function () { render(); };
    if (doc.startViewTransition && !reduced()) doc.startViewTransition(go); else go();
    say(key && BY[key] ? t(UI.done) + t(BY[key].short) : t(UI.undone));
    // A choice made by hand also opens the role's first place (oto, 28 Dec 2026: "I want to support"
    // seemed to do nothing, because it only rearranged the homepage). The homepage keeps the choice,
    // so the desk of places is there on the way back. A suggestion accepted mid-reading stays put.
    if (key && BY[key] && how !== 'suggested') {
      var first = BY[key].lead[0][0];
      if (!samePage(first)) { setTimeout(function () { location.href = first; }, 150); return true; }
    }
    return false;
  }
  function reduced() { return window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches; }

  // A link such as theimr.org/?for=lecturer chooses for the visitor (and the address is tidied).
  (function fromLink() {
    var u; try { u = new URL(location.href); } catch (e) { return; }
    var f = (u.searchParams.get('for') || '').toLowerCase();
    if (!f) return;
    var k = BY[f] ? f : ALIASES[f];
    if (k || f === 'everyone') {
      if (k) store(KEY, k); else store(KEY, null);
      store(ASKED, '1');
      count('event/role/' + (k || 'everyone') + '/link', 'Visitor role from a link: ' + (k || 'everyone'));
      u.searchParams.delete('for');
      try { history.replaceState(history.state, '', u.pathname + (u.search || '') + u.hash); } catch (e) {}
    }
  })();

  /* ---------- Screen-reader announcements ---------- */
  var live;
  function say(msg) {
    if (!live) { live = doc.createElement('div'); live.className = 'imr-r-sr'; live.setAttribute('aria-live', 'polite'); live.setAttribute('data-noi18n', ''); doc.body.appendChild(live); }
    live.textContent = ''; setTimeout(function () { live.textContent = msg; }, 60);
  }

  /* ---------- Homepage: the chooser and the desk ---------- */
  // Homepage sections, found by what they contain, so the order can follow the visitor.
  var SECTIONS = {
    map: '.wm-data', story: '.wm-story-band', support: '.wm-support', clinic: '#clinic-cta', teaching: '#teaching',
    journey: function (s) { return s.querySelector('.road'); },
    questions: function (s) { return s.querySelector('.qgrid'); },
    charts: function (s) { return s.querySelector('.three .fig'); },
    databases: function (s) { return s.querySelector('.dbgrid'); },
    ideas: function (s) { return s.querySelector('.three') && !s.querySelector('.fig') && !s.matches('#teaching'); }
  };
  var homeSlots = null; // [{el, parent, index, key}] in the order the page was written
  function tagHome() {
    if (homeSlots) return;
    homeSlots = [];
    var main = doc.getElementById('main') || doc.querySelector('main');
    if (!main) return;
    var all = main.querySelectorAll('section.band, section.clinic');
    Array.prototype.forEach.call(all, function (s, i) {
      var key = null;
      Object.keys(SECTIONS).some(function (k) { var m = SECTIONS[k]; if (typeof m === 'string' ? s.matches(m) : m(s)) { key = k; return true; } return false; });
      homeSlots.push({el: s, parent: s.parentNode, index: i, key: key});
    });
  }
  function orderHome(role) {
    tagHome();
    if (!homeSlots || !homeSlots.length) return;
    var want = role ? role.order : [];
    // Within each parent, sort its sections: the role's sections first, in the role's order; the rest as written.
    var groups = [];
    homeSlots.forEach(function (x) { var g = groups.filter(function (y) { return y.p === x.parent; })[0]; if (!g) groups.push(g = {p: x.parent, items: []}); g.items.push(x); });
    groups.forEach(function (g) {
      var items = g.items.slice();
      var anchor = items[0].el.previousSibling; // sections stay after whatever came before the first of them
      var rank = function (x) { var i = want.indexOf(x.key); return i < 0 ? 100 + x.index : i; };
      items.sort(function (a, b) { return rank(a) - rank(b); });
      var ref = anchor ? anchor.nextSibling : g.p.firstChild;
      items.forEach(function (x) { g.p.insertBefore(x.el, ref); ref = x.el.nextSibling; });
      items.forEach(function (x) { x.el.classList.toggle('imr-r-up', role ? want.indexOf(x.key) > -1 : false); });
    });
  }

  function linkList(items) {
    return items.map(function (x) { return '<li><a href="' + x[0] + '">' + esc(t(x[1])) + '</a></li>'; }).join('');
  }
  function chooserHTML() {
    return '<div class="imr-r-ask"><p class="imr-r-kick">' + esc(t(UI.start)) + '</p>' +
      '<h2 id="imr-start-h" class="imr-r-h">' + esc(t(UI.ask)) + '</h2>' +
      '<p class="imr-r-sub">' + esc(t(UI.askSub)) + '</p></div>' +
      '<ul class="imr-r-grid" role="list">' + ROLES.map(function (r) {
        return '<li><button type="button" class="imr-r-pick" data-role="' + r.key + '"><span class="imr-r-num" aria-hidden="true">' + r.mark + '</span>' +
          '<span class="imr-r-who">' + esc(t(r.label)) + '</span><span class="imr-r-what">' + esc(t(r.title)) + '</span></button></li>';
      }).join('') +
      '<li><button type="button" class="imr-r-pick imr-r-pick-all" data-role=""><span class="imr-r-num" aria-hidden="true">\u2014</span>' +
      '<span class="imr-r-who">' + esc(t(UI.browsing)) + '</span><span class="imr-r-what">' + esc(t(UI.browsingWhat)) + '</span></button></li></ul>' +
      '<p class="imr-r-foot"><span>' + esc(t(UI.privacy)) + '</span></p>';
  }
  function deskHTML(r) {
    return '<div class="imr-r-desk-top"><p class="imr-r-kick">' + esc(t(UI.visiting)) + ' <b>' + esc(t(r.short)) + '</b> \u00b7 ' +
      '<button type="button" class="imr-r-plain imr-r-change">' + esc(t(UI.change)) + '</button></p>' +
      '<h2 id="imr-start-h" class="imr-r-h">' + esc(t(r.title)) + '</h2>' +
      '<p class="imr-r-why">' + esc(t(r.why)) + '</p></div>' +
      '<ol class="imr-r-lead">' + r.lead.map(function (x, i) {
        return '<li><a href="' + x[0] + '"><span class="imr-r-n" aria-hidden="true">' + (i + 1) + '</span><b>' + esc(t(x[1])) + '</b><span>' + esc(t(x[2])) + '</span><i aria-hidden="true">\u2192</i></a></li>';
      }).join('') + '</ol>' +
      '<div class="imr-r-more"><p class="imr-r-kick">' + esc(t(UI.alsoFor)) + '</p><ul>' + linkList(r.more) + '</ul></div>' +
      (r.key !== 'worker' ? '<p class="imr-r-urgent"><a href="/help/">' + esc(lang() === 'id' ? 'Dalam bahaya sekarang? Dapatkan bantuan \u2192' : 'In danger now? Get help \u2192') + '</a></p>' : '') +
      '<p class="imr-r-foot"><button type="button" class="imr-r-plain" data-role="">' + esc(t(UI.reset)) + '</button><span>' + esc(t(UI.privacy)) + '</span></p>';
  }
  var start, panel, picking = false;
  function renderHome(r) {
    start = start || doc.querySelector('.imr-start');
    if (!start) return;
    if (!panel) {
      panel = doc.createElement('div');
      panel.className = 'imr-r-panel'; panel.setAttribute('data-noi18n', '');
      var h = start.querySelector('#imr-start-h'); if (h) h.removeAttribute('id');
      start.insertBefore(panel, start.firstChild);
      start.classList.add('imr-r-on');
      panel.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return;
        if (b.classList.contains('imr-r-change')) { picking = true; render(); var f = panel.querySelector('.imr-r-pick[aria-pressed="true"]') || panel.querySelector('.imr-r-pick'); if (f) f.focus(); return; }
        if (b.hasAttribute('data-role')) { picking = false; if (choose(b.getAttribute('data-role') || null, 'pick')) return; var h2 = panel.querySelector('.imr-r-h'); if (h2) { h2.setAttribute('tabindex', '-1'); h2.focus({preventScroll: true}); } }
      });
    }
    var showPicker = !r || picking;
    panel.className = 'imr-r-panel ' + (showPicker ? 'imr-r-choose' : 'imr-r-desk imr-r-' + r.key);
    panel.innerHTML = showPicker ? chooserHTML() : deskHTML(r);
    if (showPicker && r) { var b = panel.querySelector('[data-role="' + r.key + '"]'); if (b) b.setAttribute('aria-pressed', 'true'); }
    orderHome(r);
  }

  // The same question in the opening block, so it is on the first screen of a phone too (oto, 22 Dec 2026):
  // short choices under the headline; picking one shows the full set of places in "Start here" below.
  var heroAsk;
  function renderHeroAsk(r) {
    var hero = doc.querySelector('.wm-hero h1') || doc.querySelector('main h1');
    if (!hero) return;
    if (!heroAsk) {
      heroAsk = doc.createElement('div');
      heroAsk.className = 'imr-r-hero'; heroAsk.setAttribute('data-noi18n', '');
      hero.parentNode.insertBefore(heroAsk, hero.nextSibling);
      heroAsk.addEventListener('click', function (e) {
        var b = e.target.closest('[data-role]'); if (!b) return;
        if (choose(b.getAttribute('data-role'), 'hero')) return;
        var target = start || doc.querySelector('.imr-start');
        if (target) setTimeout(function () {
          target.scrollIntoView({behavior: reduced() ? 'auto' : 'smooth', block: 'start'});
          var h2 = target.querySelector('.imr-r-h'); if (h2) { h2.setAttribute('tabindex', '-1'); h2.focus({preventScroll: true}); }
        }, 80);
      });
    }
    heroAsk.hidden = !!r;
    if (r) return;
    heroAsk.innerHTML = '<div class="imr-r-hero-q">' + esc(t(UI.ask)) + '</div><ul role="list">' + ROLES.map(function (x) {
      return '<li><button type="button" data-role="' + x.key + '">' + esc(t(x.short)) + '</button></li>';
    }).join('') + '</ul>';
  }

  /* ---------- Homepage, first visit: the question in front of the page (oto, 23 Dec 2026) ----------
     A visitor who has not chosen is asked once, in a window over the homepage, and answers before going on.
     "Just looking around" and "In danger now? Get help now" are answers too, so nobody is held up.
     Not shown: when a choice is saved or was already asked, when a link chose (?for=), to visitors arriving
     from a search engine (Google lowers pages that cover their content for searchers on phones; those
     visitors still see the question under the headline), to robots, or in browsers without <dialog>. */
  var SEARCH = /(^|\.)(google|bing|duckduckgo|yahoo|yandex|baidu|ecosia|naver|qwant|brave)\./i;
  function askFirst() {
    if (!HOME || current() || load(ASKED)) return;
    if (/bot|crawl|spider|lighthouse|headless|slurp/i.test(navigator.userAgent || '') || navigator.webdriver) return;
    var ref = ''; try { ref = doc.referrer ? new URL(doc.referrer).hostname : ''; } catch (e) {}
    if (ref && SEARCH.test(ref)) return;
    var d = doc.createElement('dialog');
    if (typeof d.showModal !== 'function') return;
    d.className = 'imr-r-modal'; d.setAttribute('data-noi18n', ''); d.setAttribute('aria-labelledby', 'imr-r-modal-h');
    d.innerHTML = '<p class="imr-r-kick">' + esc(lang() === 'id' ? 'Selamat datang di IMR' : 'Welcome to IMR') + '</p>' +
      '<h2 id="imr-r-modal-h" class="imr-r-h">' + esc(t(UI.ask)) + '</h2>' +
      '<p class="imr-r-sub">' + esc(t(UI.modalSub)) + '</p>' +
      '<p class="imr-r-m-urgent"><a href="/help/">' + esc(lang() === 'id' ? 'Dalam bahaya sekarang? Dapatkan bantuan sekarang \u2192' : 'In danger now? Get help now \u2192') + '</a></p>' +
      '<ul role="list">' + ROLES.map(function (x) {
        return '<li><button type="button" data-role="' + x.key + '"><span class="imr-r-num" aria-hidden="true">' + x.mark + '</span>' + esc(t(x.label)) + '</button></li>';
      }).join('') + '<li><button type="button" data-role="" class="imr-r-m-all"><span class="imr-r-num" aria-hidden="true">\u2014</span>' + esc(t(UI.browsing)) + '</button></li></ul>' +
      '<p class="imr-r-m-note">' + esc(t(UI.privacy)) + '</p>';
    doc.body.appendChild(d);
    var finished = false;
    var done = function (key, how) {
      if (finished) return; finished = true;
      if (d.open) d.close(); d.remove(); doc.documentElement.classList.remove('imr-r-locked');
      if (choose(key, how)) return;
      if (key) { var target = start || doc.querySelector('.imr-start'); if (target) setTimeout(function () { target.scrollIntoView({behavior: reduced() ? 'auto' : 'smooth', block: 'start'}); }, 120); }
    };
    d.addEventListener('click', function (e) {
      var b = e.target.closest('[data-role]'); if (b) done(b.getAttribute('data-role') || null, 'welcome');
      else if (e.target.closest('.imr-r-m-urgent a')) { finished = true; store(ASKED, '1'); count('event/role/welcome-help', 'Welcome window: Get help now'); }
    });
    // Escape counts as "Just looking around", so keyboard users are never trapped.
    // (Browsers may close the window on Escape whatever the page says, so 'close' is handled too.)
    d.addEventListener('cancel', function (e) { e.preventDefault(); done(null, 'welcome-escape'); });
    d.addEventListener('close', function () { done(null, 'welcome-escape'); });
    doc.documentElement.classList.add('imr-r-locked');
    d.showModal();
    // Start on the question, not on the first answer, so nothing is picked by accident.
    var h = d.querySelector('#imr-r-modal-h'); h.setAttribute('tabindex', '-1'); h.focus();
    count('event/role-welcome/shown', 'Welcome window shown');
    // A visitor who leaves (closes the tab, goes back) with the window still open is counted once.
    window.addEventListener('pagehide', function () {
      if (!finished) { finished = true; count('event/role-welcome/left', 'Welcome window: left without answering'); }
    });
  }

  /* ---------- Every page: the switch in the menu, marks, the "Next, for you" band, notes ---------- */
  var sw;
  function renderSwitch(r) {
    // In the masthead, beside Search; on pages without it, at the end of the main menu.
    var search = doc.querySelector('.ed-mast .ed-search');
    var nav = doc.querySelector('nav[aria-label="Main"]');
    if (!search && !nav) return;
    if (!sw) {
      sw = doc.createElement('div');
      sw.className = 'imr-r-sw'; sw.setAttribute('data-noi18n', '');
      if (search) search.parentNode.insertBefore(sw, search); else nav.appendChild(sw);
      sw.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return;
        if (b.classList.contains('imr-r-sw-btn')) { var open = b.getAttribute('aria-expanded') !== 'true'; toggleSw(open); return; }
        if (b.hasAttribute('data-role')) { toggleSw(false); choose(b.getAttribute('data-role') || null, 'menu'); sw.querySelector('.imr-r-sw-btn').focus(); }
      });
      doc.addEventListener('click', function (e) { if (sw && !sw.contains(e.target)) toggleSw(false); });
      doc.addEventListener('keydown', function (e) { if (e.key === 'Escape' && sw && sw.querySelector('[aria-expanded="true"]')) { toggleSw(false); sw.querySelector('.imr-r-sw-btn').focus(); } });
    }
    sw.innerHTML = '<button type="button" class="imr-r-sw-btn" aria-expanded="false" aria-haspopup="true">' +
      (r ? '<span class="imr-r-sw-k">' + esc(t(UI.visiting)) + '</span> ' + esc(t(r.short)) : esc(t(UI.tailor))) + '</button>' +
      '<div class="imr-r-sw-menu" hidden><p>' + esc(t(UI.ask)) + '</p>' + ROLES.map(function (x) {
        return '<button type="button" data-role="' + x.key + '"' + (r && r.key === x.key ? ' aria-pressed="true"' : '') + '>' + esc(t(x.label)) + '</button>';
      }).join('') + '<button type="button" data-role="" class="imr-r-sw-all"' + (!r ? ' aria-pressed="true"' : '') + '>' + esc(t(UI.everyone)) + '</button>' +
      '<small>' + esc(t(UI.privacy)) + '</small></div>';
  }
  function toggleSw(open) {
    if (!sw) return;
    var b = sw.querySelector('.imr-r-sw-btn'), m = sw.querySelector('.imr-r-sw-menu');
    if (!b || !m) return;
    b.setAttribute('aria-expanded', open ? 'true' : 'false'); m.hidden = !open;
    m.style.top = open && window.innerWidth <= 700 ? Math.round(b.getBoundingClientRect().bottom + 8) + 'px' : '';
    if (open) { var f = m.querySelector('[aria-pressed="true"]') || m.querySelector('button'); if (f) f.focus(); }
  }

  function samePage(href) {
    var a = href.split('#')[0].replace(/index\.html$/, '');
    return a === PATH || (a + '/') === PATH;
  }
  function markMenu(r) {
    var hrefs = r ? r.lead.concat(r.more).map(function (x) { return x[0]; }) : [];
    Array.prototype.forEach.call(doc.querySelectorAll('nav[aria-label="Main"] .menu a[href]'), function (a) {
      var h = a.getAttribute('href'); if (h.charAt(0) !== '/') h = '/' + h;
      var on = hrefs.indexOf(h) > -1;
      a.classList.toggle('imr-r-mark', on);
      if (on) a.setAttribute('title', t(UI.forYou)); else if (a.getAttribute('title') === t(UI.forYou) || a.getAttribute('title') === UI.forYou.en || a.getAttribute('title') === UI.forYou.id) a.removeAttribute('title');
    });
  }

  var band;
  function renderNext(r) {
    if (HOME) return;
    if (band) { band.remove(); band = null; }
    if (!r) return;
    var picks = r.lead.concat(r.more).filter(function (x) { return !samePage(x[0]); }).slice(0, 3);
    var foot = doc.querySelector('.imr-ridge') || doc.querySelector('body > footer') || doc.querySelector('footer');
    if (!foot || !picks.length) return;
    band = doc.createElement('aside');
    band.className = 'imr-r-next'; band.setAttribute('data-noi18n', ''); band.setAttribute('aria-label', t(UI.nextFor));
    band.innerHTML = '<div class="imr-r-next-in"><p class="imr-r-kick">' + esc(t(UI.nextFor)) + ' \u00b7 ' + esc(t(r.short)) + '</p><ol>' +
      picks.map(function (x) {
        var d = x[2] ? '<span>' + esc(t(x[2])) + '</span>' : '';
        return '<li><a href="' + x[0] + '"><b>' + esc(t(x[1])) + '</b>' + d + '</a></li>';
      }).join('') + '</ol></div>';
    foot.parentNode.insertBefore(band, foot);
  }

  var note;
  function renderNote(r) {
    if (note) { note.remove(); note = null; }
    if (!r || HOME) return;
    var n = (r.notes || []).filter(function (x) { return x[0].test(PATH); })[0];
    if (!n || samePage(n[2])) return;
    var main = doc.getElementById('main') || doc.querySelector('main');
    if (!main) return;
    var h1 = main.querySelector('h1');
    note = doc.createElement('p');
    note.className = 'imr-r-note'; note.setAttribute('data-noi18n', '');
    note.innerHTML = '<span class="imr-r-note-k">' + esc(t(UI.hintPre)) + esc(low(t(r.short))) + '</span> ' + esc(t(n[1])) + ' <a href="' + n[2] + '">' + esc(t(n[3])) + ' \u2192</a>';
    if (h1 && h1.parentNode) h1.parentNode.insertBefore(note, h1.nextSibling); else main.insertBefore(note, main.firstChild);
  }

  /* ---------- A suggestion, asked once, when the visitor has not chosen ---------- */
  // Kinds of page that hint at who is reading (only counted in this browser).
  var KINDS = [
    ['academic', /^\/(codebook|open-data|data-quality|api|research|courses|publications)/],
    ['worker', /^\/(help|legal-help|rights-checklist|legal-clinic\/(problems|trafficking-check|after-return)|app|laws)\//],
    ['helper', /^\/(legal-clinic\/(what-works|how-we-work)?|field-guide|country-sheets)\/?$|mechanisms/],
    ['policy', /^\/(ratifications|international-standards|compare|migration-policies|countries-of-origin)\//],
    ['supporter', /^\/(support|impact|partners)\//]
  ];
  function suggest() {
    if (current() || load(ASKED)) return;
    var key = null, msg = null;
    var ref = ''; try { ref = doc.referrer ? new URL(doc.referrer).hostname : ''; } catch (e) {}
    if (ref && ref.indexOf('theimr.org') < 0) {
      if (/(\.edu|\.ac\.[a-z]{2}|\.edu\.[a-z]{2}|university|univ|uni-)/i.test(ref)) { key = 'academic'; msg = UI.sugUni; }
      else if (/(\.gov|\.go\.id|\.gov\.[a-z]{2}|\.gob\.|\.gouv\.|\.int$|ilo\.org|iom\.int|un\.org)/i.test(ref)) { key = 'policy'; msg = UI.sugGov; }
    }
    if (!key) {
      var kind = KINDS.filter(function (k) { return k[1].test(PATH); })[0];
      if (!kind) return;
      var seen = {}; try { seen = JSON.parse(load(SEEN) || '{}') || {}; } catch (e) {}
      seen[kind[0]] = (seen[kind[0]] || 0) + 1;
      store(SEEN, JSON.stringify(seen));
      if (seen[kind[0]] < 3) return;
      key = kind[0];
    }
    var r = BY[key];
    var box = doc.createElement('div');
    box.className = 'imr-r-sug'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', t(UI.tailor)); box.setAttribute('data-noi18n', '');
    box.innerHTML = '<p>' + esc(msg ? t(msg) : t(UI.sugRead) + low(t(r.short)) + '?') + '</p>' +
      '<div><button type="button" class="imr-r-yes">' + esc(t(UI.yes)) + '</button><button type="button" class="imr-r-no">' + esc(t(UI.no)) + '</button></div>';
    doc.body.appendChild(box);
    count('event/role-suggest/' + key, 'Role suggested: ' + key);
    box.addEventListener('click', function (e) {
      if (e.target.closest('.imr-r-yes')) { box.remove(); choose(key, 'suggested'); }
      else if (e.target.closest('.imr-r-no')) { box.remove(); store(ASKED, '1'); count('event/role-suggest/' + key + '/no', 'Role suggestion declined: ' + key); }
    });
  }

  /* ---------- Drawing everything ---------- */
  var busy = false;
  function render() {
    if (busy) return; busy = true;
    var r = current();
    root.setAttribute('data-imr-role', r ? r.key : '');
    if (HOME) { renderHeroAsk(r); renderHome(r); }
    renderSwitch(r); markMenu(r); renderNext(r); renderNote(r);
    busy = false;
  }

  function css() {
    if (doc.getElementById('imr-roles-css')) return;
    var s = doc.createElement('style'); s.id = 'imr-roles-css';
    var serif = "'Libre Caslon Display','CaslonD FB Georgia',Georgia,'Times New Roman',serif";
    var text = "'Libre Caslon Text','CaslonT FB Georgia',Georgia,'Times New Roman',serif";
    var sans = "'Figtree',system-ui,sans-serif";
    s.textContent = [
      '.imr-r-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}',
      // Homepage: the original doors stay for browsers without JavaScript.
      '.imr-start.imr-r-on>h2,.imr-start.imr-r-on>.imr-doors{display:none}',
      '.imr-r-panel{border-top:1px solid #2E2116;border-bottom:1px solid #DCCDB4;padding:26px 0 22px;margin:0 0 22px;view-transition-name:imr-role-panel}',
      '.imr-r-kick{margin:0 0 6px;font:600 12px/1.4 ' + sans + ';letter-spacing:.14em;text-transform:uppercase;color:#8F4422}',
      '.imr-r-kick b{font-weight:700;color:#2E2116}',
      '.imr-r-h{margin:0 0 8px;font-family:' + serif + '!important;font-weight:400;font-size:clamp(28px,3.6vw,40px);line-height:1.08;letter-spacing:-.01em;color:#2E2116}',
      '.imr-r-h:focus{outline:none}',
      '.imr-r-sub,.imr-r-why{margin:0 0 20px;max-width:720px;font:17px/1.55 ' + text + ';color:#3E463A}',
      '.imr-r-why{font-style:italic}',
      // The chooser: seven quiet cards.
      '.imr-r-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(250px,100%),1fr));gap:0;border-top:1px solid #DCCDB4;border-left:1px solid #DCCDB4}',
      '.imr-r-grid li{margin:0;border-right:1px solid #DCCDB4;border-bottom:1px solid #DCCDB4}',
      '.imr-r-pick{all:unset;box-sizing:border-box;display:grid;grid-template-columns:34px 1fr;gap:2px 10px;width:100%;height:100%;padding:16px 18px 18px;cursor:pointer;transition:background .25s ease}',
      '.imr-r-pick:hover{background:#F3ECE0}',
      '.imr-r-pick:focus-visible{outline:2px solid #8F4422;outline-offset:-2px;background:#F3ECE0}',
      '.imr-r-pick[aria-pressed="true"]{background:#F3ECE0;box-shadow:inset 3px 0 0 #8F4422}',
      '.imr-r-num{grid-row:span 2;font:italic 400 18px/1.25 ' + serif + ';color:#8F4422;padding-top:1px}',
      '.imr-r-who{font:600 15.5px/1.3 ' + sans + ';color:#2E2116}',
      '.imr-r-what{font:14.5px/1.45 ' + text + ';color:#5B5446}',
      '.imr-r-foot{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:baseline;margin:16px 0 0;font:13px/1.45 ' + sans + ';color:#5B5446}',
      '.imr-r-plain{all:unset;cursor:pointer;font:600 13.5px/1.4 ' + sans + ';color:#8F4422;text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}',
      '.imr-r-plain:hover{color:#2E2116}.imr-r-plain:focus-visible{outline:2px solid #8F4422;outline-offset:2px}',
      // The desk: three numbered places, then more.
      '.imr-r-lead{list-style:none;margin:0 0 22px;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid #2E2116}',
      '.imr-r-lead li{margin:0}',
      '.imr-r-lead a{position:relative;display:grid;grid-template-rows:auto auto 1fr;height:100%;box-sizing:border-box;padding:18px 22px 20px 0;margin-right:22px;color:#2E2116;text-decoration:none;border-bottom:1px solid #DCCDB4}',
      '.imr-r-lead li+li a{padding-left:22px;margin-left:-22px;border-left:1px solid #DCCDB4}',
      '.imr-r-lead li:last-child a{margin-right:0}',
      '.imr-r-pick-all .imr-r-who{font-weight:500;color:#5B5446}',
      '.imr-r-n{font:400 44px/1 ' + serif + ';color:#8F4422;margin:0 0 10px}',
      '.imr-r-lead b{font:400 22px/1.2 ' + serif + ';margin:0 0 6px}',
      '.imr-r-lead span:not(.imr-r-n){font:15px/1.5 ' + text + ';color:#5B5446}',
      '.imr-r-lead i{position:absolute;right:22px;top:20px;font-style:normal;font:500 18px ' + sans + ';color:#8F4422;transition:transform .25s ease}',
      '.imr-r-lead a:hover b{color:#8F4422}.imr-r-lead a:hover i{transform:translateX(4px)}',
      '.imr-r-lead a:focus-visible{outline:2px solid #8F4422;outline-offset:2px}',
      '.imr-r-more ul{list-style:none;margin:0;padding:0;columns:3 230px;column-gap:28px}',
      '.imr-r-more li{break-inside:avoid;margin:0;padding:7px 0;border-bottom:1px dotted #DCCDB4;font:15px/1.4 ' + sans + '}',
      '.imr-r-more a{color:#2E2116;text-decoration:none}.imr-r-more a:hover{color:#8F4422;text-decoration:underline;text-underline-offset:3px}',
      '.imr-r-urgent{margin:14px 0 0;font:600 14px ' + sans + '}.imr-r-urgent a{color:#B3261E}',
      '.imr-r-worker .imr-r-lead li:first-child b{color:#B3261E}',
      '@media (max-width:760px){.imr-r-lead{grid-template-columns:1fr}.imr-r-lead a,.imr-r-lead li+li a{margin:0;padding:16px 36px 16px 0;border-left:0}',
      '.imr-r-lead li+li a{margin-left:0}.imr-r-n{font-size:30px;margin-bottom:6px}.imr-r-lead i{right:4px}.imr-r-sub,.imr-r-why{font-size:16px}}',
      // The question in the opening block.
      '.imr-r-hero{margin:18px 0 20px;padding:14px 0 0;border-top:1px solid #DCCDB4}',
      '.imr-r-hero-q{margin:0 0 10px;font:600 12px/1.4 ' + sans + ';letter-spacing:.14em;text-transform:uppercase;color:#8F4422}',
      '.imr-r-hero ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}',
      '.imr-r-hero li{margin:0}',
      '.imr-r-hero button{all:unset;box-sizing:border-box;cursor:pointer;display:inline-flex;align-items:center;min-height:40px;padding:8px 14px;border:1px solid #2E2116;border-radius:999px;font:600 14px/1.2 ' + sans + ';color:#2E2116;background:#FAF7F2;transition:background .2s ease,color .2s ease}',
      '.imr-r-hero button:hover{background:#2E2116;color:#FAF7F2}',
      '.imr-r-hero button:focus-visible{outline:2px solid #8F4422;outline-offset:2px}',
      '.imr-r-hero[hidden]{display:none}',
      // The welcome window on a first visit to the homepage.
      'html.imr-r-locked{overflow:hidden}',
      '.imr-r-modal{box-sizing:border-box;width:min(560px,calc(100vw - 32px));max-height:calc(100vh - 32px);overflow:auto;margin:auto;padding:26px 28px 20px;border:1px solid #DCCDB4;border-top:3px solid #2E2116;background:#FAF7F2;color:#2E2116;box-shadow:0 30px 80px -30px rgba(46,33,22,.6);animation:imr-r-in .35s ease both}',
      '.imr-r-modal::backdrop{background:rgba(46,33,22,.42);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}',
      '.imr-r-modal .imr-r-sub{font-size:16px;margin-bottom:16px}',
      '.imr-r-modal ul{list-style:none;margin:0;padding:0;border-top:1px solid #DCCDB4}',
      '.imr-r-modal li{margin:0;border-bottom:1px solid #DCCDB4}',
      '.imr-r-modal li button{all:unset;box-sizing:border-box;cursor:pointer;display:grid;grid-template-columns:34px 1fr;align-items:baseline;width:100%;padding:12px 8px 12px 4px;font:600 15.5px/1.35 ' + sans + ';color:#2E2116;transition:background .2s ease}',
      '.imr-r-modal li button:hover,.imr-r-modal li button:focus-visible{background:#F3ECE0;color:#8F4422}',
      '.imr-r-modal li button:focus-visible{outline:2px solid #8F4422;outline-offset:-2px}',
      '.imr-r-modal .imr-r-m-all{font-weight:500;color:#5B5446}',
      '.imr-r-m-urgent{margin:0 0 14px;font:700 15px ' + sans + '}.imr-r-m-urgent a{color:#B3261E}',
      '.imr-r-m-note{margin:12px 0 0;font:12.5px/1.45 ' + sans + ';color:#5B5446}',
      '@media (max-width:560px){.imr-r-modal{width:100vw;max-width:100vw;max-height:92vh;margin:auto 0 0;padding:20px 18px 16px;border-left:0;border-right:0;border-bottom:0}.imr-r-modal .imr-r-h{font-size:28px}}',
      '@media (prefers-reduced-motion:reduce){.imr-r-modal{animation:none}}',
      // The switch in the main menu.
      '.imr-r-sw{position:relative;display:inline-block;vertical-align:middle;margin:0 10px 0 auto;color:#2E2116}',
      '.ed-mast .imr-r-sw+.ed-search{margin-left:0}',
      '.imr-r-sw-btn{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:4px;max-width:240px;padding:6px 12px;border:1px solid currentColor;border-radius:999px;font:600 12.5px/1.2 ' + sans + ';white-space:nowrap;overflow:hidden;text-overflow:ellipsis;opacity:.85}',
      '.imr-r-sw-btn::after{content:"\\25BE";font-size:10px;margin-left:2px}',
      '.imr-r-sw-btn:hover{opacity:1}.imr-r-sw-btn:focus-visible{outline:2px solid #8F4422;outline-offset:2px}',
      '.imr-r-sw-k{font-weight:500;opacity:.75}',
      '.imr-r-sw-menu{position:absolute;right:0;top:calc(100% + 8px);z-index:70;width:min(330px,88vw);background:#FAF7F2;color:#2E2116;border:1px solid #DCCDB4;border-top:2px solid #2E2116;box-shadow:0 18px 40px -18px rgba(46,33,22,.45);padding:8px 0 10px;text-align:left}',
      '.imr-r-sw-menu p{margin:6px 16px 6px;font:400 19px/1.2 ' + serif + '}',
      '.imr-r-sw-menu button{all:unset;box-sizing:border-box;display:block;width:100%;padding:8px 16px;cursor:pointer;font:14.5px/1.35 ' + sans + ';color:#2E2116}',
      '.imr-r-sw-menu button:hover,.imr-r-sw-menu button:focus-visible{background:#F3ECE0;color:#8F4422}',
      '.imr-r-sw-menu button[aria-pressed="true"]{box-shadow:inset 3px 0 0 #8F4422;font-weight:700}',
      '.imr-r-sw-all{border-top:1px solid #DCCDB4!important;margin-top:4px!important;color:#5B5446!important}',
      '.imr-r-sw-menu small{display:block;margin:8px 16px 0;font:12px/1.4 ' + sans + ';color:#5B5446}',
      // Phones: the masthead row is full, so the switch sits beside the Menu button.
      '@media (max-width:700px){.ed-mast .ed-brand{order:1}.ed-mast .ed-search{order:2}.ed-mast .ed-burger{order:3}.ed-mast .imr-r-sw{order:4;flex-basis:100%;margin:0}.ed-mast .ed-navrow{order:5}',
      '.imr-r-sw-btn{max-width:200px;padding:9px 12px}.imr-r-sw-menu{position:fixed;left:12px;right:12px;width:auto}}',
      // Menu links meant for this visitor.
      '.nav .menu a.imr-r-mark::before{content:"";display:inline-block;width:6px;height:6px;margin:0 8px 2px -14px;border-radius:50%;background:#8F4422;vertical-align:middle}',
      // "Next, for you" before the footer.
      '.imr-r-next{max-width:1120px;margin:48px auto 0;padding:0 24px;box-sizing:border-box}',
      '.imr-r-next-in{border-top:1px solid #2E2116;padding:16px 0 4px}',
      '.imr-r-next ol{list-style:none;margin:6px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:0 28px}',
      '.imr-r-next li{margin:0;border-bottom:1px solid #DCCDB4}',
      '.imr-r-next a{display:block;padding:12px 0 14px;color:#2E2116;text-decoration:none}',
      '.imr-r-next b{display:block;font:400 20px/1.25 ' + serif + '}',
      '.imr-r-next span{display:block;margin-top:4px;font:14.5px/1.45 ' + text + ';color:#5B5446}',
      '.imr-r-next a:hover b{color:#8F4422}',
      // A one-line note under the page title.
      '.imr-r-note{max-width:760px;margin:12px 0 18px;padding:10px 14px;border-left:3px solid #8F4422;background:#F3ECE0;font:15px/1.5 ' + sans + ';color:#2E2116}',
      '.imr-r-note a{color:#8F4422;font-weight:600}',
      '.imr-r-note-k{display:block;font:600 11.5px/1.4 ' + sans + ';letter-spacing:.12em;text-transform:uppercase;color:#8F4422;margin-bottom:2px}',
      // The suggestion, asked once.
      '.imr-r-sug{position:fixed;right:20px;bottom:20px;z-index:80;max-width:360px;padding:16px 18px;background:#FAF7F2;border:1px solid #DCCDB4;border-top:2px solid #2E2116;box-shadow:0 18px 40px -18px rgba(46,33,22,.5);font:15px/1.5 ' + sans + ';color:#2E2116;animation:imr-r-in .4s ease both}',
      '.imr-r-sug p{margin:0 0 12px;font-family:' + text + '}',
      '.imr-r-sug div{display:flex;flex-wrap:wrap;gap:8px}',
      '.imr-r-sug button{all:unset;cursor:pointer;padding:8px 14px;border:1px solid #2E2116;border-radius:999px;font:600 13.5px ' + sans + '}',
      '.imr-r-sug .imr-r-yes{background:#2E2116;color:#FAF7F2}',
      '.imr-r-sug button:focus-visible{outline:2px solid #8F4422;outline-offset:2px}',
      '@media (max-width:560px){.imr-r-sug{left:12px;right:12px;bottom:12px;max-width:none}}',
      '@keyframes imr-r-in{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}',
      '::view-transition-old(imr-role-panel),::view-transition-new(imr-role-panel){animation-duration:.35s}',
      '@media (prefers-reduced-motion:reduce){.imr-r-sug{animation:none}.imr-r-lead i,.imr-r-pick{transition:none}}',
      '@media print{.imr-r-sw,.imr-r-next,.imr-r-sug,.imr-r-note{display:none!important}}'
    ].join('\n');
    doc.head.appendChild(s);
  }

  function init() {
    css();
    render();
    // Follow the site language switch (lang.js changes <html lang>).
    var last = lang();
    new MutationObserver(function () { if (lang() !== last) { last = lang(); render(); } }).observe(root, {attributes: true, attributeFilter: ['lang']});
    // Another tab changed the choice.
    window.addEventListener('storage', function (e) { if (e.key === KEY) render(); });
    if (HOME) setTimeout(askFirst, 600); else setTimeout(suggest, 2500);
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', init); else init();
})();
