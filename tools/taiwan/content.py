"""Words for the IMR Taiwan pages (taiwan.theimr.org), in 繁體中文, Bahasa Indonesia, Tiếng Việt and English.
Vietnamese lives in content_vi.py (machine-drafted, needs a native check) and is merged in at the end.

Every legal statement here was checked against an official Taiwan source on 6 December 2026
(listed in SOURCES at the end). The pages are a DRAFT: a Taiwan lawyer must check them before
they go public (see tools/taiwan/README.md).

Style: short sentences, plain words. Indonesian follows the theimr.org guide ("kami", lowercase
"anda", English term in brackets where useful). Chinese uses Taiwan usage (移工, 雇主, 仲介).
"""

LANGS = ["zh", "id", "vi", "en"]
LANG_NAME = {"zh": "繁體中文", "id": "Bahasa Indonesia", "vi": "Tiếng Việt", "en": "English"}
HTML_LANG = {"zh": "zh-Hant-TW", "id": "id", "vi": "vi", "en": "en"}
CHECKED = "2026-12-06"

# ---------------------------------------------------------------- interface words
UI = {
    "site": {"zh": "IMR Taiwan · 移工法律資源", "id": "IMR Taiwan · Informasi hukum untuk pekerja migran",
             "en": "IMR Taiwan · Legal information for migrant workers"},
    "brand_small": {"zh": "移工法律資源", "id": "Informasi hukum pekerja migran", "en": "Legal information for migrant workers"},
    "draft": {
        "zh": "草稿，尚未公開。法律內容仍待台灣律師審閱，請勿轉傳。",
        "id": "Draf, belum untuk umum. Isi hukum masih menunggu pemeriksaan pengacara di Taiwan. Mohon jangan disebarkan.",
        "en": "Draft, not public. The legal content is waiting for a check by a Taiwan lawyer. Please do not share.",
    },
    "urgent": {
        "zh": "緊急危險請打 <a href=\"tel:110\">110</a>（警察）或 <a href=\"tel:119\">119</a>（救護車）。勞動問題請找縣市勞工局或民間團體（見「緊急求助」）。",
        "id": "Dalam bahaya, telepon <a href=\"tel:110\">110</a> (polisi) atau <a href=\"tel:119\">119</a> (ambulans). Masalah kerja: datangi dinas tenaga kerja setempat atau LSM (lihat \"Bantuan segera\").",
        "en": "In danger, call <a href=\"tel:110\">110</a> (police) or <a href=\"tel:119\">119</a> (ambulance). Work problems: go to the local labor bureau or an NGO (see \"Get help now\").",
    },
    "menu": {"zh": "選單", "id": "Menu", "en": "Menu"},
    "home": {"zh": "首頁", "id": "Beranda", "en": "Home"},
    "help": {"zh": "緊急求助", "id": "Bantuan segera", "en": "Get help now"},
    "rights": {"zh": "你的權利", "id": "Hak anda", "en": "Your rights"},
    "work": {"zh": "依工作類別", "id": "Menurut jenis pekerjaan", "en": "By type of work"},
    "cases": {"zh": "台灣判決", "id": "Putusan pengadilan Taiwan", "en": "Taiwan court decisions"},
    "laws": {"zh": "台灣法規", "id": "Peraturan Taiwan", "en": "Taiwan laws"},
    "officials": {"zh": "給政府官員", "id": "Untuk pejabat pemerintah", "en": "For government officials"},
    "countries": {"zh": "來源國", "id": "Dari negara asal", "en": "From your country"},
    "about": {"zh": "關於與加入", "id": "Tentang kami dan bergabung", "en": "About and join"},
    "in_short": {"zh": "重點", "id": "Singkatnya", "en": "In short"},
    "law_says": {"zh": "法律怎麼說", "id": "Apa kata hukum", "en": "What the law says"},
    "do_today": {"zh": "今天可以做什麼", "id": "Yang bisa anda lakukan hari ini", "en": "What you can do today"},
    "courts_said": {"zh": "台灣法院的判決", "id": "Apa kata pengadilan Taiwan", "en": "What Taiwan courts have said"},
    "get_help": {"zh": "去哪裡求助", "id": "Ke mana minta bantuan", "en": "Where to get help"},
    "checked": {"zh": "最後查核", "id": "Terakhir diperiksa", "en": "Last checked"},
    "official_text": {"zh": "官方條文", "id": "Teks resmi", "en": "Official text"},
    "read_more": {"zh": "看更多", "id": "Baca selengkapnya", "en": "Read more"},
    "case_page": {"zh": "IMR 案件頁", "id": "Halaman IMR", "en": "IMR case page"},
    "judgment": {"zh": "判決全文（司法院）", "id": "Teks putusan (Judicial Yuan)", "en": "Full judgment (Judicial Yuan)"},
    "ai_note": {"zh": "摘要為 AI 初稿，尚未經人工查核，僅有英文。",
                "id": "Ringkasan ini draf pertama dari AI, belum diperiksa manusia, dan baru tersedia dalam bahasa Inggris.",
                "en": "Summary is an AI first pass, not yet checked by a person."},
    "share": {"zh": "列印或分享", "id": "Cetak atau bagikan", "en": "Print or share"},
    "print": {"zh": "列印", "id": "Cetak", "en": "Print"},
    "whatsapp": {"zh": "用 WhatsApp 分享", "id": "Bagikan lewat WhatsApp", "en": "Share on WhatsApp"},
    "line": {"zh": "用 LINE 分享", "id": "Bagikan lewat LINE", "en": "Share on LINE"},
    "back_main": {"zh": "回到 theimr.org", "id": "Kembali ke theimr.org", "en": "Back to theimr.org"},
    "footer": {
        "zh": "移民權利研究所（Institute for Migrant Rights, IMR）成立於2007年。本站提供一般法律資訊，不是法律意見。聯絡：<a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>",
        "id": "Institute for Migrant Rights (IMR), didirikan tahun 2007. Situs ini memberi informasi hukum umum, bukan nasihat hukum. Kontak: <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>",
        "en": "Institute for Migrant Rights (IMR), founded 2007. This site gives general legal information, not legal advice. Contact: <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>",
    },
    "office": {"zh": "IMR 台灣聯絡地址：106 臺北市大安區羅斯福路二段105號8樓", "id": "Alamat IMR di Taiwan: 8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan", "vi": "Địa chỉ IMR tại Đài Loan: 8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan", "en": "IMR in Taiwan: 8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan"},
    "office": {"zh": "IMR 台灣聯絡地址：106 臺北市大安區羅斯福路二段105號8樓", "id": "Alamat IMR di Taiwan: 8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan", "vi": "Địa chỉ IMR tại Đài Loan: 8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan", "en": "IMR in Taiwan: 8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan"},
    "lang_label": {"zh": "語言", "id": "Bahasa", "en": "Language"},
}

# ---------------------------------------------------------------- home
HOME = {
    "title": {"zh": "在台灣工作的移工：你的權利，用你的語言",
              "id": "Bekerja di Taiwan: hak anda, dalam bahasa anda",
              "en": "Working in Taiwan: your rights, in your language"},
    "lede": {
        "zh": "給在台灣的移工、協助他們的人，以及制定政策的人。內容來自台灣法規、法院判決與 IMR 的資料庫。",
        "id": "Untuk pekerja migran di Taiwan, orang yang membantu mereka, dan pembuat kebijakan. Isinya berasal dari peraturan Taiwan, putusan pengadilan, dan basis data IMR.",
        "en": "For migrant workers in Taiwan, the people who help them, and the people who make policy. Built from Taiwan's laws, its court decisions and the IMR databases.",
    },
    "doors": [
        {"href": "rights/", "t": {"zh": "我或我的家人在台灣工作", "id": "Saya atau keluarga saya bekerja di Taiwan", "en": "I or my family member work in Taiwan"},
         "d": {"zh": "薪資、休假、仲介費、轉換雇主、受傷、回國。", "id": "Gaji, libur, biaya agensi, pindah majikan, cedera, pulang.",
               "en": "Pay, days off, broker fees, changing employer, injury, going home."}},
        {"href": "ngos/", "t": {"zh": "我在民間團體協助移工", "id": "Saya membantu pekerja di sebuah organisasi", "en": "I help workers at an NGO"},
         "d": {"zh": "免費使用與改作、可列印的主題單張、依工作類別整理、個案工作指引。", "id": "Bebas dipakai dan diadaptasi, lembar topik siap cetak, informasi menurut jenis kerja, panduan pendampingan kasus.",
               "en": "Free to use and adapt, print-ready topic sheets, rules by type of work, a casework guide."}},
        {"href": "officials/", "t": {"zh": "我是政府官員或研究者", "id": "Saya pejabat pemerintah atau peneliti", "en": "I work in government or research"},
         "d": {"zh": "台灣規範與國際標準對照、判決資料與下載。", "id": "Aturan Taiwan dibandingkan standar internasional, data putusan, dan unduhan.",
               "en": "Taiwan's rules set against international standards, case-law data, downloads."}},
    ],
    "facts_title": {"zh": "IMR 資料庫中的台灣", "id": "Taiwan dalam basis data IMR", "en": "Taiwan in the IMR databases"},
}

# ---------------------------------------------------------------- help page
HELP = {
    "title": {"zh": "緊急求助", "id": "Bantuan segera", "en": "Get help now"},
    "lede": {"zh": "這些電話都由政府或公益機構提供，IMR 沒有接聽電話的人員。點一下號碼就能撥打。",
             "id": "Semua nomor ini dari pemerintah atau lembaga nirlaba. IMR tidak punya petugas yang menerima telepon. Ketuk nomor untuk menelepon.",
             "en": "These lines are run by the government or non-profit bodies. IMR has no staff answering calls. Tap a number to call."},
    "lines": [
        {"num": "110", "tel": "110",
         "name": {"zh": "110 警察", "id": "110 Polisi", "en": "110 Police"},
         "d": {"zh": "人身危險、被關起來、被打。", "id": "Bahaya fisik, dikurung, dipukul.", "en": "Physical danger, being locked in, being hit."}},
        {"num": "119", "tel": "119",
         "name": {"zh": "119 消防與救護車", "id": "119 Pemadam kebakaran dan ambulans", "en": "119 Fire and ambulance"},
         "d": {"zh": "火災、重傷、急病。", "id": "Kebakaran, luka berat, sakit mendadak.", "en": "Fire, serious injury, sudden illness."}},
        {"num": "113", "tel": "113",
         "name": {"zh": "113 保護專線", "id": "113 Hotline perlindungan", "en": "113 Protection hotline"},
         "d": {"zh": "家庭暴力、性侵害、性騷擾。", "id": "Kekerasan dalam rumah tangga, kekerasan seksual, pelecehan seksual.",
               "en": "Domestic violence, sexual assault, sexual harassment."}},
        {"num": "412-8518", "tel": "024128518",
         "name": {"zh": "法律扶助基金會（法扶）全國專線", "id": "Legal Aid Foundation (法扶), nomor nasional", "en": "Legal Aid Foundation (法扶), national line"},
         "d": {"zh": "免費或低價律師協助。用手機撥打請加 02。", "id": "Bantuan pengacara gratis atau murah. Dari ponsel, tambahkan kode 02.",
               "en": "Free or low-cost help from a lawyer. From a mobile phone, add 02 in front."}},
        {"num": "→", "url": "https://fw.wda.gov.tw/wda-employer/home/consultation",
         "name": {"zh": "各縣市移工諮詢服務中心（勞動部勞動力發展署名單）", "id": "Pusat konsultasi pekerja migran di setiap kota dan kabupaten (daftar resmi Workforce Development Agency)",
                  "vi": "Trung tâm tư vấn lao động di trú ở từng thành phố, huyện (danh sách chính thức của Cục Phát triển Lực lượng Lao động)",
                  "en": "Migrant worker consultation centers in each city and county (official list, Workforce Development Agency)"},
         "d": {"zh": "工資、休假、轉換雇主、仲介費等勞動問題，找你工作所在縣市的中心，可以諮詢和協調。點進去查地址和電話。",
               "id": "Untuk masalah gaji, hari libur, pindah majikan, atau biaya agensi, datangi pusat di kota atau kabupaten tempat anda bekerja untuk konsultasi dan mediasi. Ketuk untuk melihat alamat dan teleponnya.",
               "vi": "Với vấn đề lương, ngày nghỉ, chuyển chủ hay phí môi giới, hãy đến trung tâm ở thành phố hoặc huyện nơi bạn làm việc để được tư vấn và hòa giải. Bấm vào để xem địa chỉ và số điện thoại.",
               "en": "For problems with pay, days off, changing employer or broker fees, go to the center in the city or county where you work for advice and mediation. Tap to see addresses and phone numbers."}},
    ],
    "more_title": {"zh": "其他官方管道", "id": "Saluran resmi lainnya", "en": "Other official channels"},
    "more": [
        {"zh": "<b>各縣市外籍勞工諮詢服務中心</b>：全台22處，有英語、泰語、印尼語、越南語人員，可協助勞資爭議、追討薪資與仲介費。名單見 <a href=\"https://fw.wda.gov.tw/\">外國人勞動權益網</a>。",
         "id": "<b>Pusat konsultasi pekerja asing di tiap kota/kabupaten</b>: 22 kantor di seluruh Taiwan, dengan petugas berbahasa Inggris, Thai, Indonesia, dan Vietnam. Mereka membantu sengketa kerja dan menagih gaji atau biaya agensi yang diambil secara tidak sah. Daftar ada di <a href=\"https://fw.wda.gov.tw/\">situs hak pekerja asing</a>.",
         "en": "<b>Foreign Workers Consultation Service Centers</b> in every county and city: 22 offices with English, Thai, Indonesian and Vietnamese staff. They help with disputes and with getting back wages or fees taken unlawfully. List on the <a href=\"https://fw.wda.gov.tw/\">foreign workers' rights site</a>."},
        {"zh": "<b>LINE@移點通</b>：勞動力發展署的多語 LINE 官方帳號，定期發布移工須知。從 <a href=\"https://fw.wda.gov.tw/\">外國人勞動權益網</a> 加入。",
         "id": "<b>LINE@移點通</b>: akun LINE resmi Workforce Development Agency dalam beberapa bahasa, berisi info rutin untuk pekerja migran. Gabung lewat <a href=\"https://fw.wda.gov.tw/\">situs hak pekerja asing</a>.",
         "en": "<b>LINE@移點通</b>: the Workforce Development Agency's multilingual LINE account with regular notices for migrant workers. Join from the <a href=\"https://fw.wda.gov.tw/\">foreign workers' rights site</a>."},
        {"zh": "<b>你國家的駐台辦事處</b>：遇到緊急狀況、勞資爭議或性騷擾，也可以找本國辦事處，他們會轉給勞動部。見 <a href=\"../countries/\">來源國</a>。",
         "id": "<b>Kantor perwakilan negara anda di Taipei</b>: untuk keadaan darurat, sengketa kerja, atau pelecehan seksual, anda juga bisa meminta bantuan mereka. Mereka akan meneruskan pengaduan ke Kementerian Tenaga Kerja. Lihat <a href=\"../countries/\">Dari negara asal</a>.",
         "en": "<b>Your country's office in Taipei</b>: for emergencies, disputes or sexual harassment you can also go to them; they pass complaints to the Ministry of Labor. See <a href=\"../countries/\">From your country</a>."},
    ],
    "ngo_note": {"zh": "願意被列出的民間團體，會在取得同意後加入本頁。",
                 "id": "Organisasi masyarakat akan ditambahkan di halaman ini setelah mereka setuju.",
                 "en": "Community organizations will be added to this page once they agree to be listed."},
}

