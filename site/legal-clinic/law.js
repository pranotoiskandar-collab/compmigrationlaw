/* Legal Clinic: "The law that applies to your case" and "Two ways to send your case".

   Shown on the result page, after the visitor has answered the eight questions.
   1. The law that applies: for the country chosen and the problems ticked, in plain words:
      - promises the country has made (UN treaties and ILO conventions it is bound by, from IMR's records,
        /features/c/<ISO2>.json and legal-clinic/drafter-data.json, plus the UN complaint procedures in procedures.js);
      - what its own rules say (coded rules from IMR's databases, with the legal source);
      - its laws in IMR's collection that fit the problem (with the official link);
      - what courts there have decided in similar cases (plain summaries, with the outcome);
      - three ideas that decide most cases: which state answers for it, using remedies at home first, time limits.
   2. Two ways to send: a simple way (name, the story by voice or in writing, contact optional; the page says
      plainly that IMR reads cases when it can and promises no contact or draft: Pranoto, 15 Dec 2026) or the
      full draft (the existing drafting tool).
      The simple way posts to the same Netlify form as the full draft ("clinic-intake"), so nothing changes
      on Netlify. Nothing is sent until the person presses Send.

   English and Indonesian; other Clinic languages see English (the page already says the Clinic can explain).
   Everything here reads static files; nothing the visitor types leaves the page before they press Send. */
