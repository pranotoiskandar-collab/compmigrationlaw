import csv, importlib.util, sys, collections
files=["rows_id","rows_ph","rows_agr","rows_vn","rows_th","rows_my","rows_sg","rows_other"]
rows=[]
for f in files:
    spec=importlib.util.spec_from_file_location(f,f+".py"); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for r in m.ROWS:
        if len(r)==13: r=(r[0],"")+tuple(r[1:])
        assert len(r)==14,(f,r[:3],len(r))
        rows.append(r)
cnt=collections.Counter()
out=[]
for r in rows:
    iso=r[0]; cnt[iso]+=1
    out.append(dict(id=f"hcw-sea-{iso.lower()}-{cnt[iso]:03d}",region="Southeast Asia",country_iso2=iso,subnational_unit=r[1],
      type=r[2],title_original=r[3],title_en=r[4],issuer_or_court=r[5],date=r[6],status=r[7],url_official=r[8],source_tier=r[9],
      topics=r[10],occupation=r[11],summary_en=r[12],notes=r[13]))
cols=["id","region","country_iso2","subnational_unit","type","title_original","title_en","issuer_or_court","date","status","url_official","source_tier","topics","occupation","summary_en","notes"]
types={"law","regulation","guidance","agreement","decision","report"}; st={"in force","repealed","unknown"}
for o in out:
    assert o["type"] in types,o["id"]; assert o["status"] in st,o["id"]; assert o["url_official"].startswith("https://"),o["id"]
urls=[o["url_official"] for o in out]
dups=[u for u,c in collections.Counter(urls).items() if c>1]
print("dup urls:",dups)
with open(sys.argv[1],"w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh,fieldnames=cols); w.writeheader(); w.writerows(out)
print(len(out), dict(cnt), collections.Counter(o["type"] for o in out))