# ---------------------------------------------------------------- rights topics
# Each topic: slug, title, short (In short), law (bullets), steps (numbered), issues (case filter)
TOPICS = [
    {
        "slug": "wages", "issues": ["wages"],
        "title": {"zh": "薪資與扣款", "id": "Gaji dan potongan", "en": "Wages and deductions"},
        "short": {
            "zh": "受《勞動基準法》保障的移工（工廠、營造、沿近海漁船等），薪資不得低於最低工資：2026年每月29,500元、每小時196元；2027年1月1日起每月30,900元、每小時205元。家庭看護工與家庭幫傭不適用《勞基法》，勞動部建議月薪為20,000元。遠洋漁工依漁業法規，每月至少550美元。",
            "id": "Pekerja migran yang dilindungi Undang-Undang Standar Ketenagakerjaan (Labor Standards Act), misalnya di pabrik, konstruksi, dan kapal ikan pesisir, harus menerima paling sedikit upah minimum: NT$29.500 sebulan (NT$196 per jam) pada 2026, dan NT$30.900 sebulan (NT$205 per jam) mulai 1 Januari 2027. Perawat rumah tangga dan PRT tidak dilindungi undang-undang itu. Gaji yang disarankan Kementerian Tenaga Kerja untuk mereka adalah NT$20.000 sebulan. ABK kapal ikan jarak jauh: paling sedikit US$550 sebulan menurut aturan perikanan.",
            "en": "Workers covered by the Labor Standards Act (factories, construction, coastal fishing boats and others) must be paid at least the minimum wage: NT$29,500 a month (NT$196 an hour) in 2026, and NT$30,900 a month (NT$205 an hour) from 1 January 2027. Home caregivers and domestic helpers are not covered by that Act; the Ministry of Labor's recommended pay for them is NT$20,000 a month. Distant-water fishing crew: at least US$550 a month under fisheries rules.",
        },
        "law": {
            "zh": ["《最低工資法》與勞動部公告：2027年1月1日起每月30,900元、每小時205元。",
                   "家事移工月薪：勞動部自2022年8月10日起，新聘與續聘、轉聘的家庭看護工及家庭幫傭建議月薪20,000元。這是政策，不是法律。",
                   "遠洋漁船外籍船員：《境外僱用非我國籍船員許可及管理辦法》規定每月最低550美元。",
                   "薪資或伙食住宿等扣款，應寫在你簽的契約裡。"],
            "id": ["Undang-Undang Upah Minimum (Minimum Wage Act) dan pengumuman Kementerian Tenaga Kerja: NT$30.900 sebulan dan NT$205 per jam mulai 1 Januari 2027.",
                   "Gaji pekerja rumah tangga migran: sejak 10 Agustus 2022, gaji yang disarankan untuk perawat rumah tangga dan PRT yang baru direkrut, diperpanjang, atau pindah majikan adalah NT$20.000 sebulan. Ini kebijakan, bukan undang-undang.",
                   "ABK asing kapal ikan jarak jauh: peraturan tentang izin dan pengelolaan ABK asing yang dipekerjakan di luar negeri menetapkan minimum US$550 sebulan.",
                   "Potongan gaji, misalnya untuk makan dan tempat tinggal, harus tertulis dalam kontrak yang anda tanda tangani."],
            "en": ["Minimum Wage Act and Ministry of Labor notice: NT$30,900 a month and NT$205 an hour from 1 January 2027.",
                   "Household migrant workers: since 10 August 2022 the recommended pay for newly hired, renewed or transferred home caregivers and domestic helpers is NT$20,000 a month. This is a policy, not a statute.",
                   "Foreign crew on distant-water vessels: the overseas employment regulations set a floor of US$550 a month.",
                   "Deductions, for example for food and housing, must be written in the contract you signed."],
        },
        "steps": {
            "zh": ["每個月拍下薪資單或記下領到的金額。", "記下每天上班與休息的時間。", "金額不對就找縣市勞工局或民間團體，請他們幫你和雇主溝通。", "還是不行，可到縣市勞工局申請免費調解。"],
            "id": ["Setiap bulan, foto slip gaji atau catat jumlah yang anda terima.", "Catat jam kerja dan jam istirahat setiap hari.", "Jika jumlahnya salah, datangi dinas tenaga kerja setempat atau LSM dan minta bantuan berbicara dengan majikan.", "Jika belum selesai, ajukan mediasi gratis di dinas tenaga kerja kota/kabupaten."],
            "en": ["Each month, photograph your payslip or write down what you received.", "Write down your working and rest hours each day.", "If the amount is wrong, go to the local labor bureau or an NGO and ask them to help you talk to your employer.", "If that fails, ask the local labor bureau for free mediation."],
        },
    },
    {
        "slug": "hours", "issues": ["contract", "dismissal"],
        "title": {"zh": "工時與休假", "id": "Jam kerja dan hari libur", "en": "Hours and days off"},
        "short": {
            "zh": "受《勞基法》保障的移工：每天正常工時8小時、每週40小時，加班要給加班費，每7天至少有1天例假和1天休息日。家庭看護工與幫傭沒有法定工時上限，每週休假依契約約定，休假日上班應另給工資。",
            "id": "Pekerja yang dilindungi Labor Standards Act: jam kerja normal 8 jam sehari dan 40 jam seminggu, lembur harus dibayar, dan setiap 7 hari ada paling sedikit 1 hari libur wajib dan 1 hari istirahat. Perawat rumah tangga dan PRT tidak punya batas jam kerja menurut undang-undang. Libur mingguan diatur dalam kontrak, dan jika anda bekerja pada hari libur, anda harus dibayar tambahan.",
            "en": "Workers covered by the Labor Standards Act: normal hours are 8 a day and 40 a week, overtime must be paid, and every 7 days there is at least one regular day off and one rest day. Home caregivers and domestic helpers have no legal limit on hours. Their weekly day off is set by contract, and work on that day must be paid extra.",
        },
        "law": {
            "zh": ["《勞動基準法》規範工時、加班費、例假與休息日。", "家事移工依勞動部定型化契約：每週休假、特別休假依契約；休假日工作應另給工資。", "遠洋漁工：每24小時至少休息10小時、每7天至少77小時（參照國際勞工組織第188號公約）。"],
            "id": ["Labor Standards Act mengatur jam kerja, upah lembur, hari libur wajib, dan hari istirahat.", "Pekerja rumah tangga migran mengikuti kontrak standar Kementerian Tenaga Kerja: libur mingguan dan cuti tahunan sesuai kontrak; kerja pada hari libur dibayar tambahan.", "ABK kapal jarak jauh: paling sedikit 10 jam istirahat setiap 24 jam dan 77 jam setiap 7 hari (mengacu pada Konvensi ILO No. 188)."],
            "en": ["The Labor Standards Act sets hours, overtime pay, regular days off and rest days.", "Household migrant workers follow the Ministry of Labor's standard contract: weekly day off and annual leave as agreed; work on a day off is paid extra.", "Distant-water crew: at least 10 hours of rest in any 24 and 77 hours in any 7 days (modelled on ILO Convention No. 188)."],
        },
        "steps": {
            "zh": ["把契約拍照留存，看清楚休假怎麼約定。", "每天記下工作時間，休假日上班也記下來。", "有問題找縣市勞工局或外籍勞工諮詢服務中心。"],
            "id": ["Foto kontrak anda dan baca bagaimana hari libur diatur.", "Catat jam kerja setiap hari, termasuk saat bekerja pada hari libur.", "Jika ada masalah, datangi dinas tenaga kerja setempat atau pusat konsultasi pekerja asing."],
            "en": ["Photograph your contract and check how days off are agreed.", "Write down your hours every day, including work on days off.", "If there is a problem, go to the local labor bureau or a Foreign Workers Consultation Service Center."],
        },
    },
    {
        "slug": "fees", "issues": ["recruitment"],
        "title": {"zh": "仲介費與債務", "id": "Biaya agensi dan utang", "en": "Broker fees and debt"},
        "short": {
            "zh": "在台灣，仲介向移工收的服務費有上限：來台第一年每月最多1,800元，第二年1,700元，第三年起1,500元，而且不能預先收取。雇主不得違反你的意思留置你的護照或居留證；扣留重要文件也是人口販運的手段之一。",
            "id": "Di Taiwan, biaya layanan yang boleh ditarik agensi dari pekerja migran dibatasi: paling banyak NT$1.800 sebulan pada tahun pertama, NT$1.700 pada tahun kedua, dan NT$1.500 mulai tahun ketiga. Biaya ini tidak boleh ditarik di muka. Majikan tidak boleh menahan paspor atau kartu izin tinggal (ARC) anda tanpa persetujuan anda. Menahan dokumen penting juga termasuk cara perdagangan orang.",
            "en": "In Taiwan, the service fee a broker may charge a migrant worker is capped: at most NT$1,800 a month in the first year, NT$1,700 in the second, and NT$1,500 from the third. It may not be charged in advance. Your employer may not keep your passport or residence card against your will, and holding someone's important documents is one of the means of trafficking.",
        },
        "law": {
            "zh": ["《私立就業服務機構收費項目及金額標準》第6條：服務費上限每月1,800／1,700／1,500元，不得預先收取。", "《就業服務法》第5條：雇主不得違反員工意思，留置其工作憑證或其他證明文件。", "遠洋漁工：仲介不得向船員收取服務費或招募費，也不得以扣薪作為處罰。", "在你國家付的費用，依各國規定，見「來源國」。"],
            "id": ["Standar Biaya Lembaga Penempatan Swasta, Pasal 6: biaya layanan paling banyak NT$1.800/1.700/1.500 sebulan, tidak boleh ditarik di muka.", "Employment Service Act Pasal 5: majikan tidak boleh menahan dokumen kerja atau dokumen identitas pekerja tanpa persetujuannya.", "ABK kapal jarak jauh: agensi tidak boleh menarik biaya layanan atau biaya perekrutan dari ABK, dan tidak boleh menahan gaji sebagai hukuman.", "Biaya yang dibayar di negara asal mengikuti aturan negara itu. Lihat \"Dari negara asal\"."],
            "en": ["Fee Standards for Private Employment Service Institutions, Art. 6: service fee at most NT$1,800 / 1,700 / 1,500 a month, never in advance.", "Employment Service Act Art. 5: employers may not keep a worker's work or identity documents against the worker's will.", "Distant-water crew: agencies may not charge crew service or recruitment fees, or withhold wages as a penalty.", "Fees paid at home follow your country's rules: see \"From your country\"."],
        },
        "steps": {
            "zh": ["每次付錢都要收據。", "看不懂的借款或債務文件不要簽。", "被多收費用，找縣市外籍勞工諮詢服務中心追討。"],
            "id": ["Minta kuitansi setiap kali membayar.", "Jangan tanda tangani dokumen pinjaman atau utang yang tidak anda pahami.", "Jika ditarik biaya berlebihan, datangi pusat konsultasi pekerja asing untuk menagih kembali."],
            "en": ["Get a receipt every time you pay.", "Do not sign loan or debt papers you do not understand.", "If you were overcharged, go to a Foreign Workers Consultation Service Center to get it back."],
        },
    },
    {
        "slug": "change-employer", "issues": ["work permission"],
        "title": {"zh": "轉換雇主", "id": "Pindah majikan", "en": "Changing employer"},
        "short": {
            "zh": "移工不能自由換雇主。只有在法律列出的情況下，經勞動部核准才能轉換：雇主或被看護者死亡或移民；船舶被扣押、沉沒或修繕；雇主關廠、歇業或不付薪資而終止契約；其他不是你的錯的原因。勞雇與新雇主三方同意也可以轉換。",
            "id": "Pekerja migran tidak bisa pindah majikan dengan bebas. Pindah hanya boleh dalam keadaan yang disebut undang-undang dan dengan persetujuan Kementerian Tenaga Kerja: majikan atau orang yang dirawat meninggal atau pindah ke luar negeri; kapal disita, tenggelam, atau diperbaiki; majikan menutup usaha atau tidak membayar gaji sehingga kontrak diakhiri; atau alasan lain yang bukan kesalahan anda. Pindah juga bisa jika anda, majikan lama, dan majikan baru setuju bersama.",
            "en": "Migrant workers cannot change employer freely. A change needs Ministry of Labor approval and one of the reasons the law lists: the employer or the person cared for dies or emigrates; the ship is seized, sinks or is under repair; the employer closes or stops paying wages and the contract ends; or another reason that is not your fault. A change is also possible when you, your employer and a new employer all agree.",
        },
        "law": {
            "zh": ["《就業服務法》第59條：轉換雇主或工作的四種情形。", "《就業服務法》第52條：每次聘僱許可最長3年；在台工作累計不得超過12年，符合資格的家庭看護工最多14年。", "2022年4月30日起，連續工作滿6年的移工可由雇主申請留任為「中階技術人力」。", "遠洋漁工：只有原船主簽署同意，才能轉換。"],
            "id": ["Employment Service Act Pasal 59: empat alasan untuk pindah majikan atau pekerjaan.", "Employment Service Act Pasal 52: setiap izin kerja paling lama 3 tahun; total masa kerja di Taiwan paling lama 12 tahun, atau 14 tahun untuk perawat rumah tangga yang memenuhi syarat.", "Sejak 30 April 2022, pekerja dengan 6 tahun kerja berturut-turut dapat dipertahankan majikan sebagai \"tenaga kerja terampil menengah\" (intermediate skilled worker).", "ABK kapal jarak jauh: pindah hanya dengan pelepasan tertulis dari pemilik kapal lama."],
            "en": ["Employment Service Act Art. 59: the four grounds for changing employer or job.", "Employment Service Act Art. 52: each permit lasts at most 3 years; total work in Taiwan may not exceed 12 years, or 14 years for qualifying home caregivers.", "Since 30 April 2022, workers with 6 years' continuous service may be kept on by their employer as \"intermediate skilled workers\".", "Distant-water crew: a change needs the former operator's signed release."],
        },
        "steps": {
            "zh": ["不要自己離開雇主，先找縣市勞工局或民間團體問清楚。", "保留雇主沒付薪資或虐待的證據（照片、訊息、薪資單）。", "向縣市勞工局或外籍勞工諮詢服務中心申請協助轉換。"],
            "id": ["Jangan pergi sendiri dari majikan. Tanyakan dulu ke dinas tenaga kerja setempat atau LSM.", "Simpan bukti gaji tidak dibayar atau perlakuan buruk (foto, pesan, slip gaji).", "Minta bantuan pindah majikan ke dinas tenaga kerja atau pusat konsultasi pekerja asing."],
            "en": ["Do not walk away from your employer on your own. Ask the local labor bureau or an NGO first.", "Keep evidence of unpaid wages or abuse (photos, messages, payslips).", "Ask the local labor bureau or a Foreign Workers Consultation Service Center to help with the transfer."],
        },
    },
    {
        "slug": "injury", "issues": ["injury", "welfare"],
        "title": {"zh": "受傷、生病與保險", "id": "Cedera, sakit, dan asuransi", "en": "Injury, illness and insurance"},
        "short": {
            "zh": "持工作許可的移工一到職就要加入全民健康保險，不必等6個月。受《勞基法》保障的移工也有勞工保險。工作中受傷，雇主有補償責任。遠洋漁工由雇主投保意外、壽險與醫療保險。",
            "id": "Pekerja migran dengan izin kerja harus langsung didaftarkan dalam Asuransi Kesehatan Nasional (NHI) sejak mulai bekerja, tanpa menunggu 6 bulan. Pekerja yang dilindungi Labor Standards Act juga ikut asuransi tenaga kerja (labor insurance). Jika cedera saat bekerja, majikan wajib memberi kompensasi. ABK kapal jarak jauh diasuransikan majikan untuk kecelakaan, jiwa, dan kesehatan.",
            "en": "Workers with a work permit must be enrolled in National Health Insurance from the start, with no six-month wait. Workers covered by the Labor Standards Act also have labor insurance. If you are hurt at work, the employer must compensate you. Distant-water crew are covered by employer-bought accident, life and medical insurance.",
        },
        "law": {
            "zh": ["《全民健康保險法》：持工作許可的移工即時納保。", "《勞工保險條例》與《勞動基準法》職業災害補償。", "遠洋漁工：醫療保險至少30萬元、死亡給付至少150萬元，受益人為船員。"],
            "id": ["UU Asuransi Kesehatan Nasional: pekerja dengan izin kerja langsung terdaftar.", "Peraturan Asuransi Tenaga Kerja dan kompensasi kecelakaan kerja dalam Labor Standards Act.", "ABK kapal jarak jauh: asuransi kesehatan paling sedikit NT$300.000 dan santunan kematian paling sedikit NT$1,5 juta, dibayarkan kepada ABK."],
            "en": ["National Health Insurance Act: workers with a permit are enrolled at once.", "Labor Insurance Act, and work-injury compensation under the Labor Standards Act.", "Distant-water crew: medical cover of at least NT$300,000 and death cover of at least NT$1.5 million, payable to the crew member."],
        },
        "steps": {
            "zh": ["先就醫，留下診斷書和收據。", "拍下受傷地點，記下時間和在場的人。", "向縣市勞工局問補償；需要律師可打法扶 412-8518。"],
            "id": ["Berobat dulu, simpan surat diagnosis dan kuitansi.", "Foto tempat kejadian, catat waktu dan siapa yang ada di sana.", "Tanyakan kompensasi ke dinas tenaga kerja setempat. Jika butuh pengacara, telepon Legal Aid Foundation 412-8518."],
            "en": ["Get treatment first and keep the medical certificate and receipts.", "Photograph the place, note the time and who was there.", "Ask the local labor bureau about compensation; for a lawyer, call Legal Aid on 412-8518."],
        },
    },
    {
        "slug": "going-home", "issues": ["dismissal", "contract"],
        "title": {"zh": "契約結束與回國", "id": "Kontrak selesai dan pulang", "en": "Contract end and going home"},
        "short": {
            "zh": "每次聘僱許可最長3年。沒有違法而期滿出國的移工，可以再來台工作。聘僱期間你可以請假回國，雇主應該同意。離開台灣前，先拿回所有薪資、儲蓄和可退的稅款。",
            "id": "Setiap izin kerja paling lama 3 tahun. Pekerja yang pulang setelah kontrak selesai tanpa melanggar aturan boleh kembali bekerja di Taiwan. Selama kontrak, anda boleh minta cuti pulang ke negara asal dan majikan harus mengizinkan. Sebelum meninggalkan Taiwan, ambil dulu semua gaji, tabungan, dan pengembalian pajak anda.",
            "en": "Each work permit lasts at most 3 years. Workers who leave at the end without breaking the rules may come back to work. During the contract you may take leave to go home, and the employer must agree. Before leaving Taiwan, collect all wages, savings and any tax refund.",
        },
        "law": {
            "zh": ["《就業服務法》第52條：許可期間最長3年；期滿出國後得再入國工作；聘僱期間得請假返國，雇主應予同意。", "縣市勞工局可協助追討被雇主非法扣留的薪資、仲介費、儲蓄金與退稅。"],
            "id": ["Employment Service Act Pasal 52: izin paling lama 3 tahun; boleh masuk kembali setelah pulang; boleh cuti pulang selama kontrak dan majikan harus mengizinkan.", "Dinas tenaga kerja dapat membantu menagih gaji, biaya agensi, tabungan, dan pengembalian pajak yang ditahan majikan secara tidak sah."],
            "en": ["Employment Service Act Art. 52: permits last at most 3 years; workers may re-enter after leaving; workers may take home leave during the contract and the employer must agree.", "Local labor bureaus help recover wages, fees, savings and tax refunds an employer kept unlawfully."],
        },
        "steps": {
            "zh": ["契約到期前一個月，確認雇主是否續聘。", "列出雇主欠你的錢，離台前要回來。", "有爭議時找縣市勞工局，不要在問題解決前就搭機。"],
            "id": ["Sebulan sebelum kontrak habis, tanyakan apakah majikan akan memperpanjang.", "Buat daftar uang yang masih harus dibayar majikan dan tagih sebelum pulang.", "Jika ada sengketa, datangi dinas tenaga kerja setempat. Jangan terbang pulang sebelum masalahnya selesai."],
            "en": ["A month before the contract ends, ask whether the employer will renew.", "List any money the employer still owes you and collect it before you leave.", "If there is a dispute, go to the local labor bureau and do not fly home before it is settled."],
        },
    },
    {
        "slug": "leaving-arrest", "issues": ["detention", "residence"],
        "title": {"zh": "離開雇主、被抓與遣返", "id": "Meninggalkan majikan, ditangkap, dan dideportasi", "en": "Leaving an employer, arrest and deportation"},
        "short": {
            "zh": "如果你連續3天沒上班又失去聯繫，聘僱許可可能被廢止，你會變成「失聯移工」，可能被收容並遣返。憲法法庭（釋字第708號）認為，等待遣返的收容必須讓法院及時審查。",
            "id": "Jika anda tidak masuk kerja 3 hari berturut-turut dan tidak bisa dihubungi, izin kerja anda dapat dicabut. Anda akan menjadi pekerja \"kabur\" (失聯移工) dan bisa ditahan lalu dideportasi. Mahkamah Konstitusi Taiwan (Interpretasi No. 708) memutuskan bahwa penahanan sebelum deportasi harus segera diperiksa oleh pengadilan.",
            "en": "If you miss work for 3 days in a row and cannot be reached, your work permit can be revoked. You become an \"absconded\" worker (失聯移工) and may be detained and deported. Taiwan's Constitutional Court (Interpretation No. 708) held that detention while awaiting deportation must be promptly reviewed by a court.",
        },
        "law": {
            "zh": ["《就業服務法》：連續曠職3日失去聯繫，得廢止聘僱許可。", "《入出國及移民法》規範收容與遣返。", "司法院釋字第708號（2013）：收容須有及時、有效的法院救濟。"],
            "id": ["Employment Service Act: tidak masuk kerja 3 hari berturut-turut dan hilang kontak dapat menyebabkan izin dicabut.", "Undang-Undang Imigrasi (Immigration Act) mengatur penahanan dan deportasi.", "Interpretasi Judicial Yuan No. 708 (2013): penahanan harus dapat segera diuji di pengadilan."],
            "en": ["Employment Service Act: 3 days' absence without contact can lead to revocation of the permit.", "The Immigration Act governs detention and deportation.", "Judicial Yuan Interpretation No. 708 (2013): detention needs a prompt and effective court remedy."],
        },
        "steps": {
            "zh": ["想離開雇主時，先找外籍勞工諮詢服務中心或民間團體；被虐待可能是轉換雇主的理由。", "被抓時，你可以要求通譯，並聯絡你國家的辦事處。", "需要律師打法扶 412-8518。"],
            "id": ["Jika ingin meninggalkan majikan, datangi pusat konsultasi pekerja asing atau LSM dulu. Perlakuan buruk bisa menjadi alasan untuk pindah majikan.", "Jika ditangkap, anda boleh meminta penerjemah dan menghubungi kantor perwakilan negara anda.", "Jika butuh pengacara, telepon Legal Aid Foundation 412-8518."],
            "en": ["If you want to leave your employer, go to a Foreign Workers Consultation Service Center or an NGO first; abuse can be a ground for changing employer.", "If you are arrested, you may ask for an interpreter and contact your country's office.", "For a lawyer, call Legal Aid on 412-8518."],
        },
    },
    {
        "slug": "abuse-trafficking", "issues": ["trafficking", "forced", "abuse"],
        "title": {"zh": "虐待、強迫勞動與人口販運", "id": "Kekerasan, kerja paksa, dan perdagangan orang", "en": "Abuse, forced labor and trafficking"},
        "short": {
            "zh": "被打、被關、被監控、證件被扣、被不合理的債務綁住，或工作和報酬顯不相當，都可能是人口販運。被認定為人口販運被害人，可以得到安置保護、通譯與法律協助，並可申請一年的居留許可和工作許可。因被販運而觸犯的其他違法行為，可以減輕或免除責任。",
            "id": "Dipukul, dikurung, diawasi terus, dokumen ditahan, diikat utang yang tidak masuk akal, atau upah jauh tidak sebanding dengan pekerjaan bisa merupakan perdagangan orang. Orang yang diakui sebagai korban perdagangan orang bisa mendapat tempat tinggal aman, penerjemah, dan bantuan hukum, serta bisa meminta izin tinggal satu tahun dan izin kerja. Pelanggaran lain yang terjadi karena diperdagangkan dapat dikurangi atau dibebaskan dari hukuman.",
            "en": "Being hit, locked in, watched, having your documents held, being bound by an unreasonable debt, or doing work for pay far below what the work is worth can all be trafficking. A person identified as a trafficking victim can get shelter, an interpreter and legal assistance, and can apply for a one-year residence permit and a work permit. Offences committed because of being trafficked can be reduced or excused.",
        },
        "law": {
            "zh": ["《人口販運防制法》第2條：不法手段包括強暴、脅迫、拘禁、監控、詐術、隱瞞重要資訊、不當債務約束、扣留重要文件，或利用他人難以求助的處境；強迫勞動或「勞動與報酬顯不相當」都屬人口販運。",
                   "第14條：經鑑別為被害人，可申請一年居留許可（可延長），並可直接申請工作許可。",
                   "第15條：人身安全保護、醫療、通譯、法律協助、心理輔導、陪同偵訊、租屋補貼、安置等協助。",
                   "第27條：被害人因被販運而觸犯其他刑罰或行政罰，得減輕或免除責任。",
                   "《刑法》第302條私行拘禁；《性騷擾防治法》。"],
            "id": ["UU Pencegahan Perdagangan Orang Pasal 2: cara melawan hukum termasuk kekerasan, ancaman, pengurungan, pengawasan, penipuan, menyembunyikan informasi penting, jeratan utang yang tidak wajar, menahan dokumen penting, atau memanfaatkan keadaan orang yang sulit meminta tolong. Kerja paksa atau upah yang \"jauh tidak sebanding\" dengan pekerjaan termasuk perdagangan orang.",
                   "Pasal 14: orang yang diakui sebagai korban dapat meminta izin tinggal satu tahun (bisa diperpanjang) dan langsung meminta izin kerja.",
                   "Pasal 15: perlindungan keamanan, bantuan medis, penerjemah, bantuan hukum, konseling, pendampingan saat diperiksa, bantuan sewa rumah, dan tempat tinggal aman.",
                   "Pasal 27: pelanggaran pidana atau administratif yang dilakukan korban karena diperdagangkan dapat dikurangi atau dibebaskan dari tanggung jawab.",
                   "KUHP Taiwan Pasal 302 (perampasan kemerdekaan); UU Pencegahan Pelecehan Seksual."],
            "en": ["Human Trafficking Prevention Act Art. 2: unlawful means include violence, threats, confinement, monitoring, deception, hiding key information, unreasonable debt bondage, holding important documents, or exploiting someone who finds it hard to seek help. Forced labor, or work paid \"clearly out of proportion\" to the labor, counts as trafficking.",
                   "Art. 14: a person identified as a victim may apply for a one-year residence permit (renewable) and apply directly for a work permit.",
                   "Art. 15: protection, medical care, interpreting, legal assistance, counselling, support during questioning, rent subsidy, and shelter.",
                   "Art. 27: criminal or administrative offences a victim committed because of being trafficked may be reduced or excused.",
                   "Criminal Code Art. 302 (unlawful confinement); Sexual Harassment Prevention Act."],
        },
        "signs_title": {"zh": "可能是人口販運的徵兆", "id": "Tanda-tanda kemungkinan perdagangan orang", "en": "Signs that it may be trafficking"},
        "signs": {
            "zh": ["護照、居留證或銀行卡被別人拿走。", "不能自由離開住處或工作地點，或一直被監視。", "欠仲介或雇主的錢越來越多，永遠還不完。", "做的工作和當初說的完全不同。", "薪資遠低於應得，或根本沒拿到錢。", "被威脅要被遣返、被打或家人會出事。"],
            "id": ["Paspor, ARC, atau kartu bank anda dipegang orang lain.", "Anda tidak bebas keluar dari tempat tinggal atau tempat kerja, atau terus diawasi.", "Utang kepada agensi atau majikan terus bertambah dan tidak pernah lunas.", "Pekerjaan anda sama sekali berbeda dari yang dijanjikan.", "Gaji jauh di bawah yang seharusnya, atau tidak dibayar sama sekali.", "Anda diancam akan dideportasi, dipukul, atau keluarga anda akan celaka."],
            "en": ["Someone else holds your passport, residence card or bank card.", "You cannot leave where you live or work freely, or you are watched all the time.", "Your debt to the broker or employer keeps growing and can never be paid off.", "The work is completely different from what you were promised.", "Your pay is far below what it should be, or you are not paid at all.", "You are threatened with deportation, violence, or harm to your family."],
        },
        "selfcheck": {"zh": "用 IMR 的人口販運自我檢查（英文、印尼文）", "id": "Coba cek mandiri perdagangan orang dari IMR", "en": "Try IMR's trafficking self-check"},
        "steps": {
            "zh": ["有立即危險打 110。", "性侵害、性騷擾或家暴打 113。", "其他情況找縣市勞工局或你國家的駐台辦事處；也可以請民間團體陪你。", "保存證據：照片、訊息、債務文件、薪資紀錄。"],
            "id": ["Jika dalam bahaya, telepon 110.", "Untuk kekerasan seksual, pelecehan, atau kekerasan dalam rumah tangga, telepon 113.", "Untuk hal lain, datangi dinas tenaga kerja setempat atau hubungi kantor perwakilan negara anda. Anda juga bisa meminta organisasi masyarakat untuk mendampingi.", "Simpan bukti: foto, pesan, dokumen utang, catatan gaji."],
            "en": ["In immediate danger, call 110.", "For sexual assault, harassment or domestic violence, call 113.", "Otherwise go to the local labor bureau or your country's office; an NGO can go with you.", "Keep evidence: photos, messages, debt papers, pay records."],
        },
    },
]

