#!/usr/bin/env python3
"""Publish step: write a check page for every IMR certificate and the Open Badges files.

Runs in the Netlify build after tools/imr_mark/run.py (so it does not mark the
certificate PDFs, and the /v/ folder already exists). It needs no secret: the
credentials were signed beforehand by tools/certificates/issue.py.

Writes:
  /v/<ID>/                 check page (status, details, signature check in the browser)
  /v/<ID>/credential.json  the Open Badges 3.0 credential, readable
  /v/<ID>/credential.jwt   the same, signed by IMR (what badge wallets and verifiers read)
  /v/<ID>/certificate.pdf  the printed certificate, when records/certificates/pdf/<ID>.pdf exists
  /certificates/           how IMR certificates work + "check an ID" box
  /certificates/issuer.json, jwks.json, achievements/<programme>.json, badge-internship.png
"""
import html as H
import json
import shutil
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "publish"))
import certcommon as C  # noqa: E402

E = H.escape

CSS = """<style>
.cert-kicker{font-family:Figtree,system-ui,sans-serif;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#6d625a}
.cert-sub{font-style:italic;color:#6d625a;margin:0}
.cert-status{display:flex;gap:20px;align-items:center;background:#fff;border:1px solid #E2D6C2;border-left:6px solid #1E6B4A;border-radius:12px;padding:18px 22px;margin:24px 0}
.cert-status.no{border-left-color:#8F4422}.cert-status.demo{border-left-color:#A88A4E}
.cert-status .big{font-family:Figtree,system-ui,sans-serif;font-weight:700;font-size:20px;color:#1E6B4A}
.cert-status.no .big{color:#8F4422}.cert-status.demo .big{color:#7A5E2A}
.cert-status .big span{font-weight:400;color:#6d625a;font-size:16px}
.cert-status p{margin:4px 0 0}
.cert-status .id{font-style:italic;color:#6d625a;font-size:15px}
.cert-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:26px;align-items:start}
.cert-table{border-collapse:collapse;width:100%;font-family:Figtree,system-ui,sans-serif;font-size:15px;background:#fff;border:1px solid #E2D6C2;border-radius:12px;overflow:hidden}
.cert-table th,.cert-table td{text-align:left;padding:10px 14px;border-top:1px solid #E2D6C2;vertical-align:top}
.cert-table tr:first-child th,.cert-table tr:first-child td{border-top:0}
.cert-table th{width:36%;font-weight:600;color:#6d625a}
.cert-table th small{display:block;font-weight:400;font-style:italic;font-size:13px}
.cert-table td{overflow-wrap:anywhere}
@media (max-width:480px){.cert-table th,.cert-table td{display:block;width:auto}.cert-table td{border-top:0;padding-top:2px}}
.cert-name{font-family:'Libre Caslon Display','Caslon Display',Georgia,serif;font-size:23px}
.cert-side{background:#fff;border:1px solid #E2D6C2;border-radius:12px;padding:16px 18px;font-family:Figtree,system-ui,sans-serif;font-size:14.5px}
.cert-side img{display:block;margin:0 auto 10px}
.cert-btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
.cert-btn{font-family:Figtree,system-ui,sans-serif;font-size:15px;font-weight:600;border:1.5px solid #2A211B;border-radius:999px;padding:8px 17px;text-decoration:none;color:#2A211B;background:transparent;cursor:pointer}
.cert-btn.li{border-color:#0A66C2;color:#0A66C2}
.cert-sig{font-family:Figtree,system-ui,sans-serif;margin-top:10px}.cert-sig.ok{color:#1E6B4A}.cert-sig.no{color:#8F4422}
.cert-signers{display:flex;gap:34px;flex-wrap:wrap;font-family:Figtree,system-ui,sans-serif;font-size:14.5px}
.cert-signers b{font-size:17px;display:block}
.cert-check{display:flex;gap:10px;flex-wrap:wrap;margin:10px 0}
.cert-check input{font-family:Figtree,system-ui,sans-serif;font-size:16px;padding:9px 14px;border:1.5px solid #2A211B;border-radius:999px;background:#fff;min-width:230px;letter-spacing:.05em;text-transform:uppercase}
.cert-tech{font-family:Figtree,system-ui,sans-serif;font-size:14px}
.cert-tech code{font-size:12.5px;word-break:break-all}
@media (max-width:760px){.cert-grid{grid-template-columns:1fr}.cert-status{flex-direction:column;align-items:flex-start;gap:10px}}
</style>"""

