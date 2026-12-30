/* "Your IMR guide" (oto, 29-30 Dec 2026; first called "Make your own flyer"). The reader picks a country and a problem; the page builds a
   one-page A4 flyer from IMR's own data: the rules as coded, two court decisions with plain summaries,
   and free help in that country. Data: /legal-clinic/ask/c/<CC>.json (the same files Ask IMR uses).
   The flyer carries a QR code and the address of this page with the choice in it, so a printed copy
   always leads back to the live, updated version. Built by build/flyers/make_page.py (lists below). */
(function () {
  var CFG = window.IMR_MAKER || { countries: [], topics: [] };
  var $ = function (id) { return document.getElementById(id); };
  var cache = {};
  var lang = function () { return document.documentElement.lang === 'id' ? 'id' : 'en'; };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var T = {
    en: { pick: 'Choose…', rules: 'What the rules say', courts: 'What courts decided', help: 'Free help in ', next: 'Keep exploring',
      won: 'Worker won', lost: 'Worker lost', unknown: 'Outcome not coded yet', advisory: 'Advisory opinion', ai: 'First-pass summary, not yet checked by a person', read: 'Read the ruling', src: 'Source', none_r: 'We have not coded a rule on this yet for this country.',
      none_d: 'No court decision on this in our database yet for this country.', none_h: 'See theimr.org/legal-help for free legal assistance near you.',
      qr: 'This guide online, always up to date:', made: 'Made on', fig: 'From IMR\'s databases. Legal information, not legal advice. If you are in danger now, call the local emergency number.',
      head: function (t, c) { return t + ' in ' + c; }, kick: 'Your IMR guide', empty: 'Little on this topic for this country yet. Try: ',
      ask: 'Ask IMR a question in your own words',
      // Shared "help us" wording (tools/publish/99_help_us.py, PR 336): copy exactly.
      helpCheck: 'Help us check this. We are a small team, and every check by a person makes this summary more reliable for the workers and families who use it.',
      helpWait: 'Some of this page still waits for a person to check or code it. We are a small team, and every check makes it more reliable for the workers and families who use it.',
      helpLink: 'Help check or translate →', share: 'Share this page', copied: 'Link copied', probs: 'Common problems and first steps', helpall: 'All free legal assistance' },
    id: { pick: 'Pilih…', rules: 'Apa kata aturannya', courts: 'Apa putusan pengadilan', help: 'Bantuan gratis di ', next: 'Jelajahi lebih lanjut',
      won: 'Pekerja menang', lost: 'Pekerja kalah', unknown: 'Hasil belum dikode', advisory: 'Pendapat nasihat', ai: 'Ringkasan awal, belum diperiksa manusia', read: 'Baca putusannya', src: 'Sumber', none_r: 'Kami belum mengode aturan tentang hal ini untuk negara ini.',
      none_d: 'Belum ada putusan pengadilan tentang hal ini untuk negara ini dalam basis data kami.', none_h: 'Lihat theimr.org/legal-help untuk bantuan hukum gratis di dekat anda.',
      qr: 'Panduan ini secara daring, selalu terbaru:', made: 'Dibuat pada', fig: 'Dari basis data IMR. Informasi hukum, bukan nasihat hukum. Bila anda dalam bahaya sekarang, hubungi nomor darurat setempat.',
      head: function (t, c) { return t + ' di ' + c; }, kick: 'Panduan IMR anda', empty: 'Data tentang topik ini untuk negara ini masih sedikit. Coba: ',
      ask: 'Tanya IMR dengan kata-kata anda sendiri',
      helpCheck: 'Bantu kami memeriksanya. Tim kami kecil, dan setiap pemeriksaan oleh orang membuat ringkasan ini lebih andal bagi pekerja dan keluarga yang memakainya.',
      helpWait: 'Sebagian isi halaman ini masih menunggu diperiksa atau dikodekan oleh orang. Tim kami kecil, dan setiap pemeriksaan membuatnya lebih andal bagi pekerja dan keluarga yang memakainya.',
      helpLink: 'Bantu memeriksa atau menerjemahkan →', share: 'Bagikan halaman ini', copied: 'Tautan tersalin', probs: 'Masalah yang sering terjadi dan langkah pertama', helpall: 'Semua bantuan hukum gratis' }
  };
  function name(list, code) { for (var i = 0; i < list.length; i++) if (list[i][0] === code) return list[i]; return null; }
  function fill() {
    var L = lang(), c = $('mk-c'), t = $('mk-t'), cv = c.value, tv = t.value;
    c.innerHTML = '<option value="">' + T[L].pick + '</option>' + CFG.countries.map(function (x) { return '<option value="' + x[0] + '">' + esc(L === 'id' ? x[2] : x[1]) + '</option>'; }).join('');
    t.innerHTML = '<option value="">' + T[L].pick + '</option>' + CFG.topics.map(function (x) { return '<option value="' + x[0] + '">' + esc(L === 'id' ? x[2] : x[1]) + '</option>'; }).join('');
    c.value = cv; t.value = tv;
  }
  function load(cc) {
    if (cache[cc]) return Promise.resolve(cache[cc]);
    return fetch('/legal-clinic/ask/c/' + cc + '.json').then(function (r) { return r.json(); }).then(function (d) { cache[cc] = d; return d; });
  }
  function has(x, t) { return (x.t || []).indexOf(t) >= 0; }
  var AI = /^AI first pass, not yet checked by a person\.\s*/, AI_ID = /^(Ringkasan )?[^.]*belum diperiksa[^.]*\.\s*/i;
  var PLACEHOLDER_ID = /sedang disiapkan|belum dibaca/;
  var CJK = /[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/;
  // The help directory writes places in Indonesian. In English: "Seluruh X" becomes "Across <country>",
  // other Indonesian place notes are left out rather than shown half in Indonesian.
  function cityText(c, L, cn) {
    c = String(c || '');
    if (L === 'id' || !/\b(seluruh|dengan|bagi|buka|terdekat|setiap|pusat|kota|dan)\b/i.test(c)) return c;
    var out = /seluruh/i.test(c) ? 'Across ' + cn : '';
    if (/24 jam/.test(c)) out += (out ? '; ' : '') + 'open 24 hours';
    return out;
  }
  // Decision titles: names written in Chinese, Japanese or Korean become "court (topic)" with the
  // original citation underneath; in Indonesian the title says "Putusan ..., <year>", and the name
  // stays as a citation (source citations stay as in the original, oto 3 Dec 2026).
  function decTitle(q, L, cn) {
    var nm = String(q.nm || ''), topic = (nm.match(/\(([^()]*)\)\s*$/) || [])[1] || '';
    var cite = nm.replace(/\s*\([^()]*\)\s*$/, '').replace(/^[^,]*,\s*/, '');
    if (L === 'id') return ['Putusan pengadilan di ' + cn + ', ' + q.d, CJK.test(nm) ? cite : ''];
    if (CJK.test(nm)) return [q.ct + (topic ? ' (' + topic + ')' : ''), nm.replace(/\s*\([^()]*\)\s*$/, '').replace(/^[^,]*,\s*/, '')];
    return [nm, ''];
  }
  function pickDecisions(d, t, L) {
    // Summaries checked by a person (st S or P) first, worker wins before losses; then first-pass summaries.
    // Bare listings ("Listing only") are left out: they say nothing a reader can use.
    var rank = function (x) { return (x.st === 'C' ? 10 : 0) + ({ won: 0, advisory: 1, lost: 2 }[x.oc] || 3); };
    return d.decisions.filter(function (x) {
      return has(x, t) && (x.pe || x.pi) && !/^Listing only/.test(x.pe || '') && (L !== 'id' || (x.pi && !PLACEHOLDER_ID.test(x.pi)));
    }).sort(function (a, b) {
      return (rank(a) - rank(b)) || String(b.d).localeCompare(String(a.d));
    }).slice(0, 2);
  }
  var GRP_ID = { 'domestic workers': 'pekerja rumah tangga', 'country of origin': 'negara asal', 'domestic workers going abroad': 'pekerja rumah tangga yang berangkat ke luar negeri',
    'migrant domestic workers': 'pekerja rumah tangga migran', 'Work Permit holders': 'pemegang Work Permit', 'workers under bilateral memoranda': 'pekerja berdasarkan nota kesepahaman bilateral',
    'farm workers': 'pekerja pertanian', 'sea fishers': 'awak kapal perikanan', 'crew of vessels of 20 tons and over (E-10)': 'awak kapal 20 ton ke atas (E-10)',
    'coastal fishers and aquaculture (E-9)': 'nelayan pesisir dan budi daya perikanan (E-9)', 'distant-water fishing crew': 'awak kapal perikanan laut lepas',
    'coastal and offshore fishers': 'nelayan pesisir dan lepas pantai', 'technical intern trainees': 'peserta pemagangan teknis (technical intern trainees)',
    'specified skilled workers': 'pekerja berketerampilan khusus', 'construction and farm workers': 'pekerja konstruksi dan pertanian',
    'plantation and farm workers': 'pekerja perkebunan dan pertanian', 'foreign domestic helpers': 'pekerja rumah tangga asing' };
  function cut(s, n) { s = String(s || ''); return s.length > n ? s.slice(0, s.lastIndexOf(' ', n)) + '…' : s; }
  function pickRules(d, t) {
    var seen = {}, out = [];
    d.rules.forEach(function (r) { var k = r.f + '|' + r.v; if (has(r, t) && !seen[k] && out.length < 3) { seen[k] = 1; out.push(r); } });
    return out;
  }
  function qr(url) {
    if (!window.qrcode) return '';
    var q = window.qrcode(0, 'M'); q.addData(url); q.make();
    return q.createSvgTag({ cellSize: 3, margin: 0, scalable: true });
  }
  function render() {
    var L = lang(), cc = $('mk-c').value, t = $('mk-t').value, box = $('mk-flyer'), x = T[L];
    var ql = new URLSearchParams(location.search).get('lang'), lq = (L === 'id' || ql === 'id') ? 'id' : (ql && ql !== 'en' ? ql : '');
    var url = 'https://theimr.org' + location.pathname + (cc && t ? '?c=' + cc + '&t=' + t + (lq ? '&lang=' + lq : '') : '');
    if (cc && t) { try { history.replaceState(null, '', url.replace('https://theimr.org', '')); } catch (e) {} }
    $('mk-print').disabled = !(cc && t);
    if (!(cc && t)) { box.hidden = true; return; }
    load(cc).then(function (d) {
      var C = name(CFG.countries, cc), TP = name(CFG.topics, t), cn = L === 'id' ? C[2] : C[1], tn = L === 'id' ? TP[2] : TP[1];
      var rules = pickRules(d, t), decs = pickDecisions(d, t, L), help = (d.help || []).slice(0, 3);
      var other = CFG.topics.filter(function (p) { return p[0] !== t && (d.rules.some(function (r) { return has(r, p[0]); }) || d.decisions.some(function (r) { return has(r, p[0]); })); }).slice(0, 5);
      var r = rules.length ? '<ul class="mk-rules">' + rules.map(function (q) {
        var grp = String(q.g || '').split(' · ').slice(1).join(' · '); if (L === 'id') grp = GRP_ID[grp] || grp;
        return '<li>' + (grp ? '<i>' + esc(grp) + '</i>' : '') + '<b>' + esc(L === 'id' ? q.fi : q.f) + '</b><span>' + esc(L === 'id' ? q.vi : q.v) + '</span>' + (L === 'en' && q.n ? '<small>' + esc(cut(q.n, 150)) + '</small>' : '') +
          (q.s ? '<em>' + x.src + ': ' + esc(cut(q.s, 110)) + '</em>' : '') + '</li>';
      }).join('') + '</ul>' : '<p class="mk-none">' + x.none_r + '</p>';
      var dc = decs.length ? decs.map(function (q) {
        var link = 'https://theimr.org/court-decisions/d/' + q.id + '/', txt = L === 'id' ? (q.pi || q.pe) : (q.pe || q.pi), ai = AI.test(q.pe || '');
        txt = txt.replace(AI, '').replace(AI_ID, '');
        return '<div class="mk-dec"><span class="mk-oc mk-' + esc(q.oc) + '">' + (x[q.oc] || x.unknown) + '</span>' + (ai ? '<span class="mk-ai">' + x.ai + '</span>' : '') + '<b>' + esc(decTitle(q, L, cn)[0]) + '</b><small>' + esc(L === 'id' ? decTitle(q, L, cn)[1] : (decTitle(q, L, cn)[1] ? decTitle(q, L, cn)[1] + ' · ' + q.d : q.ct + ', ' + q.d)) + '</small><p>' +
          esc(cut(txt, 240)) + '</p><a href="' + link + '?ref=your-guide">' + x.read + ' → theimr.org/court-decisions/d/' + esc(q.id) + '</a></div>';
      }).join('') : '<p class="mk-none">' + x.none_d + '</p>';
      var hp = help.length ? '<ul class="mk-help">' + help.map(function (h) {
        return '<li><b>' + esc(h.nm) + '</b>' + (cityText(h.city, L, cn) ? ' · ' + esc(cityText(h.city, L, cn)) : '') + '<span>' + esc(L === 'id' ? (h.di || h.de) : (h.de || h.di)) + '</span>' +
          ((h.tel || []).length ? '<em>' + esc(h.tel.join(' · ')) + '</em>' : '') + (h.web ? '<a href="' + esc(h.web) + '">' + esc(h.web.replace(/^https?:\/\//, '').replace(/\/$/, '')) + '</a>' : '') + '</li>';
      }).join('') + '</ul>' : '<p class="mk-none">' + x.none_h + '</p>';
      var q = (L === 'id' ? '&lang=id' : '') + '&ref=your-guide', probs = CFG.problems.indexOf(cc) >= 0 ? '/legal-clinic/problems/' + cc.toLowerCase() + '/' : '/legal-clinic/problems/';
      var nx = [[x.ask, '/legal-clinic/'], [x.probs, probs], [x.helpall, '/legal-help/']].map(function (n) {
        return '<a href="https://theimr.org' + n[1] + '?' + q.slice(1) + '"><b>' + esc(n[0]) + ' →</b><i>theimr.org' + n[1].replace(/\/$/, '') + '</i></a>';
      }).join('');
      var emptyNote = (!rules.length && !decs.length && other.length) ? '<p class="mk-empty">' + x.empty + other.map(function (p) { return esc(L === 'id' ? p[2] : p[1]); }).join(', ') + '.</p>' : '';
      var today = new Date().toISOString().slice(0, 10);
      var anyAI = decs.some(function (q) { return AI.test(q.pe || '') || q.oc === 'unknown'; });
      var helpTxt = anyAI ? x.helpCheck : ((!rules.length || !decs.length) ? x.helpWait : '');
      var helpBox = helpTxt ? '<div class="mk-helpus"><p>' + helpTxt + '</p><a href="https://theimr.org/support/' + (L === 'id' ? '?lang=id' : '') + '#volunteer" data-imr-help="volunteer">' + x.helpLink +
        '</a> <i>theimr.org/support</i> <button type="button" class="mk-share" data-imr-help="share">' + x.share + '</button></div>' : '';
      box.innerHTML = '<div class="mk-sheet">' +
        '<header class="mk-mast"><img src="/country-sheets/logo-b.png" alt="IMR" width="48" height="48"><div><b>Institute for Migrant Rights</b><small>theimr.org</small></div><span>' + x.kick + '</span></header>' +
        '<h2 class="mk-h">' + esc(x.head(tn, cn)) + '</h2>' + emptyNote +
        '<div class="mk-cols"><section><h3>' + x.rules + '</h3>' + r + '</section><section><h3>' + x.courts + '</h3>' + dc + '</section></div>' +
        '<section class="mk-hp"><h3>' + x.help + esc(cn) + '</h3>' + hp + '</section>' +
        helpBox + '<section class="mk-next"><h3>' + x.next + '</h3><div>' + nx + '</div></section>' +
        '<div class="mk-foot"><div class="mk-qr">' + qr(url) + '</div><div><b>' + x.qr + '</b><a href="' + esc(url) + '">' + esc(url.replace(/^https?:\/\//, '')) + '</a><small>' + x.made + ' ' + today + '. ' + x.fig + '</small></div></div>' +
        '</div>';
      box.hidden = false;
      // A copy straight under <body>, the only thing shown when printing (see the print CSS).
      var pc = $('mk-pcopy');
      if (!pc) { pc = document.createElement('div'); pc.id = 'mk-pcopy'; pc.setAttribute('data-noi18n', ''); document.body.appendChild(pc); }
      pc.innerHTML = box.innerHTML;
    });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.mk-share'); if (!b) return;
    var u = location.href, x = T[lang()];
    if (navigator.share) { navigator.share({ title: document.title, url: u }).catch(function () {}); return; }
    (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { b.textContent = x.copied; }).catch(function () {});
  });
  function init() {
    fill();
    var p = new URLSearchParams(location.search);
    if (p.get('c')) $('mk-c').value = p.get('c');
    if (p.get('t')) $('mk-t').value = p.get('t');
    $('mk-c').addEventListener('change', render);
    $('mk-t').addEventListener('change', render);
    $('mk-print').addEventListener('click', function () {
      try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'your-guide-print/' + $('mk-c').value + '/' + $('mk-t').value, title: 'Printed an IMR guide', event: true }); } catch (e) {}
      (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(function () { window.print(); });
    });
    new MutationObserver(function () { fill(); render(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    render();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
