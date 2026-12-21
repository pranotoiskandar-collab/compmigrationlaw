#!/usr/bin/env python3
"""Write current database counts into the annual report (report.html, report-id.html).

Counts come straight from the repository data, so every biweekly refresh can rerun this.
Usage: python3 refresh_counts.py /path/to/compmigrationlaw "1 December 2026" "1 Desember 2026" 2026.12
Then print report.html and report-id.html to PDF (A4, backgrounds on) as
imr-annual-report-2026.pdf and imr-laporan-tahunan-2026.pdf, and put the IMR seal
and watermark on them (same mark as every download on theimr.org):
    python3 refresh_counts.py --mark /path/to/compmigrationlaw
The site build marks any unmarked PDF anyway; this step marks the copies that go
to Drive and email too. Copy the marked PDFs to site/materials/files/.
"""
import collections
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) == 3 and sys.argv[1] == '--mark':
    import subprocess
    pdfs = [os.path.join(HERE, f) for f in ('imr-annual-report-2026.pdf', 'imr-laporan-tahunan-2026.pdf')]
    subprocess.run([sys.executable, os.path.join(sys.argv[2], 'tools/imr_mark/mark.py')] + [p for p in pdfs if os.path.exists(p)], check=True)
    sys.exit(0)
REPO, DATE_EN, DATE_ID, NEXT = sys.argv[1:5]