TICK = ('<svg width="60" height="60" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="none" stroke="#1E6B4A" stroke-width="2"/>'
        '<circle cx="32" cy="32" r="24" fill="#1E6B4A"/><path d="M20 33 l8 8 l16 -18" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CROSS = ('<svg width="60" height="60" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="none" stroke="#8F4422" stroke-width="2"/>'
         '<circle cx="32" cy="32" r="24" fill="#8F4422"/><path d="M23 23 L41 41 M41 23 L23 41" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/></svg>')
DEMO = ('<svg width="60" height="60" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="none" stroke="#A88A4E" stroke-width="2"/>'
        '<text x="32" y="40" text-anchor="middle" font-family="Figtree,sans-serif" font-size="22" font-weight="700" fill="#A88A4E">?</text></svg>')

CHECK_FORM = """<form class="cert-check" onsubmit="var v=this.querySelector('input').value.trim().toUpperCase().split(' ').join('');if(v){location.href='/v/'+encodeURIComponent(v)+'/';}return false;">
<input aria-label="Certificate ID" placeholder="C1-001-7K4Q" autocomplete="off"><button class="cert-btn" type="submit">Check · Periksa</button></form>"""

# Checks IMR's RS256 signature on credential.jwt inside the reader's browser (WebCrypto), against
# the public key IMR publishes at /certificates/jwks.json, and that the signed text matches this page.
SIG_JS = """<script>
(function(){
  var box=document.getElementById('cert-sig'); if(!box||!(window.crypto&&crypto.subtle)) return;
  function b64u(s){s=s.replace(/-/g,'+').replace(/_/g,'/');while(s.length%4)s+='=';var b=atob(s),a=new Uint8Array(b.length);for(var i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a;}
  function say(ok,t){box.className='cert-sig '+(ok?'ok':'no');box.innerHTML=t;}
  Promise.all([fetch('credential.jwt').then(function(r){return r.text();}),fetch('/certificates/jwks.json').then(function(r){return r.json();})]).then(function(x){
    var jwt=x[0].trim(),p=jwt.split('.'),key=(x[1].keys||[])[0];
    return crypto.subtle.importKey('jwk',{kty:'RSA',n:key.n,e:key.e,alg:'RS256',ext:true},{name:'RSASSA-PKCS1-v1_5',hash:'SHA-256'},false,['verify']).then(function(k){
      return crypto.subtle.verify('RSASSA-PKCS1-v1_5',k,b64u(p[2]),new TextEncoder().encode(p[0]+'.'+p[1]));
    }).then(function(ok){
      var body=JSON.parse(new TextDecoder().decode(b64u(p[1])));
      var same=body.credentialSubject&&body.credentialSubject.identifier&&body.credentialSubject.identifier[0].identityHash===box.getAttribute('data-name');
      if(ok&&same) say(true,'<strong>Digital signature valid.</strong> IMR&#39;s signature on this badge was checked in your browser just now. <i>Tanda tangan digital sah.</i>');
      else say(false,'<strong>Signature check failed.</strong> Please write to secretariat@theimr.org. <i>Pemeriksaan tanda tangan gagal.</i>');
    });
  }).catch(function(){say(false,'The digital signature could not be checked from this browser. The details above still come from IMR&#39;s register.');});
})();
</script>"""


def linkedin(row, p):
    issued = C.date(row["issued"])
    q = {"startTask": "CERTIFICATION_NAME", "name": f"{p['name']}, Cohort {row['cohort']}",
         "organizationName": C.ORG, "issueYear": issued.year, "issueMonth": issued.month,
         "certUrl": C.check_url(row["id"]), "certId": row["id"]}
    return "https://www.linkedin.com/profile/add?" + urllib.parse.urlencode(q)


