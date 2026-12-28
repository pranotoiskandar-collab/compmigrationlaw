/* Controls for the open course page /courses/coding-law-across-traditions/.
   Copied into the site by build/course-pages/build_course.py; the data is in course-data.js.
   Everything the visitor chooses stays in this browser (localStorage), nothing is sent. */
(function () {
  'use strict';
  var D = window.COURSE_DATA;
  if (!D) return;
  var KEY = 'imr-course-coding-law';
  var BASE = '/court-decisions/d/';

  var T = {
    en: {
      leave: 'Leave out', back: 'Put back', remove: 'Remove', added: 'added', yours: 'your reading',
      forTrad: 'added for ', used: 'Added',
      decisions: function (n) { return n === 1 ? '1 decision' : n + ' decisions'; },
      sugFrom: function (c) { return 'Decisions from ' + c + ' for this exercise'; },
      instead: 'Use these in place of the Indonesian decisions named above.',
      fill: function (n, c) { return (n === 1 ? '1 of these comes' : n + ' of these come') + ' from elsewhere in the same region, because the IMR data has too few decisions from ' + c + ' for this step.'; },
      won: 'Decided for the migrant side', lost: 'Decided against the migrant side',
      none: function (c) { return 'The IMR data has no decisions from ' + c + ' that fit this exercise yet. The Indonesian decisions named above still work.'; },
      mob: 'Decisions that record the argument on freedom to move and change employers come first; the others record other arguments.',
      pilot: 'Decisions from the AI pilot sample.',
      dwHas: function (c) { return 'IMR\u2019s scores for the rules on domestic work in ' + c + ' (2 meets the benchmark, 1 meets part of it, 0 does not):'; },
      dwNone: function (c) { return 'IMR has not scored the rules on domestic work in ' + c + ' yet. Students can score them from the law itself and compare with a country that has been scored.'; },
      dwLink: 'All the scores',
      st: { P: 'checked against the judgment', S: 'coded from summaries, not yet checked against the judgment', C: 'candidate, not yet coded' },
      printBy: 'Adapted from Coding Law across Traditions, a draft syllabus by Pranoto Iskandar (Institute for Migrant Rights), CC BY 4.0. Decisions from: ',
      tradNone: 'No added readings', countries: 'Countries', courts: 'Regional and international courts',
      dwCourt: 'IMR scores the rules on domestic work country by country. Choose a country for this exercise.',
      noPrint: 'If no print window opened, the app you are reading this in may block printing. Some phone and tablet apps do. You can download your version as a file with the button beside this one, or open this page in Safari or Chrome and print or save it from there.',
      fileName: 'coding-law-across-traditions.html',
      lk: { pub: 'Published version', oa: 'Open access', free: 'Free copy', pd: 'Full text, free of copyright' }
    },
    id: {
      leave: 'Lewati', back: 'Pakai lagi', remove: 'Hapus', added: 'ditambahkan', yours: 'bacaan anda',
      forTrad: 'tambahan untuk ', used: 'Sudah ditambahkan',
      decisions: function (n) { return n + ' putusan'; },
      sugFrom: function (c) { return 'Putusan dari ' + c + ' untuk latihan ini'; },
      instead: 'Gunakan putusan-putusan ini sebagai pengganti putusan Indonesia yang disebut di atas.',
      fill: function (n, c) { return n + ' di antaranya berasal dari negara lain di kawasan yang sama, karena data IMR belum cukup memuat putusan dari ' + c + ' untuk langkah ini.'; },
      won: 'Dimenangkan pihak migran', lost: 'Tidak dimenangkan pihak migran',
      none: function (c) { return 'Data IMR belum memuat putusan dari ' + c + ' yang cocok untuk latihan ini. Putusan Indonesia yang disebut di atas tetap dapat dipakai.'; },
      mob: 'Putusan yang mencatat argumen tentang kebebasan berpindah dan berganti majikan didahulukan; sisanya mencatat argumen lain.',
      pilot: 'Putusan dari sampel uji coba AI.',
      dwHas: function (c) { return 'Nilai IMR untuk aturan pekerjaan rumah tangga di ' + c + ' (2 memenuhi tolok ukur, 1 memenuhi sebagian, 0 tidak memenuhi):'; },
      dwNone: function (c) { return 'IMR belum menilai aturan pekerjaan rumah tangga di ' + c + '. Mahasiswa dapat menilainya langsung dari peraturannya, lalu membandingkannya dengan negara yang sudah dinilai.'; },
      dwLink: 'Semua nilai',
      st: { P: 'sudah dicocokkan dengan naskah putusan', S: 'dikodekan dari ringkasan, belum dicocokkan dengan naskah putusan', C: 'kandidat, belum dikodekan' },
      printBy: 'Diadaptasi dari Coding Law across Traditions, draf silabus oleh Pranoto Iskandar (Institute for Migrant Rights), CC BY 4.0. Putusan dari: ',
      tradNone: 'Tanpa bacaan tambahan', countries: 'Negara', courts: 'Pengadilan regional dan internasional',
      dwCourt: 'IMR menilai aturan pekerjaan rumah tangga per negara. Pilih sebuah negara untuk latihan ini.',
      noPrint: 'Jika jendela cetak tidak terbuka, aplikasi yang anda pakai untuk membaca halaman ini mungkin memblokir pencetakan. Beberapa aplikasi di ponsel dan tablet memang begitu. Anda dapat mengunduh versi anda sebagai berkas dengan tombol di sebelahnya, atau membuka halaman ini di Safari atau Chrome lalu mencetak atau menyimpannya dari sana.',
      fileName: 'mengodekan-hukum-lintas-tradisi.html',
      lk: { pub: 'Versi terbit', oa: 'Akses terbuka', free: 'Salinan gratis', pd: 'Teks lengkap, bebas hak cipta' }
    }
  };
  // Indonesian names for the domestic-work factors scored in the IMR data.
  var DWID = {
      "Coverage by labor law": "Cakupan hukum ketenagakerjaan",
      "Written contract in a language understood": "Kontrak tertulis dalam bahasa yang dipahami",
      "Minimum wage": "Upah minimum",
      "Wage payment protection": "Perlindungan pembayaran upah",
      "Hours of work": "Jam kerja",
      "Weekly rest": "Istirahat mingguan",
      "Paid annual leave": "Cuti tahunan berbayar",
      "Keeping own identity and travel documents": "Menyimpan sendiri dokumen identitas dan perjalanan",
      "Living arrangements and privacy": "Tempat tinggal dan privasi",
      "Changing employer": "Berganti pemberi kerja",
      "Agency licensing and liability": "Izin dan tanggung jawab agen penyalur",
      "Labor inspection": "Pengawasan ketenagakerjaan",
      "Dispute resolution": "Penyelesaian sengketa",
      "Social security and maternity": "Jaminan sosial dan cuti melahirkan",
      "Protection from abuse, harassment and violence": "Perlindungan dari penganiayaan, pelecehan, dan kekerasan",
      "Freedom of association": "Kebebasan berserikat",
      "Departure without sex, age or destination bans": "Keberangkatan tanpa larangan berdasarkan jenis kelamin, usia, atau negara tujuan",
      "Contract checked before departure": "Kontrak diperiksa sebelum keberangkatan",
      "No recruitment fees for domestic workers": "Tanpa biaya perekrutan bagi pekerja rumah tangga",
      "Pre-departure orientation": "Pembekalan sebelum keberangkatan",
      "Welfare fund or insurance": "Dana kesejahteraan atau asuransi",
      "Labor attachés and shelters abroad": "Atase ketenagakerjaan dan rumah singgah di luar negeri",
      "Domestic workers at home protected by labor law": "Pekerja rumah tangga di dalam negeri dilindungi hukum ketenagakerjaan",
      "Bilateral instruments on domestic work": "Perjanjian antarnegara tentang pekerjaan rumah tangga"
  };
  function lang() { return /^id/.test(document.documentElement.lang || '') ? 'id' : 'en'; }
  function t() { return T[lang()]; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  var st;
  try { st = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { st = {}; }
  st.off = st.off || {}; st.added = st.added || {};
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }

  var COUNTRY = {};
  D.countries.forEach(function (c) { COUNTRY[c[0]] = c; });
  function cname(code) { var c = COUNTRY[code]; return c ? (lang() === 'id' ? c[2] : c[1]) : code; }
  var TRAD = {};
  D.trad.forEach(function (x) { TRAD[x.key] = x; });
  function srcName(k) { var c = D.srcCourse[k]; return c ? (lang() === 'id' ? c.id : c.en) : ''; }

  var selC = document.getElementById('cr-country');
  var selT = document.getElementById('cr-trad');
  var school = document.getElementById('cr-school');
  var printHead = document.getElementById('cr-printhead');
  var sections = [].slice.call(document.querySelectorAll('.cr-s'));

  // ---------------------------------------------------------------- country list
  function fillCountries() {
    var keep = selC.value || st.country || '';
    while (selC.options.length > 1) selC.remove(1);
    while (selC.querySelector('optgroup')) selC.removeChild(selC.querySelector('optgroup'));
    [0, 1].forEach(function (court) {
      var g = document.createElement('optgroup');
      g.label = court ? t().courts : t().countries;
      g.setAttribute('data-noi18n', '');
      D.countries.forEach(function (c) {
        if (c[0] === 'ID' || (c[4] ? 1 : 0) !== court) return;
        var o = document.createElement('option');
        o.value = c[0]; o.textContent = cname(c[0]) + ' (' + t().decisions(c[3]) + ')';
        g.appendChild(o);
      });
      selC.appendChild(g);
    });
    selC.value = COUNTRY[keep] ? keep : '';
  }

  // ---------------------------------------------------------------- decisions for each exercise
  function decLi(id) {
    var d = D.dec[id];
    if (!d) return '';
    var s = t().st[d[4]] || '';
    return '<li><a href="' + BASE + encodeURIComponent(id) + '/">' + esc(d[0]) + '</a> <span class="cr-meta">' +
      esc(D.courts[d[1]]) + (d[2] ? ', ' + esc(d[2]) : '') + (d[5] !== st.country ? ' \u00b7 ' + esc(cname(d[5])) : '') +
      (s ? ' \u00b7 ' + esc(s) : '') + '</span></li>';
  }
  function list(ids) { return ids && ids.length ? '<ul>' + ids.map(decLi).join('') + '</ul>' : ''; }

  function renderDecisions() {
    var code = st.country, L = t();
    document.querySelectorAll('.cr-dec').forEach(function (box) {
      box.setAttribute('data-noi18n', '');
      if (!code || !D.sug[code]) { box.innerHTML = ''; return; }
      var n = box.getAttribute('data-ex'), s = D.sug[code], fill = s.fill || {}, c = cname(code), h = '', notes = [];
      var KEY = { one: '1', branch: '3', agree: '4', machine: '4', reasons: '5', travel: 't' };
      if (n === 'wonlost') {
        if ((s['2w'] || []).length || (s['2l'] || []).length) {
          h = '<p class="cr-meta">' + esc(L.won) + '</p>' + list(s['2w']) + '<p class="cr-meta">' + esc(L.lost) + '</p>' + list(s['2l']);
          ['2w', '2l'].forEach(function (k) { if (fill[k]) notes.push(L.fill(fill[k], c)); });
        }
      } else if (n === 'dw') {
        var dw = D.dw[code];
        h = COUNTRY[code][4] ? '<p>' + esc(L.dwCourt) + '</p>' : dw ? '<p>' + esc(L.dwHas(c)) + '</p><ul>' + dw.f.map(function (f) { return '<li>' + esc(lang() === 'id' && DWID[f[0]] || f[0]) + ': <b>' + esc(f[1]) + '</b></li>'; }).join('') + '</ul>'
               : '<p>' + esc(L.dwNone(c)) + '</p>';
        h += '<p class="cr-meta"><a href="/domestic-workers/">' + esc(L.dwLink) + '</a></p>';
        box.innerHTML = '<div class="cr-box"><h4>' + esc(L.sugFrom(c)) + '</h4>' + h + '</div>';
        return;
      } else {
        var k = KEY[n], ids = s[k] || [];
        if (ids.length) {
          h = list(ids);
          if (fill[k]) notes.push(L.fill(fill[k], c));
          if (n === 'reasons') notes.push(L.mob);
        }
        if (n === 'machine' && (s['7'] || []).length) {
          h += '<p class="cr-meta">' + esc(L.pilot) + '</p>' + list(s['7']);
          if (fill['7']) notes.push(L.fill(fill['7'], c));
        }
      }
      if (!h) { box.innerHTML = '<div class="cr-box"><p>' + esc(L.none(c)) + '</p></div>'; return; }
      box.innerHTML = '<div class="cr-box"><h4>' + esc(L.sugFrom(c)) + '</h4><p class="cr-meta">' + esc(L.instead) + '</p>' + h +
        notes.map(function (x) { return '<p class="cr-meta">' + esc(x) + '</p>'; }).join('') + '</div>';
    });
  }

  // ---------------------------------------------------------------- readings
  function tradItems(n) {
    var x = TRAD[st.trad];
    if (!x) return [];
    var out = [];
    if (n === '8' && x.glenn) out.push({ c: x.glenn, f: '' });
    (x['s' + n] || []).forEach(function (r) { out.push({ c: r.cite, f: r.course }); });
    return out;
  }
  function linksHtml(c) {
    var ls = (D.links || {})[c];
    if (!ls || !ls.length) return '';
    return '<ul class="cr-links">' + ls.map(function (l) {
      return '<li><a href="' + esc(l[2]) + '" class="cr-lk cr-lk-' + esc(l[0]) + '" rel="noopener">' + esc(t().lk[l[0]] || '') +
        '</a> <span class="cr-host">' + esc(l[1]) + '</span></li>';
    }).join('') + '</ul>';
  }
  function addedLi(r, rid, tag, removable) {
    return '<li class="cr-r' + (st.off[rid] ? ' off' : '') + '" data-rid="' + esc(rid) + '"><span class="cr-body"><span class="cr-cite">' + esc(r.c) +
      ' <span class="cr-tag">' + esc(tag) + '</span></span>' + linksHtml(r.c) + '</span> ' +
      (removable ? '<button type="button" class="cr-x gp-noprint" data-act="remove">' + esc(t().remove) + '</button>'
                 : '<button type="button" class="cr-x gp-noprint" data-act="drop" aria-pressed="' + (st.off[rid] ? 'true' : 'false') + '">' + esc(st.off[rid] ? t().back : t().leave) + '</button>') + '</li>';
  }
  function renderReadings() {
    var L = t();
    sections.forEach(function (sec) {
      var n = sec.getAttribute('data-s');
      sec.querySelectorAll('.cr-main .cr-r, .cr-sup .cr-r').forEach(function (li) {
        var off = !!st.off[li.getAttribute('data-rid')], b = li.querySelector('[data-act="drop"]');
        li.classList.toggle('off', off);
        if (b) { b.setAttribute('data-noi18n', ''); b.setAttribute('aria-pressed', off ? 'true' : 'false'); b.textContent = off ? L.back : L.leave; }
      });
      var box = sec.querySelector('.cr-added');
      box.setAttribute('data-noi18n', '');
      var trad = TRAD[st.trad], h = '';
      tradItems(n).forEach(function (r, i) { h += addedLi(r, 't-' + st.trad + '-' + n + '-' + i, L.forTrad + (lang() === 'id' ? trad.id : trad.en), false); });
      (st.added[n] || []).forEach(function (r, i) { h += addedLi(r, 'a-' + n + '-' + i, r.f ? srcName(r.f) : L.yours, true); });
      box.innerHTML = h;
      var have = {};
      (st.added[n] || []).forEach(function (r) { have[r.c] = 1; });
      sec.querySelectorAll('.cr-pool li').forEach(function (li) {
        var ce = li.querySelector('.cr-cite');
        if (!ce) return; // the reading's own list of links, not a pool reading
        var c = ce.textContent, used = !!have[c], b = li.querySelector('[data-act="add"]');
        li.classList.toggle('used', used);
        if (b) { b.disabled = used; b.setAttribute('data-noi18n', ''); b.textContent = used ? L.used : (lang() === 'id' ? 'Tambahkan' : 'Add'); }
      });
    });
  }

  function renderPrintHead() {
    var parts = [];
    if (school.value.trim()) parts.push('<b>' + esc(school.value.trim()) + '</b>');
    if (school.value.trim() || st.country) parts.push(esc(t().printBy + (st.country ? cname(st.country) : (lang() === 'id' ? 'Indonesia' : 'Indonesia'))));
    printHead.innerHTML = parts.join('<br>');
  }

  function render() { renderDecisions(); renderReadings(); renderPrintHead(); }

  // ---------------------------------------------------------------- events
  selC.addEventListener('change', function () { st.country = selC.value; save(); render(); });
  selT.addEventListener('change', function () { st.trad = selT.value; save(); render(); });
  school.addEventListener('input', function () { st.school = school.value.slice(0, 160); save(); renderPrintHead(); });
  // Printing. Some in-app browsers on phones ignore window.print(), so if no print
  // dialog opens we say so and offer the same version as a file to download.
  var printNote = document.getElementById('cr-printnote');
  var printOpened = false;
  window.addEventListener('beforeprint', function () { printOpened = true; renderPrintHead(); });
  if (window.matchMedia) {
    var pm = window.matchMedia('print');
    var onPm = function (m) { if (m.matches) printOpened = true; };
    if (pm.addEventListener) pm.addEventListener('change', onPm); else if (pm.addListener) pm.addListener(onPm);
  }
  document.getElementById('cr-print').addEventListener('click', function () {
    renderPrintHead();
    printOpened = false;
    if (printNote) printNote.hidden = true;
    try { window.print(); } catch (e) {}
    setTimeout(function () {
      if (!printOpened && printNote) { printNote.textContent = t().noPrint; printNote.hidden = false; }
    }, 1500);
  });

  function syllabusFile() {
    renderPrintHead();
    var main = document.querySelector('main').cloneNode(true);
    [].slice.call(main.querySelectorAll('.gp-noprint,.cr-r.off,.cr-x,.cr-more,.gp-btn,#comments,script,style,button,form,details,img,picture,video,iframe')).forEach(function (n) {
      if (n.parentNode) n.parentNode.removeChild(n);
    });
    [].slice.call(main.querySelectorAll('a[href]')).forEach(function (a) { a.setAttribute('href', a.href); });
    var ph = main.querySelector('#cr-printhead');
    if (ph) ph.removeAttribute('class');
    var css = 'body{font-family:Georgia,"Times New Roman",serif;max-width:46em;margin:2em auto;padding:0 1em;color:#172D24;line-height:1.55}' +
      'h1{font-size:1.7em;line-height:1.2}h2{font-size:1.3em;margin:1.6em 0 .3em}h3{font-size:1.05em;margin:1.1em 0 .3em}' +
      'a{color:#1E6B4A}.gp-num{font-size:.8em;letter-spacing:.04em;text-transform:uppercase;color:#3D5A4D;margin:2em 0 0}' +
      'ul{padding-left:1.3em}li{margin:.3em 0}@media print{a{color:#172D24;text-decoration:none}section{break-inside:auto}}';
    var html = '<!DOCTYPE html>\n<html lang="' + lang() + '"><head><meta charset="utf-8">' +
      '<meta name="viewport" content="width=device-width,initial-scale=1"><title>' + esc(document.title) + '</title>' +
      '<style>' + css + '</style></head><body>' + main.innerHTML + '</body></html>\n';
    return new Blob([html], { type: 'text/html;charset=utf-8' });
  }
  var saveBtn = document.getElementById('cr-save');
  if (saveBtn) saveBtn.addEventListener('click', function () {
    var url = URL.createObjectURL(syllabusFile());
    var a = document.createElement('a');
    a.href = url; a.download = t().fileName; a.rel = 'noopener';
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 60000);
  });
  document.getElementById('cr-reset').addEventListener('click', function () {
    st = { off: {}, added: {} }; save();
    selC.value = ''; selT.value = ''; school.value = '';
    render();
  });

  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.cr-s button[data-act]');
    if (!b) return;
    var sec = b.closest('.cr-s'), n = sec.getAttribute('data-s'), act = b.getAttribute('data-act');
    if (act === 'drop') {
      var rid = b.closest('.cr-r').getAttribute('data-rid');
      if (st.off[rid]) delete st.off[rid]; else st.off[rid] = 1;
    } else if (act === 'remove') {
      var i = +b.closest('.cr-r').getAttribute('data-rid').split('-')[2];
      (st.added[n] || []).splice(i, 1);
      Object.keys(st.off).forEach(function (k) { if (k.indexOf('a-' + n + '-') === 0) delete st.off[k]; });
    } else if (act === 'add') {
      var li = b.closest('li'), pid = li.getAttribute('data-pid'), idx = +pid.split('-p')[1] - 1, p = (D.pool[n] || [])[idx];
      if (!p) return;
      st.added[n] = st.added[n] || [];
      if (!st.added[n].some(function (r) { return r.c === p.cite; })) st.added[n].push({ c: p.cite, f: p.course });
    } else return;
    save(); renderReadings();
  });
  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (!f.classList || !f.classList.contains('cr-own')) return;
    e.preventDefault();
    var inp = f.querySelector('input'), v = inp.value.replace(/\s+/g, ' ').trim().slice(0, 400);
    if (!v) return;
    var n = f.closest('.cr-s').getAttribute('data-s');
    st.added[n] = st.added[n] || [];
    st.added[n].push({ c: v, f: '' });
    inp.value = ''; save(); renderReadings();
  });

  // Re-render our own words when the visitor switches between English and Indonesian.
  new MutationObserver(function () { fillCountries(); render(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });

  // ---------------------------------------------------------------- start
  fillCountries();
  if (st.trad && TRAD[st.trad]) selT.value = st.trad; else st.trad = '';
  if (!COUNTRY[st.country] || st.country === 'ID') st.country = '';
  selC.value = st.country;
  school.value = st.school || '';
  render();
})();
