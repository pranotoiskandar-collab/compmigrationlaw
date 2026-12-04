"""Indonesian version of a second-coding sheet (first used for Bambang Suryowidodo, 4 Dec 2026: oto asked for Bahasa Indonesia).
Usage: python3 build/second-coding/translate_sheet_id.py SHEET.xlsx OUT.xlsx  (the Read me names Bambang; change the name line for others)
Same items, same order, same item ids; tabs, headers, Read me, codebook, benchmarks and dropdowns in Indonesian.
kappa_papers.py maps the Indonesian tab names, headers and dropdown values back (ID_ALIASES)."""
import sys
from openpyxl import load_workbook
from openpyxl.styles import Alignment
from openpyxl.worksheet.datavalidation import DataValidation
SRC, DST = sys.argv[1], sys.argv[2]
wrap = Alignment(wrap_text=True, vertical="top")
TABS = {"Court decisions": "Putusan pengadilan", "Court codebook": "Buku kode putusan", "Argument codes": "Kode argumen",
        "Domestic workers": "Pekerja rumah tangga", "Comparison pages": "Halaman perbandingan"}
HEAD = {"Item": "Butir", "Case": "Perkara", "Court": "Pengadilan", "Country": "Negara", "Date": "Tanggal", "Citation": "Nomor perkara",
 "Judgment and sources": "Putusan dan sumber", "Type of case": "Jenis perkara", "Outcome for migrant side": "Hasil bagi pihak migran",
 "What happened afterwards": "Yang terjadi sesudahnya", "Stage 1 recruitment": "Tahap 1 perekrutan", "Stage 2 leaving": "Tahap 2 keberangkatan",
 "Stage 3 working abroad": "Tahap 3 bekerja di luar negeri", "Stage 4 changing or losing job": "Tahap 4 pindah atau kehilangan pekerjaan",
 "Stage 5 return and after": "Tahap 5 kepulangan dan sesudahnya", "Arguments (code=1 accepted, code=0 rejected)": "Argumen (kode=1 diterima, kode=0 ditolak)",
 "Pages or paragraphs relied on": "Halaman atau paragraf yang dirujuk", "Notes or doubts": "Catatan atau keraguan", "Minutes spent": "Menit yang dipakai",
 "Jurisdiction": "Yurisdiksi", "Role": "Peran", "Feature": "Unsur", "Benchmark": "Tolok ukur", "Code 2 means": "Kode 2 berarti",
 "Code 1 means": "Kode 1 berarti", "Code 0 means": "Kode 0 berarti", "Instruments to start with": "Instrumen untuk memulai",
 "Your code": "Kode anda", "Law and section relied on": "Undang-undang dan pasal yang dirujuk", "Link": "Tautan", "Page": "Halaman",
 "Worker group or country": "Kelompok pekerja atau negara", "Statutes to start with": "Undang-undang untuk memulai",
 "Official databases": "Basis data resmi", "Variable": "Variabel", "Definition": "Definisi", "Values": "Nilai",
 "Code": "Kode", "Argument (English)": "Argumen (Inggris)", "Argumen (Indonesia)": "Argumen (Indonesia)", "Type of law": "Jenis hukum"}
COUNTRY = {"Brazil": "Brasil", "Canada": "Kanada", "Chile": "Cile", "Israel": "Israel", "Jordan": "Yordania", "Morocco": "Maroko", "Oman": "Oman",
 "Pakistan": "Pakistan", "Qatar": "Qatar", "Singapore": "Singapura", "South Africa": "Afrika Selatan", "Spain": "Spanyol", "Taiwan": "Taiwan",
 "Tanzania": "Tanzania", "Thailand": "Thailand", "United Arab Emirates": "Uni Emirat Arab", "India": "India", "Myanmar": "Myanmar",
 "Nepal": "Nepal", "Philippines": "Filipina", "Sri Lanka": "Sri Lanka",
 "South Korea · crew of vessels of 20 tons and over (E-10)": "Korea Selatan · awak kapal 20 ton ke atas (E-10)",
 "Singapore · Work Permit holders": "Singapura · pemegang Work Permit", "Thailand · farm workers": "Thailand · pekerja pertanian"}
