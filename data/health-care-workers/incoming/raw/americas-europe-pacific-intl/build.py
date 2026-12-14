import csv, re, collections
import rows_intl, rows_uk, rows_eu, rows_am_pac, rows_round2, rows_round3
COLS="id,region,country_iso2,subnational_unit,role,type,title_original,title_en,issuer_or_court,date,status,url_official,source_tier,topics,occupation,summary_en,notes".split(',')
out=[]
def add(region,iso,sub,role,typ,to,te,iss,date,status,url,tier,topics,occ,summ,notes):
    if te=='same': te=to
    m=re.match(r'^(\d{4}(?:-\d{2}(?:-\d{2})?)?)(.*)$',date.strip())
    if not m:
        if date.strip() and date.strip()!='unknown': notes=(notes+' ' if notes else '')+'Date: '+date.strip()+'.'
        date=''
    elif m.group(2).strip():
        notes=(notes+' ' if notes else '')+'Date note: '+m.group(2).strip().strip('()')+'.'
        date=m.group(1)
    notes=re.sub(r"(in|via|from) oto's Chrome","in a browser",notes); notes=re.sub(r"\boto's\b","Pranoto's",notes); notes=re.sub(r"\boto\b","Pranoto",notes)
    out.append(dict(zip(COLS[1:],[region,iso,sub,role,typ,to,te,iss,date,status,url,tier,topics,occ,summ,notes])))
for r in rows_intl.ROWS: add(r[0],r[1],'','international',*r[2:])
NORTH={'GB','DE','IE','ES','FR','IT','EU','US','CA','AU','NZ'}
for r in rows_uk.ROWS+rows_eu.ROWS:
    add(r[0],r[1],r[2],'destination' if r[1] in NORTH else 'origin',*r[3:])
KEEP={'[2026] EWHC 2217 (Admin)','[2025] EWHC 64 (Admin)','[2025] EWCA Civ 458','[2012] UKUT 39 (IAC)','[2012] UKUT 304 (IAC)','[2017] EWHC 235 (Admin)','[2025] EWHC 3446 (Admin)','[2025] EWCA Civ 184','[2025] EWCA Civ 991'}
aside=[d for d in rows_uk.UKDEC if d[0] not in KEEP]
with open('raw/uk_sponsor_licence_rulings_set_aside.tsv','w',encoding='utf-8') as f:
    f.write('citation\ttitle\tcourt\tdate\turl\tsummary\treason_set_aside\n')
    for d in aside: f.write('\t'.join(d[:6])+'\temployer-only sponsor licence case; no migrant worker party or worker-rights finding seen\n')
for c,t,court,d,u,s,n in [d for d in rows_uk.UKDEC if d[0] in KEEP]:
    add('europe','GB','','destination','decision',f'{t} {c}',f'{t} {c}',court,d,'unknown',u,'A','sponsor licence;care workers;immigration' if 'Care' in t or 'care' in s else 'health workers;immigration',
        'care workers' if 'care' in s.lower() else 'health workers',s,n)
for r in rows_am_pac.ROWS+rows_round2.ROWS+rows_round3.ROWS:
    r=list(r)
    if r[1] in ('XC','XP','XM'): r[3]='international'
    add(*r)
seen=set()
for i,r in enumerate(out,1):
    r['id']=f'hcw-aepi-{i:04d}'
    assert r['url_official'] not in seen or not r['url_official'] or r['type']=='law', r['url_official']; seen.add(r['url_official'])
with open('americas-europe-pacific-intl.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,COLS); w.writeheader(); w.writerows(out)
print(len(out)); print(collections.Counter(r['region'] for r in out)); print(collections.Counter(r['role'] for r in out)); print(collections.Counter(r['type'] for r in out)); print(collections.Counter(r['source_tier'] for r in out))
print(sum(1 for r in out if r['subnational_unit']), [ (r['country_iso2'],r['subnational_unit']) for r in out if r['subnational_unit']])
print([ (r['country_iso2'],r['title_en'][:40]) for r in out if r['role']=='origin'])
