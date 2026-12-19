"""Build site/help/index.html, the "Get help now" page: help first for a worker in trouble, on a phone.

Order: 1) In danger now (emergency numbers for the country the person picks, from
site/legal-help/emergency.js, and KP2MI), 2) help by stage of the journey (before you go,
leaving, working abroad, changing or losing your job, after you return), 3) Ask IMR,
4) the Legal Clinic (a rights communication to a UN or regional body) last.
The header and footer are copied from site/legal-clinic/after-return.html so the page keeps the
site look. Indonesian text is in site/assets/lang-help.js.

Run from the repo root: python3 build/help-page/build.py"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(ROOT, 'site')
src = open(os.path.join(SITE, 'legal-clinic', 'after-return.html'), encoding='utf-8').read()

head, rest = src.split('<section style="padding: 88px 0 96px">', 1)
foot = rest[rest.index('<div class="imr-ridge"') if '<div class="imr-ridge"' in rest else rest.index('<footer'):]

TITLE = 'Get help now · Institute for Migrant Rights'
DESC = ('Help first for migrant workers in trouble: emergency numbers, the government office for migrant workers (KP2MI), '
        'free legal assistance, and what to do at each stage of working abroad.')
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % TITLE, head, count=1)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + DESC, head, count=1)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + TITLE, head, count=1)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + DESC, head, count=1)
head = head.replace('https://theimr.org/legal-clinic/after-return.html', 'https://theimr.org/help/')

CSS = '''<style>
.gh{max-width:760px;margin:0 auto;padding:32px 20px 72px;font-family:'Figtree',system-ui,sans-serif;color:#172D24}
.gh h1{margin:6px 0 0;font-weight:500;font-size:clamp(30px,7vw,46px);line-height:1.1}
.gh .lede{margin:12px 0 0;font-size:18px;line-height:1.5;color:#2E493D}
.gh h2{margin:0;font-weight:600;font-size:22px;line-height:1.25}
.gh p{font-size:17px;line-height:1.55}
.gh-sos{margin:20px 0 0;padding:16px 18px;border:2px solid #B3261E;border-radius:12px;background:#FFF6F4}
.gh-sos h2{color:#8C1D18}
.gh-sos label{display:block;margin:10px 0 4px;font-weight:600}
.gh-sos select{width:100%;min-height:48px;font-size:17px;padding:0 10px;border:1px solid #8C1D18;border-radius:8px;background:#fff}
.gh-btns a{display:inline-flex;align-items:center;min-height:48px;padding:0 16px;margin:8px 8px 0 0;border-radius:8px;text-decoration:none;font-weight:600;font-size:16px;background:#1E6B4A;color:#fff}
.gh-sos .gh-btns a.red{background:#B3261E}
.gh-small{font-size:13px!important;color:#3D5A4D}
.gh-stage{margin:14px 0 0;border:1px solid #C7D8CE;border-radius:10px;background:#fff}
.gh-stage summary{cursor:pointer;list-style:none;display:flex;gap:12px;align-items:center;padding:14px 16px;min-height:48px;font-weight:600;font-size:19px}
.gh-stage summary::-webkit-details-marker{display:none}
.gh-stage summary .n{flex:none;width:34px;height:34px;border-radius:50%;background:#172D24;color:#fff;display:grid;place-items:center;font-size:15px}
.gh-stage .b{padding:0 16px 14px}
.gh-stage ul{margin:6px 0 0;padding-left:20px}.gh-stage li{margin:6px 0;font-size:17px;line-height:1.5}
.gh-box{margin:22px 0 0;padding:16px 18px;border-radius:10px;background:#F4F8F5;border:1px solid #C7D8CE}
@media (max-width:700px){figure.imr-slides{display:none!important}}
</style>
'''

STAGES = [
    ('Before you go', [
        '<a href="/rights-checklist/">Know your rights before you go</a>: a one-page checklist for your country and your job, to print or keep on your phone.',
        '<a href="/country-sheets/">Country sheets</a>: the main rules of the country where you will work.',
        'You should not pay placement costs. If an agency asks you for money, ask KP2MI first.',
    ]),
    ('Leaving Indonesia', [
        'Take part in the pre-departure orientation (OPP). It is compulsory, and you must not be charged for it.',
        'Keep copies of your contract, passport and ID, on paper and on your phone. Give copies to your family.',
        'Save the KP2MI numbers in your phone: 0800 1000 in Indonesia, +62 21 2924 4800 from abroad, WhatsApp 0811 8080 141.',
    ]),
    ('Working abroad', [
        '<a href="/legal-clinic/problems/">Common problems: what to do</a>: someone keeps your passport, your wages are not paid, you want to go home, and more.',
        '<a href="/legal-help/">Find free legal assistance</a> in the country where you work, with phone and WhatsApp buttons.',
        '<a href="/legal-clinic/trafficking-check/">Could this be trafficking? Self-check</a>: a few questions, and what to do next.',
        'Keep your payslips and messages from your employer. Write down dates.',
    ]),
    ('Changing or losing your job', [
        '<a href="/legal-help/">Find free legal assistance</a> before you sign anything or leave your employer.',
        '<a href="/legal-clinic/#ask-imr">Ask IMR</a> about your situation. It answers from our data, with official sources.',
        'Tell the Indonesian embassy (KBRI) or consulate (KJRI) about unpaid wages before you go home.',
    ]),
    ('After you return', [
        '<a href="/legal-clinic/after-return.html">Getting your rights after you return</a>: unpaid wages, injury and agency debt, step by step.',
        'Social security claims: BPJS Ketenagakerjaan, call 175.',
        'Migrant workers\' organizations can go with you to government offices: <a href="/legal-help/?country=ID">find them</a>.',
    ]),
]

body = ['<section class="gh" data-pn-skip>',
        '<p class="gh-small" style="margin:0;letter-spacing:.14em;text-transform:uppercase">Legal Clinic · Get help</p>',
        '<h1>Get help now</h1>',
        '<p class="lede">For migrant workers and their families. Start with your safety, then find what fits your situation.</p>',
        '<div class="gh-sos" id="danger"><h2>In danger now?</h2>',
        '<p style="margin:8px 0 0">Call the emergency number of the country you are in. Then call the Indonesian embassy or consulate.</p>',
        '<label for="gh-c">Where are you now?</label><select id="gh-c" data-noi18n></select>',
        '<div class="gh-btns" id="gh-sos-btns" data-noi18n></div>',
        '<p class="gh-small" id="gh-sos-src" data-noi18n></p>',
        '<p style="margin:12px 0 0;font-weight:600">KP2MI, the Indonesian government office for migrant workers:</p>',
        '<div class="gh-btns"><a href="tel:+622129244800">From abroad: +62 21 2924 4800</a><a href="https://wa.me/628118080141" rel="noopener">WhatsApp KP2MI 0811 8080 141</a><a href="tel:08001000">In Indonesia: 0800 1000</a></div>',
        '<p class="gh-small">KP2MI numbers from kp2mi.go.id, checked 15 December 2026.</p>',
        '</div>',
        '<div class="gh-box"><h2>Ask IMR a question</h2>',
        '<p style="margin:8px 0 0">Write your question in your own words, in Indonesian or English. Ask IMR answers from our data and shows where to get help.</p>',
        '<div class="gh-btns"><a href="/legal-clinic/#ask-imr">Ask IMR</a></div></div>',
        '<h2 style="margin-top:30px">What do you need help with?</h2>']
for i, (h, items) in enumerate(STAGES, 1):
    body.append('<details class="gh-stage"%s><summary><span class="n">%d</span><span>%s</span></summary><div class="b"><ul>%s</ul></div></details>' % (
        '', i, h, ''.join('<li>%s</li>' % x for x in items)))
body += ['<div class="gh-box" style="background:#fff"><h2>Take your case further</h2>',
         '<p style="margin:8px 0 0">If the authorities did nothing, or the harm was serious, the IMR Legal Clinic helps you prepare a rights communication to a UN or regional human rights body. This takes time; use the help above first.</p>',
         '<div class="gh-btns"><a href="/legal-clinic/" style="background:#172D24">Go to the Legal Clinic</a></div></div>',
         '<p class="gh-small" style="margin-top:24px">This page gives general information, not legal advice. Emergency numbers were checked on official government pages; each shows its source and date.</p>',
         '</section>']

SCRIPT = '''<script src="/legal-help/emergency.js"></script>
<script>
(function () {
  var E = window.IMR_EMERGENCY || {}, sel = document.getElementById("gh-c");
  var N = { SG: ["Singapore", "Singapura"], HK: ["Hong Kong", "Hong Kong"], MY: ["Malaysia", "Malaysia"], BN: ["Brunei", "Brunei"], TW: ["Taiwan", "Taiwan"],
    KR: ["South Korea", "Korea Selatan"], JP: ["Japan", "Jepang"], AE: ["United Arab Emirates", "Uni Emirat Arab"], KW: ["Kuwait", "Kuwait"],
    BH: ["Bahrain", "Bahrain"], OM: ["Oman", "Oman"], SA: ["Saudi Arabia", "Arab Saudi"], QA: ["Qatar", "Qatar"] };
  var T = { en: { pick: "Choose a country", call: "Call", src: "Source", chk: "checked", none: "We have not yet confirmed this number on an official page. Ask the Indonesian embassy, or call KP2MI below." },
    id: { pick: "Pilih negara", call: "Telepon", src: "Sumber", chk: "diperiksa", none: "Kami belum memastikan nomor ini di halaman resmi. Tanyakan ke KBRI, atau hubungi KP2MI di bawah." } };
  function L() { return document.documentElement.lang === "id" ? "id" : "en"; }
  var cur = "";
  try { cur = new URLSearchParams(location.search).get("c") || localStorage.getItem("imr-help-c") || ""; } catch (e) {}
  function esc(s) { return String(s).replace(/[&<>"]/g, function (m) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[m]; }); }
  function draw() {
    var l = L(), t = T[l], li = l === "id" ? 1 : 0;
    sel.innerHTML = '<option value="">' + t.pick + '</option>' + Object.keys(N).sort(function (a, b) { return N[a][li] < N[b][li] ? -1 : 1; })
      .map(function (k) { return '<option value="' + k + '"' + (k === cur ? " selected" : "") + ">" + N[k][li] + "</option>"; }).join("");
    var e = E[cur], b = "", s = "";
    if (e) {
      e.n.forEach(function (x) { var sms = x[3] === "sms"; b += '<a class="' + (x[3] === "info" ? "" : "red") + '" href="' + (sms ? "sms:" : "tel:") + x[0] + '">' + (sms ? "SMS" : t.call) + " " + esc(x[0]) + " · " + esc(l === "id" ? x[2] : x[1]) + "</a>"; });
      s = t.src + ": " + esc(e.src) + " · " + t.chk + " " + esc(e.checked);
    } else if (cur) s = t.none;
    document.getElementById("gh-sos-btns").innerHTML = b;
    document.getElementById("gh-sos-src").innerHTML = s;
  }
  sel.addEventListener("change", function () { cur = this.value; try { localStorage.setItem("imr-help-c", cur); } catch (e) {} draw(); });
  new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  draw();
})();
</script>
'''

if 'lang-help.js' not in foot:
    foot = foot.replace('<script src="/assets/lang.js" defer></script>', '<script src="/assets/lang-help.js" defer></script>\n<script src="/assets/lang.js" defer></script>')
if 'lang-help.js' not in foot:
    raise SystemExit('lang.js script tag not found in the footer part')
page = head.replace('</head>', CSS + '</head>', 1) + '\n'.join(body) + '\n' + foot.replace('</body>', SCRIPT + '</body>', 1)
os.makedirs(os.path.join(SITE, 'help'), exist_ok=True)
open(os.path.join(SITE, 'help', 'index.html'), 'w', encoding='utf-8').write(page)
print('wrote site/help/index.html')
