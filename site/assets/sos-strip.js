/* "In danger now?" strip at the top of the self-help tool pages, corridor pages and country pages (added at publish by tools/help_menu.py).
   The person picks the country they are in and gets large buttons for its emergency numbers, from
   /legal-help/emergency.js (each checked on an official page), then KP2MI, then a link to /help/.
   The chosen country is remembered on this phone (the same key as the /help/ page). */
(function () {
  var box = document.querySelector(".imr-sos-strip");
  if (!box) return;
  var N = { SG: ["Singapore", "Singapura"], HK: ["Hong Kong", "Hong Kong"], MY: ["Malaysia", "Malaysia"], BN: ["Brunei", "Brunei"], TW: ["Taiwan", "Taiwan"],
    KR: ["South Korea", "Korea Selatan"], JP: ["Japan", "Jepang"], AE: ["United Arab Emirates", "Uni Emirat Arab"], KW: ["Kuwait", "Kuwait"],
    BH: ["Bahrain", "Bahrain"], OM: ["Oman", "Oman"], SA: ["Saudi Arabia", "Arab Saudi"], QA: ["Qatar", "Qatar"] };
  var T = {
    en: { q: "In danger now?", pick: "Where are you?", call: "Call", none: "Number not yet confirmed: call the Indonesian embassy or KP2MI.", kp: "KP2MI from abroad", more: "More help" },
    id: { q: "Dalam bahaya sekarang?", pick: "Anda di mana?", call: "Telepon", none: "Nomor belum dipastikan: hubungi KBRI atau KP2MI.", kp: "KP2MI dari luar negeri", more: "Bantuan lain" }
  };
  var cur = "";
  try { cur = localStorage.getItem("imr-help-c") || ""; } catch (e) {}
  var here = document.querySelector(".sp-sos[data-c]"); // corridor and country pages: the country of the page comes first
  if (here && N[here.getAttribute("data-c")]) cur = here.getAttribute("data-c");
  function esc(s) { return String(s).replace(/[&<>"]/g, function (m) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[m]; }); }
  function draw() {
    var l = document.documentElement.lang === "id" ? "id" : "en", t = T[l], li = l === "id" ? 1 : 0, E = window.IMR_EMERGENCY || {};
    var h = '<b>' + t.q + '</b> <select aria-label="' + t.pick + '"><option value="">' + t.pick + '</option>' +
      Object.keys(N).sort(function (a, b) { return N[a][li] < N[b][li] ? -1 : 1; }).map(function (k) {
        return '<option value="' + k + '"' + (k === cur ? " selected" : "") + ">" + N[k][li] + "</option>"; }).join("") + '</select><span class="b">';
    var e = E[cur];
    if (e) e.n.forEach(function (x) { if (x[3] === "info") return; var sms = x[3] === "sms";
      h += '<a class="r" href="' + (sms ? "sms:" : "tel:") + x[0] + '">' + (sms ? "SMS" : t.call) + " " + esc(x[0]) + " · " + esc(l === "id" ? x[2] : x[1]) + "</a>"; });
    else if (cur) h += '<span>' + t.none + '</span>';
    h += '<a href="tel:+622129244800">' + t.kp + ' +62 21 2924 4800</a><a href="/help/">' + t.more + ' →</a></span>';
    box.innerHTML = h;
    box.querySelector("select").addEventListener("change", function () { cur = this.value; try { localStorage.setItem("imr-help-c", cur); } catch (e) {} draw(); });
  }
  function go() { draw(); new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] }); }
  if (window.IMR_EMERGENCY) go();
  else { var s = document.createElement("script"); s.src = "/legal-help/emergency.js"; s.onload = go; s.onerror = go; document.head.appendChild(s); }
})();