RIGHTS_INDEX = {
    "title": {"zh": "你的權利", "id": "Hak anda", "en": "Your rights"},
    "lede": {"zh": "選一個主題。每頁都有重點、法律規定、今天可以做什麼，以及台灣法院的判決。",
             "id": "Pilih satu topik. Setiap halaman berisi ringkasan, aturan hukum, langkah yang bisa dilakukan hari ini, dan putusan pengadilan Taiwan.",
             "en": "Pick a topic. Each page has the short version, what the law says, what to do today, and what Taiwan courts have said."},
}

# ---------------------------------------------------------------- work types
WORK = [
    {
        "slug": "caregivers", "groups": ["DW"],
        "title": {"zh": "家庭看護工與家庭幫傭", "id": "Perawat rumah tangga dan PRT", "en": "Home caregivers and domestic helpers"},
        "body": {
            "zh": ["家庭看護工和家庭幫傭不適用《勞動基準法》，權利主要來自《就業服務法》和勞動部的定型化契約。《家事勞工保障法》草案仍未通過。",
                   "勞動部建議月薪20,000元（2022年8月10日起新聘、續聘及轉聘）。沒有法定工時上限；每週休假和特別休假依契約，休假日工作應另給工資。",
                   "通常住在雇主家。雇主不得違反你的意思留置你的護照或居留證。",
                   "在台工作累計最多12年；經專業訓練或有特殊表現、符合資格者最多14年。"],
            "id": ["Perawat rumah tangga dan PRT tidak dilindungi Labor Standards Act. Hak mereka terutama berasal dari Employment Service Act dan kontrak standar Kementerian Tenaga Kerja. RUU Perlindungan Pekerja Rumah Tangga belum disahkan.",
                   "Gaji yang disarankan Kementerian Tenaga Kerja adalah NT$20.000 sebulan (untuk yang direkrut, diperpanjang, atau pindah majikan sejak 10 Agustus 2022). Tidak ada batas jam kerja menurut undang-undang. Libur mingguan dan cuti tahunan sesuai kontrak, dan kerja pada hari libur dibayar tambahan.",
                   "Biasanya tinggal di rumah majikan. Majikan tidak boleh menahan paspor atau ARC anda tanpa persetujuan anda.",
                   "Total masa kerja di Taiwan paling lama 12 tahun, atau 14 tahun bagi yang memenuhi syarat pelatihan atau prestasi khusus."],
            "en": ["Home caregivers and domestic helpers are outside the Labor Standards Act. Their rights come mainly from the Employment Service Act and the Ministry of Labor's standard contract. A Domestic Workers Protection bill has not been passed.",
                   "The Ministry of Labor's recommended pay is NT$20,000 a month (new hires, renewals and transfers since 10 August 2022). There is no legal limit on hours; the weekly day off and annual leave are set by contract, and work on a day off is paid extra.",
                   "Workers usually live in the employer's home. Your employer may not keep your passport or residence card against your will.",
                   "Total work in Taiwan is capped at 12 years, or 14 years for those who meet training or performance conditions."],
        },
        "topics": ["wages", "hours", "change-employer", "abuse-trafficking"],
    },
    {
        "slug": "factory-farm", "groups": ["TW-C"],
        "title": {"zh": "工廠、營造與農業移工", "id": "Pabrik, konstruksi, dan pertanian", "en": "Factory, construction and farm workers"},
        "body": {
            "zh": ["工廠和營造工地的移工適用《勞動基準法》：最低工資、工時、加班費、例假與休息日都受保障，也有勞工保險和全民健保。",
                   "農業工作是否適用《勞基法》，要看雇主和聘僱方案，請向縣市勞工局確認你的情況。",
                   "可以加入或組織工會。",
                   "仲介服務費有上限，不得預先收取；轉換雇主須符合法定情形或三方同意。"],
            "id": ["Pekerja migran di pabrik dan proyek konstruksi dilindungi Labor Standards Act: upah minimum, jam kerja, upah lembur, hari libur wajib, dan hari istirahat. Mereka juga ikut asuransi tenaga kerja dan Asuransi Kesehatan Nasional.",
                   "Untuk pekerjaan pertanian, berlaku atau tidaknya Labor Standards Act tergantung majikan dan skema perekrutannya. Tanyakan ke dinas tenaga kerja setempat untuk memastikan.",
                   "Anda boleh bergabung atau membentuk serikat pekerja.",
                   "Biaya layanan agensi dibatasi dan tidak boleh ditarik di muka. Pindah majikan harus memenuhi alasan dalam undang-undang atau disetujui tiga pihak."],
            "en": ["Workers in factories and on construction sites are covered by the Labor Standards Act: minimum wage, hours, overtime pay, regular days off and rest days. They also have labor insurance and National Health Insurance.",
                   "For farm work, whether the Labor Standards Act applies depends on the employer and the hiring scheme. Ask the local labor bureau to check your case.",
                   "You may join or form a union.",
                   "Broker service fees are capped and never paid in advance. Changing employer needs a ground the law lists, or agreement of all three parties."],
        },
        "topics": ["wages", "hours", "fees", "injury"],
    },
    {
        "slug": "fishers", "groups": ["TW-C", "TW-DWF"],
        "title": {"zh": "漁工", "id": "Nelayan dan ABK", "en": "Fishers"},
        "body": {
            "zh": ["<b>沿近海漁船</b>：由勞動部管理，適用《勞動基準法》與最低工資，有勞工保險與全民健保，可以加入工會（宜蘭縣移工漁民工會2013年成立）。",
                   "<b>遠洋漁船</b>：由漁業署管理，依《遠洋漁業條例》與境外僱用船員辦法，不適用《勞基法》。每月最低550美元；每24小時至少休息10小時；仲介不得向船員收費；船主須投保。2025年11月18日修正後，船主須參加薪資墊付機制或提供銀行保證。",
                   "船舶應讓遠洋漁工在海上能對外聯絡，但實際上常有困難。上岸時可以找你國家的辦事處。"],
            "id": ["<b>Kapal ikan pesisir dan lepas pantai</b>: diawasi Kementerian Tenaga Kerja, berlaku Labor Standards Act dan upah minimum, ikut asuransi tenaga kerja dan Asuransi Kesehatan Nasional, dan boleh bergabung dengan serikat (serikat nelayan migran Yilan berdiri tahun 2013).",
                   "<b>Kapal ikan jarak jauh</b>: diawasi Badan Perikanan (Fisheries Agency) berdasarkan Undang-Undang Perikanan Jarak Jauh (Act for Distant Water Fisheries) dan peraturan ABK asing, bukan Labor Standards Act. Gaji paling sedikit US$550 sebulan; paling sedikit 10 jam istirahat setiap 24 jam; agensi tidak boleh menarik biaya dari ABK; pemilik kapal wajib membeli asuransi. Sejak perubahan 18 November 2025, pemilik kapal harus ikut mekanisme talangan gaji atau memberi jaminan bank.",
                   "Kapal wajib mengizinkan ABK kapal jarak jauh berkomunikasi dari laut, tetapi dalam praktik sering sulit. Saat di darat, hubungi kantor perwakilan negara anda."],
            "en": ["<b>Coastal and offshore boats</b>: overseen by the Ministry of Labor; the Labor Standards Act and minimum wage apply; labor insurance and National Health Insurance; fishers may join unions (the Yilan Migrant Fishermen Union was registered in 2013).",
                   "<b>Distant-water vessels</b>: overseen by the Fisheries Agency under the Act for Distant Water Fisheries and the overseas crew regulations, not the Labor Standards Act. Pay at least US$550 a month; at least 10 hours' rest in any 24; agencies may not charge crew fees; operators must insure crew. Since the 18 November 2025 amendment, operators must join a wage-advance scheme or give a bank guarantee.",
                   "Vessels must let distant-water crew communicate from sea, though in practice this is often hard. In port, contact your country's office."],
        },
        "topics": ["wages", "fees", "abuse-trafficking", "injury"],
    },
]

