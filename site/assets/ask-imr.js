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
    wage: 'gaji gajinya upah dibayar bayar bayaran digaji gajian lembur potongan dipotong pesangon thr salar wage wages pay paid unpaid underpaid overtime minimum payslip',
    hours: 'jam libur istirahat cuti lembur hours overtime holiday holidays leave',
    passport: 'paspor dokumen ktp identitas passport passports document documents',
    fees: 'biaya agen agensi calo sponsor p3mi utang hutang perekrut perekrutan penempatan kontrak fee fees agent agency agencies recruiter recruitment debt contract broker placement',
    employer: 'pindah kabur dipecat phk diberhentikan resign abscond runaway fired dismissed dismissal terminated termination quit transfer',
    violence: 'kekerasan dipukul pukul disiksa siksa pelecehan dilecehkan diperkosa perkosaan dianiaya aniaya ancam diancam violence violent abuse abused beaten beat beats hit harassment harassed rape raped assault threat threatened',
    trafficking: 'perdagangan tppo trafficking trafficked traffick dijual paksa dipaksa forced slavery bonded',
    status: 'visa ditangkap tangkap razia deportasi dideportasi dipenjara penjara ilegal overstay imigrasi tahanan ditahan detention detained arrest arrested deport deported deportation immigration permit undocumented illegal jail prison asylum refugee pengungsi suaka',
    union: 'serikat union unions organize strike mogok',
    health: 'sakit kecelakaan cedera luka asuransi bpjs meninggal wafat kematian hamil sick injury injured accident insurance died death pregnant pregnancy maternity melahirkan medical hospital',
    complain: 'mengadu adu pengaduan lapor melapor laporan pengacara advokat gugat gugatan complain complaint report lawyer sue claim',
    family: 'keluarga anak istri suami family child children spouse wife husband',
    housing: 'asrama mes kamar housing dormitory accommodation',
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
    [/serikat pekerja|trade union/, 'union'], [/bantuan hukum|legal (help|aid)/, 'complain'], [/(beats?|hit|hits|hurt|hurts) me/, 'violence']];

  function lang() {
    var l = (document.documentElement.lang || 'en').slice(0, 2);
    return l === 'id' ? 'id' : 'en';
  }
  function t(k) { return T[lang()][k]; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]; }); }
  function norm(s) { return ' ' + String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim() + ' '; }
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

  function findCountry(q) {
    var n = norm(q), hits = [];
    Object.keys(INDEX.countries).forEach(function (c) {
      var co = INDEX.countries[c];
      var names = (co.a + ' ' + co.en + ' ' + co.id).toLowerCase().split(/\s{2,}|,/).join(' ');
      // aliases are space-separated; multi-word names are tried whole first
      var cand = [co.en.toLowerCase(), co.id.toLowerCase()].concat(co.a.split(' '));
      cand.forEach(function (w) {
        w = norm(w).trim(); if (w.length < 2) return;
        var i = n.indexOf(' ' + w + ' ');
        if (i >= 0) hits.push({c: c, i: i, len: w.length});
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
    if (!hits.length) hits = fuzzy(n);
    if (!hits.length) return null;
    var places = hits.filter(function (h) { return !h.dm; });
    var pool = places.length ? places : hits;
    // Prefer a destination over Indonesia when both are named ("orang Indonesia di Malaysia").
    var other = pool.filter(function (h) { return h.c !== 'ID'; });
    pool = other.length ? other : pool;
    pool.sort(function (a, b) { return a.i - b.i || b.len - a.len; });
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
    loadIndex().then(function () {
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
    var ws = words(q || '');
    if (intl && (topics.length || ws.length)) {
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
      out.innerHTML += list('intl', norms, rNorm, 3) + stdHtml + nextSteps(q);
    }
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
    if (aboutTreaty) parts.unshift(parts.pop());
    else if (aboutCourt) parts.unshift(parts.splice(2, 1)[0]);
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
