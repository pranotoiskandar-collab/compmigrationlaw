# One-page country sheets for workers going abroad, in English and Indonesian.
# Reads the repository's own data and writes, for each origin country and language:
#   site/country-sheets/<cc>-<lang>.pdf   A4, for printing
#   site/country-sheets/<cc>-<lang>.jpg   phone-width image, for WhatsApp
# plus site/country-sheets/index.html, the download page.
#
# Sources (nothing is typed in by hand except the plain-language wording in text.py):
#   data/countries-of-origin/codings.csv, protection.csv, laws-policies.csv
#   site/legal-help/places.js            (verified phone numbers only)
#   data/court-decisions/decisions.csv   (plain_en / plain_id summaries)
#
# Usage, from the repository root:
#   python3 build/country-sheets/build.py            # all countries
#   python3 build/country-sheets/build.py ID NP      # some countries
# Needs: python3 with qrcode (pip install qrcode), node with playwright.
import csv, datetime, html, io, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from text import COUNTRY_NAMES, FEATURES, LEVEL, MONTHS, T  # noqa: E402
sys.path.insert(0, os.path.join(HERE, '..', 'flyers'))
from taglines import TAGLINES  # noqa: E402  (country sheets carry tagline 4, for workers)

OUT = os.path.join(ROOT, 'site', 'country-sheets')
WORK = os.path.join(HERE, 'html')
ORDER = ['ID', 'PH', 'NP', 'BD', 'VN', 'IN', 'LK', 'PK']
LANGS = ['en', 'id']
SITE = 'https://theimr.org'

# Court decisions to show, chosen for relevance to people working abroad.
# Only decisions with status S or P, outcome "won" and both plain summaries are used;
# a country without a pick falls back to the newest qualifying origin-court decision.
CASE_PICKS = {
    'ID': ['mk-127-2023', 'mk-050-2013'],
    'PH': ['serrano-2009', 'sameer-2014'],
    'NP': ['np-welfare-fund-2020', 'np-free-visa-2019'],
}

# Help entries to show for Indonesia (the directory has 22; one page fits about seven).
ID_HELP = ['YLBHI', 'LBH Jakarta', 'LBH Bandung', 'SBMI', 'Migrant CARE', 'KP2MI']
# Indonesian names for the Indonesian sheet (the directory gives English names).
NAME_ID = {
    'YLBHI': 'YLBHI (Yayasan Lembaga Bantuan Hukum Indonesia), kantor pusat',
    'SBMI': 'SBMI (Serikat Buruh Migran Indonesia)',
    'KP2MI': 'KP2MI (Kementerian Pelindungan Pekerja Migran Indonesia)',
    'Indonesian embassies': 'KBRI dan KJRI di negara tujuan (Perlindungan WNI)',
}
COURT_ID = {
    'Constitutional Court of Indonesia': 'Mahkamah Konstitusi',
    'Supreme Court of the Philippines': 'Mahkamah Agung Filipina',
    'Supreme Court of Nepal': 'Mahkamah Agung Nepal',
}
CROSS_BORDER = {'Justice Without Borders': None, 'Indonesian embassies': 'ID'}


def esc(s):
    return html.escape(s or '', quote=True)


