"""Country profiles: collect the context figures (24 Dec 2026).

oto, 24 Dec 2026: "create country profile for major sending and receiving countries, collect all
necessary key both legal and contextual informations".

This script downloads the official figures once and writes the data files that the publish step
tools/publish/97_country_profiles.py turns into the "Country profile" box on each country page:

  data/country-profiles/countries.csv   the profiled countries, their role and why each was chosen
  data/country-profiles/context.csv     one row per country and indicator: latest year, value, source, link
  data/country-profiles/corridors.csv   the five largest groups of migrants in the country and the five
                                         countries where most of its emigrants live (UN DESA 2024)

Sources (official only):
  UN DESA, International Migrant Stock 2024 (destination and origin table, mid-2024)
  World Bank, World Development Indicators API (api.worldbank.org)
  UNDP, Human Development Report 2026 composite indices time series (hdr.undp.org)

Usage (from the repo root):  python3 build/country-profiles/fetch.py /path/to/cache
The cache folder keeps the downloads, so a second run does not fetch them again.
"""
import csv, json, os, sys, time, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'features'))
from countries import NUM, BY2  # noqa: E402

OUT = os.path.join(ROOT, 'data', 'country-profiles')
UA = {'User-Agent': 'Mozilla/5.0 (IMR country profiles; +https://theimr.org/)'}
UNDESA = ('https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/'
          'undesa_pd_2024_ims_stock_by_sex_destination_and_origin.xlsx')
UNDESA_PAGE = 'https://www.un.org/development/desa/pd/content/international-migrant-stock'
HDR = 'https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Composite_indices_complete_time_series.csv'
HDR_PAGE = 'https://hdr.undp.org/data-center/documentation-and-downloads'

# How the countries were chosen (written into countries.csv and shown on the overview page):
# the 30 largest countries of origin and the 40 largest destinations in UN DESA 2024, outside Europe
# and North America (IMR's focus), that already have an IMR country page; plus four places central to
# IMR's corridors: Bahrain (completes the six Gulf states), South Korea, Taiwan and Sri Lanka.
TOP_ORIGINS, TOP_DESTS = 30, 40
OUT_OF_SCOPE = set('US CA GB DE FR ES IT NL BE CH AT SE PL RO UA RU PT GR IE NO DK FI CZ HU'.split())
ADDED = {'BH': 'added: completes the six Gulf states', 'KR': 'added: major East Asian destination IMR covers',
         'TW': 'added: major East Asian destination IMR covers', 'LK': 'added: major origin for Gulf domestic work'}
WDI = ['SP.POP.TOTL', 'BX.TRF.PWKR.CD.DT', 'BX.TRF.PWKR.DT.GD.ZS', 'BM.TRF.PWKR.CD.DT', 'NY.GDP.PCAP.PP.KD',
       'SL.AGR.EMPL.ZS', 'SI.POV.DDAY', 'SL.UEM.TOTL.ZS', 'SL.TLF.CACT.FE.ZS']


