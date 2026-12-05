/* IMR mark on tables and files that pages make in the browser ("Download this table", result sheets).
   Copied to /assets/imr-download-mark.js and added to every page by tools/imr_mark/run.py.
   Only files the visitor downloads are changed, at the moment of download:
     CSV   the table is unchanged; one blank line, then a "Source" line naming IMR, the page,
           the date, the licence and the citation, at the very end (Excel shows it under the table)
     JSON  a "provenance" object first, when the file is a JSON object
     TXT   two lines naming IMR at the top
     HTML  a footer with the IMR seal and the same note
   Nothing is sent anywhere. */
(function () {
  'use strict';
  if (window.__imrDownloadMark) return;
  window.__imrDownloadMark = true;
  var CITE = 'Institute for Migrant Rights (IMR), Migration Jurisprudence from the South, https://doi.org/10.5281/zenodo.24389324';
  function today() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function page() { return 'https://theimr.org' + location.pathname; }
  function note() {
    return 'Source: Institute for Migrant Rights (IMR), ' + page() + ', downloaded ' + today() +
      '. Licence CC BY 4.0: share and adapt with credit to IMR. Cite: ' + CITE + '. Check IMR files: https://theimr.org/v/';
  }
  function markText(text, type, name) {
    type = (type || '').toLowerCase(); name = (name || '').toLowerCase();
    if (text.indexOf('theimr.org/v/') !== -1) return text;          // already marked
    if (/csv/.test(type) || /\.csv$/.test(name)) {
      var nl = text.indexOf('\r\n') !== -1 ? '\r\n' : '\n';
      var end = /\r?\n$/.test(text) ? '' : nl;
      return text + end + nl + '"' + note().replace(/"/g, '""') + '"' + nl;
    }
    if (/json/.test(type) || /\.json$/.test(name)) {
      try {
        var d = JSON.parse(text);
        if (d && typeof d === 'object' && !Array.isArray(d) && !d.provenance) {
          var out = { provenance: { publisher: 'Institute for Migrant Rights (IMR)', url: page(), downloaded: today(),
            license: 'https://creativecommons.org/licenses/by/4.0/', cite: CITE, check: 'https://theimr.org/v/' } };
          for (var k in d) if (Object.prototype.hasOwnProperty.call(d, k)) out[k] = d[k];
          return JSON.stringify(out, null, /\n/.test(text) ? 2 : 0);
        }
      } catch (e) { /* not JSON: leave it */ }
      return text;
    }
    if (/html/.test(type) || /\.html?$/.test(name)) {
      var foot = '<footer style="margin:32px 0 0;padding-top:12px;border-top:1px solid #ccc;display:flex;gap:12px;align-items:center;font:13px/1.5 system-ui,sans-serif;color:#2E2116">' +
        '<img src="https://theimr.org/v/seal.png" alt="IMR seal" width="56" height="56">' +
        '<span>' + note().replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span></footer>';
      return /<\/body>/i.test(text) ? text.replace(/<\/body>/i, foot + '</body>') : text + foot;
    }
    if (/text\/plain/.test(type) || /\.txt$/.test(name)) {
      return 'Institute for Migrant Rights (IMR), ' + page() + ', downloaded ' + today() + '\n' +
        'Licence CC BY 4.0. Cite: ' + CITE + '\n\n' + text;
    }
    return text;
  }

  // Remember the text of Blobs made from plain strings, so the download can be marked when it happens.
  var NativeBlob = window.Blob, texts = new WeakMap(), urls = {};
  try {
    var Wrapped = function (parts, opts) {
      var b = new NativeBlob(parts, opts);
      if (parts && parts.length && Array.prototype.every.call(parts, function (p) { return typeof p === 'string'; })) {
        texts.set(b, Array.prototype.join.call(parts, ''));
      }
      return b;
    };
    Wrapped.prototype = NativeBlob.prototype;
    window.Blob = Wrapped;
    var nativeCreate = URL.createObjectURL;
    URL.createObjectURL = function (obj) {
      var u = nativeCreate.call(URL, obj);
      if (texts.has(obj)) urls[u] = { text: texts.get(obj), type: obj.type };
      return u;
    };
  } catch (e) { return; }

  function swap(a) {
    if (!a || !a.hasAttribute || !a.hasAttribute('download')) return;
    var href = a.getAttribute('href') || '', name = a.getAttribute('download') || '';
    if (a.__imrDone === href) return;            // this exact file was marked already
    try {
      if (urls[href]) {
        var src = urls[href], marked = markText(src.text, src.type, name);
        if (marked !== src.text) a.href = URL.createObjectURL(new NativeBlob([marked], { type: src.type }));
      } else if (/^data:[^,]*,/.test(href) && !/;base64,/.test(href.slice(0, href.indexOf(',') + 1))) {
        var head = href.slice(0, href.indexOf(',') + 1), body = decodeURIComponent(href.slice(head.length));
        var m = markText(body, head.slice(5), name);
        if (m !== body) a.href = head + encodeURIComponent(m);
      }
    } catch (e) { /* leave the download as it was */ }
    a.__imrDone = a.getAttribute('href');
  }
  var nativeClick = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function () { swap(this); return nativeClick.apply(this, arguments); };
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[download]') : null;
    if (a) swap(a);
  }, true);
})();