def status_box(row, p):
    st = row["status"]
    if st == "withdrawn":
        when = f" on {C.nice(row['withdrawn_on'])}" if row["withdrawn_on"] else ""
        when_id = f" pada {C.nice(row['withdrawn_on'], 'id')}" if row["withdrawn_on"] else ""
        return (f'<div class="cert-status no">{CROSS}<div><div class="big">Withdrawn <span>· Dicabut</span></div>'
                f'<p>IMR issued this certificate but withdrew it{when}. It is no longer valid.</p>'
                f'<p class="id">IMR pernah menerbitkan sertifikat ini, tetapi mencabutnya{when_id}. Sertifikat ini tidak berlaku lagi.</p></div></div>')
    if st == "demo":
        return (f'<div class="cert-status demo">{DEMO}<div><div class="big">Sample only <span>· Contoh saja</span></div>'
                '<p>This page shows how a certificate check looks. It was not issued to a real person.</p>'
                '<p class="id">Halaman ini menunjukkan tampilan pemeriksaan sertifikat. Sertifikat ini tidak diberikan kepada orang sungguhan.</p></div></div>')
    return (f'<div class="cert-status">{TICK}<div><div class="big">Valid certificate <span>· Sertifikat sah</span></div>'
            f'<p>The {C.ORG} issued this certificate to the person named below. These details come from IMR&#39;s own register.</p>'
            '<p class="id">Institute for Migrant Rights menerbitkan sertifikat ini untuk orang yang namanya tercantum di bawah. '
            'Rincian ini berasal dari catatan IMR sendiri.</p></div></div>')