PAGE = {"Countries of Origin": "Negara Asal", "East Asia": "Asia Timur", "Southeast Asia": "Asia Tenggara"}
ROLE = {"destination": "negara tujuan", "origin": "negara asal"}
DW = {  # feature: (label, 2, 1, 0)
 "Agency licensing and liability": ("Perizinan dan tanggung jawab agen", "Agen berizin dan bertanggung jawab kepada pekerja (pengembalian biaya, biaya pemulangan atau tanggung jawab bersama)", "Hanya perizinan", "Tidak ada perizinan"),
 "Changing employer": ("Pindah pemberi kerja", "Pekerja boleh pindah pemberi kerja tanpa persetujuan pemberi kerja", "Pindah hanya boleh dalam keadaan yang disebutkan atau setelah syarat terpenuhi", "Pindah memerlukan persetujuan pemberi kerja"),
 "Coverage by labor law": ("Cakupan hukum ketenagakerjaan", "Hukum ketenagakerjaan umum berlaku, atau undang-undang khusus memberi hak-hak intinya", "Instrumen khusus dengan hak yang lebih sempit, atau hanya pasal tertentu dari hukum umum", "Dikecualikan dari hukum ketenagakerjaan; syarat kerja hanya diatur kontrak atau sistem sponsor"),
 "Dispute resolution": ("Penyelesaian sengketa", "Pengadilan atau pengadilan hubungan industrial dengan syarat yang sama seperti pekerja lain, atau tanpa biaya", "Hanya penyelesaian administratif, atau akses yang lebih sempit", "Tidak ada jalur khusus"),
 "Freedom of association": ("Kebebasan berserikat", "Boleh membentuk dan menjadi anggota serikat pekerja", "Dibatasi (dikecualikan dari hukum perundingan bersama, atau boleh menjadi anggota tetapi tidak boleh membentuk)", "Tidak ada hak yang diakui dalam hukum"),
 "Hours of work": ("Jam kerja", "Jam kerja normal dibatasi seperti pekerja lain", "Hanya aturan istirahat harian, atau batas yang lebih panjang daripada pekerja lain", "Tidak ada batas dan tidak ada aturan istirahat harian"),
 "Keeping own identity and travel documents": ("Menyimpan sendiri dokumen identitas dan perjalanan", "Hak yang tegas, atau penahanan dokumen oleh pemberi kerja dilarang dengan sanksi", "Hanya aturan umum, tidak khusus untuk pekerja rumah tangga atau tanpa sanksi", "Tidak ada aturan"),
 "Labor inspection": ("Pengawasan ketenagakerjaan", "Pengawasan rumah tangga dibolehkan dengan perlindungan yang ditentukan", "Pengawasan hanya berdasarkan pengaduan atau hanya terhadap agen", "Tidak ada pengawasan"),
 "Living arrangements and privacy": ("Tempat tinggal dan privasi", "Pekerja boleh memilih tinggal di luar; tempat tinggal di rumah pemberi kerja harus layak dan menjaga privasi", "Hanya standar tempat tinggal; pekerja dapat diwajibkan tinggal di rumah pemberi kerja", "Tidak ada aturan"),
 "Minimum wage": ("Upah minimum", "Upah minimum menurut undang-undang berlaku dengan syarat yang sama seperti pekerja lain", "Upah minimum tersendiri atau lebih rendah, atau hanya ditetapkan lewat kebijakan", "Tidak ada upah minimum"),
 "Paid annual leave": ("Cuti tahunan berbayar", "Sama dengan atau lebih panjang daripada pekerja lain", "Lebih pendek daripada pekerja lain", "Tidak ada"),
 "Protection from abuse, harassment and violence": ("Perlindungan dari penganiayaan, pelecehan dan kekerasan", "Ketentuan khusus disertai upaya pemulihan", "Hanya hukum pidana atau perdata umum", "Tidak ada"),
 "Social security and maternity": ("Jaminan sosial dan maternitas", "Masuk sistem jaminan sosial umum, termasuk maternitas", "Sebagian: hanya layanan kesehatan, jaminan kecelakaan kerja atau asuransi dari pemberi kerja", "Dikecualikan"),
 "Wage payment protection": ("Perlindungan pembayaran upah", "Dibayar paling sedikit sebulan sekali, tercatat, dengan batas potongan atau pembayaran dalam bentuk barang", "Pembayaran berkala diwajibkan, tanpa perlindungan lain", "Tidak ada aturan pembayaran"),
 "Weekly rest": ("Istirahat mingguan", "Paling sedikit 24 jam berturut-turut, tidak dapat diganti uang atas permintaan pemberi kerja", "Ada istirahat mingguan, tetapi boleh diganti kerja berbayar atau hari lain, atau lebih pendek", "Tidak ada istirahat mingguan"),
}
PG = {
 "Redress at home": ("Pemulihan di negara asal", "Badan khusus di negara asal dapat memberi ganti rugi kepada pekerja terhadap perekrut (dan pemberi kerja di luar negeri) atas pelanggaran selama perekrutan atau masa kerja", "Pengaduan berujung sanksi administratif atau pengembalian biaya, tetapi ganti rugi harus lewat pengadilan biasa", "Hanya pengadilan biasa"),
 "Exit without sex- or age-specific restrictions": ("Keluar negeri tanpa pembatasan berdasarkan jenis kelamin atau usia", "Tidak ada pembatasan bekerja ke luar negeri selain usia dewasa, kecuali perlindungan perorangan", "Pembatasan menurut negara tujuan atau jabatan, atau usia minimum di atas 18, yang rumusannya netral gender", "Pembatasan yang rumusannya hanya berlaku bagi perempuan (usia minimum lebih tinggi, syarat izin, larangan)"),
 "Pre-departure orientation": ("Orientasi pra-pemberangkatan", "Orientasi tentang hak dan saluran pengaduan wajib dan gratis bagi pekerja", "Orientasi wajib tetapi dapat dibebankan kepada pekerja, atau wajib hanya untuk kategori tertentu", "Tidak ada orientasi wajib"),
 "Labor or welfare officers abroad": ("Atase ketenagakerjaan atau petugas kesejahteraan di luar negeri", "Undang-undang mewajibkan atase ketenagakerjaan atau petugas kesejahteraan di perwakilan di negara tujuan utama", "Petugas ditempatkan lewat keputusan administratif atau kebijakan, tanpa kewajiban undang-undang", "Tidak ada petugas khusus"),
 "Complaint channel": ("Saluran pengaduan", "Saluran publik khusus untuk pekerja migran dalam bahasa mereka", "Hanya saluran umum, atau saluran yang sulit dijangkau dari tempat kerja (misalnya di laut)", "Tidak ada saluran yang dapat dijangkau"),
 "Working time and rest": ("Waktu kerja dan istirahat", "Batas jam kerja menurut undang-undang berlaku", "Hanya waktu istirahat minimum yang berlaku, atau batas berlaku dengan pengecualian sektor", "Dikecualikan dari aturan waktu kerja"),
}
CB = {
 "branch": ("Jenis perkara: pidana = penuntutan terhadap seseorang; perdata = sengketa antara para pihak swasta (ketenagakerjaan, kontrak, perbuatan melawan hukum), termasuk gugatan terhadap agen perekrutan dan pemberi kerja; administrasi = gugatan terhadap keputusan atau tindakan instansi pemerintah (imigrasi, ketenagakerjaan, kesejahteraan) atas dasar hukum biasa; konstitusional = pengujian konstitusional, permohonan hak asasi, dan pengaduan ke badan hak asasi manusia regional atau internasional.", "pidana | perdata | administrasi | konstitusional | tidak jelas"),
 "outcome": ("Hasil bagi pekerja atau pihak migran. 'nasihat' = pendapat atau putusan yang tidak memenangkan atau mengalahkan siapa pun (advisory).", "menang | kalah | nasihat | tidak jelas"),
 "follow_up": ("Yang terjadi setelah putusan: dilaksanakan = pemulihan atau perubahan hukum sudah dilaksanakan; sebagian; tidak dilaksanakan; tidak diketahui = belum dapat dipastikan; tidak ada = tidak ada yang perlu dilaksanakan (pekerja kalah, putusan bersifat nasihat, atau hukum tetap).", "dilaksanakan | sebagian | tidak dilaksanakan | tidak diketahui | tidak ada | tidak jelas"),
 "stages": ("Tahap perjalanan migrasi tempat masalah muncul: 1 perekrutan, 2 keberangkatan, 3 bekerja di luar negeri, 4 pindah atau kehilangan pekerjaan, 5 kepulangan dan sesudahnya. Isi 'ya' atau 'tidak' untuk setiap tahap.", "ya | tidak"),
 "arguments": ("Kode argumen yang diajukan untuk pihak pekerja, dengan 1 = diterima pengadilan, 0 = ditolak (lihat tab 'Kode argumen'). Tulis kodenya dalam bahasa Inggris persis seperti di tab itu.", "daftar, misalnya status=1; equality=0"),
}
LISTS = {"Jenis perkara": ["pidana", "perdata", "administrasi", "konstitusional", "tidak jelas"], "Hasil bagi pihak migran": ["menang", "kalah", "nasihat", "tidak jelas"],
 "Yang terjadi sesudahnya": ["dilaksanakan", "sebagian", "tidak dilaksanakan", "tidak diketahui", "tidak ada", "tidak jelas"], "Kode anda": ["2", "1", "0", "tidak jelas"]}