WORK_INDEX = {
    "title": {"zh": "依工作類別", "id": "Menurut jenis pekerjaan", "en": "By type of work"},
    "lede": {"zh": "不同工作適用不同規則。給移工、社工、志工和外展人員。",
             "id": "Jenis pekerjaan yang berbeda punya aturan yang berbeda. Untuk pekerja, pendamping, relawan, dan petugas lapangan.",
             "en": "Different jobs follow different rules. For workers, caseworkers, volunteers and field staff."},
}

# ---------------------------------------------------------------- countries
COUNTRIES = {
    "title": {"zh": "來源國", "id": "Dari negara asal", "en": "From your country"},
    "lede": {"zh": "你在本國付的費用、簽的契約和本國的保護，依你國家的法律。IMR 的路線頁整理了這些規定。",
             "id": "Biaya yang anda bayar di negara asal, kontrak yang anda tanda tangani, dan perlindungan dari negara anda mengikuti hukum negara anda. Halaman koridor IMR merangkum aturan itu.",
             "en": "What you pay at home, the contract you sign there and the protection your own country gives follow your country's law. IMR's corridor pages set these out."},
    "list": [
        {"name": {"zh": "印尼", "id": "Indonesia", "en": "Indonesia"},
         "office": {"zh": "駐台北印尼經濟貿易代表處（KDEI）", "id": "Kantor Dagang dan Ekonomi Indonesia (KDEI) di Taipei", "en": "Indonesian Economic and Trade Office (KDEI), Taipei"},
         "link": {"zh": "https://theimr.org/corridors/indonesia-to-taiwan/", "id": "https://theimr.org/id/koridor/indonesia-ke-taiwan/", "en": "https://theimr.org/corridors/indonesia-to-taiwan/"}},
        {"name": {"zh": "越南", "id": "Vietnam", "en": "Vietnam"},
         "office": {"zh": "駐台北越南經濟文化辦事處", "id": "Kantor Ekonomi dan Kebudayaan Vietnam di Taipei", "en": "Vietnam Economic and Cultural Office, Taipei"},
         "link": {"zh": "https://theimr.org/corridors/vietnam-to-taiwan/", "id": "https://theimr.org/id/koridor/vietnam-ke-taiwan/", "en": "https://theimr.org/corridors/vietnam-to-taiwan/"}},
        {"name": {"zh": "菲律賓", "id": "Filipina", "en": "Philippines"},
         "office": {"zh": "馬尼拉經濟文化辦事處（MECO）", "id": "Manila Economic and Cultural Office (MECO), Taipei", "en": "Manila Economic and Cultural Office (MECO), Taipei"},
         "link": {"zh": "https://theimr.org/corridors/philippines-to-taiwan/", "id": "https://theimr.org/id/koridor/filipina-ke-taiwan/", "en": "https://theimr.org/corridors/philippines-to-taiwan/"}},
        {"name": {"zh": "泰國", "id": "Thailand", "en": "Thailand"},
         "office": {"zh": "泰國貿易經濟辦事處", "id": "Kantor Dagang dan Ekonomi Thailand di Taipei", "en": "Thailand Trade and Economic Office, Taipei"},
         "link": {"zh": "https://theimr.org/countries-of-origin/", "id": "https://theimr.org/countries-of-origin/?lang=id", "en": "https://theimr.org/countries-of-origin/"}},
    ],
    "office_note": {"zh": "各國駐台辦事處的地址和電話，見勞動部勞動力發展署 <a href=\"https://fw.wda.gov.tw/wda-employer/home/consultation\" rel=\"noopener\">諮詢窗口</a> 頁，類別選「移工輸出國家駐臺機構」。",
                    "id": "Alamat dan telepon kantor perwakilan setiap negara ada di halaman <a href=\"https://fw.wda.gov.tw/wda-employer/home/consultation\" rel=\"noopener\">諮詢窗口 (pusat konsultasi)</a> Workforce Development Agency; pilih kategori 移工輸出國家駐臺機構 (kantor negara asal pekerja migran).",
                    "vi": "Địa chỉ và số điện thoại văn phòng của từng nước có trên trang <a href=\"https://fw.wda.gov.tw/wda-employer/home/consultation\" rel=\"noopener\">諮詢窗口 (đầu mối tư vấn)</a> của Cục Phát triển Lực lượng Lao động; chọn mục 移工輸出國家駐臺機構 (cơ quan đại diện các nước có lao động di trú).",
                    "en": "Addresses and phone numbers for each country's office are on the Workforce Development Agency's <a href=\"https://fw.wda.gov.tw/wda-employer/home/consultation\" rel=\"noopener\">consultation contacts page</a>; choose the category 移工輸出國家駐臺機構 (offices of migrant workers' home countries)."},
    "office_label": {"zh": "駐台辦事處", "id": "Kantor di Taipei", "en": "Office in Taipei"},
    "corridor_label": {"zh": "IMR 路線頁", "id": "Halaman koridor IMR", "en": "IMR corridor page"},
}