def check_page(row, has_pdf):
    p = C.PROGRAMMES[row["programme"]]
    cid = row["id"]
    skills = " · ".join(E(s.strip()[:1].upper() + s.strip()[1:]) for s in row["skills"].split(";") if s.strip())
    skills_id = " · ".join(E(s.strip()[:1].upper() + s.strip()[1:]) for s in row["skills_id"].split(";") if s.strip())
    rows = [
        ("Awarded to", "Diberikan kepada", f'<span class="cert-name">{E(row["name"])}</span>'
         + (f'<br>{E(row["study"])}' if row["study"] else "")),
        ("Programme", "Program", f'{E(p["name"])}, Cohort {E(row["cohort"])}<br><i>{E(p["name_id"])}, Angkatan {E(row["cohort"])}</i>'),
        ("Dates", "Tanggal", f'{C.span(row)}<br><i>{C.span(row, "id")}</i>'),
        ("Track", "Jalur", f'{E(row["track"])}<br><i>{E(row["track_id"])}</i>'),
        ("Work done", "Hasil kerja", f'{E(row["work"])}<br><i>{E(row["work_id"])}</i>'),
        ("Hours", "Jam kerja", f'About {E(row["hours"])} hours · <i>sekitar {E(row["hours"])} jam</i>'),
        ("Skills", "Kompetensi", f'{skills}<br><i>{skills_id}</i>'),
        ("Issued", "Diterbitkan", f'{C.nice(row["issued"])}, {E(row["place"])} · No. {E(row["number"])}'),
    ]
    if row["supervisor"]:
        rows.insert(6, ("Supervised by", "Pembimbing", E(row["supervisor"])))
    if row["grade"] in C.GRADES:
        g, gi = C.GRADES[row["grade"]]
        rows.insert(7, ("Assessment", "Penilaian", f'<b>{g}</b> · <i>{gi}</i><br><span style="font-size:13px;color:#6d625a">'
                        'Supervisor&#39;s overall assessment, from IMR&#39;s written evaluation · penilaian umum pembimbing</span>'))
    if row["honour"] in C.HONOURS:
        h, hi = C.HONOURS[row["honour"]]
        note = ("For the quality of the work, with an overall assessment of excellent · untuk mutu hasil kerja, dengan penilaian umum istimewa" if row["honour"] == "distinction"
                else "For effort and contribution, chosen by the supervisors, at most two interns per cohort · untuk usaha dan kontribusi, dipilih para pembimbing, paling banyak dua peserta per angkatan")
        rows.insert(8, ("Special recognition", "Penghargaan", f'<b>{h}</b> · <i>{hi}</i><br><span style="font-size:13px;color:#6d625a">{note}</span>'))
    work = C.links(row)
    if work:
        rows.append(("Work you can see", "Hasil kerja yang bisa dilihat",
                     "<br>".join(f'<a href="{E(u)}">{E(u.replace("https://", ""))}</a>' for u in work)
                     + '<br><span style="font-size:13px;color:#6d625a">Items on theimr.org that credit this person · '
                       '<i>entri di theimr.org yang mencantumkan nama orang ini</i></span>'))
    table = '<table class="cert-table">' + "".join(
        f'<tr><th>{a}<small>{b}</small></th><td>{c}</td></tr>' for a, b, c in rows) + "</table>"
    btns = []
    if has_pdf:
        btns.append('<a class="cert-btn" href="certificate.pdf">Download PDF</a>')
    if row["status"] == "valid":
        btns.append(f'<a class="cert-btn li" href="{E(linkedin(row, p))}" rel="noopener">Add to LinkedIn</a>')
    side = (f'<div class="cert-side"><img src="/certificates/badge-internship.png" alt="IMR seal" width="120" height="120">'
            f'<b>Open Badge</b> · <span>digital certificate</span><br>'
            '<span>This certificate is also a signed digital badge in the international Open Badges 3.0 format, '
            'which badge wallets, universities and employers can read and check.</span>'
            f'<div id="cert-sig" class="cert-sig" data-name="{E(row["name"])}">Checking IMR&#39;s digital signature…</div>'
            f'<div class="cert-btns">{"".join(btns)}</div></div>')
    signers = "".join(f'<div><b>{E(n)}</b>{E(r)} · <i>{E(ri)}</i></div>' for n, r, ri in C.SIGNERS)
    co = C.cosigner(row)
    if co:
        signers += f'<div><b>{E(co[0])}</b>{E(co[1])}, {E(co[2])} · <i>co-signer · turut menandatangani</i></div>'

    body = (CSS + '<div data-noi18n>'
            f'<div class="cert-kicker">Certificate check · Periksa sertifikat</div>'
            f'<h1 style="margin:6px 0 2px">{E(p["title"])}</h1>'
            f'<p class="cert-sub">{E(p["title_id"])} · ID {E(cid)}</p>'
            + status_box(row, p)
            + f'<div class="cert-grid"><div>{table}</div>{side}</div>'
            f'<h2>Signed by · Ditandatangani oleh</h2><div class="cert-signers">{signers}</div>'
            f'<h2>What this programme is · Tentang program ini</h2><p>{E(p["description"])}</p>'
            f'<p><i>{E(p["description_id"])}</i></p>'
            '<p><a href="/internship/">How the internship works: selection, supervision and assessment</a> · '
            '<a href="/internship/#id"><i>Cara kerja program magang</i></a></p>'
            '<h2>Check another certificate · Periksa sertifikat lain</h2>'
            '<p>Type the ID printed under the QR code on the certificate.</p>' + CHECK_FORM +
            '<p>If a certificate you were shown does not match this page, or its ID is not found, please write to '
            '<a href="mailto:secretariat@theimr.org">secretariat@theimr.org</a> with the ID. '
            '<a href="/certificates/">How IMR certificates work</a>.</p>'
            '<details class="cert-tech"><summary>Technical details (for verifiers)</summary>'
            f'<p>Credential: <a href="credential.json">credential.json</a> · signed VC-JWT (RS256): '
            f'<a href="credential.jwt">credential.jwt</a> · issuer: <a href="/certificates/issuer.json">issuer.json</a> · '
            f'public key: <a href="/certificates/jwks.json">jwks.json</a></p></details>'
            '</div>' + (SIG_JS if row["status"] != "withdrawn" else ""))
    title = f"Certificate {cid}" + ("" if row["status"] != "demo" else " (sample)")
    from pagekit import make_page
    make_page(f"v/{cid}", C.check_url(cid), title,
              f"Check an {C.ORG} certificate: {p['title']}, ID {cid}.", body,
              extra_head='<meta name="robots" content="noindex">\n')