for s in range(1, 6):
    LISTS[[v for k, v in HEAD.items() if k.startswith(f"Stage {s}")][0]] = ["ya", "tidak"]
LINKTXT = [("Official sources (use these, not law firm or news pages):", "Sumber resmi (gunakan ini, bukan laman firma hukum atau berita):"),
 ("Official database (search the title there)", "Basis data resmi (cari judulnya di sana)"), ("Official text", "Teks resmi"),
 ("Standard contract (Immigration Department)", "Kontrak standar (Departemen Imigrasi)"), ("check for later orders", "periksa peraturan yang lebih baru"),
 ("Judgment", "Putusan"), ("Wage order", "Peraturan upah")]

wb = load_workbook(SRC)
n = {t: max(0, wb[t].max_row - 1) for t in ("Court decisions", "Domestic workers", "Comparison pages")}
for old, new in TABS.items():
    wb[old].title = new
for t in TABS.values():
    ws = wb[t]
    hdr = [HEAD.get(c.value, c.value) for c in ws[1]]
    for c, h in zip(ws[1], hdr):
        c.value = h
    for row in ws.iter_rows(min_row=2):
        d = {h: c for h, c in zip(hdr, row)}
        if t == "Pekerja rumah tangga":
            lab, a, b, z = DW[d["Unsur"].value]
            d["Unsur"].value, d["Kode 2 berarti"].value, d["Kode 1 berarti"].value, d["Kode 0 berarti"].value = lab, a, b, z
            d["Yurisdiksi"].value = COUNTRY[d["Yurisdiksi"].value]; d["Peran"].value = ROLE[d["Peran"].value]
            v = d["Instrumen untuk memulai"].value
            for o, nw in LINKTXT:
                v = v.replace(o, nw)
            d["Instrumen untuk memulai"].value = v
        if t == "Halaman perbandingan":
            lab, a, b, z = PG[d["Unsur"].value]
            d["Unsur"].value, d["Kode 2 berarti"].value, d["Kode 1 berarti"].value, d["Kode 0 berarti"].value = lab, a, b, z
            d["Halaman"].value = PAGE[d["Halaman"].value]; d["Kelompok pekerja atau negara"].value = COUNTRY[d["Kelompok pekerja atau negara"].value]
        if t == "Buku kode putusan":
            dfn, vals = CB[d["Variabel"].value]; d["Definisi"].value, d["Nilai"].value = dfn, vals
    if t in ("Putusan pengadilan", "Pekerja rumah tangga", "Halaman perbandingan"):
        ws.data_validations.dataValidation = []
        last = ws.max_row
        for j, h in enumerate(hdr):
            if h in LISTS and last >= 2:
                dv = DataValidation(type="list", formula1='"' + ",".join(LISTS[h]) + '"', allow_blank=True); ws.add_data_validation(dv)
                col = ws.cell(row=1, column=j + 1).column_letter; dv.add(f"{col}2:{col}{last}")