# ---------------------------------------------------------------- cases / laws pages
CASES = {
    "title": {"zh": "台灣判決", "id": "Putusan pengadilan Taiwan", "en": "Taiwan court decisions"},
    "lede": {"zh": "IMR 資料庫收錄 {n} 件與移工有關的台灣判決，其中最高審級 {apex} 件。下方列出最高審級判決，依主題分類。",
             "id": "Basis data IMR memuat {n} putusan Taiwan yang menyangkut pekerja migran, {apex} di antaranya dari pengadilan tertinggi. Di bawah ini putusan pengadilan tertinggi, dikelompokkan menurut topik.",
             "en": "The IMR database holds {n} Taiwan decisions on migrant workers, {apex} of them from the highest courts. Below are the highest-court decisions, grouped by topic."},
    "all": {"zh": "在 IMR 判決資料庫查全部判決", "id": "Lihat semua putusan di basis data IMR", "en": "See every decision in the IMR database"},
    "note": {"zh": "多數判決目前只有清單與英文 AI 初稿摘要。中文摘要將由台灣學生研究助理撰寫。",
             "id": "Sebagian besar putusan saat ini baru berupa daftar dan ringkasan draf AI berbahasa Inggris. Ringkasan bahasa Mandarin akan ditulis asisten peneliti mahasiswa di Taiwan.",
             "en": "Most decisions are listed with an English AI first-pass summary only. Chinese summaries will be written by Taiwan student research assistants."},
}
ISSUE_NAME = {
    "work permission": {"zh": "工作許可與轉換雇主", "id": "Izin kerja dan pindah majikan", "en": "Work permits and changing employer"},
    "residence": {"zh": "居留", "id": "Izin tinggal", "en": "Residence"},
    "injury": {"zh": "職業災害與受傷", "id": "Kecelakaan kerja dan cedera", "en": "Work injury"},
    "detention": {"zh": "收容與遣返", "id": "Penahanan dan deportasi", "en": "Detention and deportation"},
    "trafficking": {"zh": "人口販運", "id": "Perdagangan orang", "en": "Trafficking"},
    "nationality": {"zh": "國籍", "id": "Kewarganegaraan", "en": "Nationality"},
    "wages": {"zh": "薪資", "id": "Gaji", "en": "Wages"},
    "forced": {"zh": "強迫勞動", "id": "Kerja paksa", "en": "Forced labor"},
    "criminal": {"zh": "刑事案件", "id": "Perkara pidana", "en": "Criminal cases"},
    "dismissal": {"zh": "解僱", "id": "Pemutusan hubungan kerja", "en": "Dismissal"},
    "contract": {"zh": "契約", "id": "Kontrak", "en": "Contract"},
    "welfare": {"zh": "社會福利", "id": "Kesejahteraan sosial", "en": "Welfare"},
    "recruitment": {"zh": "招募與仲介", "id": "Perekrutan dan agensi", "en": "Recruitment and brokers"},
    "abuse": {"zh": "虐待", "id": "Kekerasan", "en": "Abuse"},
    "equality": {"zh": "平等", "id": "Kesetaraan", "en": "Equality"},
    "expulsion": {"zh": "驅逐出國", "id": "Pengusiran", "en": "Expulsion"},
    "other": {"zh": "其他", "id": "Lainnya", "en": "Other"},
}
LAWS = {
    "title": {"zh": "台灣法規", "id": "Peraturan Taiwan", "en": "Taiwan laws"},
    "lede": {"zh": "IMR 資料庫收錄 {n} 部與移工有關的台灣法律與子法。點名稱可到全國法規資料庫看官方條文。",
             "id": "Basis data IMR memuat {n} undang-undang dan peraturan pelaksana Taiwan yang menyangkut pekerja migran. Klik nama untuk membuka teks resmi di Laws & Regulations Database.",
             "en": "The IMR database lists {n} Taiwan statutes and lower-level rules on migrant workers. Tap a name for the official text in the Laws & Regulations Database."},
    "type": {"statute": {"zh": "法律", "id": "Undang-undang", "en": "Statutes"},
             "regulation": {"zh": "法規命令", "id": "Peraturan", "en": "Regulations"},
             "other": {"zh": "其他規定", "id": "Aturan lain", "en": "Other rules"}},
    "unverified": {"zh": "待查核", "id": "belum diperiksa", "en": "not yet checked"},
}

# ---------------------------------------------------------------- officials page
OFFICIALS = {
    "title": {"zh": "給政府官員與研究者", "id": "Untuk pejabat pemerintah dan peneliti", "en": "For government officials and researchers"},
    "lede": {
        "zh": "給台灣中央與地方政府、來源國駐台辦事處與勞動部門，以及研究者。本頁以國際標準為參照，說明台灣對三類移工的規範，並提供判決資料與下載。內容為學術性描述，不做排名。",
        "id": "Untuk pejabat pemerintah pusat dan daerah di Taiwan, kantor perwakilan dan kementerian tenaga kerja negara asal, serta peneliti. Halaman ini menjelaskan aturan Taiwan untuk tiga kelompok pekerja migran dengan acuan standar internasional, serta menyediakan data putusan dan unduhan. Isinya deskriptif dan akademis, tanpa pemeringkatan.",
        "en": "For Taiwan's central and local government, origin countries' offices and labor ministries, and researchers. This page sets out Taiwan's rules for three groups of migrant workers against international benchmarks, with case-law data and downloads. It is descriptive and academic, and ranks no one.",
    },
    "tbl_title": {"zh": "三類移工的規範對照", "id": "Aturan untuk tiga kelompok pekerja", "en": "Rules for three groups of workers"},
    "tbl_note": {
        "zh": "依 IMR 東亞與家事勞工資料庫的編碼（2026年10–11月）。基準：國際勞工組織第189號（家事勞工）、第188號（漁業工作）、第181號（私立就業服務機構）公約等。台灣不是國際勞工組織會員，但這些公約是區域比較的共同參照。",
        "id": "Berdasarkan pengodean basis data IMR untuk Asia Timur dan pekerja rumah tangga (Oktober sampai November 2026). Acuan: Konvensi ILO No. 189 (pekerja rumah tangga), No. 188 (pekerjaan di sektor perikanan), No. 181 (lembaga penempatan swasta), dan lainnya. Taiwan bukan anggota ILO, tetapi konvensi ini menjadi acuan bersama untuk perbandingan kawasan.",
        "en": "From IMR's East Asia and domestic workers database coding (October to November 2026). Benchmarks: ILO Conventions No. 189 (domestic workers), No. 188 (work in fishing), No. 181 (private employment agencies) and others. Taiwan is not an ILO member, but these conventions are the shared reference for regional comparison.",
    },
    "groups": {"DW": {"zh": "家事移工", "id": "Pekerja rumah tangga", "en": "Household workers"},
               "TW-C": {"zh": "沿近海漁工（及產業移工）", "id": "Nelayan pesisir (dan pekerja industri)", "en": "Coastal fishers (and industrial workers)"},
               "TW-DWF": {"zh": "遠洋漁工", "id": "ABK kapal jarak jauh", "en": "Distant-water crew"}},
    "feature": {"zh": "項目", "id": "Aspek", "en": "Feature"},
    "stats_title": {"zh": "判決資料一覽", "id": "Data putusan sekilas", "en": "Case-law data at a glance"},
    "stats_note": {"zh": "依主題（每件判決以第一個主題計）與審級。", "id": "Menurut topik (setiap putusan dihitung pada topik pertamanya) dan tingkat pengadilan.",
                   "en": "By topic (each decision counted under its first topic) and court level."},
    "level": {"apex": {"zh": "最高審級", "id": "Tertinggi", "en": "Highest"}, "appeal": {"zh": "上訴審", "id": "Banding", "en": "Appeal"},
              "first": {"zh": "第一審", "id": "Tingkat pertama", "en": "First instance"}},
    "topic": {"zh": "主題", "id": "Topik", "en": "Topic"},
    "total": {"zh": "合計", "id": "Jumlah", "en": "Total"},
    "points_title": {"zh": "政策討論常見議題", "id": "Isu yang sering dibahas dalam kebijakan", "en": "Points often raised in policy discussion"},
    "points": {
        "zh": ["家事移工不適用《勞基法》，薪資為政策建議額，沒有工時上限。《家事勞工保障法》草案尚未通過。",
               "遠洋漁工的勞動條件規定在漁業法規中，而非勞動法；2025年11月修正增加薪資墊付機制。",
               "轉換雇主限於法定情形或三方合意；遠洋漁工需原船主同意。",
               "連續曠職3日即可能廢止許可，與「失聯移工」人數及收容問題相關（釋字第708號）。",
               "2022年起的中階技術人力制度，提供長期留任途徑，但移工年資不計入永久居留。"],
        "id": ["Pekerja rumah tangga migran berada di luar Labor Standards Act; gajinya berupa saran kebijakan dan tidak ada batas jam kerja. RUU Perlindungan Pekerja Rumah Tangga belum disahkan.",
               "Syarat kerja ABK kapal jarak jauh diatur dalam peraturan perikanan, bukan hukum ketenagakerjaan; perubahan November 2025 menambah mekanisme talangan gaji.",
               "Pindah majikan terbatas pada alasan dalam undang-undang atau kesepakatan tiga pihak; ABK kapal jarak jauh memerlukan persetujuan pemilik kapal lama.",
               "Absen 3 hari dapat menyebabkan izin dicabut. Ini berkaitan dengan jumlah pekerja \"kabur\" dan masalah penahanan (Interpretasi No. 708).",
               "Skema tenaga kerja terampil menengah sejak 2022 membuka jalan tinggal jangka panjang, tetapi masa kerja sebagai pekerja migran tidak dihitung untuk izin tinggal tetap."],
        "en": ["Household migrant workers are outside the Labor Standards Act; their pay is a policy recommendation and there is no limit on hours. A Domestic Workers Protection bill has not passed.",
               "Distant-water crew conditions sit in fisheries regulations, not labor law; the November 2025 amendment added a wage-advance mechanism.",
               "Changing employer is limited to statutory grounds or three-party agreement; distant-water crew need the former operator's consent.",
               "Three days' absence can lead to revocation of the permit, which bears on the number of \"absconded\" workers and on detention (Interpretation No. 708).",
               "The intermediate skilled worker scheme (2022) opens a route to long-term stay, but years as a migrant worker do not count toward permanent residence."],
    },
    "data_title": {"zh": "下載與引用", "id": "Unduhan dan sitasi", "en": "Downloads and citation"},
    "data": {
        "zh": ["<a href=\"https://theimr.org/court-decisions/data/decisions.csv\">判決資料（CSV，全部國家）</a>：以 country = TW 篩選。",
               "<a href=\"https://theimr.org/east-asia/data/codings.csv\">東亞規範編碼（CSV）</a>與 <a href=\"https://theimr.org/east-asia/data/domestic-laws.csv\">法規清單（CSV）</a>。",
               "<a href=\"https://theimr.org/east-asia/\">東亞比較頁</a>：台灣與日本、韓國、香港等並列比較。",
               "引用：Institute for Migrant Rights, Migration Jurisprudence from the South, release v2026.12, doi:10.5281/zenodo.24737675。",
               "需要簡報或特定資料，請來信 <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>。"],
        "id": ["<a href=\"https://theimr.org/court-decisions/data/decisions.csv\">Data putusan (CSV, semua negara)</a>: saring dengan country = TW.",
               "<a href=\"https://theimr.org/east-asia/data/codings.csv\">Pengodean aturan Asia Timur (CSV)</a> dan <a href=\"https://theimr.org/east-asia/data/domestic-laws.csv\">daftar peraturan (CSV)</a>.",
               "<a href=\"https://theimr.org/east-asia/\">Halaman perbandingan Asia Timur</a>: Taiwan dibandingkan dengan Jepang, Korea Selatan, Hong Kong, dan lainnya.",
               "Sitasi: Institute for Migrant Rights, Migration Jurisprudence from the South, rilis v2026.12, doi:10.5281/zenodo.24737675.",
               "Untuk pengarahan atau data tertentu, kirim email ke <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>."],
        "en": ["<a href=\"https://theimr.org/court-decisions/data/decisions.csv\">Decisions data (CSV, all countries)</a>: filter country = TW.",
               "<a href=\"https://theimr.org/east-asia/data/codings.csv\">East Asia rule coding (CSV)</a> and <a href=\"https://theimr.org/east-asia/data/domestic-laws.csv\">list of laws (CSV)</a>.",
               "<a href=\"https://theimr.org/east-asia/\">East Asia comparison page</a>: Taiwan alongside Japan, Korea, Hong Kong and others.",
               "Cite as: Institute for Migrant Rights, Migration Jurisprudence from the South, release v2026.12, doi:10.5281/zenodo.24737675.",
               "For a briefing or specific data, email <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>."],
    },
}