def info_page(n):
    body = (CSS + '<div data-noi18n>'
            '<div class="cert-kicker">Certificates · Sertifikat</div>'
            '<h1 style="margin:6px 0 10px">How IMR certificates work</h1>'
            '<p>Every certificate IMR gives, for example to the interns of each cohort, has its own ID and QR code. '
            'Scanning the code, or typing the ID below, opens a page on theimr.org that shows what the certificate says, '
            'who signed it, and whether it is still valid.</p>'
            '<p><i>Setiap sertifikat dari IMR, misalnya untuk peserta magang setiap angkatan, memiliki nomor ID dan kode QR sendiri. '
            'Pindai kodenya, atau ketik ID-nya di bawah, untuk membuka halaman di theimr.org yang menunjukkan isi sertifikat, '
            'siapa yang menandatanganinya, dan apakah sertifikat itu masih berlaku.</i></p>'
            '<h2>Check a certificate · Periksa sertifikat</h2>' + CHECK_FORM +
            '<h2>A digital badge too</h2>'
            '<p>Each certificate is also issued as a digital badge in Open Badges 3.0, the open international format for '
            'digital certificates (1EdTech). The badge is signed with IMR&#39;s key, so badge wallets, universities and employers '
            'can check it without contacting us. Holders can add it to LinkedIn from their check page.</p>'
            '<p>For verifiers: issuer profile <a href="/certificates/issuer.json">issuer.json</a>, '
            'public key <a href="/certificates/jwks.json">jwks.json</a>. Each check page links its own signed credential.</p>'
            '<p>How interns are chosen, supervised and assessed: <a href="/internship/">the IMR internship</a>.</p>'
            '<h2>Privacy</h2><p>A check page shows only what the printed certificate itself says. Check pages are hidden from '
            'search engines and are not listed anywhere, so a page can only be opened by someone who has the ID.</p>'
            f'<p style="font-size:14px;color:#6d625a">Questions: <a href="mailto:secretariat@theimr.org">secretariat@theimr.org</a></p>'
            '</div>')
    from pagekit import make_page
    make_page("certificates", f"{C.SITE_URL}/certificates/", "How IMR certificates work",
              "Check that an Institute for Migrant Rights certificate is genuine: type its ID or scan its QR code. "
              "IMR certificates are also signed Open Badges 3.0.", body)