rm = wb["Read me"]; rm.title = "Baca dulu"
lines = [
 "Pengodean kedua untuk makalah data IMR: lembar kerja untuk Bambang Suryowidodo",
 "",
 "Terima kasih. Lembar ini menguji seberapa andal kode IMR. Anda mengode ulang sampel acak secara mandiri, lalu kami membandingkan kode anda dengan kode kami memakai kappa Cohen (tingkat kesepakatan di luar kebetulan). Hasilnya diterbitkan dalam dua makalah data dan di situs web.",
 "Satu aturan terpenting: bekerja tanpa melihat kode kami. Selama mengode, jangan membuka situs IMR, unduhan, repositori GitHub, atau halaman Putusan Pengadilan, dan jangan membahas butir dengan pengode lain sampai semua lembar kerja kembali. Apabila anda pernah melihat kode IMR untuk suatu butir, tulis 'seen' di kolom catatan dan tetap kode butir itu; butir tersebut akan kami keluarkan.",
 "Gunakan sumber resmi: teks putusan, basis data peraturan pemerintah, lembaran negara, laman kementerian atau lembaga. Apabila hanya menemukan sumber sekunder (firma hukum, laporan LSM, berita), sebutkan di kolom catatan. Apabila tidak dapat memutuskan, pilih 'tidak jelas' daripada menebak. Jawaban 'tidak jelas' tetap berguna.",
 f"Sampel anda: {n['Court decisions']} putusan pengadilan, {n['Domestic workers']} sel pekerja rumah tangga, dan {n['Comparison pages']} sel halaman perbandingan. Setiap butir juga dikode oleh rekan lain; hal itu disengaja, jadi jangan membahas butir dengan siapa pun sampai semua lembar kembali.",
 "Tab: 'Putusan pengadilan' beserta 'Buku kode putusan' dan 'Kode argumen'; 'Pekerja rumah tangga' (setiap baris menjelaskan arti kode 2, 1 dan 0); 'Halaman perbandingan'. Isi hanya kolom berwarna kuning dan pilih jawaban dari daftar pilihan. Catat berapa menit setiap butir: hal ini membantu kami merencanakan putaran berikutnya.",
 "Putusan pengadilan: baca putusannya (tautan tersedia), lalu kode jenis perkara, hasil bagi pihak migran, yang terjadi sesudahnya, tahap perjalanan migrasi yang terkait, dan argumen yang diajukan untuk pihak migran. Untuk argumen, tulis kode (dalam bahasa Inggris, persis seperti di tab 'Kode argumen') dengan =1 apabila pengadilan menerima argumen itu dan =0 apabila menolaknya, dipisah titik koma, misalnya: status=1; equality=0. Apabila tidak ada kode yang cocok, tulis argumennya di kolom catatan; jangan membuat kode baru.",
 "Pekerja rumah tangga dan halaman perbandingan: kode hukum yang berlaku saat ini untuk yurisdiksi dan unsur tersebut dengan skala 2 / 1 / 0 terhadap tolok ukur yang tertera. Instrumen yang tercantum hanya titik awal, bukan petunjuk jawaban. Judul undang-undang dan nama perkara sengaja dibiarkan dalam bahasa aslinya agar mudah dicari di basis data resmi.",
 "Setelah selesai, simpan berkas dengan nama dan tanggal anda, lalu letakkan kembali di folder anda di Drive. Perbedaan pendapat dibahas sesudahnya dan tidak dianggap sebagai kesalahan anda.",
 "Diambil 20 November 2026 (seed 20261120); sel halaman perbandingan 18 November 2026; butir anda ditetapkan 4 Desember 2026.",
]
for i, line in enumerate(lines, 1):
    rm.cell(row=i, column=1, value=line).alignment = wrap
wb.save(DST)
print(n)