(function () {
  var $ = function (s) { return document.querySelector(s); };
  function ID() { return document.documentElement.lang === 'id'; }
  function H(en, id) { return ID() ? id : en; }
  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function getJSON(u, cb) { try { var x = new XMLHttpRequest(); x.open('GET', u); x.onload = function () { try { cb(x.status === 200 ? JSON.parse(x.responseText) : null); } catch (e) { cb(null); } }; x.onerror = function () { cb(null); }; x.send(); } catch (e) { cb(null); } }

  // ---------- plain words for each treaty ----------
  var INS = {
    ICCPR: ['International Covenant on Civil and Political Rights', 'Kovenan Internasional tentang Hak-Hak Sipil dan Politik',
      'No torture, no slavery or forced labour, no arbitrary arrest or detention, a fair hearing and equal treatment.',
      'Larangan penyiksaan, perbudakan dan kerja paksa, larangan penangkapan atau penahanan sewenang-wenang, hak atas peradilan yang adil, dan perlakuan yang sama.'],
    ICESCR: ['International Covenant on Economic, Social and Cultural Rights', 'Kovenan Internasional tentang Hak-Hak Ekonomi, Sosial dan Budaya',
      'Fair wages, safe and healthy work, rest, social security, health care and housing.',
      'Upah yang adil, kerja yang aman dan sehat, waktu istirahat, jaminan sosial, layanan kesehatan, dan tempat tinggal.'],
    CEDAW: ['Convention on the Elimination of All Forms of Discrimination against Women', 'Konvensi tentang Penghapusan Segala Bentuk Diskriminasi terhadap Perempuan',
      'Women must be treated equally and protected from violence, including at work and in migration.',
      'Perempuan harus diperlakukan setara dan dilindungi dari kekerasan, termasuk di tempat kerja dan selama bermigrasi.'],
    CAT: ['Convention against Torture', 'Konvensi Menentang Penyiksaan',
      'No torture or cruel treatment, and no sending a person to a country where they face torture.',
      'Larangan penyiksaan dan perlakuan kejam, serta larangan mengirim seseorang ke negara tempat ia terancam disiksa.'],
    CERD: ['Convention on the Elimination of All Forms of Racial Discrimination', 'Konvensi tentang Penghapusan Segala Bentuk Diskriminasi Rasial',
      'No discrimination because of race, colour, descent, or national or ethnic origin.',
      'Larangan diskriminasi karena ras, warna kulit, keturunan, atau asal kebangsaan atau suku.'],
    CRC: ['Convention on the Rights of the Child', 'Konvensi tentang Hak-Hak Anak',
      'Children have the right to protection, care, health and education, whatever their papers.',
      'Anak berhak atas perlindungan, pengasuhan, kesehatan, dan pendidikan, apa pun status dokumennya.'],
    ICRMW: ['UN Migrant Workers Convention', 'Konvensi PBB tentang Pekerja Migran',
      'Rights for all migrant workers and their families, with or without papers: equal pay, keeping their own passport, fair treatment if arrested.',
      'Hak bagi semua pekerja migran dan keluarganya, berdokumen atau tidak: upah yang sama, memegang paspor sendiri, dan perlakuan yang adil jika ditangkap.'],
    C29: ['ILO Forced Labour Convention (C29)', 'Konvensi ILO tentang Kerja Paksa (K29)', 'Work forced by threat or penalty is banned and must be punished.', 'Kerja yang dipaksakan dengan ancaman atau hukuman dilarang dan pelakunya harus dihukum.'],
    P29: ['ILO Protocol on Forced Labour (P29)', 'Protokol ILO tentang Kerja Paksa (P29)', 'The state must prevent forced labour, protect victims and give them remedies, including compensation.', 'Negara wajib mencegah kerja paksa, melindungi korban, dan memberi pemulihan, termasuk ganti rugi.'],
    C105: ['ILO Abolition of Forced Labour Convention (C105)', 'Konvensi ILO tentang Penghapusan Kerja Paksa (K105)', 'No forced labour as punishment or for economic purposes.', 'Larangan kerja paksa sebagai hukuman atau untuk tujuan ekonomi.'],
    C97: ['ILO Migration for Employment Convention (C97)', 'Konvensi ILO tentang Migrasi untuk Bekerja (K97)', 'Migrant workers with permits must be treated as well as nationals on pay, unions and housing.', 'Pekerja migran yang berizin harus diperlakukan sama dengan warga negara dalam hal upah, serikat pekerja, dan tempat tinggal.'],
    C143: ['ILO Migrant Workers Convention (C143)', 'Konvensi ILO tentang Pekerja Migran (K143)', 'Basic rights of all migrant workers, action against abusive recruitment, and pay owed for work already done.', 'Hak dasar semua pekerja migran, tindakan terhadap perekrutan yang menyalahgunakan, dan hak atas upah untuk pekerjaan yang sudah dilakukan.'],
    C181: ['ILO Private Employment Agencies Convention (C181)', 'Konvensi ILO tentang Agen Penempatan Swasta (K181)', 'Agencies may not charge workers fees, and must not abuse migrant workers.', 'Agen tidak boleh memungut biaya dari pekerja dan tidak boleh menyalahgunakan pekerja migran.'],
    C189: ['ILO Domestic Workers Convention (C189)', 'Konvensi ILO tentang Pekerja Rumah Tangga (K189)', 'Domestic workers have the same basic labour rights as other workers: pay, rest, a written contract, keeping their documents.', 'Pekerja rumah tangga memiliki hak dasar yang sama dengan pekerja lain: upah, istirahat, kontrak tertulis, dan memegang dokumen sendiri.'],
    C190: ['ILO Violence and Harassment Convention (C190)', 'Konvensi ILO tentang Kekerasan dan Pelecehan (K190)', 'No violence or harassment at work, including sexual harassment.', 'Larangan kekerasan dan pelecehan di tempat kerja, termasuk pelecehan seksual.'],
    C188: ['ILO Work in Fishing Convention (C188)', 'Konvensi ILO tentang Pekerjaan dalam Penangkapan Ikan (K188)', 'Fishers must have a written agreement, rest hours, food, medical care and regular pay.', 'Awak kapal perikanan berhak atas perjanjian tertulis, jam istirahat, makanan, perawatan kesehatan, dan upah yang teratur.'],
    'MLC 2006': ['Maritime Labour Convention (MLC 2006)', 'Konvensi Ketenagakerjaan Maritim (MLC 2006)', 'Seafarers must have fair contracts, pay, rest, decent living on board, and a way home.', 'Pelaut berhak atas kontrak dan upah yang adil, istirahat, kondisi hidup yang layak di kapal, dan pemulangan.'],
    C87: ['ILO Freedom of Association Convention (C87)', 'Konvensi ILO tentang Kebebasan Berserikat (K87)', 'Workers may form and join unions.', 'Pekerja boleh mendirikan dan bergabung dengan serikat pekerja.'],
    C98: ['ILO Right to Organise and Collective Bargaining Convention (C98)', 'Konvensi ILO tentang Hak Berorganisasi dan Berunding Bersama (K98)', 'Workers are protected when they join a union and may bargain together.', 'Pekerja dilindungi ketika bergabung dengan serikat dan boleh berunding bersama.'],
    'Palermo Protocol': ['UN Trafficking in Persons Protocol (Palermo Protocol)', 'Protokol PBB tentang Perdagangan Orang (Protokol Palermo)', 'Trafficking must be a crime, and victims must be protected and helped.', 'Perdagangan orang harus menjadi tindak pidana, dan korbannya harus dilindungi dan dibantu.']
  };
  var BY_ISSUE = {
    work: ['ICESCR', 'ICRMW', 'C97', 'C143', 'C189', 'C188', 'MLC 2006', 'C181', 'C190', 'C87', 'C98'],
    forced: ['C29', 'P29', 'C105', 'Palermo Protocol', 'ICCPR', 'ICRMW', 'C181'],
    passport: ['ICRMW', 'C189', 'C29', 'P29', 'ICCPR', 'C181'],
    detention: ['ICCPR', 'ICRMW', 'CAT'], 'return': ['CAT', 'ICCPR', 'ICRMW'], refugee: ['ICCPR', 'CAT'], torture: ['CAT', 'ICCPR'],
    discrim: ['CERD', 'ICCPR', 'ICESCR', 'C143', 'ICRMW'], women: ['CEDAW', 'C189', 'C190'], child: ['CRC'],
    civil: ['ICCPR', 'C87'], esc: ['ICESCR', 'CRC']
  };
  var PROC_KEY = {ccpr: 'ICCPR', cescr: 'ICESCR', cedaw: 'CEDAW', cat: 'CAT', cerd: 'CERD', crc: 'CRC', cmw: 'ICRMW'};
  var BOUND = {ratified: 1, yes: 1, Party: 1, accession: 1, 'applied (declared)': 1};
  // court decisions: situation tags per problem
  var SIT = {
    work: ['wages', 'injury', 'dismissed', 'employer', 'fees', 'health', 'coverage', 'housing', 'union', 'welfare', 'passport'],
    forced: ['forced', 'passport', 'fees', 'wages'], passport: ['passport', 'forced'], detention: ['arrest'], 'return': ['arrest', 'residence'], refugee: ['residence'],
    torture: ['arrest', 'forced'], discrim: ['discrimination'], women: ['discrimination', 'forced', 'wages'], child: ['welfare', 'residence'],
    civil: ['union', 'discrimination', 'residence'], esc: ['health', 'housing', 'welfare', 'injury']
  };
  // the country's own rules (coded in IMR's databases): words in the rule's name per problem
  var RULE = {
    work: ['minimum wage', 'wage', 'hours', 'working time', 'coverage', 'contract', 'rest'],
    forced: ['identity and travel documents', 'changing employer', 'recruitment fees', 'agency', 'recruiters', 'abuse'],
    passport: ['identity and travel documents', 'changing employer'],
    women: ['abuse', 'maternity', 'domestic workers', 'departure without', 'exit without'],
    detention: ['route to long-term', 'changing employer'], 'return': ['return', 'redress at home'], esc: ['social', 'welfare', 'living arrangements'],
    discrim: ['coverage', 'freedom of association'], civil: ['freedom of association', 'family may accompany'], child: ['family may accompany']
  };
  var REMEDY_RULES = ['dispute resolution', 'complaint channel', 'labor inspection', 'redress at home'];

  var DATA = null, CD = null, CC = '', ST = {A: null, state: ''};

  function issues() { var a = ST.A || {}; return a.issue && a.issue.length ? a.issue : ['work']; }
  function stateName() { var a = ST.A || {}; return a.where === 'id' ? 'Indonesia' : (a.country && a.country !== 'unsure' ? a.country : ''); }
  function cname() { return CD ? (ID() && CD.id ? CD.id : CD.en) : stateName(); }

  function load(cb) {
    if (!DATA) { getJSON('/legal-clinic/drafter-data.json', function (d) { DATA = d || {iso: {}, rat: {}}; load(cb); }); return; }
    var n = stateName(), c = n === 'Indonesia' ? 'ID' : (DATA.iso[n] || '');
    if (!c) { CC = ''; CD = null; cb(); return; }
    if (c === CC && CD) { cb(); return; }
    CC = c; CD = null;
    getJSON('/features/c/' + c + '.json', function (d) { if (CC === c) { CD = d; cb(); } });
  }

  // ---------- 1. the law that applies ----------
  function treaties() {
    var want = [], st = {};
    issues().forEach(function (i) { (BY_ISSUE[i] || []).forEach(function (k) { if (want.indexOf(k) < 0) want.push(k); }); });
    if (want.indexOf('ICRMW') < 0) want.push('ICRMW');
    (CD && CD.treaties || []).forEach(function (t) {
      var k = t.i;
      if (BOUND[t.st]) st[k] = {b: 1, y: t.d}; else if ((t.st === 'signed' || t.st === 'sig') && !st[k]) st[k] = {b: 0, y: t.d};
    });
    ((DATA && DATA.rat && DATA.rat[CC]) || []).forEach(function (r) {
      var k = r[0].replace(/^C0+/, 'C'); if (r[1] === 'ratified' || r[3] === 'yes') st[k] = st[k] && st[k].b ? st[k] : {b: 1, y: r[2]};
    });
    var p = window.CLINIC_PROC && window.CLINIC_PROC[stateName()];
    if (p) Object.keys(p).forEach(function (k) { var t = PROC_KEY[k]; if (t && !(st[t] && st[t].b)) st[t] = {b: 1, y: '', viaProc: 1}; });
    var out = want.filter(function (k) { return st[k] && INS[k]; }).map(function (k) { return {k: k, s: st[k]}; });
    var missing = want.filter(function (k) { return !st[k] && INS[k]; });
    return {list: out, missing: missing};
  }
  function rules() {
    var all = (CD && CD.coded) || [], words = [], seen = {}, out = [], rem = [];
    issues().forEach(function (i) { (RULE[i] || []).forEach(function (w) { words.push(w); }); });
    function pick(list, ws, max) {
      var r = [];
      ws.forEach(function (w) { all.forEach(function (c) { var k = c.fn + '|' + c.g; if (r.length < max && !seen[k] && c.fn.toLowerCase().indexOf(w) >= 0 && c.vl) { seen[k] = 1; r.push(c); } }); });
      return r;
    }
    out = pick(all, words, 4); rem = pick(all, REMEDY_RULES, 2);
    return {main: out, remedy: rem};
  }
  function laws() {
    var L = (CD && CD.laws) || [];
    var score = function (l) { var s = l.ty === 'statute' ? 3 : l.ty === 'constitution' ? 2 : l.ty === 'regulation' ? 1 : 0; if (/unverified/i.test(l.tp || '')) s -= 2; return s; };
    return L.slice().sort(function (a, b) { return score(b) - score(a); }).slice(0, 4);
  }
  function decisions() {
    var want = {};
    issues().forEach(function (i) { (SIT[i] || []).forEach(function (s) { want[s] = 1; }); });
    var D = ((CD && CD.dec) || []).filter(function (d) { return (d.si || []).some(function (s) { return want[s]; }) && (d.pe || d.pi); });
    D.sort(function (a, b) { return (b.o === 'won' || b.o === 'lost' ? 1 : 0) - (a.o === 'won' || a.o === 'lost' ? 1 : 0) || String(b.d).localeCompare(String(a.d)); });
    return D.slice(0, 3);
  }
  function ideas() {
    var a = ST.A || {}, n = esc(cname() || H('the country responsible', 'negara yang bertanggung jawab')), out = [];
    out.push([H('Which state answers for it', 'Negara mana yang bertanggung jawab'),
      H('A UN body examines what a state did or failed to do, not what an employer or agent did. Here that state is ' + n + '. It answers for its own officials, and for not protecting you from an employer or agent when it knew, or should have known, of the risk.',
        'Badan PBB memeriksa apa yang dilakukan atau dilalaikan oleh sebuah negara, bukan oleh majikan atau agen. Di sini negara itu adalah ' + n + '. Negara bertanggung jawab atas perbuatan pejabatnya sendiri, dan atas kelalaiannya melindungi anda dari majikan atau agen jika negara tahu, atau seharusnya tahu, ada bahaya.')]);
    var dom = {
      done: H('You have a final decision at home. That is usually what UN committees need before they look at a case.', 'Anda sudah mendapat putusan akhir di dalam negeri. Biasanya itulah yang dibutuhkan komite PBB sebelum memeriksa sebuah kasus.'),
      ongoing: H('Your case at home is still going on. Committees normally wait until it ends; the UN experts (Special Procedures) do not have to wait.', 'Kasus anda di dalam negeri masih berjalan. Komite biasanya menunggu sampai kasus itu selesai; para ahli PBB (Prosedur Khusus) tidak perlu menunggu.'),
      none: H('Nothing has been tried at home yet. Most bodies first want you to use the courts, the labour office or the police. The rules below show where to start.', 'Belum ada upaya di dalam negeri. Sebagian besar badan ingin anda lebih dulu memakai pengadilan, kantor ketenagakerjaan, atau polisi. Aturan di bawah menunjukkan dari mana anda dapat mulai.'),
      blocked: H('You could not use the courts at home, or it was not safe. Say why in the draft: being sent home, no money for a lawyer, or fear of arrest are accepted reasons when they are explained.', 'Anda tidak dapat memakai pengadilan di dalam negeri, atau hal itu tidak aman. Jelaskan alasannya dalam draf: dipulangkan, tidak punya uang untuk pengacara, atau takut ditangkap dapat diterima sebagai alasan jika dijelaskan.')
    };
    out.push([H('Try the remedies at home first', 'Tempuh dulu upaya di dalam negeri'), dom[a.domestic] || dom.none]);
    var tm = {
      m4: H('Your last decision is recent. You are within every UN time limit, but some are short (six months for the race discrimination committee), so do not wait.', 'Putusan terakhir anda masih baru. Anda masih dalam semua batas waktu PBB, tetapi ada yang singkat (enam bulan untuk komite diskriminasi rasial), jadi jangan menunggu.'),
      m6: H('Some time limits are short: six months for the race discrimination committee. Act soon.', 'Sebagian batas waktu singkat: enam bulan untuk komite diskriminasi rasial. Segera bertindak.'),
      y1: H('The six-month limit for the race discrimination committee may have passed; one year applies to the committees on economic and social rights and on children.', 'Batas enam bulan untuk komite diskriminasi rasial mungkin sudah lewat; batas satu tahun berlaku untuk komite hak ekonomi dan sosial serta komite hak anak.'),
      y5: H('The Human Rights Committee accepts cases up to five years after the last decision; other committees may already be closed.', 'Komite HAM menerima kasus sampai lima tahun setelah putusan terakhir; komite lain mungkin sudah tertutup.'),
      old: H('More than five years have passed, so most committees will need a good reason for the delay. The UN experts have no fixed time limit.', 'Sudah lebih dari lima tahun, sehingga sebagian besar komite akan meminta alasan yang kuat atas keterlambatan itu. Para ahli PBB tidak memiliki batas waktu yang tetap.')
    };
    out.push([H('Watch the time', 'Perhatikan batas waktu'), tm[a.time] || H('Time limits run from the last decision at home: six months for the race discrimination committee, one year for the committees on economic and social rights and on children, five years for the Human Rights Committee. The UN experts have none.', 'Batas waktu dihitung sejak putusan terakhir di dalam negeri: enam bulan untuk komite diskriminasi rasial, satu tahun untuk komite hak ekonomi dan sosial serta komite hak anak, lima tahun untuk Komite HAM. Para ahli PBB tidak memiliki batas waktu.')]);
    return out;
  }
  function outcome(o) { return o === 'won' ? ['ok', H('The worker won', 'Pekerja menang')] : o === 'lost' ? ['no', H('The worker lost', 'Pekerja kalah')] : ['', H('Outcome not coded', 'Hasil belum dikode')]; }

  function renderLaw() {
    var box = $('#lawbox'); if (!box) return;
    var n = esc(cname());
    if (!stateName()) {
      box.innerHTML = '<h3 class="lw-h">' + H('The law that applies to your case', 'Hukum yang berlaku untuk kasus anda') + '</h3><p class="small">' +
        H('Choose the country responsible in the questions above to see its treaties, its rules and what its courts have decided.', 'Pilih negara yang bertanggung jawab dalam pertanyaan di atas untuk melihat perjanjian internasional yang mengikatnya, aturannya, dan putusan pengadilannya.') + '</p>';
      return;
    }
    if (!CD) { box.innerHTML = '<h3 class="lw-h">' + H('The law that applies to your case', 'Hukum yang berlaku untuk kasus anda') + '</h3><p class="small">' + (CC ? H('Loading…', 'Memuat…') : H('IMR has no country file for ' + n + ' yet. The Clinic officer will check the law for you.', 'IMR belum memiliki berkas negara untuk ' + n + '. Petugas Klinik akan memeriksa hukumnya untuk anda.')) + '</p>'; return; }
    var T = treaties(), R = rules(), Lw = laws(), D = decisions(), I = ideas(), h = '';
    h += '<h3 class="lw-h">' + H('The law that applies to your case: ', 'Hukum yang berlaku untuk kasus anda: ') + n + '</h3>';
    h += '<p class="lw-lead">' + H('Four things decide most cases: the promises the country has made, its own rules, what its courts have decided, and three ideas about how UN bodies work. Here they are for the problems you chose, in plain words.',
      'Ada empat hal yang menentukan sebagian besar kasus: janji yang telah dibuat negara itu, aturannya sendiri, putusan pengadilannya, dan tiga gagasan tentang cara kerja badan PBB. Berikut ini semuanya untuk masalah yang anda pilih, dalam bahasa sederhana.') + '</p>';
    // ideas
    h += '<div class="lw-ideas">' + I.map(function (x, i) { return '<div class="lw-idea"><span class="lw-n">' + (i + 1) + '</span><b>' + x[0] + '</b><p>' + x[1] + '</p></div>'; }).join('') + '</div>';
    // treaties
    h += '<details class="lw-sec" open><summary>' + H('Promises ' + n + ' has made', 'Janji yang telah dibuat ' + n) + ' <span class="lw-c">' + T.list.length + '</span></summary>';
    h += '<p class="small">' + H('A country that ratifies a treaty promises to respect these rights for everyone on its territory, including migrant workers.', 'Negara yang meratifikasi sebuah perjanjian internasional, yaitu menyatakan diri terikat olehnya, berjanji menghormati hak-hak ini bagi semua orang di wilayahnya, termasuk pekerja migran.') + '</p>';
    h += T.list.length ? '<ul class="lw-list">' + T.list.map(function (t) {
      var x = INS[t.k], tag = t.s.b ? '<span class="tag ok">' + H('Bound', 'Terikat') + (t.s.y ? H(' since ', ' sejak ') + esc(t.s.y) : '') + '</span>' : '<span class="tag mid">' + H('Signed, not ratified', 'Ditandatangani, belum diratifikasi') + '</span>';
      return '<li>' + tag + ' <b>' + esc(H(x[0], x[1])) + '</b><br><span>' + esc(H(x[2], x[3])) + '</span></li>';
    }).join('') + '</ul>' : '<p class="small">' + H('IMR has no record of the treaties most relevant to these problems for ' + n + '.', 'IMR tidak memiliki catatan tentang perjanjian internasional yang paling relevan dengan masalah ini untuk ' + n + '.') + '</p>';
    h += '<p class="small">' + H('Only treaties in IMR\'s records are listed. Full lists: ', 'Hanya perjanjian dalam catatan IMR yang dicantumkan. Daftar lengkap: ') + '<a href="https://indicators.ohchr.org/" target="_blank" rel="noopener">OHCHR</a> · <a href="https://normlex.ilo.org/" target="_blank" rel="noopener">ILO NORMLEX</a>.</p></details>';
    // own rules
    var RR = R.main.concat(R.remedy);
    if (RR.length) {
      h += '<details class="lw-sec" open><summary>' + H('What ' + n + '\'s own rules say', 'Apa kata aturan ' + n + ' sendiri') + ' <span class="lw-c">' + RR.length + '</span></summary>';
      h += '<p class="small">' + H('From IMR\'s reading of the law, with the legal source. The last ones show where to complain at home.', 'Dari pembacaan IMR atas hukumnya, dengan sumber hukumnya. Yang terakhir menunjukkan ke mana anda dapat mengadu di dalam negeri.') + '</p><ul class="lw-list">' +
        RR.map(function (c) {
          var nm = ID() && c.fi ? c.fi : c.fn, v = ID() && c.vi ? c.vi : c.vl;
          return '<li><b>' + esc(nm) + '</b>' + (c.g ? ' <span class="lw-g">' + esc(c.g) + '</span>' : '') + '<br><span>' + esc(v) + '</span>' +
            (c.n || c.src ? '<details class="lw-more"><summary>' + H('Details and source', 'Rincian dan sumber') + '</summary>' + (c.n ? '<p lang="en">' + esc(c.n) + '</p>' : '') + (c.src ? '<p class="small" lang="en">' + esc(c.src) + '</p>' : '') + '</details>' : '') + '</li>';
        }).join('') + '</ul></details>';
    }
    // laws
    if (Lw.length) {
      h += '<details class="lw-sec"><summary>' + H('Laws of ' + n + ' in IMR\'s collection', 'Undang-undang dan peraturan ' + n + ' dalam koleksi IMR') + ' <span class="lw-c">' + ((CD.L && CD.L.laws) || Lw.length) + '</span></summary><ul class="lw-list">' +
        Lw.map(function (l) { return '<li><b lang="en">' + esc(l.t) + '</b>' + (l.o && l.o !== l.t ? ' <span class="lw-g">' + esc(l.o) + '</span>' : '') + (l.tp ? '<br><span lang="en">' + esc(l.tp.replace(/\s*\((added|checked)[^)]*\)\s*$/, '')) + '</span>' : '') + (l.u ? ' <a href="' + esc(l.u) + '" target="_blank" rel="noopener">' + H('Official text ↗', 'Teks resmi ↗') + '</a>' : '') + '</li>'; }).join('') +
        '</ul><p class="small"><a href="/laws/">' + H('See all laws in IMR\'s collection →', 'Lihat semua peraturan dalam koleksi IMR →') + '</a></p></details>';
    }
    // decisions
    h += '<details class="lw-sec"' + (D.length ? ' open' : '') + '><summary>' + H('What courts in ' + n + ' have decided', 'Putusan pengadilan di ' + n) + ' <span class="lw-c">' + ((CD.L && CD.L.decisions) || 0) + '</span></summary>';
    if (D.length) {
      h += '<p class="small">' + H('Cases like yours, chosen from IMR\'s collection. Each was decided on its own facts; it shows how courts have reasoned, not how your case will end.', 'Kasus yang mirip dengan kasus anda, dipilih dari koleksi IMR. Setiap kasus diputus berdasarkan faktanya sendiri; kasus ini menunjukkan cara pengadilan bernalar, bukan bagaimana kasus anda akan berakhir.') + '</p><ul class="lw-list">' +
        D.map(function (d) { var o = outcome(d.o); return '<li>' + (o[0] ? '<span class="tag ' + o[0] + '">' + o[1] + '</span> ' : '') + '<b lang="en">' + esc(d.n) + '</b> <span class="lw-g">' + esc(d.ct) + ', ' + esc(String(d.d || '').slice(0, 4)) + '</span><br><span>' + esc(ID() && d.pi ? d.pi : d.pe) + '</span> <a href="/court-decisions/d/' + encodeURIComponent(d.id) + '/">' + H('Read more →', 'Baca selengkapnya →') + '</a></li>'; }).join('') + '</ul>';
    } else h += '<p class="small">' + H('IMR has no plain-language summary yet of a decision from ' + n + ' on these problems.', 'IMR belum memiliki ringkasan sederhana tentang putusan dari ' + n + ' untuk masalah ini.') + '</p>';
    h += '<p class="small"><a href="/court-decisions/">' + H('Search all court decisions →', 'Cari semua putusan pengadilan →') + '</a> · <a href="/legal-help/?country=' + esc(CC) + '">' + H('Free legal assistance for ' + n + ' →', 'Bantuan hukum gratis untuk ' + n + ' →') + '</a></p></details>';
    h += '<p class="small lw-foot">' + H('A guide, not legal advice. The Clinic officer checks the law for your case before anything is sent.', 'Ini panduan, bukan nasihat hukum. Petugas Klinik memeriksa hukumnya untuk kasus anda sebelum apa pun dikirim.') + ' <button type="button" class="linkbtn" id="lwprint">' + H('Print or save this page', 'Cetak atau simpan halaman ini') + '</button></p>';
    box.innerHTML = h;
  }

  // ---------- 2. two ways to send ----------
  var VOICE = null, REC = null, vt;
  function newRef() { var d = new Date(), c = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', s = ''; for (var i = 0; i < 5; i++) s += c[Math.floor(Math.random() * c.length)]; return 'IMR-' + d.toISOString().slice(0, 10).replace(/-/g, '') + '-' + s; }
  function renderWays() {
    var w = $('#sendways'); if (!w) return;
    var keep = w.querySelector('#sw-form') && !w.querySelector('#sw-form').hidden;
    var vals = {}; w.querySelectorAll('#sw-form [id]').forEach(function (e) { if ('value' in e && e.type !== 'checkbox' && e.type !== 'file') vals[e.id] = e.value; });
    var canRec = !!(navigator.mediaDevices && window.MediaRecorder);
    w.innerHTML = '<h3 class="lw-h">' + H('Two ways to send your case', 'Dua cara mengirim kasus anda') + '</h3>' +
      '<div class="sw-row">' +
      '<button type="button" class="sw-opt" id="sw-simple"><b>' + H('The simple way', 'Cara sederhana') + '</b><span>' + H('About 5 minutes. Tell us your story by voice or in writing. IMR is a small team: we read every case when we can, and it helps us understand what workers face. We cannot promise to contact you or to prepare a draft.', 'Sekitar 5 menit. Ceritakan kejadiannya dengan suara atau tulisan. IMR adalah tim kecil: kami membaca setiap kasus jika kami sempat, dan kasus itu membantu kami memahami apa yang dihadapi pekerja. Kami tidak dapat menjanjikan akan menghubungi anda atau menyusun draf.') + '</span></button>' +
      '<button type="button" class="sw-opt" id="sw-full"><b>' + H('Write the full draft yourself', 'Tulis sendiri draf lengkapnya') + '</b><span>' + H('About 30 minutes. For a lawyer, an NGO or anyone who wants to prepare the whole communication. You can download it, or send it to IMR to check.', 'Sekitar 30 menit. Untuk pengacara, LSM, atau siapa pun yang ingin menyiapkan seluruh komunikasi. Anda dapat mengunduhnya, atau mengirimnya ke IMR untuk diperiksa.') + '</span></button></div>' +
      '<form id="sw-form" class="sw-form" novalidate' + (keep ? '' : ' hidden') + '>' +
      '<label>' + H('Your name', 'Nama anda') + ' <input id="sw-name" autocomplete="name" required></label>' +
      '<label>' + H('If we are able to help, how can we reach you? Email, or a phone number with WhatsApp', 'Jika kami dapat membantu, bagaimana kami dapat menghubungi anda? Email, atau nomor telepon dengan WhatsApp') + ' <span class="opt-l">' + H('(optional)', '(tidak wajib)') + '</span><input id="sw-contact"></label>' +
      '<label>' + H('Are you the person this happened to?', 'Apakah anda orang yang mengalami kejadian ini?') + ' <select id="sw-who"><option value="self">' + H('Yes', 'Ya') + '</option><option value="other">' + H('No, I am helping them (family, friend, field staff)', 'Bukan, saya membantunya (keluarga, teman, pendamping lapangan)') + '</option></select></label>' +
      (canRec ? '<div class="voice"><p><b>' + H('Speak instead of writing.', 'Anda dapat berbicara, tidak perlu menulis.') + '</b> ' + H('Press the button and tell us what happened, in your own language. Up to 5 minutes.', 'Tekan tombolnya dan ceritakan apa yang terjadi, dalam bahasa anda sendiri. Paling lama 5 menit.') + '</p><div class="vrow"><button type="button" class="rec" id="sw-rec"><span class="dot" aria-hidden="true"></span><span id="sw-rectext">' + (VOICE ? H('Record again', 'Rekam ulang') : H('Record my story', 'Rekam cerita saya')) + '</span></button><span id="sw-time"></span></div>' + (VOICE ? '<p class="small" id="sw-have">' + H('Your recording is ready to send.', 'Rekaman anda siap dikirim.') + '</p>' : '') + '</div>' : '') +
      '<label>' + H('What happened? Short is fine: when, where, who, and what you want now.', 'Apa yang terjadi? Singkat saja cukup: kapan, di mana, siapa, dan apa yang anda inginkan sekarang.') + ' <textarea id="sw-story" rows="5"></textarea></label>' +
      '<p class="small">' + H('Keep your documents (passport copy, contract, payslips, messages, any decision). If you are in danger now, call the police or your embassy first; this form is not an emergency service. ', 'Simpan dokumen anda (salinan paspor, kontrak, slip gaji, pesan, putusan apa pun). Jika anda dalam bahaya sekarang, hubungi polisi atau kedutaan lebih dulu; formulir ini bukan layanan darurat. ') + ' <a href="/legal-help/' + (CC ? '?country=' + esc(CC) : '') + '">' + H('Find free legal assistance →', 'Cari bantuan hukum gratis →') + '</a></p>' +
      '<label class="chk"><input type="checkbox" id="sw-ok"> ' + H('Send this to the IMR Legal Clinic. The Clinic may keep it to assess the case and will not share it without my permission.', 'Kirim ini ke Klinik Hukum IMR. Klinik boleh menyimpannya untuk menilai kasus ini dan tidak akan membagikannya tanpa izin saya.') + '</label>' +
      '<p class="sendfail" id="sw-err" hidden></p>' +
      '<div class="navrow"><button type="submit" class="b1" id="sw-send">' + H('Send to the Clinic', 'Kirim ke Klinik') + '</button></div></form>';
    Object.keys(vals).forEach(function (k) { var e = document.getElementById(k); if (e) e.value = vals[k]; });
  }
  function err(msg) { var e = $('#sw-err'); e.hidden = false; e.textContent = msg; }
  document.addEventListener('click', function (e) {
    if (e.target.closest('#sw-simple')) { var f = $('#sw-form'); f.hidden = false; $('#sw-name').focus(); return; }
    if (e.target.closest('#sw-full')) { var t = $('#todraft'); if (t) t.click(); return; }
    if (e.target.closest('#lwprint')) { window.print(); return; }
    if (e.target.closest('#sw-rec')) {
      var b = $('#sw-rec');
      if (REC) { REC.stop(); return; }
      navigator.mediaDevices.getUserMedia({audio: true}).then(function (st) {
        var chunks = [], sec = 0; REC = new MediaRecorder(st);
        REC.ondataavailable = function (ev) { chunks.push(ev.data); };
        REC.onstop = function () { clearInterval(vt); st.getTracks().forEach(function (t) { t.stop(); }); VOICE = new Blob(chunks, {type: REC.mimeType || 'audio/webm'}); REC = null; renderWays(); };
        REC.start(); b.classList.add('on'); $('#sw-rectext').textContent = H('Stop recording', 'Berhenti merekam');
        vt = setInterval(function () { sec++; $('#sw-time').textContent = Math.floor(sec / 60) + ':' + ('0' + sec % 60).slice(-2); if (sec >= 300 && REC) REC.stop(); }, 1000);
      }).catch(function () { $('#sw-rectext').textContent = H('Microphone not allowed. Please write instead.', 'Mikrofon tidak diizinkan. Silakan menulis saja.'); });
    }
  });
  document.addEventListener('submit', function (e) {
    if (e.target.id !== 'sw-form') return;
    e.preventDefault();
    var name = $('#sw-name').value.trim(), contact = $('#sw-contact').value.trim(), story = $('#sw-story').value.trim();
    if (!name) { err(H('Please write your name.', 'Mohon tulis nama anda.')); return; }
    if (!story && !VOICE) { err(H('Please record or write what happened.', 'Mohon rekam atau tulis apa yang terjadi.')); return; }
    if (!$('#sw-ok').checked) { err(H('Please tick the box to agree to send it.', 'Mohon centang kotak persetujuan untuk mengirimnya.')); return; }
    var REF = newRef(), who = $('#sw-who').value === 'self' ? 'The person affected' : 'Someone helping the person affected';
    var draft = 'SIMPLE WAY: story only. The page told the person that IMR reads cases when it can and does not promise contact or a draft.\nReference: ' + REF +
      '\nState responsible: ' + (stateName() || 'not given') + '\nSent by: ' + who + '\nName: ' + name + '\nContact: ' + contact +
      '\nPage language: ' + (document.documentElement.lang || 'en') + '\nVoice message: ' + (VOICE ? 'yes (attached)' : 'no') +
      '\n\nWhat happened, in their own words:\n' + (story || '(see voice message)') + '\n\nAnswers to the eight questions:\n' + (($('#answers') || {}).value || '');
    var fd = new FormData();
    [['form-name', 'clinic-intake'], ['reference', REF], ['answers', ($('#answers') || {}).value || ''], ['suggested_mechanisms', ($('#suggested') || {}).value || ''],
      ['draft', draft], ['language', document.documentElement.lang || 'en'], ['author_name', name], ['contact', contact || 'not given'], ['facts', story],
      ['mechanism', 'Simple way: story only, no draft requested'], ['consent', 'yes']].forEach(function (p) { fd.append(p[0], p[1]); });
    if (VOICE) fd.append('voice_message', new File([VOICE], REF + '-voice.' + ((VOICE.type.split('/')[1] || 'webm').split(';')[0]), {type: VOICE.type}));
    var btn = $('#sw-send'); btn.disabled = true; btn.textContent = H('Sending…', 'Mengirim…');
    function again() { btn.disabled = false; btn.textContent = H('Send to the Clinic', 'Kirim ke Klinik'); }
    function keep() { again(); if (window.IMROutbox) window.IMROutbox.queue(REF, fd).catch(function () { fail(); }); else fail(); }
    function fail() { again(); err(H('It could not be sent just now. Please try again, or email your story to secretariat@theimr.org with the reference ' + REF + '.', 'Belum dapat dikirim. Silakan coba lagi, atau kirim cerita anda lewat email ke secretariat@theimr.org dengan nomor referensi ' + REF + '.')); }
    function done(ref) { VOICE = null; var f = $('#sw-form'); f.innerHTML = '<p><b>' + H('Sent. Thank you.', 'Terkirim. Terima kasih.') + '</b> ' + H('Your reference: ', 'Nomor referensi anda: ') + '<b>' + esc(ref) + '</b>.</p><p>' + H('IMR reads every case when it can. We cannot promise a reply. If you want to take the case further yourself, use "Write the full draft yourself" above, or contact a legal assistance organisation.', 'IMR membaca setiap kasus jika sempat. Kami tidak dapat menjanjikan balasan. Jika anda ingin membawa kasus ini lebih jauh sendiri, pakai "Tulis sendiri draf lengkapnya" di atas, atau hubungi organisasi bantuan hukum.') + ' <a href="/legal-help/">' + H('Find free legal assistance →', 'Cari bantuan hukum gratis →') + '</a></p>'; f.scrollIntoView({block: 'center'}); }
    if (navigator.onLine === false) { keep(); return; }
    fetch('/', {method: 'POST', body: fd})
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); done(REF); })
      .catch(function (x) { if (!/^HTTP /.test(x && x.message)) keep(); else fail(); });
  });

  // ---------- public ----------
  function show(A) { ST.A = A; renderWays(); renderLaw(); load(renderLaw); }
  new MutationObserver(function () { if (ST.A) { renderLaw(); renderWays(); } }).observe(document.documentElement, {attributes: true, attributeFilter: ['lang']});
  window.ClinicLaw = {show: show};
})();
