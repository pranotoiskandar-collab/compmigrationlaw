"""Build site/legal-clinic/problems/index.html, "Common problems: what to do", and its Indonesian text.

Why: a volunteer (Sejal) noticed that the Legal Clinic had nothing for a worker whose passport is held
by the employer or agency, and oto asked (18 December 2026) to cover the other common problems too, then
for about a hundred. The problems are in problems_data.py, grouped by stage of the journey (before you
leave to after you return, plus families and scams); the passport problem, with the rule in each main
destination country, is here. The page has a search box, quick links to the problems asked about most,
and a box that explains the terms it uses. Each problem has plain steps and links to the site's tools.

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

TITLE = '1001 common problems: what to do · Institute for Migrant Rights'
DESC = t('1001 common problems of migrant workers and their families, from recruitment to return and in 14 countries where Indonesians work: a held passport, '
         'unpaid wages, wanting to go home, arrest, scams, and problems on farms, fishing boats and in homes, each with plain steps and where to get help.',
         '1001 masalah yang sering dialami pekerja migran dan keluarganya, sejak perekrutan sampai kepulangan dan di 14 negara tempat orang Indonesia bekerja: paspor ditahan, '
         'upah tidak dibayar, ingin pulang, ditangkap, penipuan, serta masalah di perkebunan, kapal ikan, dan rumah tangga, masing-masing dengan langkah sederhana dan tempat meminta bantuan.')
t('1001 common problems: what to do · Institute for Migrant Rights', '1001 masalah yang sering terjadi: apa yang harus dilakukan · Institute for Migrant Rights')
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
.cp-find{display:block;margin:22px 0 6px;font-weight:600;font-size:17px}
#cp-q{width:100%;box-sizing:border-box;min-height:50px;font-size:17px;padding:0 14px;border:1px solid #8FA99B;border-radius:10px;background:#fff}
#cp-none{margin:12px 0 0}
.cp-sub{margin:20px 0 0!important;font-size:16px!important;color:#3D5A4D}
.cp-jump .n{display:inline-block;margin-left:6px;padding:0 7px;border-radius:10px;background:#DCE8E1;font-size:13px}
.cp-g{margin:34px 0 0!important;padding-top:8px;border-top:2px solid #172D24;scroll-margin-top:12px}
.cp-words{margin:18px 0 0;padding:10px 14px;border:1px solid #C7D8CE;border-radius:10px;background:#fff}
.cp-words summary{cursor:pointer;font-weight:600;min-height:32px}
.cp-words dt{font-weight:700;margin-top:8px}.cp-words dd{margin:2px 0 0;font-size:16px;line-height:1.5}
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

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from problems_data import GROUPS as STAGES, P as PROBLEMS  # noqa: E402
from problems_more1 import P1  # noqa: E402
from problems_more2 import P2  # noqa: E402
from problems_more3 import GROUPS_MORE, P3  # noqa: E402

# Journey stages first (scams last), then groups by type of work and situation (oto, 20 December 2026).
GROUPS = [g for g in STAGES if g[0] != 'scam'] + GROUPS_MORE + [g for g in STAGES if g[0] == 'scam']
PROBLEMS = PROBLEMS + P1 + P2 + P3

# The passport problem, with its country rules (PASSPORT above), opens the 'docs' group.
PASSPORT_P = ('passport', 'docs', 'Someone is keeping my passport', 'Paspor saya ditahan orang lain',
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
     ['help', 'tc', 'ask', 'wiz'])
P = []
for _g in GROUPS:
    if _g[0] == 'docs':
        P.append(PASSPORT_P)
    P += [x for x in PROBLEMS if x[1] == _g[0]]

import countries as CTRY  # noqa: E402
RULES, PLACES, EMERG = CTRY.load(SITE)
CP = {cc: [x for x in P if CTRY.matches(RULES[cc], x[0])] for cc, *_ in CTRY.COUNTRIES}  # country pages
N_ALL = len(P) + sum(len(v) for v in CP.values())

TXT = {
    'kicker': t('Legal Clinic · Get help', 'Klinik Hukum · Cari bantuan'),
    'h1': t('1001 common problems: what to do', '1001 masalah yang sering terjadi: apa yang harus dilakukan'),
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


GICON = {'before': 'home', 'leaving': 'agency', 'pay': 'wages', 'work': 'job', 'docs': 'passport', 'health': 'sick',
         'job': 'status', 'law': 'arrest', 'home': 'home', 'after': 'family', 'family': 'family', 'scam': 'abuse',
         'domestic': 'home', 'care': 'sick', 'farm': 'job', 'sea': 'agency', 'factory': 'job', 'trainee': 'agency',
         'women': 'family', 'undoc': 'status'}
TOP = ['passport', 'wages', 'home', 'abuse', 'sick', 'status']  # quick links: the problems asked about most
WORDS = [  # terms used on the page, explained once (oto's rule: never assume the reader knows a term)
    ('KBRI, KJRI', 'the Indonesian embassy (Kedutaan Besar) and consulate (Konsulat Jenderal) in the country where you are.',
     'Kedutaan Besar dan Konsulat Jenderal Republik Indonesia di negara tempat anda berada.'),
    ('KP2MI', 'the Indonesian government ministry for the protection of migrant workers. Call 0800 1000 in Indonesia, +62 21 2924 4800 from abroad, or WhatsApp 0811 8080 141.',
     'Kementerian Pelindungan Pekerja Migran Indonesia. Hubungi 0800 1000 di Indonesia, +62 21 2924 4800 dari luar negeri, atau WhatsApp 0811 8080 141.'),
    ('P3MI', 'the licensed Indonesian placement agency that recruits and sends workers abroad.',
     'Perusahaan Penempatan Pekerja Migran Indonesia, agensi berizin yang merekrut dan memberangkatkan pekerja ke luar negeri.'),
    ('Dinas Tenaga Kerja (Disnaker)', 'the manpower office of your regency or city in Indonesia.', 'kantor ketenagakerjaan di kabupaten atau kota anda di Indonesia.'),
    ('BPJS Ketenagakerjaan', 'the Indonesian social security office that pays benefits after work accidents and death. Call 175.',
     'badan jaminan sosial ketenagakerjaan Indonesia yang membayar santunan bila terjadi kecelakaan kerja dan kematian. Hubungi 175.'),
    ('SPLP', 'a travel document the embassy can give you to go home when you have no passport (Surat Perjalanan Laksana Paspor).',
     'dokumen perjalanan yang dapat diberikan KBRI atau KJRI agar anda bisa pulang bila tidak memegang paspor (Surat Perjalanan Laksana Paspor).'),
]
TXT['lede'] = t('For migrant workers and their families: %d common problems on this page, from before you leave to after you return, and %d more on the pages for 14 countries where Indonesians work, %d in all. Search, or tap a stage, a type of work or a country, then tap your problem to see plain steps and where to get help.' % (len(P), N_ALL - len(P), N_ALL),
                'Untuk pekerja migran dan keluarganya: %d masalah yang sering terjadi di halaman ini, sejak sebelum berangkat sampai setelah pulang, dan %d lagi di halaman untuk 14 negara tempat orang Indonesia bekerja, seluruhnya %d. Cari, atau ketuk sebuah tahap, jenis pekerjaan, atau negara, lalu ketuk masalah anda untuk melihat langkah-langkah sederhana dan tempat meminta bantuan.' % (len(P), N_ALL - len(P), N_ALL))
TXT['ctry'] = t('In the country where you work', 'Di negara tempat anda bekerja')
TXT['find'] = t('Find your problem', 'Cari masalah anda')
TXT['most'] = t('Asked most often', 'Paling sering ditanyakan')
TXT['stages'] = t('By stage', 'Menurut tahap')
TXT['types'] = t('By type of work and situation', 'Menurut jenis pekerjaan dan keadaan')
TXT['words'] = t('Words used on this page', 'Istilah yang dipakai di halaman ini')
TXT['nores'] = t('Nothing found. Try another word, or ask IMR in your own words.', 'Tidak ditemukan. Coba kata lain, atau tanyakan kepada Tanya IMR dengan kata-kata anda sendiri.')
TXT['ph'] = t('For example: passport, salary, visa', 'Contoh: paspor, gaji, visa')
PTITLE = {x[0]: x[2] for x in P}
MORE = {g[0] for g in GROUPS_MORE}

body = ['<section class="cp" data-pn-skip>',
        '<p class="cp-small" style="margin:0;letter-spacing:.14em;text-transform:uppercase">%s</p>' % TXT['kicker'],
        '<h1>%s</h1>' % TXT['h1'],
        '<p class="lede">%s</p>' % TXT['lede'],
        '<p class="cp-sos"><b>%s</b> %s <a href="/help/#danger">%s</a></p>' % (TXT['sos'], TXT['sos2'], TXT['sosl']),
        '<label class="cp-find" for="cp-q">%s</label><input id="cp-q" type="search" autocomplete="off" data-ph-en="%s" data-ph-id="%s" placeholder="%s">' % (
            TXT['find'], TXT['ph'], ID[TXT['ph']], TXT['ph']),
        '<p id="cp-none" hidden>%s</p>' % TXT['nores'],
        '<div id="cp-nav"><h2 class="cp-sub">%s</h2><ul class="cp-jump">%s</ul>' % (TXT['most'], ''.join('<li><a href="#%s">%s</a></li>' % (k, PTITLE[k]) for k in TOP)),
        '<h2 class="cp-sub">%s</h2><ul class="cp-jump">%s</ul>' % (TXT['stages'], ''.join(
            '<li><a href="#g-%s">%s <span class="n" data-noi18n>%d</span></a></li>' % (g, t(en, id_), sum(1 for x in P if x[1] == g)) for g, en, id_ in GROUPS if g not in MORE)),
        '<h2 class="cp-sub">%s</h2><ul class="cp-jump">%s</ul>' % (TXT['types'], ''.join(
            '<li><a href="#g-%s">%s <span class="n" data-noi18n>%d</span></a></li>' % (g, t(en, id_), sum(1 for x in P if x[1] == g)) for g, en, id_ in GROUPS if g in MORE)),
        '<h2 class="cp-sub">%s</h2><ul class="cp-jump">%s</ul>' % (TXT['ctry'], ''.join(
            '<li><a href="/legal-clinic/problems/%s/">%s <span class="n" data-noi18n>%d</span></a></li>' % (cc.lower(), t(en, id_), len(CP[cc])) for cc, en, id_, *_ in CTRY.COUNTRIES)),
        '<details class="cp-words"><summary>%s</summary><dl>%s</dl></details></div>' % (TXT['words'], ''.join(
            '<dt data-noi18n>%s</dt><dd>%s</dd>' % (w, t(en, id_)) for w, en, id_ in WORDS))]
for g, gen, gid in GROUPS:
    body.append('<h2 class="cp-g" id="g-%s">%s</h2>' % (g, gen))
    for pid, grp, en, id_, intro, intro_id, steps, ks in [x for x in P if x[1] == g]:
        t(en, id_)
        if intro:
            t(intro, intro_id)
        b = ['<details class="cp-p" id="%s" data-g="%s"><summary><span class="i">%s</span><span>%s</span></summary><div class="b">' % (pid, g, svg(GICON[g] if pid != 'passport' else 'passport'), en),
             '<p style="margin:0">%s</p>' % intro if intro else '',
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
  // Open the problem named in the address (#passport, #wages ...).
  function open() {
    var h = (location.hash || "").slice(1), el = h && document.getElementById(h);
    if (!el) return;
    if (el.classList.contains("cp-c")) { var p = el.closest(".cp-p"); if (p) p.open = true; }
    if (el.tagName === "DETAILS") el.open = true;
  }
  window.addEventListener("hashchange", open);
  open();
  // Search: matches the words shown (English or Indonesian), the steps included, ignoring accents and case.
  var q = document.getElementById("cp-q"), none = document.getElementById("cp-none"), nav = document.getElementById("cp-nav");
  var items = [].slice.call(document.querySelectorAll(".cp-p")), heads = [].slice.call(document.querySelectorAll(".cp-g"));
  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, ""); }
  function run() {
    var words = norm(q.value).split(/\\s+/).filter(Boolean), shown = 0;
    items.forEach(function (d) {
      var txt = norm(d.textContent), ok = words.every(function (w) { return txt.indexOf(w) >= 0; });
      d.hidden = !ok; if (ok) shown++;
    });
    heads.forEach(function (h) { var g = h.id.slice(2); h.hidden = !items.some(function (d) { return d.getAttribute("data-g") === g && !d.hidden; }); });
    none.hidden = shown > 0; nav.hidden = words.length > 0;
  }
  q.addEventListener("input", run);
  function ph() { q.placeholder = q.getAttribute(document.documentElement.lang === "id" ? "data-ph-id" : "data-ph-en"); }
  new MutationObserver(ph).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  ph();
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

# ---------------- Country pages: /legal-clinic/problems/<cc>/ ----------------
CT = {
    'back': t('All common problems', 'Semua masalah yang sering terjadi'),
    'rule': t('What IMR\'s databases record for this country', 'Yang dicatat basis data IMR untuk negara ini'),
    'local': t('Where to get help', 'Tempat meminta bantuan'),
    'emb': t('The Indonesian embassy or consulate', 'Perwakilan Republik Indonesia'),
    'more': t('More free legal assistance in this country', 'Bantuan hukum gratis lainnya di negara ini'),
    'gen': t('This problem in general', 'Masalah ini secara umum'),
    'lh': t('Local help', 'Bantuan setempat'),
    'em': t('Emergency numbers:', 'Nomor darurat:'),
    'note': t('The rules shown come from IMR\'s databases. They say what the law says, not what always happens, and laws change. Check with the embassy or free legal assistance before you act.',
              'Aturan yang ditampilkan berasal dari basis data IMR. Aturan itu menyatakan apa kata hukum, bukan apa yang selalu terjadi, dan hukum dapat berubah. Tanyakan kepada perwakilan RI atau layanan bantuan hukum gratis sebelum bertindak.'),
    'others': t('Other countries', 'Negara lain'),
}
for cc, cen, cid, rep_en, rep_id in CTRY.COUNTRIES:
    t(cen, cid)
    probs = CP[cc]
    ctitle = t('Common problems in %s: what to do' % cen, 'Masalah yang sering terjadi di %s: apa yang harus dilakukan' % cid)
    cdesc = t('%d common problems of Indonesian migrant workers in %s, each with the rule there as IMR\'s databases record it, plain steps, and where to get help.' % (len(probs), cen),
              '%d masalah yang sering dialami pekerja migran Indonesia di %s, masing-masing dengan aturan di sana menurut basis data IMR, langkah sederhana, dan tempat meminta bantuan.' % (len(probs), cid))
    url = 'https://theimr.org/legal-clinic/problems/%s/' % cc.lower()
    h = re.sub(r'<title>.*?</title>', '<title>%s · Institute for Migrant Rights</title>' % ctitle, head, count=1)
    t('%s · Institute for Migrant Rights' % ctitle, '%s · Institute for Migrant Rights' % ID[ctitle])
    h = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + cdesc.replace('\\', ''), h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + cdesc, h, count=1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + ctitle, h, count=1)
    h = h.replace('https://theimr.org/legal-clinic/problems/"', url + '"')
    em = EMERG.get(cc)
    sos = ('<p class="cp-sos"><b>%s</b> %s %s</p>' % (TXT['sos'], CT['em'], ', '.join(
        '<a href="%s:%s" data-noi18n>%s</a> (<span>%s</span>)' % ('sms' if x[3:] == ['sms'] else 'tel', x[0], x[0], t(x[1], x[2])) for x in em['n'] if x[3:] != ['info'])) if em else
           '<p class="cp-sos"><b>%s</b> %s <a href="/help/#danger">%s</a></p>' % (TXT['sos'], TXT['sos2'], TXT['sosl']))
    lh = ['<div class="cp-law" id="local-help"><h2>%s</h2>' % CT['local'],
          '<h3>%s</h3><p style="margin:0">%s</p>' % (CT['emb'], t('Contact %s.' % rep_en, 'Hubungi %s.' % rep_id))]
    for p in PLACES.get(cc, []):
        tel = ''.join('<a href="tel:%s" data-noi18n>%s</a> ' % (x.replace(' ', ''), x) for x in p.get('tel', []))
        wa = ''.join('<a href="https://wa.me/%s" data-noi18n>WhatsApp %s</a> ' % (re.sub(r'\D', '', x), x) for x in p.get('wa', []))
        web = ('<a href="%s" data-noi18n>%s</a>' % (p['web'], re.sub(r'^https?://(www\.)?', '', p['web']).rstrip('/'))) if p.get('web') else ''
        lh.append('<h3 data-noi18n>%s</h3><p style="margin:0">%s</p><p class="cp-small" style="margin:4px 0 0">%s%s%s</p>' % (
            p['n'], t(p['d'], p['d_id']), tel, wa, web))
    lh.append(links(['help', 'now']).replace('/legal-help/"', '/legal-help/?country=%s"' % cc) + '</div>')
    cb = ['<section class="cp" data-pn-skip>',
          '<p class="cp-small" style="margin:0;letter-spacing:.14em;text-transform:uppercase"><a href="/legal-clinic/problems/">%s</a></p>' % CT['back'],
          '<h1>%s</h1>' % ctitle, '<p class="lede">%s</p>' % cdesc, sos,
          '<p class="cp-small">%s</p>' % CT['note'],
          '<label class="cp-find" for="cp-q">%s</label><input id="cp-q" type="search" autocomplete="off" data-ph-en="%s" data-ph-id="%s" placeholder="%s">' % (
              TXT['find'], TXT['ph'], ID[TXT['ph']], TXT['ph']),
          '<p id="cp-none" hidden>%s</p>' % TXT['nores'],
          '<div id="cp-nav"><ul class="cp-jump"><li><a href="#local-help">%s</a></li>%s</ul>' % (CT['lh'], ''.join(
              '<li><a href="#g-%s">%s <span class="n" data-noi18n>%d</span></a></li>' % (g, en, sum(1 for x in probs if x[1] == g))
              for g, en, id_ in GROUPS if any(x[1] == g for x in probs))),
          ''.join(lh), '</div>']
    for g, gen, gid in GROUPS:
        gp = [x for x in probs if x[1] == g]
        if not gp:
            continue
        cb.append('<h2 class="cp-g" id="g-%s">%s</h2>' % (g, gen))
        for pid, grp, en, id_, intro, intro_id, steps, ks in gp:
            rr = []
            for r in CTRY.matches(RULES[cc], pid):
                gi_ = (r.get('gi') if r.get('gi') and r.get('gi') != r['g'] else CTRY.GI.get(r['g'], r['g']))
                if gi_.startswith(cen + ' '):
                    gi_ = cid + gi_[len(cen):]
                gl = t(r['g'], gi_)
                rr.append('<li><b>%s</b> <span class="cp-small">(<span>%s</span>)</span>: <span>%s</span> <span class="cp-src" data-noi18n>%s</span></li>' % (
                    t(r['f'], r['fi']), gl, t(r['v'], r['vi']), CTRY.SRC_FIX.get((cc, r['f']), r['s'])))
            cb.append(''.join([
                '<details class="cp-p" id="%s" data-g="%s"><summary><span class="i">%s</span><span>%s</span></summary><div class="b">' % (pid, g, svg(GICON[g] if pid != 'passport' else 'passport'), en),
                '<div class="cp-law"><h3 style="margin-top:0">%s</h3><ul style="margin:0;padding-left:20px">%s</ul></div>' % (CT['rule'], ''.join(rr)),
                '<h3>%s</h3><ol>%s</ol>' % (TXT['what'], ''.join('<li>%s</li>' % t(a, b) for a, b in steps)),
                '<div class="cp-btns"><a href="#local-help">%s</a><a href="/legal-clinic/problems/#%s">%s</a></div></div></details>' % (CT['lh'], pid, CT['gen'])]))
    cb += ['<div class="cp-law" style="margin-top:24px"><h2>%s</h2><ul class="cp-jump">%s</ul></div>' % (CT['others'], ''.join(
               '<li><a href="/legal-clinic/problems/%s/">%s</a></li>' % (c2.lower(), e2) for c2, e2, *_ in CTRY.COUNTRIES if c2 != cc)),
           '<p class="cp-small" style="margin-top:24px">%s</p>' % TXT['disc'], '</section>']
    cpage = h.replace('</head>', CSS + '</head>', 1) + '\n'.join(cb) + '\n' + foot.replace('</body>', SCRIPT + '</body>', 1)
    os.makedirs(os.path.join(SITE, 'legal-clinic', 'problems', cc.lower()), exist_ok=True)
    open(os.path.join(SITE, 'legal-clinic', 'problems', cc.lower(), 'index.html'), 'w', encoding='utf-8').write(cpage)
print('wrote %d country pages; %d problems in all' % (len(CTRY.COUNTRIES), N_ALL))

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
