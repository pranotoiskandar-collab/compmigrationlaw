"""Write data/courses/understanding-law-beyond-the-west/weeks.json: the sixteen-week plan of the five
Understanding Law beyond the West courses (two weeks for each of the seven sessions, then two weeks for the
students' own papers), from weeks_first_clr.py and weeks_cjs_lit_lrt.py.

The learning outcomes are the ones printed in each course's two-page brochure (data/.../files/*-brochure-*.pdf).

Usage from the repository root: python3 build/course-pages/make_weeks.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from weeks_first_clr import FIRST, CLR  # noqa: E402
from weeks_cjs_lit_lrt import CJS, LIT, LRT  # noqa: E402

OUTCOMES = {
    "first": [
        ("Explain how the Western idea of law came to be adopted across the world, and why the label of a legal family hides as much as it shows.", "Menjelaskan bagaimana gagasan Barat tentang hukum diterima di seluruh dunia, dan mengapa label keluarga hukum menutupi sama banyaknya dengan yang ditunjukkannya."),
        ("Describe legal traditions in which law is not set apart from the rest of life, such as the chthonic tradition, Islamic law and Javanese traditional law.", "Menggambarkan tradisi hukum yang tidak memisahkan hukum dari bagian kehidupan lainnya, seperti tradisi chthonic, hukum Islam, dan hukum adat Jawa."),
        ("Weigh the arguments for and against the possibility of understanding a foreign law, and use the idea of the legal transplant with care.", "Menimbang argumen yang mendukung dan menolak kemungkinan memahami hukum asing, serta memakai gagasan pencangkokan hukum (legal transplant) dengan cermat."),
        ("Compare what the humanities and the social sciences can each add to the understanding of law, and place Indonesian legal scholarship within that wider effort.", "Membandingkan sumbangan ilmu humaniora dan ilmu-ilmu sosial bagi pemahaman tentang hukum, dan menempatkan ilmu hukum Indonesia dalam upaya yang lebih luas itu."),
    ],
    "clr": [
        ("Show how a legal problem in their own society is reasoned about by ordinary people as well as by lawyers and judges.", "Menunjukkan bagaimana sebuah persoalan hukum dalam masyarakatnya sendiri dinalar oleh orang biasa, di samping oleh ahli hukum dan hakim."),
        ("Tell a legal system, a legal tradition and a legal culture apart, and choose a method that reveals how reasoning is embedded.", "Membedakan sistem hukum, tradisi hukum, dan budaya hukum, lalu memilih metode yang dapat mengungkap keterlekatan penalaran."),
        ("Compare traditions of legal reasoning, such as those of the qadi, the kgotla and the code-based judge, on their own terms.", "Membandingkan tradisi penalaran hukum, seperti penalaran qadi, kgotla, dan hakim yang bernalar melalui kitab undang-undang, menurut ukurannya masing-masing."),
        ("Test an AI tool’s answer to a legal question, verify every rule and citation, and say whose reasoning the machine has learned.", "Menguji jawaban sebuah perangkat AI atas sebuah pertanyaan hukum, memeriksa setiap aturan dan rujukannya, dan menyebut penalaran siapa yang telah dipelajari mesin itu."),
    ],
    "cjs": [
        ("Explain the debate on whether legal categories can be carried from one society to another, and take a reasoned side in it.", "Menjelaskan perdebatan tentang apakah kategori hukum dapat dibawa dari satu masyarakat ke masyarakat lain, dan mengambil sikap yang beralasan di dalamnya."),
        ("Look for law beyond the state, in custom, chiefship, religion and everyday life, and say what the prevailing theory misses there.", "Mencari hukum di luar negara, dalam adat, kepemimpinan adat, agama, dan kehidupan sehari-hari, lalu menyebut apa yang luput dari teori yang berlaku."),
        ("Test a claim about history or custom, such as Maine’s move from status to contract, against an institution in their own tradition.", "Menguji sebuah klaim tentang sejarah atau adat, seperti peralihan dari status ke kontrak menurut Maine, terhadap sebuah lembaga dalam tradisinya sendiri."),
        ("Write about a concept of law in a Southern setting as a contribution to general jurisprudence, not only as a case study.", "Menulis tentang sebuah konsep hukum dalam konteks negara berkembang sebagai sumbangan bagi filsafat hukum umum, bukan sekadar studi kasus."),
    ],
    "lit": [
        ("Explain how the common law, the civil law and international law each came to tell a story about their own past, and why those stories matter.", "Menjelaskan bagaimana common law, civil law, dan hukum internasional masing-masing menyusun kisah tentang masa lalunya sendiri, dan mengapa kisah-kisah itu penting."),
        ("Tell a historical fact apart from a legal argument dressed as history, in a court’s or a profession’s account of its own origins.", "Membedakan fakta sejarah dari argumen hukum yang dibungkus sebagai sejarah, dalam cerita sebuah pengadilan atau profesi hukum tentang asal-usulnya sendiri."),
        ("Trace a rule, a concept or a global standard from its source to the code or practice of their own country, noting what was received, rejected and changed on the way.", "Menelusuri sebuah aturan, konsep, atau standar global dari sumbernya hingga ke kitab undang-undang atau praktik di negaranya sendiri, sambil mencatat apa yang diterima, ditolak, dan diubah di sepanjang jalan."),
        ("Write a legal history of one rule, institution or idea beyond the West, aware of whose past it tells and whose sources it relies on.", "Menulis sejarah hukum dari satu aturan, lembaga, atau gagasan di luar Barat, dengan menyadari masa lalu siapa yang diceritakannya dan sumber siapa yang dipakainya."),
    ],
    "lrt": [
        ("Explain the idea of a higher law that judges rulers and customs, and weigh whether the Axial Age is history or a story Europe tells about itself.", "Menjelaskan gagasan tentang hukum yang lebih tinggi yang menilai penguasa dan adat, dan menimbang apakah Zaman Poros itu sejarah atau kisah yang diceritakan Eropa tentang dirinya sendiri."),
        ("Read a religious legal tradition through its own sources and jurists, and trace one rule along its chain of authority.", "Membaca sebuah tradisi hukum keagamaan melalui sumber dan ahli hukumnya sendiri, dan menelusuri satu aturan sepanjang mata rantai kewenangannya."),
        ("Ask whether religion and law are two things in a given tradition, or whether the division is imported.", "Bertanya apakah agama dan hukum merupakan dua hal yang terpisah dalam sebuah tradisi, atau apakah pemisahan itu didatangkan dari luar."),
        ("Analyse how a modern state, their own included, defines, recognises and regulates religion, and what it borrows from theology.", "Menganalisis bagaimana negara modern, termasuk negaranya sendiri, mendefinisikan, mengakui, dan mengatur agama, serta apa yang dipinjamnya dari teologi."),
    ],
}

COMMON = {
    "how": ("The course runs for sixteen weekly meetings, which fits the Indonesian academic calendar. Each of its seven sessions takes two weeks: the first week is a seminar on the main reading, the second on the supporting readings, and each week ends with a short exercise in which students put what they have read to work on a text, a decision or a practice they know. The last two weeks are given to the students' own papers: a workshop in Week 15 and presentations in Week 16. Some exercises use decisions from IMR's Court Decisions database. Most of these decisions have not yet been read and coded by a person, so students read each decision in full, from the link to the court's own text, and do not rely on IMR's short record of it.",
            "Mata kuliah ini berlangsung dalam enam belas pertemuan mingguan, sesuai dengan kalender akademik Indonesia. Setiap sesi dari ketujuh sesinya berlangsung dua minggu: minggu pertama berupa seminar tentang bacaan utama, minggu kedua tentang bacaan pendukung, dan setiap minggu ditutup dengan latihan singkat. Dalam latihan itu, mahasiswa memakai apa yang sudah mereka baca untuk menelaah sebuah teks, putusan, atau praktik yang mereka kenal. Dua minggu terakhir diberikan untuk makalah mahasiswa sendiri: lokakarya pada Minggu 15 dan presentasi pada Minggu 16. Beberapa latihan memakai putusan dari basis data Putusan Pengadilan IMR. Sebagian besar putusan itu belum dibaca dan dikodekan oleh manusia, sehingga mahasiswa membaca setiap putusan secara lengkap melalui tautan ke teks resmi di situs pengadilan, dan tidak bersandar pada catatan singkat IMR tentang putusan itu."),
    "ai": ("Students may use AI tools to find readings or to check their understanding, as long as they treat each tool as one more reader and not as the last word. Whenever a tool's answer goes into the journal or the paper, the student notes which tool it was and what it was asked, checks every rule, fact and citation against the source itself, and says what they kept or changed. A summary made by a tool does not replace reading the text.",
           "Mahasiswa boleh memakai perangkat AI untuk mencari bacaan atau memeriksa pemahamannya, asalkan setiap perangkat diperlakukan sebagai satu pembaca tambahan, bukan sebagai penentu akhir. Setiap kali jawaban sebuah perangkat masuk ke jurnal atau makalah, mahasiswa mencatat perangkat apa yang dipakai dan apa yang ditanyakan kepadanya, memeriksa setiap aturan, fakta, dan rujukan dengan sumbernya langsung, lalu menyebut apa yang dipertahankan atau diubah. Ringkasan buatan perangkat AI tidak menggantikan kegiatan membaca teksnya."),
    "abroad": ("The course was written for Indonesian students, but its questions travel. Where an exercise uses an Indonesian text, such as the KUHPerdata, the 1945 Constitution or a decision of an Indonesian court, use the matching text from your own country. Where it asks about adat, use the customary or religious orders your students know. The decisions in IMR's Court Decisions database come from courts in many countries, so the exercises that use them work anywhere. On a shorter calendar, teach each session in one week and keep the two paper weeks.",
               "Mata kuliah ini ditulis untuk mahasiswa Indonesia, tetapi pertanyaan-pertanyaannya dapat dibawa ke mana saja. Bila sebuah latihan memakai teks Indonesia, misalnya KUHPerdata, UUD 1945, atau putusan pengadilan Indonesia, pakailah teks yang sepadan dari negara anda sendiri. Bila latihan itu bertanya tentang hukum adat, pakailah tatanan adat atau agama yang dikenal mahasiswa anda. Putusan dalam basis data Putusan Pengadilan IMR berasal dari pengadilan di banyak negara, sehingga latihan yang memakainya dapat dikerjakan di mana pun. Bila kalender akademiknya lebih pendek, ajarkan setiap sesi dalam satu minggu dan pertahankan dua minggu untuk makalah."),
    "w15": (("Workshop: Planning the Paper", "Lokakarya: Merencanakan Makalah"),
            ("There is no new reading this week. Each student brings a one-page plan of their paper: the question, the main sources, the method, and the answer they expect to defend, drawing on the steps they took at the end of each session. In pairs, students read each other's plans and mark where a claim needs a source, where a term needs defining for a reader who does not know it, and where the plan assumes what it should show. They revise the plan and note in their journal or log what they changed and why. Where the paper concerns people who could be identified, they agree how they will write about them with care.",
             "Minggu ini tidak ada bacaan baru. Setiap mahasiswa membawa rencana makalah sepanjang satu halaman: pertanyaannya, sumber-sumber utamanya, metodenya, dan jawaban yang hendak dibelanya, dengan bertumpu pada langkah-langkah yang sudah diambil di akhir setiap sesi. Secara berpasangan, mahasiswa membaca rencana teman mereka dan menandai bagian ketika sebuah klaim memerlukan sumber, ketika sebuah istilah perlu didefinisikan bagi pembaca yang belum mengenalnya, dan ketika rencana itu menganggap sudah terbukti apa yang justru harus ditunjukkannya. Mereka memperbaiki rencana itu dan mencatat di jurnal atau catatan mereka apa yang diubah dan mengapa. Bila makalah menyangkut orang-orang yang dapat dikenali, mereka bersepakat tentang cara menulis tentang orang-orang itu dengan hati-hati.")),
    "w16": (("Presentations and Looking Back", "Presentasi dan Menengok ke Belakang"),
            ("Students present their papers in short talks of about ten minutes: the question, the main source and the answer so far, with one question from a classmate after each talk. To close the course, each student reads back through their journal or log and writes one page on how their understanding of {theme} changed over the semester. The paper itself is due after the last meeting, on a date the lecturer sets. Students who want to carry these questions into the reading and coding of court decisions can go on to Coding Law across Traditions.",
             "Mahasiswa mempresentasikan makalahnya dalam pemaparan singkat sekitar sepuluh menit: pertanyaannya, sumber utamanya, dan jawabannya sejauh ini, dengan satu pertanyaan dari teman sekelas setelah setiap pemaparan. Untuk menutup mata kuliah, setiap mahasiswa membaca kembali jurnal atau catatannya dan menulis satu halaman tentang bagaimana pemahamannya tentang {theme} berubah selama satu semester. Makalahnya sendiri dikumpulkan setelah pertemuan terakhir, pada tanggal yang ditentukan dosen. Mahasiswa yang ingin membawa pertanyaan-pertanyaan ini ke kegiatan membaca dan mengodekan putusan pengadilan dapat melanjutkan ke Mengodekan Hukum Lintas Tradisi.")),
}


def course(key, c, n_supporting):
    out = {"outcomes": OUTCOMES[key], "journal": c["journal"], "theme": c["theme"], "parts": c["parts"], "sessions": []}
    if "paper" in c:
        out["paper"] = c["paper"]
    assert len(c["sessions"]) == 7, key
    for i, s in enumerate(c["sessions"]):
        a = list(s["a"]["read"])
        n = n_supporting[i]
        assert all(0 <= j < n for j in a), (key, i, a, n)
        b = [j for j in range(n) if j not in a]
        out["sessions"].append({"a": {"read": a, "en": s["a"]["en"], "id": s["a"]["id"]},
                                "b": {"read": b, "en": s["b"]["en"], "id": s["b"]["id"]}})
    return out


SRC = ROOT / "data" / "courses" / "understanding-law-beyond-the-west"
first = json.loads((SRC / "syllabus.json").read_text(encoding="utf-8"))
series = json.loads((SRC / "series.json").read_text(encoding="utf-8"))
counts = {"first": [len(s["supporting"]) for s in first["sessions"]]}
for c in series["courses"]:
    counts[c["id"]] = [len(s["supporting"]) for s in c["sessions"]]
data = {"common": COMMON,
        "first": course("first", FIRST, counts["first"]),
        "clr": course("clr", CLR, counts["clr"]),
        "cjs": course("cjs", CJS, counts["cjs"]),
        "lit": course("lit", LIT, counts["lit"]),
        "lrt": course("lrt", LRT, counts["lrt"])}
(SRC / "weeks.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", SRC / "weeks.json")