# ---------------------------------------------------------------- about / join
ABOUT = {
    "title": {"zh": "關於 IMR 與加入我們", "id": "Tentang IMR dan bergabung", "en": "About IMR and joining us"},
    "body": {
        "zh": ["移民權利研究所（IMR）成立於2007年，建立全球南方的移民法與判決資料庫（Migration Jurisprudence from the South），讓移工與協助者能查到法律與判決。",
               "本站整理台灣的資料，內容來自官方法規、司法院判決和 IMR 資料庫。我們只引用官方來源；本站不是法律意見，也沒有人員即時回覆。",
               "<b>加入我們</b>：我們正在找台灣的法律系學生與志工，協助閱讀判決、撰寫中文摘要、翻譯與審閱。部分研究助理工作有給薪。請來信 <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>，或看 <a href=\"https://theimr.org/support/\">支持 IMR</a>。"],
        "id": ["Institute for Migrant Rights (IMR), didirikan tahun 2007, membangun basis data hukum dan putusan migrasi dari Dunia Selatan (Migration Jurisprudence from the South) agar pekerja migran dan pendamping mereka bisa menemukan hukum dan putusan.",
               "Situs ini merangkum informasi tentang Taiwan dari peraturan resmi, putusan Judicial Yuan, dan basis data IMR. Kami hanya mengutip sumber resmi. Situs ini bukan nasihat hukum dan tidak ada petugas yang menjawab secara langsung.",
               "<b>Bergabung</b>: kami mencari mahasiswa hukum dan relawan di Taiwan untuk membaca putusan, menulis ringkasan bahasa Mandarin, menerjemahkan, dan memeriksa. Sebagian pekerjaan asisten peneliti dibayar. Kirim email ke <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a> atau lihat <a href=\"https://theimr.org/support/?lang=id\">Dukung IMR</a>."],
        "en": ["The Institute for Migrant Rights (IMR), founded in 2007, builds Migration Jurisprudence from the South, a database of migration law and court decisions from the Global South, so that workers and the people who help them can find the law and the cases.",
               "This site brings together Taiwan material from official laws, Judicial Yuan decisions and the IMR databases. We cite official sources only. It is not legal advice, and no one answers in real time.",
               "<b>Join us</b>: we are looking for law students and volunteers in Taiwan to read judgments, write Chinese summaries, translate and review. Some research assistant posts are paid. Email <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a> or see <a href=\"https://theimr.org/support/\">Support IMR</a>."],
    },
}

ABOUT["office_h"] = {"zh": "台灣聯絡處", "id": "Kantor kontak di Taiwan", "vi": "Văn phòng liên lạc tại Đài Loan", "en": "Taiwan contact office"}
ABOUT["office"] = {
    "zh": "106 臺北市大安區羅斯福路二段105號8樓<br>聯絡人：黃昱中律師（Wallace Yu-Jhong Huang），IMR 台灣發展主任<br>Email：<a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>（請先來信，勿直接到訪）",
    "id": "8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan<br>Kontak: Wallace Yu-Jhong Huang (黃昱中), pengacara, Direktur Pengembangan IMR untuk Taiwan<br>Email: <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a> (kirim email dulu sebelum datang)",
    "vi": "8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan<br>Người liên hệ: luật sư Wallace Yu-Jhong Huang (黃昱中), Giám đốc Phát triển của IMR tại Đài Loan<br>Email: <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a> (vui lòng gửi email trước khi đến)",
    "en": "8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan<br>Contact: Wallace Yu-Jhong Huang (黃昱中), attorney, IMR Development Director, Taiwan<br>Email: <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a> (please email before visiting)",
}

ABOUT["office_h"] = {"zh": "台灣聯絡處", "id": "Kantor kontak di Taiwan", "vi": "Văn phòng liên lạc tại Đài Loan", "en": "Taiwan contact office"}
ABOUT["office"] = {
    "zh": "106 臺北市大安區羅斯福路二段105號8樓<br>聯絡人：黃昱中律師（Wallace Yu-Jhong Huang），IMR 台灣發展主任<br>Email：<a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>（請先來信，勿直接到訪）",
    "id": "8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan<br>Kontak: Wallace Yu-Jhong Huang (黃昱中), pengacara, Direktur Pengembangan IMR untuk Taiwan<br>Email: <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a> (kirim email dulu sebelum datang)",
    "vi": "8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan<br>Người liên hệ: luật sư Wallace Yu-Jhong Huang (黃昱中), Giám đốc Phát triển của IMR tại Đài Loan<br>Email: <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a> (vui lòng gửi email trước khi đến)",
    "en": "8F., No. 105, Sec. 2, Roosevelt Rd., Da'an Dist., Taipei 106, Taiwan<br>Contact: Wallace Yu-Jhong Huang (黃昱中), attorney, IMR Development Director, Taiwan<br>Email: <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a> (please email before visiting)",
}

HOME["sign_alt"] = {"zh": "台北龍山寺捷運站地下街的指示牌，只有中文、英文和日文", "id": "Papan petunjuk di pusat belanja bawah tanah stasiun MRT Longshan Temple, Taipei, hanya dalam bahasa Mandarin, Inggris dan Jepang",
                    "vi": "Biển chỉ dẫn ở khu mua sắm ngầm ga MRT Longshan Temple, Đài Bắc, chỉ có tiếng Trung, tiếng Anh và tiếng Nhật",
                    "en": "Signs in the underground mall at Longshan Temple MRT station, Taipei, in Chinese, English and Japanese only"}
HOME["sign_cap"] = {"zh": "台北龍山寺捷運站的指示牌有中文、英文和日文，卻很少有大多數移工使用的語言。本站提供中文、印尼文、越南文和英文。",
                    "id": "Papan petunjuk di stasiun MRT Longshan Temple, Taipei, ada dalam bahasa Mandarin, Inggris dan Jepang, tetapi jarang dalam bahasa yang dipakai sebagian besar pekerja migran. Situs ini tersedia dalam bahasa Mandarin, Indonesia, Vietnam dan Inggris.",
                    "vi": "Biển chỉ dẫn ở ga MRT Longshan Temple, Đài Bắc, có tiếng Trung, tiếng Anh và tiếng Nhật, nhưng hiếm khi có ngôn ngữ mà phần lớn lao động di trú sử dụng. Trang này có tiếng Trung, tiếng Indonesia, tiếng Việt và tiếng Anh.",
                    "en": "Signs at Longshan Temple MRT station in Taipei come in Chinese, English and Japanese, but rarely in the languages most migrant workers speak. This site is in Chinese, Indonesian, Vietnamese and English."}

# ---------------------------------------------------------------- sources (shown on every rights page footer)
SOURCES = [
    ("Ministry of Labor: minimum wage from 1 Jan 2027 (press release, 29 Sep 2026)", "https://www.mol.gov.tw/1607/1632/1633/99195/"),
    ("Workforce Development Agency: household migrant worker pay Q&A (updated 9 Feb 2026)", "https://fw.wda.gov.tw/wda-employer/home/faq/2c95efb39c3f10e4019c4000d5ab0213"),
    ("Fee Standards for Private Employment Service Institutions, Art. 6", "https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=N0090028"),
    ("Employment Service Act (amended 20 Jan 2025), Arts 5, 50, 52, 59, 73", "https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=N0090001"),
    ("Human Trafficking Prevention Act (amended 14 Jun 2023), Arts 2, 14, 15, 27", "https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0080177"),
    ("Ministry of Labor: notices on work rights of foreign workers (consultation centers)", "https://english.mol.gov.tw/21139/21162/21166/21638/"),
    ("Legal Aid Foundation", "https://www.laf.org.tw/"),
    ("IMR East Asia coding (Taiwan groups)", "https://theimr.org/east-asia/"),
]
SOURCES_TITLE = {"zh": "資料來源", "id": "Sumber", "en": "Sources"}

# ---------------------------------------------------------------- compare tool
COMPARE = {
    "title": {"zh": "台灣與其他目的地國比較", "id": "Bandingkan Taiwan dengan negara tujuan lain",
              "en": "Compare Taiwan with other destinations"},
    "lede": {
        "zh": "選一個國家或制度，和台灣並排比較。資料來自 IMR 的編碼，每一項都有說明與來源。",
        "id": "Pilih satu negara atau skema untuk dibandingkan berdampingan dengan Taiwan. Data berasal dari pengodean IMR; setiap aspek punya catatan dan sumber.",
        "en": "Pick a country or scheme to set side by side with Taiwan. The data comes from IMR's coding; every feature has a note and a source.",
    },
    "mode_dw": {"zh": "看護工與家事移工（34個目的地）", "id": "Perawat dan pekerja rumah tangga (34 negara tujuan)",
                "vi": "Khán hộ công và giúp việc gia đình (34 nước tiếp nhận)", "en": "Care and domestic workers (34 destinations)"},
    "care_note": {"zh": "台灣的家庭看護工（在雇主家照顧長者或病人的移工）歸在這一組，和其他國家的家事與照顧移工比較。",
                  "id": "Perawat rumah tangga di Taiwan (pekerja migran yang merawat orang tua atau orang sakit di rumah majikan) masuk kelompok ini, dibandingkan dengan pekerja rumah tangga dan perawat di negara lain.",
                  "vi": "Khán hộ công gia đình ở Đài Loan (lao động di cư chăm sóc người già hoặc người bệnh tại nhà chủ) thuộc nhóm này, được so sánh với lao động giúp việc và chăm sóc ở các nước khác.",
                  "en": "Taiwan's home caregivers (migrant workers who look after older or sick people in the employer's home) are in this group, compared with domestic and care workers in other countries."},
    "mode_sec": {"zh": "漁工與產業移工制度（亞洲）", "id": "Nelayan dan skema pekerja lain (Asia)", "en": "Fishers and other worker schemes (Asia)"},
    "taiwan": {"zh": "台灣", "id": "Taiwan", "en": "Taiwan"},
    "pick_tw": {"zh": "台灣的哪一類", "id": "Kelompok di Taiwan", "en": "Taiwan group"},
    "pick_other": {"zh": "比較對象", "id": "Bandingkan dengan", "en": "Compare with"},
    "feature": {"zh": "項目", "id": "Aspek", "en": "Feature"},
    "v2": {"zh": "符合基準", "id": "Sesuai acuan", "en": "Meets benchmark"},
    "v1": {"zh": "部分", "id": "Sebagian", "en": "Partly"},
    "v0": {"zh": "未達基準", "id": "Belum sesuai", "en": "Below benchmark"},
    "vn": {"zh": "未判定", "id": "Belum ditentukan", "en": "Not determined"},
    "summary": {"zh": "符合基準的項目數", "id": "Jumlah aspek yang sesuai acuan", "en": "Features meeting the benchmark"},
    "details": {"zh": "說明與來源", "id": "Catatan dan sumber", "en": "Note and source"},
    "en_note": {"zh": "說明與來源目前只有英文。", "id": "Catatan dan sumber saat ini hanya dalam bahasa Inggris.", "en": ""},
    "method": {
        "zh": "每一項以國際標準為基準，分為三級：符合基準、部分、未達基準。這是對法律條文的描述，不代表實際執行情況，也不是排名。編碼日期與查核狀態見各項說明。",
        "id": "Setiap aspek dinilai terhadap standar internasional dalam tiga tingkat: sesuai acuan, sebagian, belum sesuai. Ini gambaran isi aturan, bukan pelaksanaannya di lapangan, dan bukan pemeringkatan. Tanggal pengodean dan status pemeriksaan ada di catatan tiap aspek.",
        "en": "Each feature is scored against an international benchmark on three levels: meets the benchmark, partly, below. This describes the written rules, not how they work in practice, and it is not a ranking. Coding dates and check status are in each note.",
    },
    "nojs": {"zh": "這個比較工具需要 JavaScript。", "id": "Alat pembanding ini memerlukan JavaScript.", "en": "This comparison tool needs JavaScript."},
}
FEATURE_NAME = {
    # domestic workers scheme
    "cov": {"zh": "勞動法適用", "id": "Cakupan hukum ketenagakerjaan", "en": "Coverage by labor law"},
    "con": {"zh": "看得懂的書面契約", "id": "Kontrak tertulis dalam bahasa yang dipahami", "en": "Written contract in a language understood"},
    "wage": {"zh": "最低工資", "id": "Upah minimum", "en": "Minimum wage"},
    "pay": {"zh": "薪資給付保障", "id": "Perlindungan pembayaran gaji", "en": "Wage payment protection"},
    "hrs": {"zh": "工時", "id": "Jam kerja", "en": "Hours of work"},
    "rest": {"zh": "每週休息", "id": "Istirahat mingguan", "en": "Weekly rest"},
    "leave": {"zh": "特別休假", "id": "Cuti tahunan berbayar", "en": "Paid annual leave"},
    "doc": {"zh": "自己保管證件", "id": "Menyimpan dokumen sendiri", "en": "Keeping own documents"},
    "live": {"zh": "住宿與隱私", "id": "Tempat tinggal dan privasi", "en": "Living arrangements and privacy"},
    "mob": {"zh": "轉換雇主", "id": "Pindah majikan", "en": "Changing employer"},
    "fee": {"zh": "招募費用", "id": "Biaya perekrutan", "en": "Recruitment fees"},
    "agen": {"zh": "仲介許可與責任", "id": "Izin dan tanggung jawab agensi", "en": "Agency licensing and liability"},
    "insp": {"zh": "勞動檢查", "id": "Pengawasan ketenagakerjaan", "en": "Labor inspection"},
    "disp": {"zh": "爭議處理", "id": "Penyelesaian sengketa", "en": "Dispute resolution"},
    "soc": {"zh": "社會保險與產假", "id": "Jaminan sosial dan cuti melahirkan", "en": "Social security and maternity"},
    "viol": {"zh": "防止虐待、騷擾與暴力", "id": "Perlindungan dari kekerasan dan pelecehan", "en": "Protection from abuse, harassment and violence"},
    "org": {"zh": "結社自由", "id": "Kebebasan berserikat", "en": "Freedom of association"},
    # sector scheme
    "lab": {"zh": "勞動法適用", "id": "Cakupan undang-undang ketenagakerjaan", "en": "Coverage by labor statute"},
    "hours": {"zh": "工時與休息", "id": "Jam kerja dan istirahat", "en": "Working time and rest"},
    "union": {"zh": "結社自由", "id": "Kebebasan berserikat", "en": "Freedom of association"},
    "fees": {"zh": "招募費用", "id": "Biaya perekrutan", "en": "Recruitment fees"},
    "ins": {"zh": "社會保險", "id": "Jaminan sosial", "en": "Social insurance"},
    "comp": {"zh": "申訴管道", "id": "Saluran pengaduan", "en": "Complaint channel"},
    "res": {"zh": "長期居留途徑", "id": "Jalan menuju izin tinggal jangka panjang", "en": "Route to long-term residence"},
    "fam": {"zh": "家人可隨行", "id": "Keluarga boleh ikut", "en": "Family may accompany"},
}

