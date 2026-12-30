"""Where each flyer sends its reader next (oto, 29 Dec 2026: a flyer should keep giving links to other
pages, not be a dead end). Four pages per sector, shown as a "Keep exploring" row on page 2 of the PDF
and as cards on the read-online page. The last one is always /updates/, so even an old printout leads
to what is new.

Each entry: (title EN, title ID, one line EN, one line ID, path). Paths are site paths; the Indonesian
flyer links them with ?lang=id so the page opens in Indonesian.

Links in the PDF are absolute (https://theimr.org/...) and carry ?ref=flyer-<sector>-<lang>, which
GoatCounter records as the referrer, so we can see which flyers send people where."""

UPDATES = ("What's new this month", "Yang baru bulan ini",
           "New decisions, laws and pages, every month.", "Putusan, peraturan, dan halaman baru, setiap bulan.",
           "/updates/")

NEXT = {
    "students": [
        ("Volunteer or intern", "Relawan atau magang",
         "Roles, tasks and how to sign up.", "Peran, tugas, dan cara mendaftar.", "/support/volunteer/"),
        ("Free open courses", "Kuliah terbuka gratis",
         "Background courses on law beyond the West.", "Mata kuliah dasar tentang hukum di luar Barat.", "/courses/"),
        ("Court decisions", "Putusan pengadilan",
         "Search 12,000+ rulings for a paper or a moot.", "Cari 12.000+ putusan untuk makalah atau peradilan semu.", "/court-decisions/"),
        UPDATES,
    ],
    "universities": [
        ("Open courses", "Kuliah terbuka",
         "Course material to adapt for your faculty.", "Bahan kuliah untuk disesuaikan dengan fakultas anda.", "/courses/"),
        ("Partner with us", "Menjadi mitra",
         "Clinical placements, research and data.", "Penempatan klinis, riset, dan data.", "/partners/"),
        ("Research", "Riset",
         "Papers and studies built on the databases.", "Makalah dan kajian berbasis basis data.", "/research/"),
        UPDATES,
    ],
    "governments": [
        ("Compare countries", "Bandingkan negara",
         "Two or more countries' rules side by side.", "Aturan dua negara atau lebih secara berdampingan.", "/compare/"),
        ("International standards", "Standar internasional",
         "ILO, ICRMW and GCM, linked to national law.", "ILO, ICRMW, dan GCM, tertaut ke hukum nasional.", "/international-standards/"),
        ("Country sheets", "Lembar negara",
         "One page per country, to print or share.", "Satu halaman per negara, untuk dicetak atau dibagikan.", "/country-sheets/"),
        UPDATES,
    ],
    "international-organisations": [
        ("International standards", "Standar internasional",
         "How the norms appear in national law.", "Bagaimana norma tercermin dalam hukum nasional.", "/international-standards/"),
        ("Coverage", "Cakupan",
         "What the data covers, country by country.", "Apa yang dicakup data, per negara.", "/coverage/"),
        ("Compare countries", "Bandingkan negara",
         "Rules side by side, with official sources.", "Aturan berdampingan, dengan sumber resmi.", "/compare/"),
        UPDATES,
    ],
    "ngos": [
        ("Free legal assistance", "Bantuan hukum gratis",
         "Groups in 37 countries to refer workers to.", "Lembaga di 37 negara untuk rujukan pekerja.", "/legal-help/"),
        ("Field staff handbook", "Buku saku pendamping",
         "What to ask, what to note, where to refer.", "Apa yang ditanyakan, dicatat, dan ke mana merujuk.", "/field-guide/"),
        ("Rights checklist", "Daftar periksa hak",
         "Short questions to check a worker's situation.", "Pertanyaan singkat untuk memeriksa keadaan pekerja.", "/rights-checklist/"),
        UPDATES,
    ],
    "workers-and-families": [
        ("Common problems", "Masalah yang sering terjadi",
         "Unpaid wages, a held passport, and more.", "Upah tidak dibayar, paspor ditahan, dan lainnya.", "/legal-clinic/problems/"),
        ("Free legal assistance", "Bantuan hukum gratis",
         "Who can help, and how to reach them.", "Siapa yang dapat membantu dan cara menghubunginya.", "/legal-help/"),
        ("Country sheets", "Lembar negara",
         "The rules of one country on one page.", "Aturan satu negara dalam satu halaman.", "/country-sheets/"),
        UPDATES,
    ],
}

HEAD = {"en": "Keep exploring on theimr.org", "id": "Jelajahi lebih lanjut di theimr.org"}
