#!/usr/bin/env python3
"""Write current database counts into the annual report (report.html, report-id.html).

Counts come straight from the repository data, so every biweekly refresh can rerun this.
Usage: python3 refresh_counts.py /path/to/compmigrationlaw "1 December 2026" "1 Desember 2026" 2026.12
Then print report.html and report-id.html to PDF (A4, backgrounds on).
"""
import collections
import csv
import os
import re
import sys

REPO, DATE_EN, DATE_ID, NEXT = sys.argv[1:5]
HERE = os.path.dirname(os.path.abspath(__file__))

dec = list(csv.DictReader(open(os.path.join(REPO, 'data/court-decisions/decisions.csv'), encoding='utf-8')))
N = len(dec)
COUNTRIES = len(set(d['country'] for d in dec))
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
nl = list(csv.DictReader(open(os.path.join(REPO, 'data/migration-law/national-laws.csv'), encoding='utf-8')))
NL, NL_STATES = len(nl), len(set(r['s'] for r in nl))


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
    t = sub(r'(?s)<p class="cite">.*?</p>',
            '<p class="cite">Institute for Migrant Rights (2026). <i>Migration Jurisprudence from the South: databases of migration and labor law</i> [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24389324</p>', t)
    open(path, 'w', encoding='utf-8').write(t)


update(os.path.join(HERE, 'report.html'), 'en')
update(os.path.join(HERE, 'report-id.html'), 'id')
print(f'decisions {N}, countries {COUNTRIES}, norms {NORMS}, national laws {NL} from {NL_STATES} states')
