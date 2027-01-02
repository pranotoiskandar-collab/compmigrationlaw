/* IMR usage events for GoatCounter (cookie-free, no personal data). Counts database downloads, use of the
   main tools, and how people engage with a page. Events appear in the GoatCounter dashboard under paths
   starting with "event/". The plan behind them: docs/engagement-measurement.md.

   Privacy rules (keep them when adding events):
   - No cookies, no visitor id. Each engagement event fires at most once per page view.
   - Never record what anyone types: no search words, no form content (Legal Clinic pages included).
   - Phone and WhatsApp taps record the page, never the number. Links out record the website name only.
   - GoatCounter's "ignore this browser" setting (localStorage skipgc) still stops everything. */
(function () {
  /* A tagged link's code (utm_source, see docs/engagement-measurement.md) goes with every event as its source, so the
     dashboard can show reading and use per post, not only visits. Without a code GoatCounter uses the usual referrer. */
  var tag = "";
  try { tag = (new URLSearchParams(location.search).get("utm_source") || "").trim().slice(0, 60); } catch (e) {}
  function send(path, title) {
    try {
      var v = {path: path, title: title || path, event: true};
      if (tag) v.referrer = tag;
      if (window.goatcounter && window.goatcounter.count) window.goatcounter.count(v);
    } catch (e) {}
  }
  var page = location.pathname.replace(/index\.html$/, "") || "/";
  var lang = function () { try { return (localStorage.getItem("imr-lang") || document.documentElement.lang || "en").slice(0, 2); } catch (e) { return "en"; } };
  var fired = {};
  function once(path, title) { if (fired[path]) return; fired[path] = 1; send(path, title); }

  /* Downloads, phone/WhatsApp/email taps and links out to other websites (one click handler, so a link counts once). */
  var DL = "a[download], a[href$='.csv'], a[href$='.json'], a[href$='.bib'], a[href$='.pdf'], a[href$='.docx'], button[id^='dl-'], .dl, [data-dl]";
  document.addEventListener("click", function (e) {
    if (!e.target.closest) return;
    var el = e.target.closest(DL);
    if (el) {
      var name = (el.getAttribute("href") || el.id || el.textContent || "").trim().replace(/\s+/g, " ").slice(0, 80);
      if (el.getAttribute("data-dl-where")) name += " @" + el.getAttribute("data-dl-where"); /* e.g. the top-of-page links */
      send("event/download" + page + name, "Download: " + name + " (" + page + ")");
      return;
    }
    var a = e.target.closest("a[href]");
    if (!a) return;
    /* Links in the "next step" box at the top of a decision page (tools/publish/98_next_step.py). */
    var nx = a.getAttribute("data-imr-next");
    if (nx) once("event/next/" + nx.replace(/[^a-z-]/g, "") + page, "Next step: " + nx + " (" + page + ")");
    var href = a.getAttribute("href") || "";
    if (/^tel:/i.test(href)) return once("event/help/tel" + page, "Phone number tapped (" + page + ")");
    if (/^mailto:/i.test(href)) return once("event/help/mail" + page, "Email address tapped (" + page + ")");
    var host = "";
    try { host = new URL(a.href, location.href).hostname.replace(/^www\./, ""); } catch (err) { return; }
    if (/(^|\.)(wa\.me|whatsapp\.com)$/.test(host)) return once("event/help/wa" + page, "WhatsApp link tapped (" + page + ")");
    if (!host || host === location.hostname.replace(/^www\./, "") || /(^|\.)theimr\.(org|netlify\.app)$/.test(host) || /goatcounter|zgo\.at/.test(host)) return;
    once("event/out/" + host + page, "Link out to " + host + " (" + page + ")");
  }, true);

  /* "Help us check this / Share this page" boxes next to unverified or uncoded entries (tools/publish/99_help_us.py). */
  document.addEventListener("click", function (e) {
    var h = e.target.closest && e.target.closest("[data-imr-help]");
    if (h) send("event/help-us/" + h.getAttribute("data-imr-help") + page, "Help us: " + h.getAttribute("data-imr-help") + " (" + page + ")");
  }, true);

  document.addEventListener("change", function (e) {
    var t = e.target; if (!t || !t.id) return;
    if (t.id === "migconv") send("event/tool" + page + "migrant-conventions-" + (t.checked ? "on" : "off"), "Score switch C97/C143/C189 " + (t.checked ? "on" : "off"));
    else if (t.id === "cd-tool") send("event/tool" + page + "reasoning-" + t.value, "Reasoning tool filter: " + t.value);
  }, true);
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-view], [data-cmode], [data-lens], [data-lang], .lang-switch button, #gocmp");
    if (!b) return;
    var v = b.getAttribute("data-view") || b.getAttribute("data-cmode") || b.getAttribute("data-lens") || b.getAttribute("data-lang") || b.id || "";
    if (v) send("event/tool" + page + "view-" + v, "View or option: " + v + " (" + page + ")");
  }, true);

  /* Reading time: seconds the page is open AND on screen (another tab or a locked phone does not count). */
  var seen = 0;
  var clock = setInterval(function () {
    if (document.visibilityState !== "visible") return;
    seen += 1;
    if (seen === 30) once("event/read/30s" + page, "Read 30 seconds (" + page + ")");
    if (seen === 180) { once("event/read/3m" + page, "Read 3 minutes (" + page + ")"); clearInterval(clock); }
  }, 1000);

  /* Scroll depth, only on pages at least two screens long. */
  var ticking = false;
  function depth() {
    ticking = false;
    var full = document.documentElement.scrollHeight, view = window.innerHeight;
    if (!full || full < view * 2) return;
    var reached = (window.scrollY + view) / full;
    if (reached >= 0.5) once("event/scroll/50" + page, "Scrolled half way (" + page + ")");
    if (reached >= 0.9) once("event/scroll/90" + page, "Scrolled to 90% (" + page + ")");
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; setTimeout(depth, 400); } }, {passive: true});

  /* Site search: search.js fires "imr:search" with the number of results only (never the words).
     Counted once the visitor stops typing, at most 3 searches per page view. */
  var searchTimer = null, searches = 0;
  document.addEventListener("imr:search", function (e) {
    var n = e.detail && typeof e.detail.n === "number" ? e.detail.n : -1;
    if (n < 0) return;
    clearTimeout(searchTimer);
    searchTimer = setTimeout(function () {
      if (searches >= 3) return;
      searches += 1;
      send("event/search/" + (n > 0 ? "found" : "none"), n > 0 ? "Search with results" : "Search with no results");
    }, 2500);
  });

  /* "Did this page help you?" on help, country, corridor and court decision pages: two taps, no free text. */
  var ASK = /^\/(id\/)?(help|legal-help|rights-checklist|country-sheets|corridors|countries|countries-of-origin|legal-clinic\/problems|court-decisions\/d|field-guide)\//;
  var TXT = {
    en: {q: "Did this page help you?", yes: "Yes", no: "No", why: "What was wrong?", thanks: "Thank you. This helps us improve the page.",
      sq: "How could we make this page better? (optional)", sn: "Please do not write names, phone numbers, passport numbers or details of a case. For help with your own case, use the Legal Clinic.",
      send: "Send suggestion", sent: "Thank you. We read every suggestion.",
      r: [["find", "I could not find what I needed"], ["hard", "Too hard to read"], ["lang", "Not in my language"], ["old", "Out of date"]]},
    id: {q: "Apakah halaman ini membantu anda?", yes: "Ya", no: "Tidak", why: "Apa yang kurang?", thanks: "Terima kasih. Ini membantu kami memperbaiki halaman ini.",
      sq: "Bagaimana halaman ini bisa lebih baik? (tidak wajib)", sn: "Mohon jangan menulis nama, nomor telepon, nomor paspor, atau rincian kasus. Untuk bantuan atas kasus anda sendiri, gunakan Klinik Hukum.",
      send: "Kirim saran", sent: "Terima kasih. Kami membaca setiap saran.",
      r: [["find", "Saya tidak menemukan yang saya cari"], ["hard", "Terlalu sulit dibaca"], ["lang", "Tidak dalam bahasa saya"], ["old", "Sudah tidak berlaku"]]}
  };
  function helpful() {
    if (!ASK.test(page) || document.getElementById("imr-helpful")) return;
    var foot = document.querySelector("body > footer") || document.querySelector("footer");
    if (!foot) return;
    var css = document.createElement("style");
    css.textContent = "#imr-helpful{background:#FBF6EC;border-top:1px solid #E9DECB;padding:28px 20px;text-align:center;font-family:'Figtree',system-ui,sans-serif;color:#2E2116}" +
      "#imr-helpful p{margin:0 0 14px;font-size:18px;font-weight:600}#imr-helpful .hb{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}" +
      "#imr-helpful button{min-height:48px;min-width:110px;padding:10px 22px;background:transparent;color:#2E2116;border:1.5px solid #2E2116;border-radius:2px;font:600 16px 'Figtree',system-ui,sans-serif;cursor:pointer}" +
      "#imr-helpful button:hover,#imr-helpful button:focus-visible{background:#2E2116;color:#FBF6EC}" +
      "#imr-helpful .hs{max-width:560px;margin:0 auto;text-align:left}#imr-helpful label{display:block;font-weight:600;margin:0 0 6px}" +
      "#imr-helpful textarea{display:block;width:100%;box-sizing:border-box;padding:10px;font:16px 'Figtree',system-ui,sans-serif;border:1px solid #C9B898;border-radius:2px;background:#fff;color:#2E2116}" +
      "#imr-helpful small{display:block;margin:6px 0 12px;font-size:14px;color:#5B5446}#imr-helpful .hp{position:absolute;left:-9999px}";
    document.head.appendChild(css);
    var box = document.createElement("section");
    box.id = "imr-helpful"; box.setAttribute("data-noi18n", ""); box.setAttribute("aria-live", "polite");
    var state = "ask", answer = "", draft = "";
    function t() { return TXT[lang() === "id" ? "id" : "en"]; }
    function btn(label, fn) { var b = document.createElement("button"); b.type = "button"; b.textContent = label; b.addEventListener("click", fn); return b; }
    function draw() {
      var x = t(); box.textContent = "";
      var p = document.createElement("p"), row = document.createElement("div"); row.className = "hb";
      if (state === "ask") {
        p.textContent = x.q;
        row.appendChild(btn(x.yes, function () { once("event/helpful/yes" + page, "Page helped (" + page + ")"); answer = "yes"; state = "suggest"; draw(); }));
        row.appendChild(btn(x.no, function () { once("event/helpful/no" + page, "Page did not help (" + page + ")"); state = "why"; draw(); }));
      } else if (state === "why") {
        p.textContent = x.why;
        x.r.forEach(function (r) { row.appendChild(btn(r[1], function () { once("event/helpful/no-" + r[0] + page, "Page did not help: " + r[0] + " (" + page + ")"); answer = "no-" + r[0]; state = "suggest"; draw(); })); });
      } else if (state === "suggest") {
        /* Optional suggestion: free text goes to the Netlify form "page-suggestion" (declared in 404.html), never to
           GoatCounter. The note asks people not to write personal details. */
        p.textContent = x.thanks;
        var f = document.createElement("form"); f.className = "hs";
        var lab = document.createElement("label"); lab.textContent = x.sq; lab.setAttribute("for", "imr-sug");
        var ta = document.createElement("textarea"); ta.id = "imr-sug"; ta.name = "suggestion"; ta.rows = 3; ta.maxLength = 1000; ta.value = draft;
        ta.addEventListener("input", function () { draft = ta.value; });
        var note = document.createElement("small"); note.textContent = x.sn;
        var hp = document.createElement("input"); hp.type = "text"; hp.name = "website"; hp.tabIndex = -1; hp.autocomplete = "off"; hp.className = "hp";
        f.appendChild(lab); f.appendChild(ta); f.appendChild(note); f.appendChild(hp);
        var go = btn(x.send, function () {}); go.type = "submit"; f.appendChild(go);
        f.addEventListener("submit", function (ev) {
          ev.preventDefault();
          var text = ta.value.trim(); if (!text || hp.value) return;
          go.disabled = true;
          var body = new URLSearchParams({"form-name": "page-suggestion", page: page, answer: answer, language: lang(), suggestion: text, website: ""});
          fetch("/", {method: "POST", headers: {"Content-Type": "application/x-www-form-urlencoded"}, body: body.toString()})
            .then(function (r) { if (!r.ok) throw 0; once("event/helpful/suggested" + page, "Suggestion sent (" + page + ")"); state = "done"; draft = ""; draw(); })
            .catch(function () { go.disabled = false; });
        });
        box.appendChild(p); box.appendChild(f);
        return;
      } else {
        p.textContent = x.sent;
      }
      box.appendChild(p); if (row.childNodes.length) box.appendChild(row);
    }
    draw();
    foot.parentNode.insertBefore(box, foot);
    try { new MutationObserver(draw).observe(document.documentElement, {attributes: true, attributeFilter: ["lang"]}); } catch (e) {}
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", helpful); else helpful();

  window.addEventListener("load", function () {
    setTimeout(function () {
      send("event/lang/" + lang() + page, "Language " + lang());
      /* Page not found: record the address asked for, so broken links can be fixed. */
      var m = document.querySelector("meta[name='imr-page']");
      if (m && m.getAttribute("content") === "404") send("event/404" + page, "Page not found: " + page);
    }, 1500);
  });
})();
