/* Site search (Pagefind, built at publish time into /pagefind/ by the Netlify build command).
   Works without a server: the index is a set of small static files fetched as needed. */
(function () {
  var PER = 10, shown = 0, results = [], pf = null, seq = 0;
  var $ = function (id) { return document.getElementById(id); };
  function t(en, id) { return window.FT ? FT.t(en, id) : en; }
  function esc(s) { return window.FT ? FT.esc(s) : String(s); }
  function load() {
    if (!pf) pf = import('/pagefind/pagefind.js').then(function (m) { m.options({excerptLength: 26}); return m; });
    return pf;
  }
  function status(s) { $('s-status').textContent = s; }
  function more() {
    var next = results.slice(shown, shown + PER); shown += next.length;
    $('s-more').hidden = shown >= results.length;
    return Promise.all(next.map(function (r) { return r.data(); })).then(function (list) {
      list.forEach(function (d) {
        var li = document.createElement('li');
        var url = d.url.replace(/index\.html$/, '');
        var title = (d.meta && d.meta.title) || url;
        li.innerHTML = '<a href="' + esc(url) + '">' + esc(title) + '</a><p class="s-ex">' + d.excerpt + '</p><p class="s-url">' + esc(url) + '</p>';
        $('s-results').appendChild(li);
      });
    });
  }
  function run(q) {
    var my = ++seq;
    $('s-results').innerHTML = ''; $('s-more').hidden = true; shown = 0; results = [];
    if (window.FT) FT.setParams({q: q});
    if (!q) { status(''); return; }
    status(t('Searching…', 'Mencari…'));
    load().then(function (m) { return m.search(q); }).then(function (res) {
      if (my !== seq) return;
      results = res.results;
      var n = results.length;
      try { document.dispatchEvent(new CustomEvent('imr:search', {detail: {n: n}})); } catch (e) {}
      status(n ? t(n === 1 ? '1 page found' : n.toLocaleString('en') + ' pages found', n.toLocaleString('id') + ' halaman ditemukan')
               : t('No pages found. Try fewer or different words.', 'Tidak ada halaman yang ditemukan. Coba kata lain atau lebih sedikit kata.'));
      return more();
    }).catch(function () {
      if (my === seq) status(t('Search is not available on this copy of the site.', 'Pencarian tidak tersedia pada salinan situs ini.'));
    });
  }
  function start() {
    var input = $('s-q');
    input.placeholder = t('For example: unpaid wages, Malaysia', 'Misalnya: gaji tidak dibayar, Malaysia');
    $('s-form').addEventListener('submit', function (e) { e.preventDefault(); run(input.value.trim()); });
    $('s-more').addEventListener('click', more);
    var timer;
    input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(function () { run(input.value.trim()); }, 350); });
    var q = new URLSearchParams(location.search).get('q') || '';
    input.value = q;
    if (q) run(q); else input.focus();
  }
  if (window.FT && FT.start) FT.start(function () { if (!start.done) { start.done = 1; start(); } else { var i = $('s-q'); i.placeholder = t('For example: unpaid wages, Malaysia', 'Misalnya: gaji tidak dibayar, Malaysia'); run(i.value.trim()); } });
  else document.addEventListener('DOMContentLoaded', start);
})();