INTERN_EN = [
    ("What it is", """<p>A twelve-week research internship on IMR's open databases, <i>Migration Jurisprudence from the South</i>: court decisions and laws on migrant workers from more than 120 countries. It is done remotely, 8 to 10 hours a week, in a small group of about 8 to 12 interns. It is unpaid, and IMR never charges a fee.</p>"""),
    ("Dates", """<p><b>Cohort 2:</b> applications by Sunday 18 April 2027 · internship from Monday 17 May to Friday 6 August 2027.</p>
<p><b>Cohort 1:</b> internship from 18 January to 9 April 2027. Applications have closed.</p>
<p>If you would like to start before May, you can join now as an assistant: <a href="/support/volunteer/">sign up here</a>.</p>"""),
    ("How interns are chosen", """<p>By a written task, not an interview. Applicants send a one-page CV, a motivation of up to 200 words, and a plain summary (about 150 words) of one decision from <a href="/court-decisions/">theimr.org/court-decisions/</a> with a link to its official source. IMR scores every application with the same written rubric.</p>"""),
    ("What interns do", """<p>Each intern works in one track tied to the databases: checking records against official sources, coding decisions a second time so IMR can measure how reliable its coding is, writing plain-language summaries, watching for new laws and rules, reviewing translations, or following up what happened after a case.</p>"""),
    ("Supervision", """<p>Every intern has a named supervisor from IMR's research staff, gets feedback on each batch of work, and has their work reviewed before it is published.</p>"""),
    ("Assessment", """<p>At the end, the intern writes a short final report (what they did, what they found, what could be better), and the supervisor fills in IMR's written evaluation: accuracy, use of primary sources, reliability, clarity of writing and teamwork. The evaluation gives an overall assessment: <b>satisfactory</b>, <b>good</b>, <b>very good</b> or <b>excellent</b>.</p>
<p>A certificate is given to interns who complete their track and agreed hours, hand in the final report, and receive at least "satisfactory".</p>"""),
    ("Special recognition", """<p>Two kinds of special recognition are printed on the certificate and shown on its check page. An intern can receive both, and in some cohorts no one receives one.</p>
<p><b>With Distinction</b>, for the quality of the work. An intern receives it when all of these hold:</p>
<ul><li>the overall assessment is "excellent", which on the evaluation form needs the top score (4 out of 4) on all five points: accuracy, use of primary sources, reliability, clarity of writing and teamwork;</li>
<li>every batch of work was handed in by its agreed date, or a new date was agreed beforehand;</li>
<li>the final report was handed in on time.</li></ul>
<p><b>Outstanding Contributor</b>, for effort and contribution. A supervisor nominates the intern in writing, with reasons, and the supervisors and the Executive Director decide together. The intern must have completed the track with an overall assessment of at least "very good", and done at least two of these:</p>
<ul><li>delivered clearly more than the agreed task (for example, a quarter more items) within the agreed 8 to 10 hours a week, without lowering accuracy;</li>
<li>found an error, a gap or a new official source that improved the databases;</li>
<li>regularly helped other interns, for example by explaining a source or a rule of the codebook;</li>
<li>took on a hard task by choice, such as a language, a country or a court with few published decisions.</li></ul>
<p>At most two interns per cohort receive it (one in a cohort of fewer than eight). Working longer hours does not count: it rewards what was achieved and shared, not time spent.</p>"""),
    ("What interns receive", """<ul><li>A certificate signed by IMR's Executive Director and the Chair of its Advisory Board, with an ID and QR code that open its <a href="/certificates/">check page</a>.</li>
<li>The same certificate as a signed digital badge (Open Badges 3.0) that can be added to LinkedIn.</li>
<li>With their consent, their name on each item they gathered, linked from the check page, so anyone can see the work itself.</li>
<li>A letter for their university (surat keterangan) and, on request, a reference letter from their supervisor.</li></ul>"""),
    ("Rules that protect people", """<p>Interns never see Legal Clinic submissions or the personal data of people who ask IMR for help, and they do not give legal advice. IMR treats states neutrally: the data compares law and does not rank countries.</p>"""),
]
INTERN_ID = [
    ("Apa ini", """<p>Program magang riset selama dua belas minggu pada basis data terbuka IMR, <i>Pandangan Hukum Migrasi dari Dunia Berkembang</i>: putusan pengadilan dan peraturan tentang pekerja migran dari lebih dari 120 negara. Program ini dijalankan dari jarak jauh, 8 sampai 10 jam per minggu, dalam kelompok kecil berisi sekitar 8 sampai 12 peserta. Program ini tidak berbayar, dan IMR tidak pernah memungut biaya.</p>"""),
    ("Jadwal", """<p><b>Angkatan 2:</b> pendaftaran paling lambat Minggu, 18 April 2027 · magang Senin, 17 Mei sampai Jumat, 6 Agustus 2027.</p>
<p><b>Angkatan 1:</b> magang 18 Januari sampai 9 April 2027. Pendaftaran sudah ditutup.</p>
<p>Jika anda ingin mulai sebelum Mei, anda dapat bergabung sekarang sebagai asisten: <a href="/support/volunteer/?lang=id">daftar di sini</a>.</p>"""),
    ("Cara seleksi", """<p>Melalui tugas tertulis, tanpa wawancara. Pendaftar mengirim CV satu halaman, motivasi paling banyak 200 kata, dan ringkasan sederhana (sekitar 150 kata) atas satu putusan dari <a href="/court-decisions/">theimr.org/court-decisions/</a> beserta tautan ke sumber resminya. IMR menilai setiap pendaftaran dengan rubrik tertulis yang sama.</p>"""),
    ("Tugas peserta", """<p>Setiap peserta bekerja pada satu jalur yang terkait dengan basis data: memeriksa catatan terhadap sumber resmi, mengode ulang putusan agar IMR dapat mengukur keandalan pengodeannya, menulis ringkasan dengan bahasa sederhana, memantau peraturan baru, memeriksa terjemahan, atau menelusuri apa yang terjadi setelah suatu perkara.</p>"""),
    ("Pendampingan", """<p>Setiap peserta memiliki pembimbing dari tim peneliti IMR, menerima masukan atas setiap kelompok pekerjaan, dan hasil kerjanya diperiksa sebelum diterbitkan.</p>"""),
    ("Penilaian", """<p>Di akhir program, peserta menulis laporan akhir singkat (apa yang dikerjakan, apa yang ditemukan, apa yang dapat diperbaiki), dan pembimbing mengisi formulir evaluasi tertulis IMR: ketelitian, penggunaan sumber primer, keandalan, kejelasan tulisan, dan kerja sama. Evaluasi ini menghasilkan penilaian umum: <b>cukup</b>, <b>baik</b>, <b>sangat baik</b>, atau <b>istimewa</b>.</p>
<p>Sertifikat diberikan kepada peserta yang menyelesaikan jalur dan jam kerja yang disepakati, menyerahkan laporan akhir, dan memperoleh penilaian paling rendah "cukup".</p>"""),
    ("Penghargaan khusus", """<p>Ada dua jenis penghargaan khusus yang dicetak pada sertifikat dan ditampilkan di halaman pemeriksaannya. Seorang peserta dapat menerima keduanya, dan pada beberapa angkatan mungkin tidak ada yang menerimanya.</p>
<p><b>Dengan Pujian</b> (With Distinction), untuk mutu hasil kerja. Peserta menerimanya bila semua syarat berikut terpenuhi:</p>
<ul><li>penilaian umumnya "istimewa", yang pada formulir evaluasi mensyaratkan nilai tertinggi (4 dari 4) pada kelima butir: ketelitian, penggunaan sumber primer, keandalan, kejelasan tulisan, dan kerja sama;</li>
<li>setiap kelompok pekerjaan diserahkan paling lambat pada tanggal yang disepakati, atau tanggal baru telah disepakati sebelumnya;</li>
<li>laporan akhir diserahkan tepat waktu.</li></ul>
<p><b>Kontributor Terbaik</b> (Outstanding Contributor), untuk usaha dan kontribusi. Seorang pembimbing mengusulkan peserta secara tertulis beserta alasannya, lalu para pembimbing dan Direktur Eksekutif memutuskannya bersama. Peserta harus telah menyelesaikan jalurnya dengan penilaian umum paling rendah "sangat baik", dan melakukan paling sedikit dua hal berikut:</p>
<ul><li>menyelesaikan pekerjaan yang jelas lebih banyak daripada tugas yang disepakati (misalnya seperempat lebih banyak entri) dalam 8 sampai 10 jam per minggu yang disepakati, tanpa mengurangi ketelitian;</li>
<li>menemukan kesalahan, kekosongan, atau sumber resmi baru yang memperbaiki basis data;</li>
<li>secara rutin membantu peserta lain, misalnya dengan menjelaskan suatu sumber atau aturan dalam buku kode (codebook);</li>
<li>atas pilihannya sendiri mengambil tugas yang sulit, seperti bahasa, negara, atau pengadilan yang sedikit menerbitkan putusan.</li></ul>
<p>Paling banyak dua peserta per angkatan menerimanya (satu peserta bila angkatannya kurang dari delapan orang). Jam kerja yang lebih panjang tidak dihitung: penghargaan ini menghargai apa yang dicapai dan dibagikan, bukan lamanya waktu.</p>"""),
    ("Yang diterima peserta", """<ul><li>Sertifikat yang ditandatangani Direktur Eksekutif IMR dan Ketua Dewan Penasihat, dengan ID dan kode QR yang membuka <a href="/certificates/">halaman pemeriksaannya</a>.</li>
<li>Sertifikat yang sama dalam bentuk lencana digital bertanda tangan (Open Badges 3.0) yang dapat ditambahkan ke LinkedIn.</li>
<li>Dengan persetujuan peserta, namanya dicantumkan pada setiap entri yang ia kumpulkan, dengan tautan dari halaman pemeriksaan, sehingga siapa pun dapat melihat hasil kerjanya.</li>
<li>Surat keterangan untuk kampus dan, bila diminta, surat rekomendasi dari pembimbing.</li></ul>"""),
    ("Aturan yang melindungi orang", """<p>Peserta tidak pernah melihat pengaduan ke Klinik Hukum atau data pribadi orang yang meminta bantuan IMR, dan tidak memberikan nasihat hukum. IMR bersikap netral terhadap negara: data ini membandingkan hukum dan tidak memeringkat negara.</p>"""),
]


