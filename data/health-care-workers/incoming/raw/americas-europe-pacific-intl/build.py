import csv, re, collections
import rows_intl, rows_uk, rows_eu, rows_am_pac
COLS="id,region,country_iso2,subnational_unit,role,type,title_original,title_en,issuer_or_court,date,status,url_official,source_tier,topics,occupation,summary_en,notes".split(',')
out=[]
def add(region,iso,sub,role,typ,to,te,iss,date,status,url,tier,topics,occ,summ,notes):
    if te=='same': te=to
    notes=re.sub(r"(in|via|from) Pranoto's Chrome","in a browser",notes); notes=re.sub(r"\boto's\b","Pranoto's",notes); notes=re.sub(r"\boto\b","Pranoto",notes)
    out.append(dict(zip(COLS[1:],[region,iso,sub,role,typ,to,te,iss,date,status,url,tier,topics,occ,summ,notes])))
for r in rows_intl.ROWS: add(r[0],r[1],'','international',*r[2:])
NORTH={'GB','DE','IE','ES','FR','IT','EU','US','CA','AU','NZ'}
for r in rows_uk.ROWS+rows_eu.ROWS:
    add(r[0],r[1],r[2],'destination' if r[1] in NORTH else 'origin',*r[3:])
for c,t,court,d,u,s,n in rows_uk.UKDEC:
    add('europe','GB','','destination','decision',f'{t} {c}',f'{t} {c}',court,d,'unknown',u,'A','sponsor licence;care workers;immigration' if 'Care' in t or 'care' in s else 'health workers;immigration',
        'care workers' if 'care' in s.lower() else 'health workers',s,n)
for r in rows_am_pac.ROWS: add(*r)
seen=set()
for i,r in enumerate(out,1):
    r['id']=f'hcw-aepi-{i:04d}'
    assert r['url_official'] not in seen or not r['url_official'], r['url_official']; seen.add(r['url_official'])
with open('americas-europe-pacific-intl.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,COLS); w.writeheader(); w.writerows(out)
print(len(out)); print(collections.Counter(r['region'] for r in out)); print(collections.Counter(r['role'] for r in out)); print(collections.Counter(r['type'] for r in out)); print(collections.Counter(r['source_tier'] for r in out))
print(sum(1 for r in out if r['subnational_unit']), [ (r['country_iso2'],r['subnational_unit']) for r in out if r['subnational_unit']])
print([ (r['country_iso2'],r['title_en'][:40]) for r in out if r['role']=='origin'])
