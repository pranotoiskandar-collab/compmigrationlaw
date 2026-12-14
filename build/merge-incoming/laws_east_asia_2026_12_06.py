"""East Asia crawl of 6 December 2026 (five rounds, Pranoto's Chrome): laws and lower-level rules.

Reads data/east-asia/incoming/raw/*_2026-12-06.tsv and adds rows:
  - cn_mn_lower_rules  -> data/migration-law/national-laws.csv (after the country's last row; never re-sort; CRLF)
  - ea_lower_rules     -> site/east-asia/ea-data.js laws + data/east-asia/domestic-laws.csv (JP/KR/TW/HK)
Rerunnable: rows whose url or id is already present are skipped.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data/east-asia/incoming/raw"
DATE = "2026-12-06"


def tsv(name):
    p = RAW / f"{name}_{DATE}.tsv"
    if not p.exists():
        return []
    with open(p, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def slug(t, n=40):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:n].strip("-")


# ---------------- national-laws.csv (CN, MN) ----------------
np_ = ROOT / "data/migration-law/national-laws.csv"
with open(np_, encoding="utf-8", newline="") as fh:
    rd = csv.DictReader(fh); nf = rd.fieldnames; nrows = list(rd)
urls = {r["url"] for r in nrows}; ids = {r["id"] for r in nrows}
added = {}
for r in tsv("cn_mn_lower_rules"):
    if r["url"] in urls:
        continue
    rid = f"{r['s'].lower()}-{r['year']}-{slug(r['title'], 60)}"[:68]
    while rid in ids:
        rid += "-b"
    row = {k: "" for k in nf}
    row.update({"id": rid, "s": r["s"], "region": "asia", "title": r["title"], "orig": r["orig"], "no": r["no"],
                "year": r["year"], "amended": r["amended"], "type": r["type"], "topic": r["topic"],
                "farm_domestic": r["farm_domestic"], "url": r["url"], "link": "text", "source_tier": r["source_tier"],
                "status": "Unverified",
                "note": f"Lower-level rules crawl of {DATE}; listed in force on the official database, text not read. "
                        + r["note"] + " English title is our working translation.",
                "last_checked": DATE})
    last = max(i for i, x in enumerate(nrows) if x["s"] == r["s"])
    nrows.insert(last + 1, row); ids.add(rid); urls.add(r["url"])
    added[r["s"]] = added.get(r["s"], 0) + 1
# Update: Regulations on the Administration of Employment of Foreigners (deep link, amendment year)
for x in nrows:
    if x["id"].startswith("cn-1996-regulations-on-the-administration-of-employment-of-f") and "gov.cn/zhengce" not in x["url"]:
        x.update({"url": "https://www.gov.cn/zhengce/2022-08/31/content_5711314.htm", "amended": "2017",
                  "source_tier": "official (National Rules Database, gov.cn)",
                  "note": "Departmental rule of the labour ministry (1996), amended 2010 and 2017. Link to the National Rules Database checked " + DATE + ".",
                  "last_checked": DATE})
with open(np_, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, nf, lineterminator="\r\n"); w.writeheader(); w.writerows(nrows)

# ---------------- /east-asia/ (site/east-asia/ea-data.js + data/east-asia/domestic-laws.csv) ----------------
J = lambda v: json.dumps(v, ensure_ascii=False)
TAG = f" (added {DATE}, unverified)"
ep = ROOT / "site/east-asia/ea-data.js"
L = ep.read_text(encoding="utf-8").split("\n")
a = next(i for i, ln in enumerate(L) if ln.strip() == "laws: [")
b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
existing = [(m.group(1), m.group(2).lower(), m.group(3)) for ln in L[a:b]
            for m in [re.search(r'\{s:"([A-Z]{2})", title:"([^"]*)".*url:"([^"]*)"', ln)] if m]
csvp = ROOT / "data/east-asia/domestic-laws.csv"
crow = list(csv.DictReader(open(csvp, encoding="utf-8", newline="")))
fields = list(crow[0].keys())
ids = {r["id"] for r in crow}
ea_added = Counter()
for rec in tsv("ea_lower_rules"):
    rec = {f: rec.get(f, "") for f in ["s", "title", "orig", "year", "amended", "type", "topic", "groups", "url", "link"]}
    rec["link"] = rec["link"] or "text"
    s_, url = rec["s"], rec["url"]
    if any(es == s_ and (eu.rstrip("/") == url.rstrip("/") or et == rec["title"].lower()) for es, et, eu in existing):
        continue
    rec["topic"] += TAG
    line = "    {" + ", ".join(f"{f}:{J(rec[f])}" for f in ["s", "title", "orig", "year", "amended", "type", "topic", "groups", "url", "link"]) + "},"
    last = max((i for i in range(a + 1, b) if L[i].lstrip().startswith('{s:' + J(s_))), default=b - 1)
    if not L[last].rstrip().endswith(","):
        L[last] = L[last].rstrip() + ","
    L.insert(last + 1, line); b += 1
    existing.append((s_, rec["title"].lower(), url))
    cid = f"{s_.lower()}-{rec['year'] + '-' if rec['year'] else ''}{slug(rec['title'])}"
    while cid in ids:
        cid += "-2"
    ids.add(cid)
    crow.append({**{f: rec.get(f, "") for f in fields}, "id": cid, "last_checked": DATE})
    ea_added[s_] += 1
b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
L[b - 1] = L[b - 1].rstrip().rstrip(",")
ep.write_text("\n".join(L), encoding="utf-8")
with open(csvp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fields, lineterminator="\n"); w.writeheader(); w.writerows(crow)
print("national-laws added", added, "| east-asia added", dict(ea_added))