dec = list(csv.DictReader(open(os.path.join(REPO, 'data/court-decisions/decisions.csv'), encoding='utf-8')))
N = len(dec)
# countries only: X* codes are regional and international bodies (same rule as the website)
COUNTRIES = len(set(d['country'] for d in dec if len(d['country']) == 2 and not d['country'].startswith('X')))
tier = collections.Counter(d['tier'] for d in dec)
status = collections.Counter(d['status'] for d in dec)
forum = collections.Counter(d['forum'] for d in dec if d['tier'] == 'national')
reg = collections.Counter(d['region'] for d in dec)
REGIONS = [  # key, EN, ID, count
    ('asia', 'Asia', 'Asia', reg['asia']),
    ('africa', 'Africa', 'Afrika', reg['africa']),
    ('americas', 'Americas', 'Amerika', reg['latam'] + reg['americas']),
    ('pacific', 'Pacific', 'Pasifik', reg['pacific']),
    ('intl', 'UN and global bodies', 'PBB dan badan global', reg['intl']),
    ('europe', 'Europe (comparators)', 'Eropa (pembanding)', reg['europe']),
    ('me', 'Middle East and Gulf', 'Timur Tengah dan Teluk', reg['mideast'] + reg['gulf']),
]
REGIONS.sort(key=lambda r: -r[3])
norms = list(csv.DictReader(open(os.path.join(REPO, 'data/migration-law/migration-norms.csv'), encoding='utf-8')))
NORMS = len(norms)
NT = collections.Counter(r['tier'] for r in norms)  # G global, R regional, N national, P key reports
nl = list(csv.DictReader(open(os.path.join(REPO, 'data/migration-law/national-laws.csv'), encoding='utf-8')))
NL, NL_STATES = len(nl), len(set(r['s'] for r in nl))
# countries of origin compared on the nine questions (codings.csv: one row per country and feature)
ORIGIN = len(set(r['country'] for r in csv.DictReader(open(os.path.join(REPO, 'data/countries-of-origin/codings.csv'), encoding='utf-8'))))
# free legal assistance directory: entries and countries in site/legal-help/places.js
_lh = open(os.path.join(REPO, 'site/legal-help/places.js'), encoding='utf-8').read()
_places = _lh[_lh.index('places:'):]
_codes = re.findall(r'\{\s*c:\s*"([A-Z]{2})"', _places)
HELP, HELP_C = len(_codes), len(set(c for c in _codes if not c.startswith('X')))  # XB = cross-border entries
WORDS_EN = {8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve'}
WORDS_ID = {8: 'delapan', 9: 'sembilan', 10: 'sepuluh', 11: 'sebelas', 12: 'dua belas'}


def en(n):
    return f'{n:,}'


def idn(n):
    return f'{n:,}'.replace(',', '.')


def bars(lang):
    top = REGIONS[0][3]
    out = ['<div class="bars">']
    for _, e, i, n in REGIONS:
        w = round(100 * n / top, 1)
        w = '100' if w == 100 else f'{w}'
        out.append(f'<div class="bar"><span>{e if lang == "en" else i}</span><div class="t"><i style="width:{w}%"></i></div>'
                   f'<span class="n">{(en if lang == "en" else idn)(n)}</span></div>')
    out.append('</div>')
    return '\n'.join(out)


def sub(pat, rep, t, count=0):
    t2, k = re.subn(pat, rep, t, count=count)
    if not k:
        raise SystemExit(f'pattern not found: {pat}')
    return t2


def update(path, lang):
    t = open(path, encoding='utf-8').read()
    f = en if lang == 'en' else idn
    num = r'[0-9][0-9.,]*'
    t = sub(r'(?s)<div class="bars">.*?</div>\n</div>', lambda m: bars(lang), t, 1)
    if lang == 'en':
        t = sub(rf'publishes {num} court decisions on migrants from {num} countries, an atlas of {num} global',
                f'publishes {f(N)} court decisions on migrants from {COUNTRIES} countries, an atlas of {NORMS} global', t)
        t = sub(rf'<b>{num}</b><span>court decisions on migrants from {num} countries',
                f'<b>{f(N)}</b><span>court decisions on migrants from {COUNTRIES} countries', t)
        t = sub(rf'<b>{num}</b><span>global, regional and national norms', f'<b>{NORMS}</b><span>global, regional and national norms', t)
        t = sub(rf'Decisions by region, [^(]*\(n = {num}\)', f'Decisions by region, {DATE_EN} (n = {f(N)})', t)
        t = sub(rf'National courts</td><td>{num}</td></tr><tr><td>Regional bodies</td><td>{num}</td></tr><tr><td>International courts and UN treaty bodies</td><td>{num}<',
                f'National courts</td><td>{f(tier["national"])}</td></tr><tr><td>Regional bodies</td><td>{f(tier["regional"])}</td></tr><tr><td>International courts and UN treaty bodies</td><td>{f(tier["international"])}<', t)
        t = sub(rf'Among national courts, {num} decisions come from countries of destination and {num} from',
                f'Among national courts, {f(forum["destination"])} decisions come from countries of destination and {f(forum["origin"])} from', t)
        t = sub(rf'summaries</td><td>{num}</td></tr><tr><td>Candidates listed for checking</td><td>{num}<',
                f'summaries</td><td>{f(status["S"])}</td></tr><tr><td>Candidates listed for checking</td><td>{f(status["C"])}<', t)
        t = sub(rf'<td>{num} norms across three tiers \(([^)]*)\), with ratifications in {num} countries; a separate table of {num} national migration laws from {num} states',
                lambda m: f'<td>{NORMS} norms across three tiers ({m.group(1)}), with ratifications in 187 countries; a separate table of {f(NL)} national migration laws from {NL_STATES} states', t)
        t = sub(rf'<td>{num} decisions from {num} countries, with summaries', f'<td>{f(N)} decisions from {COUNTRIES} countries, with summaries', t)
        t = sub(r'<p class="note">Figures counted from [^<]*</p>',
                f'<p class="note">Figures counted from the published data on {DATE_EN}; they will be archived in data release {NEXT}.</p>', t)
        t = sub(r'<h3><span class="num">4</span>[^<]*</h3><p>[^<]*</p>',
                '<h3><span class="num">4</span>Publish the data papers</h3><p>The first versioned releases are archived on Zenodo with a permanent identifier (DOI). Next comes publishing two papers that describe the collection.</p>', t)
    else:
        t = sub(rf'menerbitkan {num} putusan pengadilan tentang pekerja migran dari {num} negara, atlas {num} norma',
                f'menerbitkan {f(N)} putusan pengadilan tentang pekerja migran dari {COUNTRIES} negara, atlas {NORMS} norma', t)
        t = sub(rf'<b>{num}</b><span>putusan pengadilan tentang pekerja migran dari {num} negara',
                f'<b>{f(N)}</b><span>putusan pengadilan tentang pekerja migran dari {COUNTRIES} negara', t)
        t = sub(rf'<b>{num}</b><span>norma global', f'<b>{NORMS}</b><span>norma global', t)
        t = sub(rf'Putusan menurut kawasan, [^(]*\(n = {num}\)', f'Putusan menurut kawasan, {DATE_ID} (n = {f(N)})', t)
        t = sub(rf'Pengadilan nasional</td><td>{num}</td></tr><tr><td>Lembaga kawasan</td><td>{num}</td></tr><tr><td>Pengadilan internasional dan badan traktat PBB</td><td>{num}<',
                f'Pengadilan nasional</td><td>{f(tier["national"])}</td></tr><tr><td>Lembaga kawasan</td><td>{f(tier["regional"])}</td></tr><tr><td>Pengadilan internasional dan badan traktat PBB</td><td>{f(tier["international"])}<', t)
        t = sub(rf'nasional, {num} putusan berasal dari negara tujuan dan {num} dari',
                f'nasional, {f(forum["destination"])} putusan berasal dari negara tujuan dan {f(forum["origin"])} dari', t)
        t = sub(rf'ringkasan</td><td>{num}</td></tr><tr><td>Kandidat yang menunggu pemeriksaan</td><td>{num}<',
                f'ringkasan</td><td>{f(status["S"])}</td></tr><tr><td>Kandidat yang menunggu pemeriksaan</td><td>{f(status["C"])}<', t)
        t = sub(rf'<td>{num} norma pada tiga tingkat \(([^)]*)\), dengan data ratifikasi di {num} negara; serta tabel tersendiri berisi {num} undang-undang migrasi nasional dari {num} negara',
                lambda m: f'<td>{NORMS} norma pada tiga tingkat ({m.group(1)}), dengan data ratifikasi di 187 negara; serta tabel tersendiri berisi {f(NL)} undang-undang migrasi nasional dari {NL_STATES} negara', t)
        t = sub(rf'<td>{num} putusan dari {num} negara, dengan ringkasan', f'<td>{f(N)} putusan dari {COUNTRIES} negara, dengan ringkasan', t)
        t = sub(r'<p class="note">Angka dihitung dari [^<]*</p>',
                f'<p class="note">Angka dihitung dari data yang diterbitkan per {DATE_ID} dan akan diarsipkan dalam rilis data {NEXT}.</p>', t)
        t = sub(r'<h3><span class="num">4</span>[^<]*</h3><p>[^<]*</p>',
                '<h3><span class="num">4</span>Menerbitkan makalah data</h3><p>Rilis berversi kami telah diarsipkan di Zenodo dengan pengenal permanen (DOI). Langkah berikutnya adalah menerbitkan dua makalah yang menjelaskan himpunan data tersebut.</p>', t)
    w = (WORDS_EN if lang == 'en' else WORDS_ID)[ORIGIN]
    if lang == 'en':
        t = sub(rf'\({num} global, {num} regional, {num} national, plus {num} key reports\)',
                f'({NT["G"]} global, {NT["R"]} regional, {NT["N"]} national, plus {NT["P"]} key reports)', t)
        t = sub(r'Checked line by line against the judgment</td><td>[^<]*<', f'Checked line by line against the judgment</td><td>{f(status["P"])}<', t)
        t = sub(r'a comparison of [a-z ]+ countries of origin', f'a comparison of {w} countries of origin', t)
        t = sub(rf'<td>{num} countries of origin compared', f'<td>{ORIGIN} countries of origin compared', t)
        t = sub(rf'<b>{num}</b><span>free legal assistance organisations in {num} countries', f'<b>{HELP}</b><span>free legal assistance organisations in {HELP_C} countries', t)
        t = sub(rf'<td>{num} organisations in {num} countries;', f'<td>{HELP} organisations in {HELP_C} countries;', t)
        t = sub(rf'directory of free legal assistance in {num} countries', f'directory of free legal assistance in {HELP_C} countries', t)
    else:
        t = sub(rf'\({num} global, {num} kawasan, {num} nasional, ditambah {num} laporan utama\)',
                f'({NT["G"]} global, {NT["R"]} kawasan, {NT["N"]} nasional, ditambah {NT["P"]} laporan utama)', t)
        t = sub(r'Diperiksa baris demi baris terhadap putusan</td><td>[^<]*<', f'Diperiksa baris demi baris terhadap putusan</td><td>{f(status["P"])}<', t)
        t = sub(r'perbandingan [a-z ]+ negara asal', f'perbandingan {w} negara asal', t)
        t = sub(rf'<td>{num} negara asal dibandingkan', f'<td>{ORIGIN} negara asal dibandingkan', t)
        t = sub(rf'<b>{num}</b><span>lembaga bantuan hukum gratis di {num} negara', f'<b>{HELP}</b><span>lembaga bantuan hukum gratis di {HELP_C} negara', t)
        t = sub(rf'<td>{num} lembaga di {num} negara;', f'<td>{HELP} lembaga di {HELP_C} negara;', t)
        t = sub(rf'direktori bantuan hukum gratis di {num} negara', f'direktori bantuan hukum gratis di {HELP_C} negara', t)
    t = sub(r'(?s)<p class="cite">.*?</p>',
            '<p class="cite">Institute for Migrant Rights (2026). <i>Migration Jurisprudence from the South: databases of migration and labor law</i> [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24389324</p>', t)
    open(path, 'w', encoding='utf-8').write(t)


update(os.path.join(HERE, 'report.html'), 'en')
update(os.path.join(HERE, 'report-id.html'), 'id')
print(f'decisions {N}, countries {COUNTRIES}, norms {NORMS}, national laws {NL} from {NL_STATES} states, '
      f'origin countries {ORIGIN}, legal assistance {HELP} in {HELP_C} countries')