# ---------------------------------------------------------------- NGOs page
NGOS = {
    "title": {"zh": "給民間團體與社工", "id": "Untuk organisasi masyarakat dan pendamping", "en": "For NGOs and caseworkers"},
    "lede": {
        "zh": "本站給所有協助移工的團體免費使用，不必註冊，也不必事先問我們。",
        "id": "Situs ini bebas dipakai oleh semua organisasi yang membantu pekerja migran, tanpa mendaftar dan tanpa perlu bertanya dulu kepada kami.",
        "en": "Any group that helps migrant workers may use this site for free, with no sign-up and no need to ask us first.",
    },
    "sections": [
        {"h": {"zh": "免費使用與改作", "id": "Bebas dipakai dan diadaptasi", "en": "Free to use and adapt"},
         "p": {"zh": "本站文字與資料採用 <a href=\"https://creativecommons.org/licenses/by/4.0/deed.zh-hant\">創用CC 姓名標示 4.0</a> 授權。你可以複製、翻譯、印成傳單或放進自己的網站和教材，只要註明：「資料來源：Institute for Migrant Rights（theimr.org），CC BY 4.0」，並說明你改了什麼。IMR 的名稱和標誌不在授權範圍內。",
               "id": "Teks dan data situs ini berlisensi <a href=\"https://creativecommons.org/licenses/by/4.0/deed.id\">Creative Commons Atribusi 4.0</a>. Anda boleh menyalin, menerjemahkan, mencetaknya sebagai selebaran, atau memasukkannya ke situs dan materi pelatihan anda, asalkan mencantumkan: \"Sumber: Institute for Migrant Rights (theimr.org), CC BY 4.0\" dan menyebutkan perubahan yang anda buat. Nama dan logo IMR tidak termasuk dalam lisensi ini.",
               "en": "The text and data on this site are licensed under <a href=\"https://creativecommons.org/licenses/by/4.0/\">Creative Commons Attribution 4.0</a>. You may copy, translate, print as flyers, or put into your own website and training materials, as long as you credit \"Source: Institute for Migrant Rights (theimr.org), CC BY 4.0\" and say what you changed. IMR's name and logo are not covered."}},
        {"h": {"zh": "可列印的主題單張", "id": "Lembar topik siap cetak", "en": "Print-ready topic sheets"},
         "p": {"zh": "每個「你的權利」主題頁按「列印」，就會印成一張 A4，不含選單，附最後查核日期和求助電話。可以印中文、印尼文、英文三種版本，讓移工看得懂的那一面朝上。",
               "id": "Di setiap halaman topik \"Hak anda\", tekan \"Cetak\" untuk mendapat satu lembar A4 tanpa menu, lengkap dengan tanggal pemeriksaan terakhir dan nomor bantuan. Cetak dalam bahasa Mandarin, Indonesia, atau Inggris, sesuai bahasa yang dipahami pekerja.",
               "en": "On each \"Your rights\" topic page, press \"Print\" for a single A4 sheet without menus, with the last-checked date and the help numbers. Print it in Chinese, Indonesian or English, whichever the worker reads."}},
        {"h": {"zh": "分享給移工", "id": "Membagikan ke pekerja", "en": "Sharing with workers"},
         "p": {"zh": "每頁都有 WhatsApp 和 LINE 分享按鈕。網頁很輕，便宜的手機和不穩的網路也能開。每頁的網址固定，可以放進你的群組公告或 QR code。",
               "id": "Setiap halaman punya tombol bagikan lewat WhatsApp dan LINE. Halamannya ringan, jadi bisa dibuka di ponsel murah dan jaringan lemah. Alamat setiap halaman tetap, sehingga bisa dimasukkan ke pengumuman grup atau kode QR anda.",
               "en": "Every page has WhatsApp and LINE share buttons. Pages are light enough for cheap phones and weak connections. Each page keeps a fixed address you can put in group notices or a QR code."}},
        {"h": {"zh": "個案工作怎麼用", "id": "Cara memakainya dalam pendampingan kasus", "en": "Using it in casework"},
         "list": {"zh": ["有危險先看「緊急求助」。", "用「你的權利」或「依工作類別」，和移工一起確認他的情況適用哪些規則。", "需要援引判決時，用「台灣判決」找類似案件，並點到司法院判決全文。", "注意每頁的最後查核日期；規則可能改變，重要決定前請問縣市勞工局或律師。"],
                  "id": ["Jika ada bahaya, buka \"Bantuan segera\" lebih dulu.", "Gunakan \"Hak anda\" atau \"Menurut jenis pekerjaan\" bersama pekerja untuk memastikan aturan mana yang berlaku baginya.", "Jika perlu mengutip putusan, cari perkara serupa di \"Putusan pengadilan Taiwan\" dan buka teks lengkapnya di Judicial Yuan.", "Perhatikan tanggal pemeriksaan terakhir di setiap halaman. Aturan bisa berubah; sebelum keputusan penting, tanyakan dinas tenaga kerja setempat atau pengacara."],
                  "en": ["If someone is in danger, start with \"Get help now\".", "Use \"Your rights\" or \"By type of work\" with the worker to see which rules apply to them.", "To cite a ruling, find similar cases under \"Taiwan court decisions\" and open the full judgment at the Judicial Yuan.", "Check each page's last-checked date. Rules change; before an important decision, ask the local labor bureau or a lawyer."]}},
        {"h": {"zh": "一起改進", "id": "Bantu memperbaiki", "en": "Help improve it"},
         "p": {"zh": "發現錯誤、想被列在「緊急求助」頁，或能協助越南語、菲律賓語、泰語翻譯，請來信 <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>。我們會在你書面同意後才列出你的團體。",
               "id": "Jika menemukan kesalahan, ingin dicantumkan di halaman \"Bantuan segera\", atau bisa membantu terjemahan bahasa Vietnam, Tagalog, atau Thai, kirim email ke <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>. Kami hanya mencantumkan organisasi anda setelah ada persetujuan tertulis.",
               "en": "If you spot a mistake, want to be listed on \"Get help now\", or can help with Vietnamese, Tagalog or Thai, email <a href=\"mailto:secretariat@theimr.org\">secretariat@theimr.org</a>. We list a group only with its written consent."}},
    ],
    "links_h": {"zh": "常用頁面", "id": "Halaman yang sering dipakai", "en": "Pages you will use most"},
}
UI["ngos"] = {"zh": "給民間團體", "id": "Untuk organisasi", "en": "For NGOs"}
UI["compare"] = {"zh": "國家比較", "id": "Bandingkan negara", "en": "Compare countries"}
UI["credit"] = {"zh": "可自由使用：Institute for Migrant Rights（theimr.org），CC BY 4.0", "id": "Bebas dipakai: Institute for Migrant Rights (theimr.org), CC BY 4.0", "en": "Free to reuse: Institute for Migrant Rights (theimr.org), CC BY 4.0"}

# ---------------------------------------------------------------- questions box (home page)
ASK = {
    "title": {"zh": "問一個問題", "id": "Ajukan pertanyaan", "en": "Ask a question"},
    "placeholder": {"zh": "例如：學生可以打工嗎？", "id": "Misalnya: bolehkah mahasiswa bekerja?", "en": "For example: can students work?"},
    "none": {"zh": "找不到答案。請看「緊急求助」或「你的權利」。", "id": "Jawaban tidak ditemukan. Lihat \"Bantuan segera\" atau \"Hak anda\".", "en": "No answer found. See \"Get help now\" or \"Your rights\"."},
    "popular": {"zh": "常見問題", "id": "Pertanyaan umum", "en": "Common questions"},
}
# Each: keywords (any language, lower case), q and a per language, link = page under the language root.
QA = [
    {"k": "student 學生 僑外生 留學生 打工 part-time mahasiswa pelajar kuliah sekolah kerja paruh waktu 20",
     "q": {"zh": "外國學生可以在台灣打工嗎？", "id": "Bolehkah mahasiswa asing bekerja di Taiwan?", "en": "Can foreign students work in Taiwan?"},
     "a": {"zh": "可以，但要先向勞動部申請工作許可。依《就業服務法》第50條，在大專校院就讀的外國留學生，以及在高中以上學校就讀的僑生和華裔學生，可以工作，但除寒暑假外，每週最多20小時。超時工作或沒有許可就工作，可能被罰，也可能影響居留。",
           "id": "Boleh, tetapi harus lebih dulu mendapat izin kerja dari Kementerian Tenaga Kerja. Menurut Employment Service Act Pasal 50, mahasiswa asing di perguruan tinggi, serta pelajar keturunan Tionghoa perantauan di sekolah menengah atas ke atas, boleh bekerja paling lama 20 jam seminggu, kecuali saat libur musim dingin dan musim panas. Bekerja lebih lama atau tanpa izin bisa dikenai sanksi dan dapat memengaruhi izin tinggal.",
           "en": "Yes, but you need a work permit from the Ministry of Labor first. Under Employment Service Act Art. 50, foreign students at universities and colleges, and overseas Chinese students at senior high school or above, may work up to 20 hours a week, except during the winter and summer breaks. Working longer or without a permit can lead to penalties and can affect your residence."},
     "link": "rights/wages/"},
    {"k": "產學 產學合作 專班 新南向 industry academia work-study program magang kuliah sambil kerja program kerja-belajar",
     "q": {"zh": "我在「產學合作專班」，學校安排的工作有保障嗎？", "id": "Saya ikut program kuliah-kerja (產學合作專班). Apakah pekerjaan yang diatur kampus dilindungi?",
           "en": "I am in a study-and-work program (產學合作專班). Is the work my school arranges protected?"},
     "a": {"zh": "這類專班由教育部管理。在工廠的有薪工作，通常仍需要工作許可，並受每週20小時上限（寒暑假除外）；實習的規則依教育部規定，細節仍在查核中。保留課表、契約和薪資單；學校或工廠要你超時工作、扣證件或收錢，可以向學校、教育部或縣市勞工局反映，情節嚴重時可能是人口販運。",
           "id": "Program seperti ini diawasi Kementerian Pendidikan. Kerja berbayar di pabrik biasanya tetap memerlukan izin kerja dan batas 20 jam seminggu (kecuali saat libur). Aturan magang mengikuti ketentuan Kementerian Pendidikan dan rinciannya masih kami periksa. Simpan jadwal kuliah, kontrak, dan slip gaji. Jika kampus atau pabrik menyuruh anda bekerja melebihi batas, menahan dokumen, atau menarik uang, laporkan ke kampus, Kementerian Pendidikan, atau dinas tenaga kerja setempat. Kasus berat bisa merupakan perdagangan orang.",
           "en": "These programs are overseen by the Ministry of Education. Paid work in a factory usually still needs a work permit and is subject to the 20-hour weekly limit outside the breaks; internship rules follow the Ministry of Education's regulations, which we are still checking. Keep your timetable, contract and payslips. If the school or factory makes you work over the limit, holds your documents or takes money from you, report it to the school, the Ministry of Education or the local labor bureau; serious cases can be trafficking."},
     "link": "rights/abuse-trafficking/"},
    {"k": "minimum wage 最低工資 薪水 薪資 gaji upah minimum 30900 29500 205",
     "q": {"zh": "最低工資是多少？", "id": "Berapa upah minimum?", "en": "What is the minimum wage?"},
     "a": {"zh": "2026年每月29,500元、每小時196元；2027年1月1日起每月30,900元、每小時205元。適用受《勞基法》保障的工作，不包括家庭看護工與幫傭。",
           "id": "NT$29.500 sebulan (NT$196 per jam) pada 2026; NT$30.900 sebulan (NT$205 per jam) mulai 1 Januari 2027. Berlaku untuk pekerjaan yang dilindungi Labor Standards Act, tidak termasuk perawat rumah tangga dan PRT.",
           "en": "NT$29,500 a month (NT$196 an hour) in 2026; NT$30,900 a month (NT$205 an hour) from 1 January 2027. It applies to work covered by the Labor Standards Act, not to home caregivers and domestic helpers."},
     "link": "rights/wages/"},
    {"k": "caregiver 看護 幫傭 家事 domestic helper perawat prt pembantu rumah tangga 20000",
     "q": {"zh": "家庭看護工的薪水是多少？", "id": "Berapa gaji perawat rumah tangga?", "en": "How much should a home caregiver be paid?"},
     "a": {"zh": "勞動部建議月薪20,000元（2022年8月10日起新聘、續聘及轉聘）。這是政策，不是法律；家事移工不適用《勞基法》。",
           "id": "Gaji yang disarankan Kementerian Tenaga Kerja adalah NT$20.000 sebulan (untuk yang direkrut, diperpanjang, atau pindah majikan sejak 10 Agustus 2022). Ini kebijakan, bukan undang-undang; pekerja rumah tangga tidak dilindungi Labor Standards Act.",
           "en": "The Ministry of Labor's recommended pay is NT$20,000 a month (new hires, renewals and transfers since 10 August 2022). It is a policy, not a statute; household workers are outside the Labor Standards Act."},
     "link": "work/caregivers/"},
    {"k": "change employer 轉換 換雇主 pindah majikan ganti majikan transfer",
     "q": {"zh": "我可以換雇主嗎？", "id": "Bisakah saya pindah majikan?", "en": "Can I change employer?"},
     "a": {"zh": "只有在法律列出的情況（雇主或被看護者死亡或移民、關廠、不付薪資而終止契約等）經勞動部核准，或你、原雇主、新雇主三方同意時才可以。先找縣市勞工局或民間團體，不要自己離開。",
           "id": "Hanya dalam keadaan yang disebut undang-undang (majikan atau orang yang dirawat meninggal atau pindah ke luar negeri, usaha tutup, gaji tidak dibayar sehingga kontrak diakhiri, dan lainnya) dengan persetujuan Kementerian Tenaga Kerja, atau jika anda, majikan lama, dan majikan baru setuju. Tanyakan dulu ke dinas tenaga kerja setempat atau LSM, jangan pergi sendiri.",
           "en": "Only on the grounds the law lists (the employer or person cared for dies or emigrates, closure, unpaid wages ending the contract and others) with Ministry of Labor approval, or when you, your employer and a new employer all agree. Ask the local labor bureau or an NGO first; do not just leave."},
     "link": "rights/change-employer/"},
    {"k": "broker fee 仲介 服務費 agency biaya agensi pt calo 1800",
     "q": {"zh": "仲介每個月可以收多少？", "id": "Berapa biaya agensi per bulan?", "en": "How much may a broker charge each month?"},
     "a": {"zh": "第一年每月最多1,800元，第二年1,700元，第三年起1,500元，不得預先收取。",
           "id": "Paling banyak NT$1.800 sebulan pada tahun pertama, NT$1.700 pada tahun kedua, dan NT$1.500 mulai tahun ketiga. Tidak boleh ditarik di muka.",
           "en": "At most NT$1,800 a month in the first year, NT$1,700 in the second and NT$1,500 from the third, never in advance."},
     "link": "rights/fees/"},
    {"k": "passport 護照 居留證 arc paspor dokumen ditahan documents kept",
     "q": {"zh": "雇主拿走我的護照怎麼辦？", "id": "Majikan memegang paspor saya. Apa yang harus saya lakukan?", "en": "My employer took my passport. What can I do?"},
     "a": {"zh": "雇主不得違反你的意思留置證件（《就業服務法》第5條），扣留重要文件也是人口販運的手段。找縣市勞工局或民間團體。",
           "id": "Majikan tidak boleh menahan dokumen anda tanpa persetujuan anda (Employment Service Act Pasal 5), dan menahan dokumen penting juga merupakan cara perdagangan orang. Datangi dinas tenaga kerja setempat atau LSM.",
           "en": "Your employer may not keep your documents against your will (Employment Service Act Art. 5), and holding important documents is a means of trafficking. Go to the local labor bureau or an NGO."},
     "link": "rights/abuse-trafficking/"},
    {"k": "run away 逃跑 失聯 曠職 kabur lari meninggalkan majikan absconded 3 days",
     "q": {"zh": "我離開雇主會怎樣？", "id": "Apa yang terjadi jika saya meninggalkan majikan?", "en": "What happens if I leave my employer?"},
     "a": {"zh": "連續曠職3日失去聯繫，聘僱許可會被廢止（《就業服務法》第73條），可能被收容和遣返。先找縣市勞工局或民間團體；被虐待可能是合法轉換雇主的理由。",
           "id": "Jika tidak masuk kerja 3 hari berturut-turut dan hilang kontak, izin kerja dicabut (Employment Service Act Pasal 73), dan anda bisa ditahan serta dideportasi. Tanyakan dulu ke dinas tenaga kerja setempat atau LSM; perlakuan buruk bisa menjadi alasan sah untuk pindah majikan.",
           "en": "If you miss work for 3 days in a row and lose contact, your permit is revoked (Employment Service Act Art. 73) and you may be detained and deported. Ask the local labor bureau or an NGO first; abuse can be a lawful ground for changing employer."},
     "link": "rights/leaving-arrest/"},
    {"k": "trafficking 人口販運 強迫勞動 forced labor perdagangan orang kerja paksa debt 債務 utang",
     "q": {"zh": "這是人口販運嗎？", "id": "Apakah ini perdagangan orang?", "en": "Is this trafficking?"},
     "a": {"zh": "被拘禁、監控、證件被扣、被不合理債務綁住、工作與報酬顯不相當，都可能是人口販運。被害人可得到安置、通譯、法律協助，以及一年居留和工作許可。危險時打 110。",
           "id": "Dikurung, diawasi, dokumen ditahan, diikat utang tidak wajar, atau upah jauh tidak sebanding dengan pekerjaan bisa merupakan perdagangan orang. Korban bisa mendapat tempat tinggal aman, penerjemah, bantuan hukum, serta izin tinggal dan izin kerja satu tahun. Dalam bahaya, telepon 110.",
           "en": "Confinement, being watched, documents held, unreasonable debt, or pay far below the work can all be trafficking. Victims can get shelter, an interpreter, legal assistance, and a one-year residence and work permit. In danger, call 110."},
     "link": "rights/abuse-trafficking/"},
    {"k": "injury 受傷 職災 生病 sakit cedera kecelakaan kerja insurance 保險 健保 asuransi",
     "q": {"zh": "工作受傷怎麼辦？", "id": "Saya cedera saat bekerja. Apa yang harus saya lakukan?", "en": "I was hurt at work. What now?"},
     "a": {"zh": "先就醫並保留診斷書和收據。持工作許可的移工有全民健保；雇主對職業災害有補償責任。找縣市勞工局或法扶 412-8518。",
           "id": "Berobat dulu dan simpan surat diagnosis serta kuitansi. Pekerja dengan izin kerja ikut Asuransi Kesehatan Nasional; majikan wajib memberi kompensasi kecelakaan kerja. Datangi dinas tenaga kerja setempat atau telepon Legal Aid Foundation 412-8518.",
           "en": "Get treatment and keep the medical certificate and receipts. Workers with a permit have National Health Insurance; employers must compensate work injuries. Go to the local labor bureau or call Legal Aid on 412-8518."},
     "link": "rights/injury/"},
    {"k": "how long 多久 12 年 14 年 berapa lama tahun maksimal years stay 中階 intermediate",
     "q": {"zh": "我最多可以在台灣工作幾年？", "id": "Berapa lama paling lama saya boleh bekerja di Taiwan?", "en": "How many years can I work in Taiwan?"},
     "a": {"zh": "累計最多12年，符合資格的家庭看護工最多14年（《就業服務法》第52條）。連續工作滿6年，可由雇主申請留任為中階技術人力。",
           "id": "Total paling lama 12 tahun, atau 14 tahun bagi perawat rumah tangga yang memenuhi syarat (Employment Service Act Pasal 52). Setelah 6 tahun berturut-turut, majikan dapat mengajukan anda sebagai tenaga kerja terampil menengah.",
           "en": "Up to 12 years in total, or 14 for qualifying home caregivers (Employment Service Act Art. 52). After 6 years' continuous work, your employer may apply to keep you as an intermediate skilled worker."},
     "link": "rights/change-employer/"},
    {"k": "day off 休假 放假 libur cuti rest 加班 lembur overtime hours 工時 jam kerja",
     "q": {"zh": "我有休假嗎？", "id": "Apakah saya berhak libur?", "en": "Do I get days off?"},
     "a": {"zh": "受《勞基法》保障者：每7天至少1天例假和1天休息日，加班要給加班費。家庭看護工與幫傭：每週休假依契約，休假日上班應另給工資。",
           "id": "Jika dilindungi Labor Standards Act: setiap 7 hari paling sedikit 1 hari libur wajib dan 1 hari istirahat, dan lembur dibayar. Perawat rumah tangga dan PRT: libur mingguan sesuai kontrak, dan kerja pada hari libur dibayar tambahan.",
           "en": "Under the Labor Standards Act: at least one regular day off and one rest day every 7 days, and overtime is paid. Home caregivers and domestic helpers: a weekly day off by contract, with extra pay for working on it."},
     "link": "rights/hours/"},
    {"k": "family 家人 keluarga anak suami istri bring 隨行 ikut",
     "q": {"zh": "家人可以來台灣跟我住嗎？", "id": "Bolehkah keluarga ikut tinggal di Taiwan?", "en": "Can my family come to live with me?"},
     "a": {"zh": "一般移工的家人不能因此取得居留。家人在本國想協助你，可以聯絡你國家的駐台辦事處。",
           "id": "Keluarga pekerja migran biasa tidak bisa mendapat izin tinggal karena itu. Keluarga di negara asal yang ingin membantu bisa menghubungi kantor perwakilan negara anda di Taipei.",
           "en": "Families of ordinary migrant workers cannot get residence on that basis. Family at home who want to help can contact your country's office in Taipei."},
     "link": "countries/"},
]

