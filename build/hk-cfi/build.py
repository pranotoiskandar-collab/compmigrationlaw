"""Hong Kong Court of First Instance rulings: a collection of its own, kept out of the main counts.

Usage: python3 build/hk-cfi/build.py

Pranoto decided on 5 December 2026 that the 3,577 Court of First Instance rulings from the 17 November Hong Kong
backlog (nearly all leave refusals in non-refoulement judicial reviews) get their own table and page, apart from
Court Decisions. They are NOT added to data/court-decisions/decisions.csv or cd-data.js, so no headline count,
support-page chart, country count, standards tag or main search includes them.

Writes
  data/court-decisions/hk-cfi-nonrefoulement.csv               same columns as decisions.csv
  site/court-decisions/hong-kong-first-instance/index.html     page with search and filters
  site/court-decisions/hong-kong-first-instance/hk-cfi.json    the rows the page shows
and adds the page to site/sitemap.xml. Rerun after the backlog or the main table changes (rows already in the main
table are skipped by the selection script).
"""
import csv, html, json, re, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "build/east-asia-cases"))
from imr_candidates import to_row  # noqa: E402

URL = "/court-decisions/hong-kong-first-instance/"
BASE = "https://theimr.org"
H = html.escape

# 1. Select the rows with the same script and rules as the 4 Dec East Asia crawl.
with tempfile.TemporaryDirectory() as td:
    out = Path(td) / "hk.json"
    subprocess.run([sys.executable, str(ROOT / "build/merge-incoming/decisions_east_asia_2026_12_04.py"), str(SITE), str(out),
                    "--with-cfi"], check=True, stdout=subprocess.DEVNULL)
    new = [e for e in json.loads(out.read_text(encoding="utf-8"))["new"]
           if e["cc"] == "HK" and e["court"].startswith("Court of First Instance")]
new.sort(key=lambda e: (e["date"], e["id"]), reverse=True)