def get(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return path
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                open(path, 'wb').write(r.read())
            return path
        except Exception as e:  # network hiccups: retry with backoff
            print('retry', url, e); time.sleep(2 ** i * 3)
    raise SystemExit('could not download ' + url)


def undesa(cache):
    import openpyxl
    p = get(UNDESA, os.path.join(cache, 'undesa_2024_od.xlsx'))
    ws = openpyxl.load_workbook(p, read_only=True)['Table 1']
    rows = []
    for r in ws.iter_rows(min_row=12, values_only=True):
        if r[0] is None or r[14] is None:
            continue
        rows.append((r[4], str(r[5]).strip(), r[6], int(r[14]), int(r[30] or 0)))  # dest code, origin name, origin code, both sexes, women
    return rows


def code(x):
    try:
        return NUM.get('%03d' % int(x))
    except (TypeError, ValueError):
        return None


def main(cache):
    os.makedirs(cache, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    rows = undesa(cache)
    imm, imm_w, emi, emi_w, pairs = {}, {}, {}, {}, []
    for d, oname, o, v, w in rows:
        dc, oc = code(d), code(o)
        if dc and oname == 'World':
            imm[dc], imm_w[dc] = v, w
        elif d == 900 and oc:
            emi[oc], emi_w[oc] = v, w
        elif dc and oc:
            pairs.append((dc, oc, v))
    rank_o = [k for k, _ in sorted(emi.items(), key=lambda a: -a[1])]
    rank_d = [k for k, _ in sorted(imm.items(), key=lambda a: -a[1])]
    pages = set(os.listdir(os.path.join(ROOT, 'site', 'countries')))
    slug = lambda c: BY2[c][2].lower().replace(' sar', '').replace(' ', '-').replace('viet-nam', 'vietnam')
    chosen = {}
    for c in rank_o[:TOP_ORIGINS]:
        if c not in OUT_OF_SCOPE and slug(c) in pages:
            chosen[c] = 'origin: no. %d by emigrants living abroad' % (rank_o.index(c) + 1)
    for c in rank_d[:TOP_DESTS]:
        if c not in OUT_OF_SCOPE and slug(c) in pages:
            why = 'destination: no. %d by migrants living there' % (rank_d.index(c) + 1)
            chosen[c] = chosen[c] + '; ' + why if c in chosen else why
    for c, why in ADDED.items():
        chosen.setdefault(c, why)
    def role(c):
        a, b = emi.get(c, 0), imm.get(c, 0)
        return 'origin' if a > 2 * b else 'destination' if b > 2 * a else 'both'
    with open(os.path.join(OUT, 'countries.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['iso2', 'country', 'slug', 'role', 'emigrants_2024', 'immigrants_2024', 'why_chosen'])
        for c in sorted(chosen, key=lambda c: BY2[c][2]):
            w.writerow([c, BY2[c][2], slug(c), role(c), emi.get(c, ''), imm.get(c, ''), chosen[c]])
    src_un = 'UN DESA, International Migrant Stock 2024'
    ctx = []
    for c in chosen:
        if c in imm:
            ctx += [(c, 'immigrants', 2024, imm[c], src_un, UNDESA_PAGE), (c, 'immigrants_women', 2024, imm_w[c], src_un, UNDESA_PAGE)]
        if c in emi:
            ctx += [(c, 'emigrants', 2024, emi[c], src_un, UNDESA_PAGE), (c, 'emigrants_women', 2024, emi_w[c], src_un, UNDESA_PAGE)]
    with open(os.path.join(OUT, 'corridors.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['iso2', 'direction', 'rank', 'partner', 'migrants_2024', 'source'])
        for c in chosen:
            ins = sorted([p for p in pairs if p[0] == c], key=lambda p: -p[2])[:5]
            outs = sorted([p for p in pairs if p[1] == c], key=lambda p: -p[2])[:5]
            for i, p in enumerate(ins):
                w.writerow([c, 'from', i + 1, p[1], p[2], src_un])
            for i, p in enumerate(outs):
                w.writerow([c, 'to', i + 1, p[0], p[2], src_un])
    # World Bank WDI: latest non-empty year, 2010 onwards
    iso3 = {}
    meta = json.load(open(get('https://api.worldbank.org/v2/country/all?format=json&per_page=400', os.path.join(cache, 'wb_countries.json'))))[1]
    income = {m['iso2Code']: m['incomeLevel']['value'] for m in meta}
    for m in meta:
        iso3[m['iso2Code']] = m['id']
    wb = [c for c in chosen if c in iso3]
    for ind in WDI:
        url = 'https://api.worldbank.org/v2/country/%s/indicator/%s?format=json&date=2010:2025&per_page=2000' % (';'.join(iso3[c] for c in wb), ind)
        data = json.load(open(get(url, os.path.join(cache, 'wdi_' + ind + '.json'))))
        best = {}
        for r in data[1] or []:
            c = r['country']['id']
            if r['value'] is not None and (c not in best or int(r['date']) > int(best[c]['date'])):
                best[c] = r
        for c, r in best.items():
            ctx.append((c, ind, int(r['date']), r['value'], 'World Bank, World Development Indicators (%s)' % ind,
                        'https://data.worldbank.org/indicator/%s?locations=%s' % (ind, c)))
    for c in wb:
        if income.get(c) and income[c] != 'Not classified':
            ctx.append((c, 'income_group', 2026, income[c], 'World Bank country classification', 'https://datahelpdesk.worldbank.org/knowledgebase/articles/906519'))
    # UNDP HDI: latest year and rank
    p = get(HDR, os.path.join(cache, 'hdr26.csv'))
    rows = list(csv.DictReader(open(p, encoding='latin-1')))
    i3 = {v: k for k, v in iso3.items()}; i3['TWN'] = 'TW'
    yrs = sorted(int(k[4:]) for k in rows[0] if k.startswith('hdi_') and k[4:].isdigit())
    rank_col = [k for k in rows[0] if k.startswith('hdi_rank_')][0]
    for r in rows:
        c = i3.get(r['iso3'])
        if c in chosen:
            for y in reversed(yrs):
                if r.get('hdi_%d' % y):
                    ctx.append((c, 'hdi', y, float(r['hdi_%d' % y]), 'UNDP, Human Development Report 2026 data', HDR_PAGE))
                    if r.get(rank_col):
                        ctx.append((c, 'hdi_rank', y, int(float(r[rank_col])), 'UNDP, Human Development Report 2026 data', HDR_PAGE))
                    break
    ctx.sort(key=lambda x: (x[0], x[1]))
    with open(os.path.join(OUT, 'context.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['iso2', 'indicator', 'year', 'value', 'source', 'url'])
        w.writerows(ctx)
    print(len(chosen), 'countries;', len(ctx), 'context rows')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/tmp/country-profiles-cache')