def internship_page():
    def sec(items):
        ids = {"Special recognition": "recognition", "Penghargaan khusus": "penghargaan"}
        return "".join((f'<h2 id="{ids[h]}">' if h in ids else "<h2>") + f"{h}</h2>{b}" for h, b in items)
    body = (CSS + '<div data-noi18n>'
            '<div class="cert-kicker">Internship · Program magang</div>'
            '<h1 style="margin:6px 0 4px">The IMR internship</h1>'
            '<p class="cert-sub">How interns are chosen, supervised and assessed · '
            '<a href="#id">Baca dalam bahasa Indonesia</a></p>'
            + sec(INTERN_EN) +
            '<p>To apply, email <a href="mailto:secretariat@theimr.org">secretariat@theimr.org</a> with the subject '
            '"IMR internship: [your university]".</p>'
            '<hr style="margin:40px 0;border:0;border-top:1px solid #E2D6C2">'
            '<h1 id="id" style="margin:6px 0 4px">Program magang IMR</h1>'
            '<p class="cert-sub">Cara peserta dipilih, dibimbing, dan dinilai</p>'
            + sec(INTERN_ID) +
            '<p>Untuk mendaftar, kirim surel ke <a href="mailto:secretariat@theimr.org">secretariat@theimr.org</a> dengan subjek '
            '"Magang IMR: [nama kampus]".</p></div>')
    from pagekit import make_page
    make_page("internship", f"{C.SITE_URL}/internship/", "The IMR internship",
              "IMR's twelve-week remote research internship on migrant worker law: selection by written task, "
              "a named supervisor, written assessment, and a verifiable certificate. Cohort 2: 17 May to 6 August 2027, apply by 18 April 2027.",
              body)


