"""Build site/legal-clinic/problems/index.html, "Common problems: what to do", and its Indonesian text.

Why: a volunteer (Sejal) noticed that the Legal Clinic had nothing for a worker whose passport is held
by the employer or agency, and oto asked (18 December 2026) to cover the other common problems too.
The page puts the passport problem first, with the rule in each main destination country, then the
problems Indonesian migrant workers and their families raise most often: unpaid wages, wanting to go
home, a job that is not what was promised, fees and debt, sickness and injury, losing legal status,
arrest, violence, a family member who cannot be reached, and an agency that took money but never sent
the worker. Each problem has plain steps and links to the site's existing tools.

Every string is written here in English and Indonesian side by side. The script writes the page and
site/assets/lang-problems.js (Indonesian, merged into lang.js like lang-help.js). Steps contain no
links in mid-sentence, so each translates as one piece of text.

Country rules: Taiwan, South Korea, Japan and Singapore were read on official sites on 18 December 2026
(law.moj.gov.tw, law.go.kr, laws.e-gov.go.jp, mom.gov.sg). The other countries repeat the coding in
IMR's Domestic Workers database (data/domestic-workers), so they speak of domestic workers.
The header and footer are copied from site/legal-clinic/after-return.html, as for /help/.

Run from the repo root: python3 build/problems-page/build.py"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(ROOT, 'site')
ID = {}  # English text -> Indonesian


def t(en, id_):
    ID[en] = id_
    return en


src = open(os.path.join(SITE, 'legal-clinic', 'after-return.html'), encoding='utf-8').read()
head, rest = src.split('<section style="padding: 88px 0 96px">', 1)
foot = rest[rest.index('<div class="imr-ridge"') if '<div class="imr-ridge"' in rest else rest.index('<footer'):]

TITLE = 'Common problems: what to do · Institute for Migrant Rights'
DESC = t('What to do when an employer or agency keeps your passport, your wages are not paid, you want to go home, '
         'or you face another common problem as a migrant worker: plain steps, the rules where you work, and where to get help.',
         'Apa yang harus dilakukan bila majikan atau agensi menahan paspor anda, upah anda tidak dibayar, anda ingin pulang, '
         'atau anda menghadapi masalah lain yang sering dialami pekerja migran: langkah sederhana, aturan di negara tempat anda bekerja, dan tempat meminta bantuan.')
t('Common problems: what to do · Institute for Migrant Rights', 'Masalah yang sering terjadi: apa yang harus dilakukan · Institute for Migrant Rights')
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % TITLE, head, count=1)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + DESC, head, count=1)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + TITLE, head, count=1)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + DESC, head, count=1)
head = head.replace('https://theimr.org/legal-clinic/after-return.html', 'https://theimr.org/legal-clinic/problems/')

CSS = '''<style>
.cp{max-width:760px;margin:0 auto;padding:32px 20px 72px;font-family:'Figtree',system-ui,sans-serif;color:#172D24}
.cp h1{margin:6px 0 0;font-weight:500;font-size:clamp(30px,7vw,46px);line-height:1.1}
.cp .lede{margin:12px 0 0;font-size:18px;line-height:1.5;color:#2E493D}
.cp h2{margin:0;font-weight:600;font-size:22px;line-height:1.25}
.cp h3{margin:16px 0 4px;font-weight:600;font-size:18px}
.cp p{font-size:17px;line-height:1.55}
.cp-small{font-size:13px!important;color:#3D5A4D}
.cp-sos{margin:18px 0 0;padding:12px 16px;border:2px solid #B3261E;border-radius:12px;background:#FFF6F4;font-size:17px}
.cp-sos a{color:#8C1D18;font-weight:700}
.cp-jump{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0;padding:0;list-style:none}
.cp-jump a{display:inline-flex;align-items:center;min-height:44px;padding:0 12px;border:1px solid #B2C7BC;border-radius:22px;background:#fff;color:#172D24;text-decoration:none;font-size:15px}
.cp-p{margin:14px 0 0;border:1px solid #C7D8CE;border-radius:10px;background:#fff;scroll-margin-top:12px}
.cp-p>summary{cursor:pointer;list-style:none;display:flex;gap:12px;align-items:center;padding:14px 16px;min-height:52px;font-weight:600;font-size:19px}
.cp-p>summary::-webkit-details-marker{display:none}
.cp-p>summary .i{flex:none;width:36px;height:36px;border-radius:50%;background:#172D24;color:#fff;display:grid;place-items:center}
.cp-p>summary .i svg{width:20px;height:20px}
.cp-p .b{padding:0 16px 16px}
.cp-p ol{margin:6px 0 0;padding-left:22px}.cp-p li{margin:8px 0;font-size:17px;line-height:1.5}
.cp-btns a{display:inline-flex;align-items:center;min-height:48px;padding:0 16px;margin:8px 8px 0 0;border-radius:8px;text-decoration:none;font-weight:600;font-size:16px;background:#1E6B4A;color:#fff}
.cp-law{margin:12px 0 0;padding:12px 14px;border-radius:8px;background:#F4F8F5;border:1px solid #C7D8CE}
.cp-c{border-top:1px solid #D6E3DB}
.cp-c:first-of-type{border-top:0}
.cp-c summary{cursor:pointer;padding:10px 0;min-height:44px;display:flex;align-items:center;font-weight:600;font-size:17px}
.cp-c p{margin:0 0 6px}
.cp-src{font-size:13px!important;color:#3D5A4D}
@media (max-width:700px){figure.imr-slides{display:none!important}}
</style>
'''

ICON = {  # 24x24 line icons, drawn for this page
    'passport': '<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 16h6"/>',
    'wages': '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M7 9v.01M17 15v.01"/>',
    'home': '<path d="M4 11 12 4l8 7"/><path d="M6 10v10h12V10"/>',
    'job': '<rect x="4" y="7" width="16" height="12" rx="2"/><path d="M9 7V5h6v2"/><path d="M9 13l2 2 4-4"/>',
    'fees': '<path d="M12 3v18"/><path d="M16 7c0-1.7-1.8-3-4-3s-4 1.3-4 3 1.8 2.6 4 3 4 1.3 4 3-1.8 3-4 3-4-1.3-4-3"/>',
    'sick': '<path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.6-7 10-7 10z"/><path d="M12 9v5M9.5 11.5h5"/>',
    'status': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'arrest': '<path d="M6 4v16M10 4v16M14 4v16M18 4v16M4 4h16M4 20h16"/>',
    'abuse': '<path d="M12 3 3 20h18L12 3z"/><path d="M12 10v4M12 17v.01"/>',
    'family': '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 20a6 6 0 0 1 12 0M14 15a4.5 4.5 0 0 1 7 4"/>',
    'agency': '<path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/><circle cx="12" cy="12" r="9"/>',
}


def svg(k):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>' % ICON[k])


# Links used under the problems: (href, English, Indonesian)
L = {
    'help': ('/legal-help/', 'Find free legal assistance', 'Cari bantuan hukum gratis'),
    'now': ('/help/#danger', 'Emergency numbers', 'Nomor darurat'),
    'tc': ('/legal-clinic/trafficking-check/', 'Could this be trafficking? Self-check', 'Apakah ini perdagangan orang? Periksa sendiri'),
    'ask': ('/legal-clinic/#ask-imr', 'Ask IMR', 'Tanya IMR'),
    'after': ('/legal-clinic/after-return.html', 'Getting your rights after you return', 'Mendapatkan hak anda setelah pulang'),
    'works': ('/legal-clinic/what-works/', 'What works where', 'Apa yang berhasil, dan di mana'),
    'sheets': ('/country-sheets/', 'Country sheets', 'Lembar negara'),
    'check': ('/rights-checklist/', 'Know your rights before you go', 'Kenali hak anda sebelum berangkat'),
    'wiz': ('/legal-clinic/#wiz', 'Prepare a rights communication', 'Siapkan komunikasi hak'),
    'helpid': ('/legal-help/?country=ID', 'Free legal assistance in Indonesia', 'Bantuan hukum gratis di Indonesia'),
}
for _h, en, id_ in L.values():
    t(en, id_)

# Passport rules where Indonesians work: (code, name EN, name ID, rule EN, rule ID, source, checked)
PASSPORT = [
    ('TW', 'Taiwan', 'Taiwan',
     'An employer may not unlawfully keep a foreign worker\'s passport or residence permit. The fine is NT$60,000 to NT$300,000, and the employer can lose the permit to employ foreign workers. Agencies may not keep your documents either.',
     'Majikan tidak boleh menahan paspor atau izin tinggal pekerja asing secara melawan hukum. Dendanya NT$60.000 sampai NT$300.000, dan majikan dapat kehilangan izin mempekerjakan pekerja asing. Agensi juga tidak boleh menahan dokumen anda.',
     'Employment Service Act arts 40(1)(10), 57(8), 67 and 72 (law.moj.gov.tw)', True),
    ('KR', 'South Korea', 'Korea Selatan',
     'No one may take a foreigner\'s passport or alien registration card to secure a job contract or a debt. The penalty is up to 3 years in prison or a fine of up to 30 million won.',
     'Tidak seorang pun boleh mengambil paspor atau kartu registrasi orang asing (alien registration card) sebagai jaminan kontrak kerja atau utang. Hukumannya penjara paling lama 3 tahun atau denda paling banyak 30 juta won.',
     'Immigration Act arts 33-3(1) and 94(19) (law.go.kr)', True),
    ('JP', 'Japan', 'Jepang',
     'For technical intern trainees, the company and the supervising organisation may not keep your passport or residence card. Keeping it against your will is punished with up to 6 months in prison or a fine of up to 300,000 yen. For other visas, we have not yet found a rule that names this; ask for help. Japan is replacing the trainee programme from 1 April 2027, and we will update this.',
     'Bagi peserta pemagangan teknis (technical intern trainee), perusahaan dan lembaga pengawas tidak boleh menyimpan paspor atau kartu izin tinggal (residence card) anda. Menahannya di luar kehendak anda diancam penjara paling lama 6 bulan atau denda paling banyak 300.000 yen. Untuk visa lain, kami belum menemukan aturan yang menyebutkan hal ini; mintalah bantuan. Jepang mengganti program pemagangan ini mulai 1 April 2027, dan kami akan memperbaruinya.',
     'Technical Intern Training Act arts 48(1) and 111(5) (laws.e-gov.go.jp)', True),
    ('SG', 'Singapore', 'Singapura',
     'The Ministry of Manpower (MOM) says employers should not keep their workers\' passports or force workers to hand them over. You must be able to get your passport at any time. If your employer will not give it back, contact MOM.',
     'Kementerian Tenaga Kerja Singapura (Ministry of Manpower, MOM) menyatakan bahwa majikan tidak boleh menyimpan paspor pekerjanya atau memaksa pekerja menyerahkannya. Anda harus bisa mengambil paspor anda kapan saja. Bila majikan tidak mau mengembalikannya, hubungi MOM.',
     'MOM, "Can an employer keep a worker\'s passport?" (mom.gov.sg)', True),
    ('MY', 'Malaysia', 'Malaysia',
     'Holding another person\'s passport without lawful reason is an offence.',
     'Menyimpan paspor milik orang lain tanpa alasan yang sah merupakan tindak pidana.',
     'Passports Act 1966 s. 12(1)(f)', False),
    ('HK', 'Hong Kong', 'Hong Kong',
     'Employment agencies may not keep your documents. Hong Kong has no law that names employers, but your passport is yours: ask for it back, and get help if it is refused.',
     'Agensi penyalur tidak boleh menyimpan dokumen anda. Hong Kong tidak memiliki undang-undang yang secara khusus menyebut majikan, tetapi paspor itu milik anda: mintalah kembali, dan carilah bantuan bila ditolak.',
     'Code of Practice for Employment Agencies (Labour Department)', False),
    ('SA', 'Saudi Arabia', 'Arab Saudi',
     'For domestic workers: the employer may not keep the worker\'s passport or personal documents.',
     'Bagi pekerja rumah tangga: majikan tidak boleh menyimpan paspor atau dokumen pribadi pekerja.',
     'Domestic Workers Regulation, MD 40676/1445 art. 15(2)', False),
    ('AE', 'United Arab Emirates', 'Uni Emirat Arab',
     'For domestic workers: you have the right to keep your own identity documents. An employer who keeps them can be fined.',
     'Bagi pekerja rumah tangga: anda berhak menyimpan sendiri dokumen identitas anda. Majikan yang menahannya dapat didenda.',
     'Federal Decree-Law 9/2022 art. 11(11); Cabinet Resolution 106/2022', False),
    ('QA', 'Qatar', 'Qatar',
     'Taking a worker\'s passport is an offence, with a fine of up to 25,000 riyals. The employer may keep it only if you agreed in writing.',
     'Mengambil paspor pekerja merupakan tindak pidana, dengan denda paling banyak 25.000 riyal. Majikan hanya boleh menyimpannya bila anda menyetujuinya secara tertulis.',
     'Law 21/2015 arts 8 and 33', False),
    ('KW', 'Kuwait', 'Kuwait',
     'For domestic workers: the employer may not take your passport, but may keep it with your consent.',
     'Bagi pekerja rumah tangga: majikan tidak boleh mengambil paspor anda, tetapi boleh menyimpannya dengan persetujuan anda.',
     'Ministerial Decision 2194/2016 art. 8(8); Ministerial Decision 22/2022 art. 23', False),
    ('BH', 'Bahrain', 'Bahrain',
     'Employers may not take workers\' passports.',
     'Majikan tidak boleh mengambil paspor pekerja.',
     'Penal Code art. 395', False),
    ('OM', 'Oman', 'Oman',
     'For domestic workers: the employer may keep your passport or documents only with your written consent.',
     'Bagi pekerja rumah tangga: majikan hanya boleh menyimpan paspor atau dokumen anda dengan persetujuan tertulis dari anda.',
     'Ministerial Decision 574/2025, Regulation art. 5', False),
]

# The problems: (id, icon, title EN, title ID, intro EN, intro ID, [steps (EN, ID)], [link keys])
P = [
    ('passport', 'passport', 'Someone is keeping my passport', 'Paspor saya ditahan orang lain',
     'Your passport belongs to you and to the government that issued it. In most countries where Indonesians work, an employer or agency may not keep it against your will. The UN Migrant Workers Convention, which Indonesia has ratified, says that only an official authorised by law may take a migrant worker\'s passport (Article 21). The ILO counts keeping a worker\'s passport as a sign of forced labour.',
     'Paspor adalah milik anda dan milik pemerintah yang menerbitkannya. Di sebagian besar negara tempat orang Indonesia bekerja, majikan atau agensi tidak boleh menahannya di luar kehendak anda. Konvensi PBB tentang Pekerja Migran (Konvensi Internasional tentang Perlindungan Hak-Hak Seluruh Pekerja Migran dan Anggota Keluarganya), yang telah diratifikasi Indonesia, menyatakan bahwa hanya pejabat yang diberi wewenang oleh undang-undang yang boleh mengambil paspor pekerja migran (Pasal 21). ILO menggolongkan penahanan paspor pekerja sebagai salah satu tanda kerja paksa.',
     [('If it is safe, ask for your passport back. Ask in a text or WhatsApp message, so there is a record, and keep the reply.',
       'Bila aman, mintalah paspor anda kembali. Mintalah melalui SMS atau pesan WhatsApp agar ada catatannya, dan simpan balasannya.'),
      ('Do not sign a paper that says you agree to let them keep your passport, unless you really want that.',
       'Jangan menandatangani surat yang menyatakan anda setuju paspor anda disimpan oleh mereka, kecuali anda memang menghendakinya.'),
      ('Keep a photo of your passport and write down its number. Send a copy to your family.',
       'Simpan foto paspor anda dan catat nomornya. Kirimkan salinannya kepada keluarga anda.'),
      ('Contact the Indonesian embassy (KBRI) or consulate (KJRI). They can contact your employer or agency. If your passport cannot be recovered, they can give you a travel document to go home (Surat Perjalanan Laksana Paspor, SPLP).',
       'Hubungi Kedutaan Besar Republik Indonesia (KBRI) atau Konsulat Jenderal Republik Indonesia (KJRI). Mereka dapat menghubungi majikan atau agensi anda. Bila paspor anda tidak dapat diambil kembali, mereka dapat memberikan dokumen perjalanan agar anda bisa pulang (Surat Perjalanan Laksana Paspor, SPLP).'),
      ('Report it to the labour office or the police in the country where you work. Free legal assistance can go with you.',
       'Laporkan kepada kantor ketenagakerjaan atau polisi di negara tempat anda bekerja. Layanan bantuan hukum gratis dapat mendampingi anda.'),
      ('If your employer also does not pay you, threatens you or does not let you leave, this may be forced labour or trafficking. Do the self-check.',
       'Bila majikan anda juga tidak membayar upah, mengancam anda, atau tidak membiarkan anda pergi, hal ini mungkin merupakan kerja paksa atau perdagangan orang. Lakukan pemeriksaan sendiri.')],
     ['help', 'tc', 'ask', 'wiz']),
    ('wages', 'wages', 'My wages are not paid, or are cut', 'Upah saya tidak dibayar, atau dipotong',
     'Unpaid or cut wages are among the problems migrant workers report most. You can claim them while you are abroad, and in many cases also after you come home.',
     'Upah yang tidak dibayar atau dipotong termasuk masalah yang paling sering dilaporkan pekerja migran. Anda dapat menuntutnya selama di luar negeri, dan dalam banyak kasus juga setelah pulang.',
     [('Write down every day you worked, your hours, and what you were paid. Keep payslips, bank transfers and messages.',
       'Catat setiap hari anda bekerja, jam kerja anda, dan berapa yang dibayarkan. Simpan slip gaji, bukti transfer bank, dan pesan-pesan.'),
      ('Ask your employer for the missing pay in writing, if it is safe.',
       'Bila aman, mintalah kekurangan upah kepada majikan secara tertulis.'),
      ('Go to the labour office or labour court of the country where you work, with free legal assistance. Do not wait: many countries set a time limit for claims.',
       'Datangi kantor ketenagakerjaan atau pengadilan perburuhan di negara tempat anda bekerja, bersama layanan bantuan hukum gratis. Jangan menunda: banyak negara menetapkan batas waktu untuk mengajukan tuntutan.'),
      ('Tell the Indonesian embassy (KBRI) or consulate (KJRI) before you go home.',
       'Laporkan kepada KBRI atau KJRI sebelum anda pulang.')],
     ['help', 'works', 'after', 'ask']),
    ('home', 'home', 'I want to go home, but I am not allowed to', 'Saya ingin pulang, tetapi tidak diizinkan',
     'Asking to be sent home is one of the most common complaints Indonesian migrant workers make to the government. Your contract should say when it ends and who pays for the journey home.',
     'Permintaan untuk dipulangkan merupakan salah satu pengaduan yang paling sering disampaikan pekerja migran Indonesia kepada pemerintah. Perjanjian kerja anda seharusnya menyebutkan kapan kontrak berakhir dan siapa yang menanggung biaya kepulangan.',
     [('Look at your contract: when does it end, and who pays for the ticket home?',
       'Periksa perjanjian kerja anda: kapan kontrak berakhir, dan siapa yang membayar tiket pulang?'),
      ('Contact the Indonesian embassy (KBRI) or consulate (KJRI), and KP2MI: WhatsApp 0811 8080 141, or +62 21 2924 4800 from abroad.',
       'Hubungi KBRI atau KJRI, serta KP2MI: WhatsApp 0811 8080 141, atau +62 21 2924 4800 dari luar negeri.'),
      ('In some countries, leaving your employer without permission can cost you your visa. Ask for help before you leave, unless you are in danger.',
       'Di beberapa negara, meninggalkan majikan tanpa izin dapat membuat visa anda dicabut. Mintalah bantuan sebelum pergi, kecuali bila anda dalam bahaya.'),
      ('If you are in danger, leave and call the emergency number of the country you are in.',
       'Bila anda dalam bahaya, segera pergi dan hubungi nomor darurat negara tempat anda berada.')],
     ['now', 'help', 'ask']),
    ('job', 'job', 'The job is not what I was promised', 'Pekerjaan saya tidak sesuai dengan yang dijanjikan',
     'Different work, a different employer, lower pay or longer hours than in the contract you signed in Indonesia.',
     'Pekerjaan berbeda, majikan berbeda, upah lebih rendah, atau jam kerja lebih panjang daripada perjanjian kerja yang anda tandatangani di Indonesia.',
     [('Compare your work with the contract you signed in Indonesia. Keep both contracts if you were given a new one abroad.',
       'Bandingkan pekerjaan anda dengan perjanjian kerja yang anda tandatangani di Indonesia. Simpan kedua perjanjian bila anda diberi perjanjian baru di luar negeri.'),
      ('Report it to the Indonesian placement agency (P3MI) that sent you and to KP2MI. The agency has duties to you under Indonesian law.',
       'Laporkan kepada perusahaan penempatan (P3MI) yang memberangkatkan anda dan kepada KP2MI. Perusahaan penempatan memiliki kewajiban kepada anda menurut hukum Indonesia.'),
      ('Get free legal assistance in the country where you work before you sign anything new.',
       'Mintalah bantuan hukum gratis di negara tempat anda bekerja sebelum menandatangani apa pun yang baru.')],
     ['help', 'sheets', 'ask']),
    ('fees', 'fees', 'I paid too much to the agency, or I am in debt', 'Saya membayar terlalu mahal kepada agensi, atau saya terjerat utang',
     'Under Indonesian rules the employer pays the placement costs, with some exceptions. A debt that you cannot leave until it is paid can be debt bondage.',
     'Menurut aturan Indonesia, biaya penempatan ditanggung pemberi kerja, dengan beberapa pengecualian. Utang yang membuat anda tidak bisa pergi sebelum melunasinya dapat merupakan jeratan utang.',
     [('Keep every receipt, transfer and message about money you paid or owe.',
       'Simpan setiap kuitansi, bukti transfer, dan pesan tentang uang yang anda bayar atau utang anda.'),
      ('Ask KP2MI whether the charge was allowed: 0800 1000 in Indonesia, WhatsApp 0811 8080 141.',
       'Tanyakan kepada KP2MI apakah pungutan itu dibolehkan: 0800 1000 di Indonesia, WhatsApp 0811 8080 141.'),
      ('If wages are cut to pay a debt, or you are told you cannot leave until it is paid, do the self-check.',
       'Bila upah anda dipotong untuk membayar utang, atau anda diberi tahu tidak boleh pergi sebelum melunasinya, lakukan pemeriksaan sendiri.')],
     ['tc', 'check', 'after']),
    ('sick', 'sick', 'I am sick or injured', 'Saya sakit atau cedera',
     'Get treatment first. Indonesian migrant workers must be covered by BPJS Ketenagakerjaan, and many destination countries also require insurance.',
     'Dapatkan perawatan lebih dahulu. Pekerja migran Indonesia wajib terdaftar dalam BPJS Ketenagakerjaan, dan banyak negara tujuan juga mewajibkan asuransi.',
     [('See a doctor and keep every medical paper and receipt.',
       'Periksakan diri ke dokter dan simpan setiap surat keterangan medis dan kuitansi.'),
      ('Tell your employer in writing that you are sick or were hurt at work, and when it happened.',
       'Beri tahu majikan secara tertulis bahwa anda sakit atau cedera di tempat kerja, dan kapan hal itu terjadi.'),
      ('For BPJS Ketenagakerjaan claims, call 175. Ask the embassy or free legal assistance about the insurance in the country where you work.',
       'Untuk klaim BPJS Ketenagakerjaan, hubungi 175. Tanyakan kepada KBRI atau layanan bantuan hukum gratis tentang asuransi di negara tempat anda bekerja.')],
     ['help', 'after']),
    ('status', 'status', 'I left my employer, or my visa has expired', 'Saya meninggalkan majikan, atau visa saya sudah habis',
     'You still have rights, including to wages you earned. But you may be at risk of arrest, so get advice first.',
     'Anda tetap memiliki hak, termasuk atas upah yang sudah anda peroleh. Namun anda mungkin berisiko ditangkap, jadi mintalah nasihat lebih dahulu.',
     [('Contact the Indonesian embassy (KBRI) or consulate (KJRI). They can help with documents and going home.',
       'Hubungi KBRI atau KJRI. Mereka dapat membantu urusan dokumen dan kepulangan.'),
      ('Ask free legal assistance before you go to the immigration office. Some countries have programmes that let workers fix their status or leave without a penalty.',
       'Mintalah bantuan hukum gratis sebelum mendatangi kantor imigrasi. Beberapa negara memiliki program yang memungkinkan pekerja memperbaiki statusnya atau pulang tanpa sanksi.'),
      ('Keep your proof of work and pay. You can still claim unpaid wages.',
       'Simpan bukti pekerjaan dan upah anda. Anda tetap dapat menuntut upah yang belum dibayar.')],
     ['help', 'ask']),
    ('arrest', 'arrest', 'I was arrested, or I am in detention', 'Saya ditangkap, atau saya ditahan',
     'You have the right to ask that the Indonesian embassy or consulate be told, and to contact it.',
     'Anda berhak meminta agar KBRI atau KJRI diberi tahu, dan berhak menghubunginya.',
     [('Ask the officers to tell the Indonesian embassy or consulate, and ask to speak to it.',
       'Mintalah petugas untuk memberi tahu KBRI atau KJRI, dan mintalah untuk berbicara dengan mereka.'),
      ('Ask for an interpreter. Do not sign papers you do not understand.',
       'Mintalah penerjemah. Jangan menandatangani surat yang tidak anda pahami.'),
      ('Your family in Indonesia can report your case to KP2MI on 0800 1000.',
       'Keluarga anda di Indonesia dapat melaporkan kasus anda kepada KP2MI di 0800 1000.')],
     ['help', 'wiz']),
    ('abuse', 'abuse', 'Someone hits, threatens or sexually abuses me', 'Saya dipukul, diancam, atau dilecehkan secara seksual',
     'Your safety comes first. This is a crime in every country, whatever your visa.',
     'Keselamatan anda yang utama. Perbuatan ini merupakan tindak pidana di setiap negara, apa pun visa anda.',
     [('If you are in danger now, call the emergency number of the country you are in.',
       'Bila anda dalam bahaya sekarang, hubungi nomor darurat negara tempat anda berada.'),
      ('Contact the Indonesian embassy (KBRI) or consulate (KJRI). Many have a shelter.',
       'Hubungi KBRI atau KJRI. Banyak di antaranya memiliki tempat penampungan.'),
      ('When you are safe, keep photos of injuries, messages and the names of witnesses.',
       'Setelah anda aman, simpan foto luka, pesan-pesan, dan nama saksi.')],
     ['now', 'help', 'tc']),
    ('family', 'family', 'My family member abroad cannot be reached', 'Anggota keluarga saya di luar negeri tidak bisa dihubungi',
     'For families in Indonesia. Gather what you know before you report.',
     'Untuk keluarga di Indonesia. Kumpulkan informasi yang anda ketahui sebelum melapor.',
     [('Write down the worker\'s full name, passport number, country, employer, address and the agency that sent them.',
       'Catat nama lengkap pekerja, nomor paspor, negara, majikan, alamat, dan perusahaan penempatan yang memberangkatkannya.'),
      ('Report to KP2MI on 0800 1000, and to the agency that sent them.',
       'Laporkan kepada KP2MI di 0800 1000, dan kepada perusahaan penempatan yang memberangkatkannya.'),
      ('Migrant workers\' organisations in your area can go with you to government offices.',
       'Organisasi pekerja migran di daerah anda dapat mendampingi anda ke kantor pemerintah.')],
     ['helpid', 'ask']),
    ('agency', 'agency', 'The agency took my money, but I never left', 'Agensi mengambil uang saya, tetapi saya tidak pernah berangkat',
     'Paying an agency that never sends you is a common fraud. Act quickly, and keep all proof.',
     'Membayar agensi yang tidak pernah memberangkatkan anda merupakan penipuan yang sering terjadi. Bertindaklah segera, dan simpan semua bukti.',
     [('Keep receipts, transfers, messages and the names of the people you dealt with.',
       'Simpan kuitansi, bukti transfer, pesan-pesan, dan nama orang-orang yang berurusan dengan anda.'),
      ('Report to KP2MI on 0800 1000 and to the manpower office (Dinas Tenaga Kerja) in your regency or city.',
       'Laporkan kepada KP2MI di 0800 1000 dan kepada Dinas Tenaga Kerja di kabupaten atau kota anda.'),
      ('If you were deceived, you can also report it to the police. Free legal assistance can go with you.',
       'Bila anda ditipu, anda juga dapat melaporkannya kepada polisi. Layanan bantuan hukum gratis dapat mendampingi anda.')],
     ['helpid', 'ask']),
]

TXT = {
    'kicker': t('Legal Clinic · Get help', 'Klinik Hukum · Cari bantuan'),
    'h1': t('Common problems: what to do', 'Masalah yang sering terjadi: apa yang harus dilakukan'),
    'lede': t('For migrant workers and their families. Tap your problem to see plain steps and where to get help.',
              'Untuk pekerja migran dan keluarganya. Ketuk masalah anda untuk melihat langkah-langkah sederhana dan tempat meminta bantuan.'),
    'sos': t('In danger now?', 'Dalam bahaya sekarang?'),
    'sos2': t('Call the emergency number of the country you are in.', 'Hubungi nomor darurat negara tempat anda berada.'),
    'sosl': t('Emergency numbers →', 'Nomor darurat →'),
    'what': t('What to do', 'Apa yang harus dilakukan'),
    'law': t('What the law says where you work', 'Apa kata hukum di negara tempat anda bekerja'),
    'lawn': t('Tap the country. Taiwan, South Korea, Japan and Singapore were checked on official government sites on 18 December 2026. The others come from IMR\'s Domestic Workers database, so they speak of domestic workers; rules for other workers may differ.',
              'Ketuk nama negaranya. Taiwan, Korea Selatan, Jepang, dan Singapura diperiksa di situs resmi pemerintah pada 18 Desember 2026. Negara lainnya berasal dari basis data Pekerja Rumah Tangga IMR, sehingga berlaku bagi pekerja rumah tangga; aturan bagi pekerja lain mungkin berbeda.'),
    'src': t('Source:', 'Sumber:'),
    'chk': t('checked 18 December 2026', 'diperiksa 18 Desember 2026'),
    'dw': t('from IMR\'s Domestic Workers database', 'dari basis data Pekerja Rumah Tangga IMR'),
    'help': t('Where to get help', 'Tempat meminta bantuan'),
    'none': t('Not on this list?', 'Tidak ada dalam daftar ini?'),
    'none2': t('Ask IMR in your own words, or find free legal assistance. If the authorities did nothing, the Legal Clinic can help you take the case to a UN or regional human rights body.',
               'Tanyakan kepada Tanya IMR dengan kata-kata anda sendiri, atau carilah bantuan hukum gratis. Bila pihak berwenang tidak bertindak, Klinik Hukum dapat membantu anda membawa kasus ke badan hak asasi manusia PBB atau regional.'),
    'disc': t('This page gives general information, not legal advice. Laws change; check with free legal assistance before you act.',
              'Halaman ini berisi informasi umum, bukan nasihat hukum. Hukum dapat berubah; tanyakan kepada layanan bantuan hukum gratis sebelum bertindak.'),
}


def links(keys):
    return '<div class="cp-btns">%s</div>' % ''.join('<a href="%s">%s</a>' % (L[k][0], L[k][1]) for k in keys)


body = ['<section class="cp" data-pn-skip>',
        '<p class="cp-small" style="margin:0;letter-spacing:.14em;text-transform:uppercase">%s</p>' % TXT['kicker'],
        '<h1>%s</h1>' % TXT['h1'],
        '<p class="lede">%s</p>' % TXT['lede'],
        '<p class="cp-sos"><b>%s</b> %s <a href="/help/#danger">%s</a></p>' % (TXT['sos'], TXT['sos2'], TXT['sosl']),
        '<ul class="cp-jump">%s</ul>' % ''.join('<li><a href="#%s">%s</a></li>' % (p[0], t(p[2], p[3])) for p in P)]
for pid, ic, en, id_, intro, intro_id, steps, ks in P:
    t(intro, intro_id)
    b = ['<details class="cp-p" id="%s"><summary><span class="i">%s</span><span>%s</span></summary><div class="b">' % (pid, svg(ic), en),
         '<p style="margin:0">%s</p>' % intro,
         '<h3>%s</h3><ol>%s</ol>' % (TXT['what'], ''.join('<li>%s</li>' % t(s, si) for s, si in steps))]
    if pid == 'passport':
        b.append('<div class="cp-law"><h3 style="margin-top:0">%s</h3><p class="cp-small">%s</p>' % (TXT['law'], TXT['lawn']))
        for code, n, ni, r, ri, s, checked in PASSPORT:
            t(n, ni)
            t(r, ri)
            b.append('<details class="cp-c" id="passport-%s"><summary>%s</summary><p>%s</p><p class="cp-src">%s <span data-noi18n>%s</span> · %s</p></details>' % (
                code.lower(), n, r, TXT['src'], s, TXT['chk'] if checked else TXT['dw']))
        b.append('</div>')
    b.append('<h3>%s</h3>%s</div></details>' % (TXT['help'], links(ks)))
    body.append(''.join(b))
body += ['<div class="cp-law" style="margin-top:24px"><h2>%s</h2><p style="margin:8px 0 0">%s</p>%s</div>' % (TXT['none'], TXT['none2'], links(['ask', 'help', 'wiz'])),
         '<p class="cp-small" style="margin-top:24px">%s</p>' % TXT['disc'],
         '</section>']

SCRIPT = '''<script>
(function () {
  // Open the problem named in the address (#passport, #wages ...), and keep the open one in the address.
  function open() {
    var h = (location.hash || "").slice(1), el = h && document.getElementById(h);
    if (!el) return;
    if (el.classList.contains("cp-c")) { var p = el.closest(".cp-p"); if (p) p.open = true; }
    if (el.tagName === "DETAILS") el.open = true;
  }
  window.addEventListener("hashchange", open);
  open();
})();
</script>
'''

if 'lang-problems.js' not in foot:
    foot = foot.replace('<script src="/assets/lang.js" defer></script>',
                        '<script src="/assets/lang-problems.js" defer></script>\n<script src="/assets/lang.js" defer></script>')
if 'lang-problems.js' not in foot:
    raise SystemExit('lang.js script tag not found in the footer part')
page = head.replace('</head>', CSS + '</head>', 1) + '\n'.join(body) + '\n' + foot.replace('</body>', SCRIPT + '</body>', 1)
os.makedirs(os.path.join(SITE, 'legal-clinic', 'problems'), exist_ok=True)
open(os.path.join(SITE, 'legal-clinic', 'problems', 'index.html'), 'w', encoding='utf-8').write(page)

js = ['/* Indonesian for /legal-clinic/problems/ ("Common problems: what to do"). Written by build/problems-page/build.py;',
      '   edit the text there, not here. Loaded before /assets/lang.js (same merge pattern as lang-help.js). */',
      '(function () {', '  var A = ' + json.dumps(ID, ensure_ascii=False, indent=0, sort_keys=True) + ';',
      '  function merge(D) { D.id = D.id || {}; for (var k in A) if (!Object.prototype.hasOwnProperty.call(D.id, k)) D.id[k] = A[k]; return D; }',
      '  if (window.SITE_I18N) { merge(window.SITE_I18N); return; }',
      '  var d = Object.getOwnPropertyDescriptor(window, "SITE_I18N");',
      '  if (d && d.set && d.get) {',
      '    try { Object.defineProperty(window, "SITE_I18N", {configurable: true, enumerable: true, get: d.get, set: function (v) { d.set.call(window, v); merge(d.get.call(window)); }}); return; } catch (e) {}',
      '  }',
      '  var cur;',
      '  try { Object.defineProperty(window, "SITE_I18N", {configurable: true, enumerable: true, get: function () { return cur; }, set: function (v) { cur = merge(v || {}); }}); }',
      '  catch (e) { window.SITE_I18N = merge({}); }',
      '})();', '']
open(os.path.join(SITE, 'assets', 'lang-problems.js'), 'w', encoding='utf-8').write('\n'.join(js))
print('wrote site/legal-clinic/problems/index.html and site/assets/lang-problems.js (%d Indonesian strings)' % len(ID))
