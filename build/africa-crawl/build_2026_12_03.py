"""Build the 2026-12-03 Africa incoming files from the raw crawl TSVs.

Run from the repository root:  python3 -I build/africa-crawl/build_2026_12_03.py
Reads  data/africa/incoming/raw-2026-12-03/{decisions_raw,laws_raw}.tsv
Writes data/africa/incoming/court-decisions-2026-12-03.csv and laws-2026-12-03.csv
Rows already on the site (same citation or same link) are left out.
"""
import csv, re, unicodedata, pathlib

ROOT = pathlib.Path('.')
RAW = ROOT / 'data/africa/incoming/raw-2026-12-03'
OUT = ROOT / 'data/africa/incoming'
DATE = '2026-12-03'

DEC_COLS = ['id','name','court','tier','forum','level','country','region','date','citation','branch','sector','issues','situations','stages','outcome','follow_up','arguments','status','reasoning_tools','question','holding','plain_en','plain_id','sources','official_link','source_tier','site_status','checked_on','note']
LAW_COLS = ['country','regional_body','title','title_original','number','type','topic','adopted','in_force','amended','covers_farm_or_domestic_work','official_link','source_tier','site_status','checked_on','note']
TOPIC = {'labour':'labor','recruitment':'labor; recruitment','asylum':'protection','mobility':'mobility','trafficking':'trafficking'}
REGIONAL = ("African Court",)

def slug(s, n=40):
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
    s = re.sub(r'\b(v|and|the|of|others|another|anor|ors|minister|home|affairs|republic|government)\b',' ',s)
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')[:n].strip('-')

def existing():
    cites, links = set(), set()
    files = [ROOT/'data/court-decisions/decisions.csv'] + sorted((ROOT/'data').glob('*/incoming/court-decisions*.csv'))
    for f in files:
        if f.name.endswith('2026-12-03.csv'):
            continue
        for r in csv.DictReader(open(f, encoding='utf-8')):
            blob = ' '.join(r.get(k,'') or '' for k in ('citation','sources','official_link'))
            for m in re.findall(r'\[(\d{4})\]\s*([A-Z]{3,})\s*(\d+)', blob):
                cites.add(m)
            for u in re.findall(r'https?://\S+', blob):
                links.add(u.rstrip(';,').split('?')[0])
    return cites, links

def branch(name, court):
    if re.match(r'^(S|R|State|Police|Pce|P|Republic|The Republic)\s+v\b', name) or re.search(r'\bv\s+(S|R|Police|Pce|The Republic|Republic)$', name):
        return 'criminal'
    if re.search(r'Labour|Industrial', court):
        return 'private'
    if re.search(r'Constitutional', court):
        return 'constitutional'
    if re.search(r'Home Affairs|Immigration|Refugee|Minister|Director|Government|Attorney|Ministry|Commissioner', name):
        return 'administrative'
    return 'private'

def level(court):
    if re.search(r'^Constitutional Court of South Africa', court): return 'apex'
    if re.search(r'Supreme Court of Appeal|Court of Appeal|Labour Appeal', court): return 'appeal'
    return 'first'

def build_decisions():
    cites, links = existing()
    rows, skipped, ids = [], 0, set()
    for r in csv.DictReader(open(RAW/'decisions_raw.tsv', encoding='utf-8'), delimiter='\t'):
        link = r['link'].strip()
        cm = re.findall(r'\[(\d{4})\]\s*([A-Z]{3,})\s*(\d+)', r['citation'])
        if link.split('?')[0] in links or any(c in cites for c in cm):
            skipped += 1; continue
        regional = r['court'].startswith(REGIONAL)
        base = f"af-{r['country'].lower()}-{slug(r['name'])}-{r['date'][:4]}"
        i, k = base, 2
        while i in ids:
            i = f"{base}-{k}"; k += 1
        ids.add(i)
        official = r['source_tier'].startswith('official')
        portal = r['source_tier'].split('(')[1].split(',')[0].split(';')[0].strip(') ') if '(' in r['source_tier'] else 'portal'
        rows.append({
            'id': i, 'name': r['name'], 'court': r['court'],
            'tier': 'regional' if regional else 'national',
            'forum': 'regional' if regional else 'destination',
            'level': 'regional' if regional else level(r['court']),
            'country': r['country'], 'region': 'africa', 'date': r['date'], 'citation': r['citation'],
            'branch': 'constitutional' if regional else branch(r['name'], r['court']),
            'status': 'C', 'sources': link,
            'official_link': link if official else '',
            'source_tier': r['source_tier'], 'site_status': 'new', 'checked_on': '',
            'note': f"Unverified (AI-gathered from the {portal} listing or search summary on {DATE}; judgment not yet read). Issue: {r['issue']}",
        })
    with open(OUT/f'court-decisions-{DATE}.csv','w',newline='',encoding='utf-8') as f:
        w = csv.DictWriter(f, DEC_COLS); w.writeheader()
        for row in rows: w.writerow({c: row.get(c,'') for c in DEC_COLS})
    return len(rows), skipped

def build_laws():
    have = set()
    for f in [ROOT/'data/migration-law/national-laws.csv'] + sorted((ROOT/'data').glob('*/incoming/laws*.csv')):
        if f.name.endswith('2026-12-03.csv'): continue
        for r in csv.DictReader(open(f, encoding='utf-8')):
            for k in ('url','official_link'):
                if r.get(k): have.add(r[k].strip())
    rows, skipped = [], 0
    for r in csv.DictReader(open(RAW/'laws_raw.tsv', encoding='utf-8'), delimiter='\t'):
        if r['official_link'] in have:
            skipped += 1; continue
        farm = 'yes (agriculture)' if 'Agricultural Sector' in r['title'] else ''
        rows.append({'country': r['country'], 'title': r['title'], 'number': r['number'], 'type': r['type'],
                     'topic': TOPIC.get(r['topic'], r['topic']), 'adopted': r['adopted'],
                     'covers_farm_or_domestic_work': farm, 'official_link': r['official_link'],
                     'source_tier': r['source_tier'], 'site_status': 'new', 'checked_on': '', 'note': r['note']})
    with open(OUT/f'laws-{DATE}.csv','w',newline='',encoding='utf-8') as f:
        w = csv.DictWriter(f, LAW_COLS); w.writeheader()
        for row in rows: w.writerow({c: row.get(c,'') for c in LAW_COLS})
    return len(rows), skipped

if __name__ == '__main__':
    print('decisions', build_decisions())
    print('laws', build_laws())