UI["caselaw"] = {"zh": "判決與法規", "id": "Putusan dan peraturan", "en": "Cases and laws"}
UI["traf_card"] = {"zh": "可能是人口販運嗎？看徵兆與被害人保護", "id": "Mungkinkah ini perdagangan orang? Lihat tanda-tandanya dan perlindungan korban", "en": "Could it be trafficking? Signs and protection for victims"}
UI["more_for"] = {"zh": "給其他使用者", "id": "Untuk pengguna lain", "en": "For other users"}
FILTERS = {
    "search": {"zh": "搜尋（案號、法院、關鍵字）", "id": "Cari (nomor perkara, pengadilan, kata kunci)", "en": "Search (case number, court, keyword)"},
    "topic": {"zh": "主題", "id": "Topik", "en": "Topic"},
    "level": {"zh": "審級", "id": "Tingkat", "en": "Court level"},
    "work": {"zh": "工作類別", "id": "Jenis pekerjaan", "en": "Type of work"},
    "from": {"zh": "年份起", "id": "Dari tahun", "en": "From year"},
    "all": {"zh": "全部", "id": "Semua", "en": "All"},
    "shown": {"zh": "顯示 {n} 件", "id": "Menampilkan {n} putusan", "en": "Showing {n} decisions"},
    "more": {"zh": "顯示更多", "id": "Tampilkan lagi", "en": "Show more"},
    "loading": {"zh": "載入中…", "id": "Memuat…", "en": "Loading…"},
    "works": {"caregiver": {"zh": "家庭看護與幫傭", "id": "Perawat rumah tangga dan PRT", "en": "Caregivers and domestic"},
              "fisher": {"zh": "漁工", "id": "Nelayan dan ABK", "en": "Fishers"},
              "factory": {"zh": "工廠與營造", "id": "Pabrik dan konstruksi", "en": "Factory and construction"},
              "student": {"zh": "學生", "id": "Pelajar dan mahasiswa", "en": "Students"}},
    "laws_search": {"zh": "搜尋法規名稱", "id": "Cari nama peraturan", "en": "Search law names"},
}
UI["cmp_fact"] = {"zh": "可比較的國家與制度", "id": "Negara dan skema yang bisa dibandingkan", "en": "Countries and schemes to compare"}


# ---------------------------------------------------------------- other destinations (box on each rights topic)
# Which coded features answer each topic: dw = domestic-workers scheme, sec = sector scheme (Asia).
OTHER_FEATS = {
    "wages": {"dw": ["wage", "pay"], "sec": ["wage"]},
    "hours": {"dw": ["hrs", "rest", "leave"], "sec": ["hours"]},
    "fees": {"dw": ["fee", "doc", "agen"], "sec": ["fees"]},
    "change-employer": {"dw": ["mob"], "sec": ["mob"]},
    "injury": {"dw": ["soc"], "sec": ["ins"]},
    "going-home": {"dw": [], "sec": ["res", "fam"]},
    "leaving-arrest": {"dw": ["disp"], "sec": ["comp"]},
    "abuse-trafficking": {"dw": ["viol", "doc"], "sec": ["comp"]},
}
OTHER_PEERS_DW = ["HK", "SG", "MY"]
OTHER_PEERS_SEC = ["KR-E9", "JP-SSW", "SG-WP", "MY-PLT"]
PEER_NAME = {
    "TW": {"zh": "台灣", "id": "Taiwan", "vi": "Đài Loan", "en": "Taiwan"},
    "HK": {"zh": "香港", "id": "Hong Kong", "vi": "Hồng Kông", "en": "Hong Kong"},
    "SG": {"zh": "新加坡", "id": "Singapura", "vi": "Singapore", "en": "Singapore"},
    "MY": {"zh": "馬來西亞", "id": "Malaysia", "vi": "Malaysia", "en": "Malaysia"},
    "KR": {"zh": "韓國", "id": "Korea Selatan", "vi": "Hàn Quốc", "en": "South Korea"},
    "JP": {"zh": "日本", "id": "Jepang", "vi": "Nhật Bản", "en": "Japan"},
}
OTHER = {
    "title": {"zh": "其他目的地國怎麼規定", "id": "Bagaimana negara tujuan lain mengaturnya",
              "vi": "Các nước tiếp nhận khác quy định thế nào", "en": "How other destination countries handle this"},
    "lede": {"zh": "同一個問題，依各國法律的規定。資料來自 IMR 的編碼，以國際標準為基準；這是對法律條文的描述，不是排名。",
             "id": "Masalah yang sama menurut hukum negara tujuan lain. Data dari pengkodean IMR, diukur dengan standar internasional; ini menggambarkan aturan tertulis, bukan peringkat.",
             "vi": "Cùng một vấn đề, theo luật của các nước tiếp nhận khác. Dữ liệu lấy từ việc mã hóa của IMR, đối chiếu với chuẩn quốc tế; đây là mô tả quy định trên giấy, không phải bảng xếp hạng.",
             "en": "The same issue under other destination countries' law. Data from IMR's coding, measured against international benchmarks; it describes the written rules and is not a ranking."},
    "dw": {"zh": "家庭看護工與家庭幫傭", "id": "Perawat dan pekerja rumah tangga", "vi": "Khán hộ công và giúp việc gia đình", "en": "Home caregivers and domestic helpers"},
    "sec": {"zh": "工廠與漁業移工（台灣：產業及沿近海漁工）", "id": "Pekerja pabrik dan perikanan (Taiwan: industri dan kapal pesisir)",
            "vi": "Lao động nhà máy và ngư nghiệp (Đài Loan: công nghiệp và tàu cá gần bờ)", "en": "Factory and fishing workers (Taiwan: industry and coastal fishing)"},
    "others": {"zh": "其他 {n} 個目的地國", "id": "{n} negara tujuan lain", "vi": "{n} nước tiếp nhận khác", "en": "{n} other destinations"},
    "link": {"zh": "逐項比較台灣與其他國家", "id": "Bandingkan Taiwan dengan negara lain, butir demi butir",
             "vi": "So sánh từng tiêu chí giữa Đài Loan và các nước khác", "en": "Compare Taiwan with other countries, feature by feature"},
}

# NGO print sheet now in four languages
NGOS["sections"][1]["p"] = {
    "zh": "每個「你的權利」主題頁按「列印」，就會印成一張 A4，不含選單，附最後查核日期和求助電話。可以印中文、印尼文、越南文、英文四種版本，選移工看得懂的語言。",
    "id": "Di setiap halaman topik \"Hak anda\", tekan \"Cetak\" untuk satu lembar A4 tanpa menu, dengan tanggal pemeriksaan terakhir dan nomor bantuan. Cetak dalam bahasa Mandarin, Indonesia, Vietnam atau Inggris, sesuai bahasa yang dibaca pekerja.",
    "en": "On each \"Your rights\" topic page, press \"Print\" for a single A4 sheet without menus, with the last-checked date and the help numbers. Print it in Chinese, Indonesian, Vietnamese or English, whichever the worker reads.",
}


def merge_vi():
    """Add the Vietnamese from content_vi.py as "vi" next to every zh/id/en entry."""
    from content_vi import VI, VI_K
    g = globals()
    missing = []

    def walk(o, path):
        if isinstance(o, dict):
            if "en" in o and "id" in o and "zh" in o:
                key = ".".join(path)
                if "vi" in o:
                    return
                if key in VI:
                    o["vi"] = VI[key]
                else:
                    missing.append(key)
                    o["vi"] = o["en"]
                return
            for k, v in o.items():
                walk(v, path + [str(k)])
        elif isinstance(o, (list, tuple)):
            for i, v in enumerate(o):
                walk(v, path + [str(i)])

    for name in [n for n in g if n.isupper() and n not in ("LANGS", "LANG_NAME", "HTML_LANG", "CHECKED")]:
        walk(g[name], [name])
    for q, k in zip(QA, VI_K):
        q["k"] += " " + k
    return missing


VI_MISSING = merge_vi()