def read_csv(*p):
    with open(os.path.join(ROOT, *p), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def load_places():
    js = open(os.path.join(ROOT, 'site', 'legal-help', 'places.js'), encoding='utf-8').read()
    out = subprocess.run(['node', '-e', 'global.window={};eval(require("fs").readFileSync(0,"utf8"));'
                          'process.stdout.write(JSON.stringify(window.LEGAL_HELP))'],
                         input=js, capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def nice_date(d, lang):
    return f'{d.day} {MONTHS[lang][d.month - 1]} {d.year}'


def first_sentence(s):
    m = re.match(r'(.+?[.!?])(\s|$)', s or '')
    return m.group(1) if m else (s or '')


def web_label(u):
    u = re.sub(r'^https?://(www\.)?', '', u or '').rstrip('/')
    return u.split('/')[0] if len(u) > 34 else u


def qr_svg(url):
    import qrcode
    import qrcode.image.svg
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    buf = io.BytesIO(); img.save(buf)
    s = buf.getvalue().decode()
    s = re.sub(r'<\?xml[^>]*>', '', s)
    s = re.sub(r'width="[^"]*mm" height="[^"]*mm"', 'width="100%" height="100%"', s, count=1)
    return s


ICONS = {
    'coin': '<circle cx="12" cy="12" r="8"/><path d="M14.5 9.5c-.6-.9-1.5-1.3-2.5-1.3-1.4 0-2.5.8-2.5 1.9 0 2.7 5 1.4 5 4 0 1.1-1.1 1.9-2.5 1.9-1.1 0-2-.4-2.6-1.3M12 6.5v1.7M12 15.9v1.6"/>',
    'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M9.5 12h6M9.5 15h6M9.5 18h4"/>',
    'class': '<path d="M3 9l9-4 9 4-9 4z"/><path d="M7 11v4.5c1.5 1.3 3.2 2 5 2s3.5-.7 5-2V11M21 9v5"/>',
    'shield': '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    'phone': '<path d="M6.5 3.5h3l1.5 4-2 1.3a10 10 0 005.2 5.2l1.3-2 4 1.5v3a2 2 0 01-2 2A15 15 0 014.5 5.5a2 2 0 012-2z"/>',
    'scale': '<path d="M12 4v16M8 20h8M5 7h14M5 7l-2.5 6a2.5 2.5 0 005 0zM19 7l-2.5 6a2.5 2.5 0 005 0z"/>',
    'house': '<path d="M3.5 11L12 4l8.5 7"/><path d="M6 9.5V20h12V9.5"/><path d="M10 20v-5h4v5"/>',
    'flag': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
}


def icon(name, cls='ic'):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def pick_cases(cc, decisions):
    ok = {d['id']: d for d in decisions
          if d['country'] == cc and d['outcome'] == 'won' and d['status'] in ('S', 'P')
          and d['plain_en'] and d['plain_id']}
    picks = [ok[i] for i in CASE_PICKS.get(cc, []) if i in ok]
    if not picks and cc not in CASE_PICKS:
        picks = sorted((d for d in ok.values() if d['forum'] == 'origin'), key=lambda d: d['date'], reverse=True)[:2]
    return picks


def pick_help(cc, places):
    rows = [p for p in places if p['c'] == cc and not p.get('lbh')]
    if cc == 'ID':
        rows = [p for key in ID_HELP for p in places if p['c'] == 'ID' and p['n'].startswith(key)]
    for p in places:
        if p['c'] == 'XB':
            for key, only in CROSS_BORDER.items():
                if p['n'].startswith(key) and (only is None or only == cc):
                    rows.append(p)
    return rows


# Main laws to show, where the first three statutes in the file are not the right ones
# (BD: the 2012 trafficking Act was replaced in 2026; VN: the law on workers abroad comes first).
MAIN_LAWS = {
    'BD': ['bd-2013-overseas-employment-and-migrants-act-201', 'bd-2018-wage-earners-welfare-board-act-2018',
           'bd-2026-human-trafficking-and-migrant-smuggling'],
    'VN': ['vn-2020-law-on-vietnamese-workers-working-abroad', 'vn-2026-law-amending-the-law-on-vietnamese-guest',
           'vn-2019-labour-code-no-45-2019-qh14'],
}


def pick_laws(cc, laws):
    by_id = {r['id']: r for r in laws}
    picks = [by_id[i] for i in MAIN_LAWS.get(cc, []) if i in by_id]
    if len(picks) == 3:
        return picks
    rows = [r for r in laws if r['s'] == cc and r['type'] == 'statute' and 'repealed' not in r['title'].lower()]
    return rows[:3]


def law_title(r, lang):
    # The Indonesian sheet shows the official Indonesian title for Indonesian laws.
    if lang == 'id' and r['s'] == 'ID' and r['orig']:
        return r['orig']
    return r['title']


def approx(n, lang):
    # Rounded figure for print: exact below 20, then rounded down with a "+" when rounding cut something off.
    step = 1 if n < 20 else 10 if n < 200 else 50 if n < 1000 else 100
    r = n // step * step
    s = f'{r:,}'.replace(',', '.' if lang == 'id' else ',')
    return s + ('+' if r < n else '')


def counts(cc, data):
    laws = [r for r in data['laws'] if r['s'] == cc]
    new = [r for r in laws if (r['year'] or '')[:4].isdigit() and int(r['year'][:4]) >= 2024]
    agree = [r for r in data['instruments'] if r['level'] == 'bilateral' and cc in r['s'].split(',')]
    dec = [d for d in data['decisions'] if d['country'] == cc]
    return len(laws), len(new), len(agree), len(dec)


def pick_recent(cc, laws, skip):
    rows = [r for r in laws if r['s'] == cc and r['id'] not in skip and 'repealed' not in r['title'].lower() and (r['year'] or '')[:4].isdigit()
            and r['type'] in ('statute', 'regulation', 'guidance', 'policy')]
    # Prefer rules about work abroad (national or regional), newest first.
    key = re.compile(r'migra|overseas|abroad|foreign employment|emigra|luar negeri|placement|penempatan|recruit|'
                     r'deploy|seafar|welfare fund|return|trafficking|perdagangan orang', re.I)
    rel = [r for r in rows if key.search(' '.join((r['title'], r['orig'])))]
    rel = rel or [r for r in rows if key.search(r['topic'])]
    rows = rel or rows
    rows.sort(key=lambda r: (r['year'][:4], r['last_checked']), reverse=True)
    return rows[:2]


def short(s, n=120):
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + '…'


def sheet_body(cc, lang, data, today, logo):
    L = 0 if lang == 'en' else 1
    cname = COUNTRY_NAMES[cc][L]
    t = lambda k, **kw: T[k][L].format(**kw)
    cod = {r['feature']: r for r in data['codings'] if r['country'] == cc}
    cod.update({r['feature']: r for r in data['protection'] if r['country'] == cc})

    rows = []
    for key, ic, labels, ans in FEATURES:
        r = cod.get(key)
        if not r:
            continue
        v = int(r['value'])
        rows.append(
            f'<li class="f v{v}">{icon(ic)}<div><div class="fl"><b>{esc(labels[L])}</b>'
            f'<span class="lv"><i></i>{esc(LEVEL[v][L])}</span></div>'
            f'<p>{esc(ans[v][L])}</p></div></li>')

    main_laws = pick_laws(cc, data['laws'])
    laws = ''.join(f'<li>{esc(short(law_title(r, lang)))}</li>' for r in main_laws)
    recent = ''.join(f'<li>{esc(short(law_title(r, lang), 150))}' + ('' if r['year'][:4] in law_title(r, lang) else f' <em>({esc(r["year"][:4])})</em>') + '</li>'
                     for r in pick_recent(cc, data['laws'], {r['id'] for r in main_laws}))

    n_laws, n_new, n_agree, n_dec = counts(cc, data)
    stats = [(approx(n_laws, lang), t('st_laws')), (approx(n_new, lang), t('st_new')),
             (approx(n_agree, lang), t('st_agree')), (approx(n_dec, lang), t('st_dec', c=cname))]
    stats_html = ''.join(f'<div><b>{esc(n)}</b><span>{esc(s)}</span></div>' for n, s in stats)

    helps = []
    for p in pick_help(cc, data['places']):
        tel = ' · '.join(esc(x) for x in (p.get('tel') or [])[:2])
        d = first_sentence(p.get('d_id') if lang == 'id' and p.get('d_id') else p.get('d'))
        city = p.get('city_id') if lang == 'id' and p.get('city_id') else p.get('city')
        name = p['n']
        if lang == 'id':
            name = next((v for k, v in NAME_ID.items() if name.startswith(k)), name)
        if p['c'] == 'XB':
            city = None
        if city:
            city = city.split(',')[0]
        helps.append(
            f'<li><b>{esc(name)}</b>' + (f' <span class="city">{esc(city)}</span>' if city and cc == 'ID' else '') +
            (f'<div class="tel">{icon("phone", "ic s")}{tel}</div>' if tel else '') +
            (f'<div class="web">{esc(web_label(p.get("web")))}</div>' if p.get('web') else '') +
            f'<p>{esc(d)}</p></li>')
    has_phone = any(p.get('tel') for p in pick_help(cc, data['places']) if p['c'] == cc)
    help_none = '' if has_phone else f'<p class="none">{esc(t("help_none", c=cname))}</p>'

    cases = pick_cases(cc, data['decisions'])
    if cases:
        case_html = ''.join(
            f'<li><p>{esc(d["plain_" + lang])}</p><div class="cite">{esc(COURT_ID.get(d["court"], d["court"]) if lang == "id" else d["court"])}, {esc(d["date"][:4])} · {esc(d["citation"] if lang == "id" and d["citation"] else d["name"])}</div></li>'
            for d in cases)
        case_html = f'<ul class="cases">{case_html}</ul><p class="small">{esc(t("cases_note"))}</p>'
    else:
        case_html = f'<p class="none">{esc(t("cases_none", c=cname))}</p>'

    tips = ''.join(f'<li>{esc(x[L])}</li>' for x in T['tips'])
    lh = f'{SITE}/legal-help/' + ('?lang=id' if lang == 'id' else '')
    more = f'{SITE}/countries-of-origin/'

    return f'''<div class="page">
<header class="mast"><img src="{logo}" alt="IMR" width="50" height="47"><div><b>Institute for Migrant Rights</b><small>{esc(t("proj"))}</small></div><div class="tag">{esc(t("tag"))}</div></header>
<div class="ht">
  <h1>{esc(t("title", c=cname))}</h1>
  <p class="cs-tagline">{esc(TAGLINES[4][lang][0])}</p>
  <p class="sub">{esc(t("sub", c=cname))}</p>
</div>
<div class="stats">{stats_html}</div>
<div class="cols">
  <section class="law">
    <h2>{esc(t("law_h", c=cname))}</h2>
    <ul class="feat">{"".join(rows)}</ul>
    <p class="small">{esc(t("law_note"))}</p>
    <h3>{esc(t("laws_h"))}</h3>
    <ul class="laws">{laws}</ul>
    {f'<h3>{esc(t("recent_h"))}</h3><ul class="laws">{recent}</ul>' if recent else ''}
    <div class="tips">
      <h2>{esc(t("tips_h"))}</h2>
      <ol>{tips}</ol>
    </div>
  </section>
  <section class="side">
    <div class="help">
      <h2>{icon("phone", "ic h")}{esc(t("help_h"))}</h2>
      {help_none}
      <ul class="hl">{"".join(helps)}</ul>
      <p class="small">{esc(t("help_note"))}</p>
    </div>
    <div class="court">
      <h2>{icon("scale", "ic h")}{esc(t("cases_h"))}</h2>
      {case_html}
    </div>
  </section>
</div>
<footer class="foot">
  <div class="qr"><div class="code">{qr_svg(lh)}</div><div><b>{esc(t("qr_help"))}</b><span>theimr.org/legal-help</span></div></div>
  <div class="qr"><div class="code">{qr_svg(more)}</div><div><b>{esc(t("qr_more"))}</b><span>theimr.org/countries-of-origin</span></div></div>
  <div class="qr"><div class="code">{qr_svg(SITE + '/updates/')}</div><div><b>{esc(t("qr_updates"))}</b><span>theimr.org/updates</span></div></div>
  <p class="made"><b>{esc(t("disclaimer"))}</b> {esc(t("about"))} {esc(t("made", d=nice_date(today, lang)))}</p>
</footer>
</div>'''


FONTS = '''@font-face{{font-family:'Libre Caslon Display';src:url({f}/libre-caslon-display-latin.woff2) format('woff2')}}
@font-face{{font-family:Figtree;font-weight:300 900;src:url({f}/figtree-latin.woff2) format('woff2')}}
@font-face{{font-family:Figtree;font-weight:300 900;src:url({f}/figtree-latin-ext.woff2) format('woff2');unicode-range:U+0100-024F,U+1E00-1EFF}}'''


def sheet(cc, lang, data, today):
    # The print file that render.js turns into the PDF and the phone image (fonts from the site, no network).
    L = 0 if lang == 'en' else 1
    fonts = FONTS.format(f='../../../site/assets/fonts')
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(T["title"][L].format(c=COUNTRY_NAMES[cc][L]))}</title>
<style>{fonts}
html,body{{margin:0;background:#FBF6EC}}</style>
<link rel="stylesheet" href="../sheet.css">
</head><body><div class="cs">
{sheet_body(cc, lang, data, today, '../../../site/country-sheets/logo-b.png')}
</div></body></html>'''


def web_page(cc, lang, data, today, css):
    # Read-online page in the site's own frame (head, menu and footer of an existing page).
    L = 0 if lang == 'en' else 1
    tpl = open(os.path.join(ROOT, 'site', 'ai-use', 'index.html'), encoding='utf-8').read()
    head_end = tpl.index('</header>') + len('</header>')
    foot_start = tpl.index('<div class="imr-ridge"') if '<div class="imr-ridge"' in tpl else tpl.index('<footer')
    top, bottom = tpl[:head_end], tpl[foot_start:]
    cname = COUNTRY_NAMES[cc][L]
    title = T['title'][L].format(c=cname)
    url = f'{SITE}/country-sheets/{cc.lower()}-{lang}.html'
    desc = T['sub'][L].format(c=cname) + ('. One page, free to print and share.' if L == 0 else '. Satu halaman, bebas dicetak dan dibagikan.')
    top = re.sub(r'<html lang="[^"]*"', f'<html lang="{lang}"', top, count=1)
    top = re.sub(r'<title>.*?</title>', f'<title>{esc(title)} · IMR</title>', top, flags=re.S)
    top = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + esc(desc), top)
    top = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + esc(title), top)
    top = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + esc(desc), top)
    top = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + url, top)
    top = top.replace('https://theimr.org/ai-use/', url)
    top = re.sub(r'<script type="application/ld\+json">.*?</script>',
                 '<script type="application/ld+json">' + json.dumps({
                     "@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url,
                     "description": desc, "inLanguage": lang,
                     "license": "https://creativecommons.org/licenses/by/4.0/",
                     "publisher": {"@type": "Organization", "name": "Institute for Migrant Rights"}}) + '</script>',
                 top, count=1, flags=re.S)
    other = 'id' if lang == 'en' else 'en'
    w = WEB[lang]
    bar = (f'<nav class="cs-bar" data-noi18n aria-label="{esc(w["nav"])}"><a href="/country-sheets/">← {esc(w["all"])}</a>'
           f'<a class="cs-b" href="{cc.lower()}-{lang}.pdf" download data-goatcounter-click="country-sheet-{cc.lower()}-{lang}-pdf">{esc(w["pdf"])}</a>'
           f'<a class="cs-b" href="{cc.lower()}-{lang}.jpg" data-goatcounter-click="country-sheet-{cc.lower()}-{lang}-png">{esc(w["img"])}</a>'
           f'<a href="{cc.lower()}-{other}.html" hreflang="{other}" lang="{other}">{esc(WEB[other]["other"])}</a></nav>')
    body = f'''
<main class="wrap" id="main" style="max-width:920px;margin:0 auto;padding:24px 16px 32px">
<style>{FONTS.format(f='/assets/fonts')}
{css}
.cs-bar{{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:0 auto 16px;max-width:860px;font-family:Figtree,system-ui,sans-serif;font-size:15px}}
.cs-bar a{{color:#8F4422}}
.cs-bar .cs-b{{display:inline-block;padding:6px 12px;border:1.5px solid #8F4422;border-radius:99px;text-decoration:none;font-weight:600}}
</style>
{bar}
<div class="cs web" lang="{lang}" data-noi18n data-pn-skip>
{sheet_body(cc, lang, data, today, 'logo-b.png')}
</div>
</main>
'''
    return top + body + bottom


WEB = {
    'en': {'nav': 'Country sheet', 'all': 'All country sheets', 'pdf': 'Download PDF (A4)',
           'img': 'Image for WhatsApp', 'other': 'Read in English'},
    'id': {'nav': 'Lembar negara', 'all': 'Semua lembar negara', 'pdf': 'Unduh PDF (A4)',
           'img': 'Gambar untuk WhatsApp', 'other': 'Baca dalam bahasa Indonesia'},
}


def index_page(done, today):
    # Uses the head, header and footer of an existing site page so the look follows the site.
    tpl = open(os.path.join(ROOT, 'site', 'ai-use', 'index.html'), encoding='utf-8').read()
    head_end = tpl.index('</header>') + len('</header>')
    foot_start = tpl.index('<div class="imr-ridge"') if '<div class="imr-ridge"' in tpl else tpl.index('<footer')
    top, bottom = tpl[:head_end], tpl[foot_start:]
    title = 'Country sheets to print and share'
    desc = ('One-page sheets for people going abroad to work: what the law of their country says, '
            'where to get free help, and court decisions that helped workers. In English and Indonesian.')
    top = re.sub(r'<title>.*?</title>', f'<title>{title} · Institute for Migrant Rights</title>', top, flags=re.S)
    top = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + desc, top)
    top = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + title, top)
    top = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + desc, top)
    top = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>https://theimr.org/country-sheets/', top)
    top = top.replace('https://theimr.org/ai-use/', 'https://theimr.org/country-sheets/')
    top = re.sub(r'<script type="application/ld\+json">.*?</script>',
                 '<script type="application/ld+json">' + json.dumps({
                     "@context": "https://schema.org", "@type": "WebPage", "name": title,
                     "url": "https://theimr.org/country-sheets/", "description": desc,
                     "inLanguage": ["en", "id"], "license": "https://creativecommons.org/licenses/by/4.0/"}) + '</script>',
                 top, count=1, flags=re.S)
    cards = []
    for cc in [c for c in ORDER if c in done]:
        en = COUNTRY_NAMES[cc][0].replace('the ', '')
        links = ' '.join(
            f'<a class="cs-btn" href="{cc.lower()}-{lg}.html" lang="{lg}">{"Read in English" if lg == "en" else "Baca dalam bahasa Indonesia"}</a>'
            f'<a class="cs-btn alt" href="{cc.lower()}-{lg}.pdf" download data-goatcounter-click="country-sheet-{cc.lower()}-{lg}-pdf">PDF</a>'
            f'<a class="cs-btn alt" href="{cc.lower()}-{lg}.jpg" data-goatcounter-click="country-sheet-{cc.lower()}-{lg}-png">'
            f'{"Image for WhatsApp" if lg == "en" else "Gambar untuk WhatsApp"}</a>'
            for lg in LANGS)
        cards.append(f'<li class="cs-card"><a href="{cc.lower()}-en.jpg"><img src="{cc.lower()}-en-thumb.jpg" alt="{esc(en)}" loading="lazy" width="300" height="424"></a>'
                     f'<h3>{esc(en)}</h3><div class="cs-links">{links}</div></li>')
    body = f'''
<main class="wrap" style="max-width:1120px;margin:0 auto;padding:40px 20px 24px">
<style>
.cs-intro{{max-width:760px;font-size:18px;line-height:1.55}}
.cs-grid{{list-style:none;padding:0;margin:28px 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:22px}}
.cs-card{{background:#FBF6EC;border:1px solid #DCCDB4;border-radius:10px;padding:14px}}
.cs-card img{{width:100%;height:auto;display:block;border:1px solid #DCCDB4;border-radius:4px}}
.cs-card h3{{margin:12px 0 8px;font-size:19px}}
.cs-links{{display:flex;flex-wrap:wrap;gap:6px}}
.cs-btn{{display:inline-block;font-size:13.5px;font-weight:600;padding:6px 11px;border-radius:99px;background:transparent;color:#8F4422!important;border:1.5px solid #8F4422;text-decoration:none}}
.cs-btn.alt{{border-width:1px;font-weight:500}}
.cs-how{{max-width:760px;font-size:16px;line-height:1.55}}
</style>
<h1>{title}</h1>
<p class="cs-intro">One page for each country. Each sheet says, in plain words, what the law of the worker's own country promises before departure and while abroad, lists free help with checked phone numbers, and summarises court decisions that helped workers. Read them here, print them, or send them on WhatsApp.</p>
<ul class="cs-grid">{"".join(cards)}</ul>
<div class="cs-how">
<h2>Where the content comes from</h2>
<p>The sheets are made automatically from our open data: the <a href="/countries-of-origin/">Countries of Origin</a> database (law), the <a href="/legal-help/">Find legal assistance</a> directory (help, with phone numbers only where checked), and <a href="/court-decisions/">Court Decisions</a> (summaries). The short answers restate the database codes in everyday words; the database pages give the legal sources. This is general information, not legal advice.</p>
<p>Last made on: <span data-noi18n>{today.isoformat()}</span></p>
<p>Free to copy, print and share under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. To suggest a correction, <a href="/contact.html">write to us</a>.</p>
</div>
</main>
'''
    return top + body + bottom


def i18n_block():
    # Indonesian strings for the download page, added to the site switch (assets/lang.js).
    d = {
        'Country sheets to print and share': 'Lembar negara untuk dicetak dan dibagikan',
        "One page for each country. Each sheet says, in plain words, what the law of the worker's own country promises before departure and while abroad, lists free help with checked phone numbers, and summarises court decisions that helped workers. Read them here, print them, or send them on WhatsApp.":
            'Satu halaman untuk setiap negara. Setiap lembar menjelaskan dengan bahasa sederhana apa yang dijanjikan hukum negara asal pekerja sebelum keberangkatan dan selama di luar negeri, mencantumkan bantuan gratis dengan nomor telepon yang telah diperiksa, serta meringkas putusan pengadilan yang membantu pekerja. Baca di sini, cetak, atau kirimkan melalui WhatsApp.',
        'Read in English': 'Baca dalam bahasa Inggris',
        'Country sheets:': 'Lembar negara:',
        'one page for each country, in plain words, to read online, print or send on WhatsApp.': 'satu halaman untuk setiap negara, dengan bahasa sederhana, untuk dibaca daring, dicetak, atau dikirim melalui WhatsApp.',
        'All sheets →': 'Semua lembar →',
        'One page for each of eight countries of origin, in English and Indonesian: read online, download the PDF to print, or send the image on WhatsApp.': 'Satu halaman untuk masing-masing dari delapan negara asal, dalam bahasa Inggris dan Indonesia: baca daring, unduh PDF untuk dicetak, atau kirim gambarnya melalui WhatsApp.',
        'Open the country sheets': 'Buka lembar negara',
        'Where the content comes from': 'Asal isi lembar',
        'Image for WhatsApp': 'Gambar untuk WhatsApp',
        'English · PDF': 'Bahasa Inggris · PDF',
        'Bahasa Indonesia · PDF': 'Bahasa Indonesia · PDF',
        'Country sheets to print and share · Institute for Migrant Rights': 'Lembar negara untuk dicetak dan dibagikan · Institute for Migrant Rights',
        'Philippines': 'Filipina', 'Viet Nam': 'Vietnam', 'Indonesia': 'Indonesia', 'Nepal': 'Nepal',
        'Bangladesh': 'Bangladesh', 'India': 'India', 'Sri Lanka': 'Sri Lanka', 'Pakistan': 'Pakistan',
        'The sheets are made automatically from our open data: the': 'Lembar ini dibuat secara otomatis dari data terbuka kami, yakni basis data',
        'database (law), the': '(hukum), direktori',
        'directory (help, with phone numbers only where checked), and': '(bantuan, dengan nomor telepon hanya jika telah diperiksa), serta',
        '(summaries). The short answers restate the database codes in everyday words; the database pages give the legal sources. This is general information, not legal advice.':
            '(ringkasan). Jawaban singkat merupakan penjelasan kode basis data dalam bahasa sehari-hari; halaman basis data memuat sumber hukumnya. Lembar ini merupakan informasi umum, bukan nasihat hukum.',
        'Last made on:': 'Terakhir dibuat pada:',
        'Free to copy, print and share under': 'Bebas disalin, dicetak, dan dibagikan dengan lisensi',
        '. To suggest a correction,': '. Untuk mengusulkan koreksi,',
        'write to us': 'hubungi kami',
        'One-page country sheets to print or send on WhatsApp →': 'Lembar negara satu halaman untuk dicetak atau dikirim melalui WhatsApp →',
    }
    return d


def patch_lang():
    # Adds the download page's Indonesian strings to the site language switch. Idempotent.
    p = os.path.join(ROOT, 'site', 'assets', 'lang.js')
    js = open(p, encoding='utf-8').read()
    head = 'window.SITE_I18N={"id":{'
    if head not in js:
        print('lang.js: dictionary start not found, Indonesian strings not added'); return
    add = ''.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ','
                  for k, v in i18n_block().items() if json.dumps(k, ensure_ascii=False) + ':' not in js)
    if add:
        open(p, 'w', encoding='utf-8').write(js.replace(head, head + add, 1))


def patch_links(today, done=()):
    # Lists the page in the sitemap and llms.txt and links it from Find legal assistance. Idempotent.
    url = 'https://theimr.org/country-sheets/'
    p = os.path.join(ROOT, 'site', 'sitemap.xml'); x = open(p, encoding='utf-8').read()
    line = f'  <url><loc>{url}</loc><lastmod>{today.isoformat()}</lastmod></url>'
    x = re.sub(r'  <url><loc>' + re.escape(url) + r'[^<]*</loc>.*?</url>\n', '', x)
    for cc in done:
        for lg in LANGS:
            line += f'\n  <url><loc>{url}{cc.lower()}-{lg}.html</loc><lastmod>{today.isoformat()}</lastmod></url>'
    open(p, 'w', encoding='utf-8').write(x.replace('</urlset>', line + '\n</urlset>'))
    p = os.path.join(ROOT, 'site', 'llms.txt'); x = open(p, encoding='utf-8').read()
    if url not in x:
        anchor = '- [Find legal assistance](https://theimr.org/legal-help/)'
        i = x.index(anchor); j = x.index('\n', i) + 1
        x = x[:j] + f'- [Country sheets]({url}): one-page sheets (PDF and image, English and Indonesian) for workers from origin countries: what their law says, free help with checked phone numbers, court decisions\n' + x[j:]
        open(p, 'w', encoding='utf-8').write(x)
    p = os.path.join(ROOT, 'site', 'legal-help', 'index.html'); x = open(p, encoding='utf-8').read()
    if '/country-sheets/' not in x:
        h = '<h1 class="lh-h1">Find free legal assistance near you</h1>'
        x = x.replace(h, h + '\n<p class="lh-sheets" style="margin:6px 0 0;font-size:15px"><a href="/country-sheets/">One-page country sheets to print or send on WhatsApp →</a></p>', 1)
        open(p, 'w', encoding='utf-8').write(x)


SLUGS = {'ID': ('indonesia', 'indonesia'), 'PH': ('philippines', 'filipina'), 'NP': ('nepal', 'nepal'),
         'BD': ('bangladesh', 'bangladesh'), 'VN': ('vietnam', 'vietnam'), 'IN': ('india', 'india'),
         'LK': ('sri-lanka', 'sri-lanka'), 'PK': ('pakistan', 'pakistan')}
BOX_START, BOX_END = '<!-- country-sheet-box -->', '<!-- /country-sheet-box -->'


def put_box(path, anchor_re, box):
    # Puts (or replaces) a marked box right after the first match of anchor_re. Idempotent.
    if not os.path.exists(path):
        return False
    x = open(path, encoding='utf-8').read()
    x = re.sub(re.escape(BOX_START) + '.*?' + re.escape(BOX_END), '', x, flags=re.S)
    m = re.search(anchor_re, x, flags=re.S)
    if not m:
        print('no anchor in', path); return False
    x = x[:m.end()] + BOX_START + box + BOX_END + x[m.end():]
    open(path, 'w', encoding='utf-8').write(x)
    return True


BOX_CSS = ('border:1px solid #DCCDB4;background:#F2EADB;border-radius:8px;padding:12px 16px;margin:14px 0 18px;'
           'font-size:16px;line-height:1.5')


def patch_country_pages(done):
    # Country pages (/countries/<slug>/ and /id/negara/<slug>/): a box with the sheet to read or download.
    for cc in done:
        en, idn = SLUGS[cc]
        box = (f'<p class="cs-box" data-pn-skip style="{BOX_CSS}"><b>One-page sheet for workers going abroad from {esc(COUNTRY_NAMES[cc][0])}:</b> '
               f'<a href="/country-sheets/{cc.lower()}-en.html">read online</a> · '
               f'<a href="/country-sheets/{cc.lower()}-en.pdf" download>PDF</a> · '
               f'<a href="/country-sheets/{cc.lower()}-id.html" lang="id">Bahasa Indonesia</a></p>')
        put_box(os.path.join(ROOT, 'site', 'countries', en, 'index.html'), r'<h1 class="g-h1">.*?</h1>', box)
        box = (f'<p class="cs-box" data-pn-skip style="{BOX_CSS}"><b>Lembar satu halaman untuk pekerja dari {esc(COUNTRY_NAMES[cc][1])} yang akan ke luar negeri:</b> '
               f'<a href="/country-sheets/{cc.lower()}-id.html">baca daring</a> · '
               f'<a href="/country-sheets/{cc.lower()}-id.pdf" download>PDF</a> · '
               f'<a href="/country-sheets/{cc.lower()}-en.html" lang="en">English</a></p>')
        put_box(os.path.join(ROOT, 'site', 'id', 'negara', idn, 'index.html'), r'<h1 class="g-h1">.*?</h1>', box)


def sheet_list(done, lang='en'):
    items = []
    for cc in [c for c in ORDER if c in done]:
        nm = COUNTRY_NAMES[cc][0].replace('the ', '')
        items.append(f'<li><b>{esc(nm)}</b>: <a href="/country-sheets/{cc.lower()}-en.html">English</a> '
                     f'(<a href="/country-sheets/{cc.lower()}-en.pdf" download>PDF</a>) · '
                     f'<a href="/country-sheets/{cc.lower()}-id.html" lang="id">Bahasa Indonesia</a> '
                     f'(<a href="/country-sheets/{cc.lower()}-id.pdf" download>PDF</a>)</li>')
    return '<ul class="cs-list" data-noi18n style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:2px 24px;margin:8px 0 12px;padding-left:20px;line-height:1.7">' + ''.join(items) + '</ul>'


def patch_hubs(done):
    # Countries of Origin page and the Materials page: the list of sheets, to read online or download.
    p = os.path.join(ROOT, 'site', 'countries-of-origin', 'index.html')
    box = (f'<div class="cs-box" data-pn-skip style="{BOX_CSS}"><b>Country sheets:</b> one page for each country, '
           f'in plain words, to read online, print or send on WhatsApp. <a href="/country-sheets/">All sheets →</a>'
           + sheet_list(done) + '</div>')
    put_box(p, r'<h1 class="g-h1">.*?</h1>', box)
    p = os.path.join(ROOT, 'site', 'materials', 'index.html')
    if os.path.exists(p):
        x = open(p, encoding='utf-8').read()
        x = x.replace('<!-- country-sheets-link -->', '')
        x = x.replace('<p>One page for each of eight countries of origin, in English and Indonesian, as a PDF to print and as an image for phones.</p>',
                      '<p>One page for each of eight countries of origin, in English and Indonesian: read online, download the PDF to print, or send the image on WhatsApp.</p>')
        open(p, 'w', encoding='utf-8').write(x)
        put_box(p, r'<section class="gp-sec" id="country-sheets">.*?</p>\s*<h2>Country sheets</h2>\s*<p>.*?</p>',
                sheet_list(done) + '<p><a class="gp-btn" href="/country-sheets/">Open the country sheets</a></p>')


def main():
    want = [a.upper() for a in sys.argv[1:]] or ORDER
    today = datetime.date.today()
    data = {
        'codings': read_csv('data', 'countries-of-origin', 'codings.csv'),
        'protection': read_csv('data', 'countries-of-origin', 'protection.csv'),
        'laws': read_csv('data', 'countries-of-origin', 'laws-policies.csv'),
        'instruments': read_csv('data', 'countries-of-origin', 'instruments.csv'),
        'decisions': read_csv('data', 'court-decisions', 'decisions.csv'),
        'places': load_places()['places'],
    }
    css = open(os.path.join(HERE, 'sheet.css'), encoding='utf-8').read()
    os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    jobs = []
    for cc in want:
        for lg in LANGS:
            name = f'{cc.lower()}-{lg}'
            with open(os.path.join(WORK, name + '.html'), 'w', encoding='utf-8') as f:
                f.write(sheet(cc, lg, data, today))
            with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8') as f:
                f.write(web_page(cc, lg, data, today, css))
            jobs.append(name)
    if os.environ.get('NO_RENDER') != '1':
        subprocess.run(['node', os.path.join(HERE, 'render.js'), WORK, OUT, *jobs], check=True)
    done = [c for c in ORDER if os.path.exists(os.path.join(OUT, c.lower() + '-en.pdf'))]
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(index_page(done, today))
    patch_lang()
    patch_links(today, done)
    patch_country_pages(done)
    patch_hubs(done)
    print('sheets:', ', '.join(jobs))


if __name__ == '__main__':
    main()
