/* Indonesian strings for the Hong Kong first-instance page. Written by build/hk-cfi/build.py.
   Loaded before /assets/lang.js; extends window.SITE_I18N when lang.js assigns it (same pattern as ../cd-i18n.js). */
(function () {
  var A = {
"› Hong Kong": "› Hong Kong",
"Hong Kong first-instance rulings · Court Decisions · IMR": "Putusan tingkat pertama Hong Kong · Putusan Pengadilan · IMR",
"Hong Kong Court of First Instance rulings": "Putusan Pengadilan Tingkat Pertama (Court of First Instance) Hong Kong",
"rulings of the Court of First Instance of Hong Kong, listed here as a collection of their own. Nearly all are decisions on leave to apply for judicial review of refusals of non-refoulement (torture, persecution and other risk) claims. Most refuse leave, often in short written decisions.": "putusan Pengadilan Tingkat Pertama Hong Kong, dicantumkan di sini sebagai koleksi tersendiri. Hampir semuanya adalah putusan atas permohonan izin untuk mengajukan uji yudisial (judicial review) terhadap penolakan klaim non-refoulement (risiko penyiksaan, persekusi dan risiko lain). Sebagian besar menolak izin tersebut, sering kali dengan putusan tertulis yang singkat.",
"Counted separately.": "Dihitung terpisah.",
"These rulings are not part of the main Court Decisions figures, charts or search, so that one court's large set of similar leave decisions does not distort the picture of migrant-worker case law. Hong Kong's Court of Appeal, District Court and Court of Final Appeal decisions are in": "Putusan-putusan ini tidak termasuk dalam angka, grafik maupun pencarian utama Putusan Pengadilan, agar banyaknya putusan izin yang serupa dari satu pengadilan tidak mengaburkan gambaran putusan tentang pekerja migran. Putusan Court of Appeal, District Court dan Court of Final Appeal Hong Kong terdapat di",
"Listing only: found by keyword search in the Hong Kong Judiciary's Legal Reference System; nobody has read these rulings yet. The topic is a first guess from the case title. Each link opens the judgment on the Judiciary's site.": "Daftar saja: ditemukan melalui pencarian kata kunci di Legal Reference System milik Kekuasaan Kehakiman Hong Kong; putusan-putusan ini belum dibaca. Topik adalah dugaan awal dari judul perkara. Setiap tautan membuka putusan di situs Kekuasaan Kehakiman Hong Kong.",
"Download the table (CSV)": "Unduh tabel (CSV)",
"Name or citation": "Nama atau kutipan",
"All years": "Semua tahun",
"All topics": "Semua topik",
"of": "dari",
"rulings": "putusan",
"Show more": "Tampilkan lebih banyak",
"The list needs JavaScript.": "Daftar ini memerlukan JavaScript.",
"instead.": "sebagai gantinya.",
"Non-refoulement (3,224)": "Non-refoulement (larangan pengusiran) (3,224)",
"Deportation or removal (215)": "Deportasi atau pemulangan paksa (215)",
"Residence (26)": "Izin tinggal (26)",
"Domestic helper / work permission (110)": "Pekerja rumah tangga / izin kerja (110)",
"Trafficking (2)": "Perdagangan orang (2)",
"2026 (927)": "2026 (927)",
"2025 (936)": "2025 (936)",
"2024 (615)": "2024 (615)",
"2023 (524)": "2023 (524)",
"2022 (358)": "2022 (358)",
"2021 (217)": "2021 (217)"
};
  var cur;
  function merge(v) { if (v && v.id) { for (var k in A) if (!Object.prototype.hasOwnProperty.call(v.id, k)) v.id[k] = A[k]; } return v; }
  if (window.SITE_I18N) { merge(window.SITE_I18N); return; }
  try {
    Object.defineProperty(window, "SITE_I18N", {configurable: true, enumerable: true, get: function () { return cur; }, set: function (v) { cur = merge(v); }});
  } catch (e) {}
})();