def main():
    out = C.SITE / "certificates"
    (out / "achievements").mkdir(parents=True, exist_ok=True)
    shutil.copy(C.DATA / "badge-internship.png", out / "badge-internship.png")
    (out / "issuer.json").write_text(json.dumps(C.issuer_profile(), indent=2, ensure_ascii=False), encoding="utf-8")
    jwk = json.loads(C.PUBLIC_KEY.read_text(encoding="utf-8"))
    (out / "jwks.json").write_text(json.dumps({"keys": [jwk]}, indent=2), encoding="utf-8")
    made, skipped = 0, []
    seen = set()
    for row in C.rows():
        if row["programme"] not in seen:
            seen.add(row["programme"])
            ach = {"@context": C.CONTEXT, **C.achievement(row)}
            (out / "achievements" / f"{C.PROGRAMMES[row['programme']]['slug']}.json").write_text(
                json.dumps(ach, indent=2, ensure_ascii=False), encoding="utf-8")
        jwt = C.ISSUED / f"{row['id']}.jwt"
        if not jwt.exists():
            skipped.append(row["id"])
            continue
        pdf = C.PDF / f"{row['id']}.pdf"
        check_page(row, pdf.exists())
        d = C.SITE / "v" / row["id"]
        shutil.copy(jwt, d / "credential.jwt")
        shutil.copy(C.ISSUED / f"{row['id']}.json", d / "credential.json")
        if pdf.exists():
            shutil.copy(pdf, d / "certificate.pdf")
        made += 1
    info_page(made)
    internship_page()
    note = f"; not signed yet, so no page: {', '.join(skipped)}" if skipped else ""
    print(f"Certificates: {made} check page(s) under /v/, info page /certificates/{note}")


if __name__ == "__main__":
    main()
