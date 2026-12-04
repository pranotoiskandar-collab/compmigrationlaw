/* /international-standards/: court decisions and national laws by the international standard that addresses them.
   Data: /international-standards/standards.json (tools/publish/38_standards.py, from data/international-standards/). */
(function () {
  var FT = window.FT, $ = function (id) { return document.getElementById(id); };
  var D, MAX = 300;

  function code(i) { return D.codes[i]; }
  function label(i) { var c = code(i); return FT.t(c[2], c[3]); }
  function cname(cc) { var n = D.names[cc]; return n ? FT.t(n[0], n[1]) : cc; }
  function fam(f) { return FT.t(f[1], f[2]); }

  function counts() {
    var n = {};
    D.codes.forEach(function (c, i) { n[i] = [0, 0]; });
    D.decisions.forEach(function (d) { d[7].forEach(function (i) { n[i][0]++; }); });
    D.laws.forEach(function (l) { l[6].forEach(function (i) { n[i][1]++; }); });
    return n;
  }
  function fill() {
    var s = $('st-s').value || FT.param('s') || '', c = $('st-c').value || FT.param('c') || '';
    var n = counts();
    $('st-s').innerHTML = '<option value="">' + FT.esc(FT.t('All standards (overview)', 'Semua standar (ikhtisar)')) + '</option>' + D.fams.map(function (f) {
      return '<optgroup label="' + FT.esc(fam(f)) + '">' + D.codes.map(function (x, i) { return [x, i]; }).filter(function (x) { return x[0][1] === f[0] && (n[x[1]][0] + n[x[1]][1]); })
        .map(function (x) { return '<option value="' + x[0][0] + '">' + FT.esc(label(x[1])) + '</option>'; }).join('') + '</optgroup>';
    }).join('');
    var cs = {};
    D.decisions.forEach(function (d) { if (d[2]) cs[d[2]] = 1; });
    D.laws.forEach(function (l) { if (l[2]) cs[l[2]] = 1; });
    $('st-c').innerHTML = '<option value="">' + FT.esc(FT.t('All countries and bodies', 'Semua negara dan badan')) + '</option>' +
      Object.keys(cs).sort(function (a, b) { return cname(a).localeCompare(cname(b), FT.L); }).map(function (k) { return '<option value="' + k + '">' + FT.esc(cname(k)) + '</option>'; }).join('');
    $('st-s').value = s; $('st-c').value = c;
    var k = FT.param('k'); if (k && !$('st-k')._set) { $('st-k').value = k; $('st-k')._set = 1; }
  }
  function overview(c, q) {
    var n = {};
    D.codes.forEach(function (x, i) { n[i] = [0, 0]; });
    D.decisions.forEach(function (d) { if (!c || d[2] === c) d[7].forEach(function (i) { n[i][0]++; }); });
    D.laws.forEach(function (l) { if (!c || l[2] === c) l[6].forEach(function (i) { n[i][1]++; }); });
    var h = '<div class="ft-scroll"><table class="ft-t"><thead><tr><th>' + FT.esc(FT.t('Standard', 'Standar')) + '</th><th class="c">' + FT.esc(FT.t('Court decisions', 'Putusan pengadilan')) +
      '</th><th class="c">' + FT.esc(FT.t('National laws', 'Undang-undang nasional')) + '</th></tr></thead><tbody>';
    D.fams.forEach(function (f) {
      var rows = D.codes.map(function (x, i) { return [x, i]; }).filter(function (x) { return x[0][1] === f[0] && (!q || label(x[1]).toLowerCase().indexOf(q) >= 0); });
      if (!rows.length) return;
      h += '<tr><th colspan="3" scope="colgroup">' + FT.esc(fam(f)) + '</th></tr>';
      rows.forEach(function (x) {
        var i = x[1];
        h += '<tr><td><a href="#" data-s="' + x[0][0] + '">' + FT.esc(label(i)) + '</a>' + (x[0][5] ? ' <span class="ft-small">(' + FT.esc(x[0][5]) + ')</span>' : '') +
          '</td><td class="c">' + n[i][0] + '</td><td class="c">' + n[i][1] + '</td></tr>';
      });
    });
    return h + '</tbody></table></div>';
  }
  function render() {
    var s = $('st-s').value, c = $('st-c').value, k = $('st-k').value, q = ($('st-q').value || '').toLowerCase();
    FT.setParams({s: s, c: c, k: k === 'both' ? '' : k});
    if (!s) {
      $('st-count').textContent = D.decisions.length + ' ' + FT.t('decisions and', 'putusan dan') + ' ' + D.laws.length + ' ' + FT.t('laws carry at least one tag. Counts describe our collection; they are not a ranking of states.', 'undang-undang memiliki sedikitnya satu tag. Angka ini menggambarkan koleksi kami, bukan peringkat negara.');
      $('st-out').innerHTML = overview(c, q);
      return;
    }
    var i = D.codes.map(function (x) { return x[0]; }).indexOf(s), x = D.codes[i];
    var dec = k === 'l' ? [] : D.decisions.filter(function (d) { return d[7].indexOf(i) >= 0 && (!c || d[2] === c) && (!q || (d[1] + ' ' + cname(d[2])).toLowerCase().indexOf(q) >= 0); });
    var laws = k === 'd' ? [] : D.laws.filter(function (l) { return l[6].indexOf(i) >= 0 && (!c || l[2] === c) && (!q || (l[1] + ' ' + cname(l[2])).toLowerCase().indexOf(q) >= 0); });
    dec.sort(function (a, b) { return (a[5] === 'C') - (b[5] === 'C') || (a[3] < b[3] ? 1 : a[3] > b[3] ? -1 : 0); });
    laws.sort(function (a, b) { return cname(a[2]).localeCompare(cname(b[2]), FT.L) || (a[3] < b[3] ? 1 : -1); });
    $('st-count').textContent = dec.length + ' ' + FT.t('court decisions', 'putusan pengadilan') + ' · ' + laws.length + ' ' + FT.t('national laws', 'undang-undang nasional');
    var h = '<article class="ft-law"><h3><a href="' + FT.esc(x[4]) + '" rel="noopener">' + FT.esc(label(i)) + '</a></h3><p class="m">' +
      (x[5] ? FT.esc(x[5]) + ' · ' : '') + '<a href="#" data-s="">' + FT.esc(FT.t('Back to the overview', 'Kembali ke ikhtisar')) + '</a></p></article>';
    if (dec.length) {
      h += '<h2>' + FT.esc(FT.t('Court decisions', 'Putusan pengadilan')) + ' (' + dec.length + ')</h2><ul>' + dec.slice(0, MAX).map(function (d) {
        return '<li><a href="/court-decisions/d/' + FT.esc(d[0]) + '/">' + FT.esc(d[1]) + '</a> <span class="ft-small">' + FT.esc(cname(d[2])) + ' · ' + FT.esc(d[3]) +
          (d[5] === 'C' ? ' · ' + FT.esc(FT.t('unchecked candidate, tags provisional', 'kandidat belum diperiksa, tag sementara')) : '') + '</span></li>';
      }).join('') + '</ul>' + (dec.length > MAX ? '<p class="ft-note">' + FT.esc(FT.t('Showing the first ' + MAX + '. Choose a country or search to narrow the list, or use the filter in the court decisions collection.', 'Menampilkan ' + MAX + ' entri pertama. Pilih negara atau gunakan pencarian, atau pakai penyaring di koleksi putusan pengadilan.')) + ' <a href="/court-decisions/">' + FT.esc(FT.t('Court decisions', 'Putusan pengadilan')) + '</a></p>' : '');
    }
    if (laws.length) {
      h += '<h2>' + FT.esc(FT.t('National laws', 'Undang-undang nasional')) + ' (' + laws.length + ')</h2><ul>' + laws.slice(0, MAX).map(function (l) {
        var db = D.dbs[l[5]] || [l[5], l[5], '#'];
        return '<li>' + (l[4] ? '<a href="' + FT.esc(l[4]) + '" rel="noopener">' + FT.esc(l[1]) + '</a>' : FT.esc(l[1])) + ' <span class="ft-small">' + FT.esc(cname(l[2])) + (l[3] ? ' · ' + FT.esc(l[3]) : '') +
          ' · <a href="' + FT.esc(db[2]) + '">' + FT.esc(FT.t(db[0], db[1])) + '</a></span></li>';
      }).join('') + '</ul>';
    }
    if (!dec.length && !laws.length) h += '<p class="ft-note">' + FT.esc(FT.t('Nothing found for this choice.', 'Tidak ada hasil untuk pilihan ini.')) + '</p>';
    $('st-out').innerHTML = h;
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-s]');
    if (!a) return;
    e.preventDefault(); $('st-s').value = a.getAttribute('data-s'); render(); $('st-count').scrollIntoView({block: 'start'});
  });
  FT.json('/international-standards/standards.json').then(function (d) {
    D = d; fill(); render();
    ['st-s', 'st-c', 'st-k'].forEach(function (id) { $(id).addEventListener('change', render); });
    $('st-q').addEventListener('input', render);
    FT.onLang(function () { fill(); render(); });
  });
})();