# 2. Table
cols = list(csv.DictReader(open(ROOT / "data/court-decisions/decisions.csv", encoding="utf-8")).fieldnames)
rows = [dict(to_row(e), last_checked="2026-12-05") for e in new]
with open(ROOT / "data/court-decisions/hk-cfi-nonrefoulement.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, cols, extrasaction="ignore", restval=""); w.writeheader(); w.writerows(rows)

# 3. Page data (short keys keep the file small)
TOPIC = {"nonrefoulement": "Non-refoulement", "expulsion": "Deportation or removal", "work permission": "Domestic helper / work permission",
         "residence": "Residence", "trafficking": "Trafficking"}
data = [{"n": e["name"], "d": e["date"], "c": e["cite"], "t": TOPIC.get(e["issues"][0], e["issues"][0]), "u": e["src"][0]["u"]} for e in new]
pdir = SITE / URL.strip("/")
pdir.mkdir(parents=True, exist_ok=True)
(pdir / "hk-cfi.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

# 4. Page, in the shell of the plain decisions list
shell = (SITE / "court-decisions/d/index.html").read_text(encoding="utf-8")
k = shell.find("<h1>All decisions: list</h1>")
top = shell[:shell.rfind("<main", 0, k)]
end = shell[shell.find("</ul></div></main>", k) + len("</ul></div></main>"):]
N = len(new)
years = Counter(e["date"][:4] for e in new)
topics = Counter(r["t"] for r in data)
title = "Hong Kong first-instance rulings · Court Decisions · IMR"
desc = f"{N:,} Hong Kong Court of First Instance rulings in non-refoulement and immigration judicial reviews, listed apart from Court Decisions, each linked to the Hong Kong Judiciary."
top = re.sub(r"<title>.*?</title>", f"<title>{H(title)}</title>", top, count=1, flags=re.S)
top = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{H(desc)}">', top, count=1)
top = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{BASE}{URL}">', top, count=1)
top = re.sub(r'(<meta property="og:url" content=")[^"]*(")', rf"\g<1>{BASE}{URL}\2", top, count=1)
top = re.sub(r'(<meta property="og:title" content=")[^"]*(")', r"\g<1>Hong Kong first-instance rulings · Migration Jurisprudence from the South\2", top, count=1)
top = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + H(desc) + m.group(2), top, count=1)
yopts = "".join(f'<option value="{y}">{y} ({n:,})</option>' for y, n in sorted(years.items(), reverse=True))
topts = "".join(f'<option value="{H(t)}">{H(t)} ({n:,})</option>' for t, n in topics.most_common())
body = f"""<main style="padding: 48px 0 72px"><div style="max-width:880px;margin:0 auto;padding:0 24px">
<p style="margin:0 0 6px"><a href="/court-decisions/">Court Decisions</a> › Hong Kong</p>
<h1>Hong Kong Court of First Instance rulings</h1>
<p><span data-noi18n>{N:,}</span> rulings of the Court of First Instance of Hong Kong, listed here as a collection of their own. Nearly all are decisions on leave to apply for judicial review of refusals of non-refoulement (torture, persecution and other risk) claims. Most refuse leave, often in short written decisions.</p>
<p><strong>Counted separately.</strong> These rulings are not part of the {'{'}main{'}'} Court Decisions figures, charts or search, so that one court's large set of similar leave decisions does not distort the picture of migrant-worker case law. Hong Kong's Court of Appeal, District Court and Court of Final Appeal decisions are in <a href="/court-decisions/">Court Decisions</a>.</p>
<p class="g-note">Listing only: found by keyword search in the Hong Kong Judiciary's Legal Reference System; nobody has read these rulings yet. The topic is a first guess from the case title. Each link opens the judgment on the Judiciary's site. <a href="/court-decisions/data/hk-cfi-nonrefoulement.csv">Download the table (CSV)</a>.</p>
<div style="display:grid;grid-template-columns:2fr 1fr 1fr;gap:12px;margin:20px 0 8px">
<div><label for="hk-q">Search</label><br><input id="hk-q" type="search" placeholder="Name or citation" style="width:100%;min-height:40px"></div>
<div><label for="hk-y">Year</label><br><select id="hk-y" style="width:100%;min-height:40px"><option value="">All years</option>{yopts}</select></div>
<div><label for="hk-t">Topic</label><br><select id="hk-t" style="width:100%;min-height:40px"><option value="">All topics</option>{topts}</select></div>
</div>
<p id="hk-count" aria-live="polite"></p>
<ol id="hk-list" data-noi18n style="padding-left:22px;line-height:1.5"></ol>
<p><button type="button" id="hk-more" class="g-btn" hidden>Show more</button></p>
<noscript><p>The list needs JavaScript. <a href="/court-decisions/data/hk-cfi-nonrefoulement.csv">Download the table (CSV)</a> instead.</p></noscript>
</div></main>
<script>
(function () {{
  var D = [], shown = 50, q = document.getElementById("hk-q"), y = document.getElementById("hk-y"), t = document.getElementById("hk-t");
  function esc(s) {{ return String(s).replace(/[&<>"]/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]; }}); }}
  function draw() {{
    var s = q.value.toLowerCase(), R = D.filter(function (r) {{
      return (!y.value || r.d.slice(0, 4) === y.value) && (!t.value || r.t === t.value) && (!s || (r.n + " " + r.c).toLowerCase().indexOf(s) >= 0);
    }});
    document.getElementById("hk-count").innerHTML = '<span data-noi18n>' + R.length.toLocaleString("en") + '</span> of <span data-noi18n>' + D.length.toLocaleString("en") + "</span> rulings";
    document.getElementById("hk-list").innerHTML = R.slice(0, shown).map(function (r) {{
      return '<li><a href="' + esc(r.u) + '" rel="noopener">' + esc(r.n) + '</a> <span class="g-note">' + esc(r.c) + " · " + esc(r.d) + " · " + esc(r.t) + "</span></li>";
    }}).join("");
    document.getElementById("hk-more").hidden = R.length <= shown;
  }}
  [q, y, t].forEach(function (el) {{ el.addEventListener("input", function () {{ shown = 50; draw(); }}); }});
  document.getElementById("hk-more").addEventListener("click", function () {{ shown += 100; draw(); }});
  fetch("hk-cfi.json").then(function (r) {{ return r.json(); }}).then(function (d) {{ D = d; draw(); }});
}})();
</script>
<script src="hk-i18n.js" defer></script>"""
body = body.replace("{main}", "main")
(pdir / "index.html").write_text(top + body + end, encoding="utf-8")

# 4b. Indonesian strings (loaded before /assets/lang.js, same pattern as cd-i18n.js)
TOPIC_ID = {"Non-refoulement": "Non-refoulement (larangan pengusiran)", "Deportation or removal": "Deportasi atau pemulangan paksa",
            "Residence": "Izin tinggal", "Domestic helper / work permission": "Pekerja rumah tangga / izin kerja", "Trafficking": "Perdagangan orang"}
I = {
    "› Hong Kong": "› Hong Kong",
    "Hong Kong first-instance rulings · Court Decisions · IMR": "Putusan tingkat pertama Hong Kong · Putusan Pengadilan · IMR",
    "Hong Kong Court of First Instance rulings": "Putusan Pengadilan Tingkat Pertama (Court of First Instance) Hong Kong",
    "rulings of the Court of First Instance of Hong Kong, listed here as a collection of their own. Nearly all are decisions on leave to apply for judicial review of refusals of non-refoulement (torture, persecution and other risk) claims. Most refuse leave, often in short written decisions.":
        "putusan Pengadilan Tingkat Pertama Hong Kong, dicantumkan di sini sebagai koleksi tersendiri. Hampir semuanya adalah putusan atas permohonan izin untuk mengajukan uji yudisial (judicial review) terhadap penolakan klaim non-refoulement (risiko penyiksaan, persekusi dan risiko lain). Sebagian besar menolak izin tersebut, sering kali dengan putusan tertulis yang singkat.",
    "Counted separately.": "Dihitung terpisah.",
    "These rulings are not part of the main Court Decisions figures, charts or search, so that one court's large set of similar leave decisions does not distort the picture of migrant-worker case law. Hong Kong's Court of Appeal, District Court and Court of Final Appeal decisions are in":
        "Putusan-putusan ini tidak termasuk dalam angka, grafik maupun pencarian utama Putusan Pengadilan, agar banyaknya putusan izin yang serupa dari satu pengadilan tidak mengaburkan gambaran putusan tentang pekerja migran. Putusan Court of Appeal, District Court dan Court of Final Appeal Hong Kong terdapat di",
    "Listing only: found by keyword search in the Hong Kong Judiciary's Legal Reference System; nobody has read these rulings yet. The topic is a first guess from the case title. Each link opens the judgment on the Judiciary's site.":
        "Daftar saja: ditemukan melalui pencarian kata kunci di Legal Reference System milik Kekuasaan Kehakiman Hong Kong; putusan-putusan ini belum dibaca. Topik adalah dugaan awal dari judul perkara. Setiap tautan membuka putusan di situs Kekuasaan Kehakiman Hong Kong.",
    "Download the table (CSV)": "Unduh tabel (CSV)",
    "Name or citation": "Nama atau kutipan",
    "All years": "Semua tahun",
    "All topics": "Semua topik",
    "of": "dari",
    "rulings": "putusan",
    "Show more": "Tampilkan lebih banyak",
    "The list needs JavaScript.": "Daftar ini memerlukan JavaScript.",
    "instead.": "sebagai gantinya.",
}
for t, n in topics.items():
    I[f"{t} ({n:,})"] = f"{TOPIC_ID[t]} ({n:,})"
for y, n in years.items():
    I[f"{y} ({n:,})"] = f"{y} ({n:,})"
(pdir / "hk-i18n.js").write_text("""/* Indonesian strings for the Hong Kong first-instance page. Written by build/hk-cfi/build.py.
   Loaded before /assets/lang.js; extends window.SITE_I18N when lang.js assigns it (same pattern as ../cd-i18n.js). */
(function () {
  var A = """ + json.dumps(I, ensure_ascii=False, indent=0) + """;
  var cur;
  function merge(v) { if (v && v.id) { for (var k in A) if (!Object.prototype.hasOwnProperty.call(v.id, k)) v.id[k] = A[k]; } return v; }
  if (window.SITE_I18N) { merge(window.SITE_I18N); return; }
  try {
    Object.defineProperty(window, "SITE_I18N", {configurable: true, enumerable: true, get: function () { return cur; }, set: function (v) { cur = merge(v); }});
  } catch (e) {}
})();
""", encoding="utf-8")

# 5. Sitemap
sm = SITE / "sitemap.xml"
x = sm.read_text(encoding="utf-8")
if f"<loc>{BASE}{URL}</loc>" not in x:
    sm.write_text(x.replace("</urlset>", f"  <url><loc>{BASE}{URL}</loc></url>\n</urlset>"), encoding="utf-8")
print(f"hk-cfi: {N} rulings; topics {dict(topics)}")
