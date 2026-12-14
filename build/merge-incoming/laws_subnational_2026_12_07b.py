"""Publish round 2 of the subnational crawl (7 December 2026) as unverified rows.

Usage: python3 build/merge-incoming/laws_subnational_2026_12_07b.py SITE      (SITE = the site/ folder)

Reads two incoming files (incoming law columns plus `subnational_unit`):
- data/east-asia/incoming/laws-subnational-2026-12-07b.csv -> /east-asia/ (SITE/east-asia/ea-data.js `laws`)
  and data/east-asia/domestic-laws.csv:
    127 Korean local ordinances and rules on foreign seasonal workers and foreign workers (law.go.kr;
        raw list in data/east-asia/incoming/raw/kr_local_ordinances_2026-12-07.tsv),
    5 Japanese prefectural ordinances (Okayama, Nara, Gunma, Miyagi, Shizuoka),
    8 Taiwanese city administrative rules on new residents (Taipei, New Taipei, Taoyuan; type "guidance").
- data/migration-law/incoming/laws-subnational-2026-12-07b.csv -> data/migration-law/national-laws.csv:
    8 Mexican state laws and regulations, 2 Canadian provincial and 2 Australian state rules (destination context).
English titles marked "unofficial translation" are ours. Rows already listed (same state and link, or same state
and title) are skipped, so the script is safe to rerun. Every new row says "added 2026-12-07, unverified".
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site"
D = ROOT / "data"
DATE = "2026-12-07"
TAG = f" (added {DATE}, unverified)"
J = lambda v: json.dumps(v, ensure_ascii=False)
slug = lambda s, n=40: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")[:n].strip("-")
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8-sig")))


def write(p, fields, rs):
    eol = "\r\n" if b"\r\n" in p.read_bytes()[:4000] else "\n"  # keep the file's own line endings
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fields, extrasaction="ignore", restval="", lineterminator=eol)
        w.writeheader(); w.writerows(rs)


# ---------------------------------------------------------------- 1. East Asia (KR, JP, TW)
new = []
for r in rows(D / "east-asia/incoming/laws-subnational-2026-12-07b.csv"):
    s = r["country"]
    groups = "KR-E9" if s == "KR" and "계절" not in r["title_original"] else ""
    topic = f"Subnational rule ({r['subnational_unit']}): {r['topic']}"
    if r["number"] and s != "TW":
        topic += f". {r['number']}"
    new.append(dict(s=s, title=r["title"], orig=r["title_original"], year=(r["adopted"] or "")[:4],
                    amended=r["amended"], type=r["type"], topic=topic, groups=groups, url=r["official_link"], link="text"))

ep = SITE / "east-asia/ea-data.js"
L = ep.read_text(encoding="utf-8").split("\n")
a = next(i for i, ln in enumerate(L) if ln.strip() == "laws: [")
b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
existing = [(m.group(1), m.group(2).lower(), m.group(3)) for ln in L[a:b]
            for m in [re.search(r'\{s:"([A-Z]{2})", title:"([^"]*)".*url:"([^"]*)"', ln)] if m]
csvp = D / "east-asia/domestic-laws.csv"
crow = rows(csvp); fields = list(crow[0].keys()); ids = {r["id"] for r in crow}
added, skipped = Counter(), Counter()
for rec in new:
    s, url = rec["s"], rec["url"]
    if any(es == s and (eu.rstrip("/") == url.rstrip("/") or et == rec["title"].lower()) for es, et, eu in existing):
        skipped[s] += 1
        continue
    rec["topic"] += TAG
    line = "    {" + ", ".join(f"{f}:{J(rec[f])}" for f in ["s", "title", "orig", "year", "amended", "type", "topic", "groups", "url", "link"]) + "},"
    last = max((i for i in range(a + 1, b) if L[i].lstrip().startswith('{s:' + J(s))), default=b - 1)
    if not L[last].rstrip().endswith(","):
        L[last] = L[last].rstrip() + ","
    L.insert(last + 1, line); b += 1
    existing.append((s, rec["title"].lower(), url))
    cid = f"{s.lower()}-{rec['year'] + '-' if rec['year'] else ''}{slug(rec['title'].replace(' (unofficial translation)', ''), 60)}"
    while cid in ids:
        cid += "-2"
    ids.add(cid)
    crow.append({**{f: rec.get(f, "") for f in fields}, "id": cid, "last_checked": DATE})
    added[s] += 1
b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
L[b - 1] = L[b - 1].rstrip().rstrip(",")
ep.write_text("\n".join(L), encoding="utf-8")
write(csvp, fields, crow)
print("east-asia added", sum(added.values()), dict(added), "skipped", dict(skipped))

# ---------------------------------------------------------------- 2. national laws (MX, CA, AU)
NLP = D / "migration-law/national-laws.csv"
NL = rows(NLP); nfields = list(NL[0].keys())
nhave = {r["url"] for r in NL} | {(r["s"], norm(r["title"])) for r in NL}
REGION = {"MX": "americas", "CA": "americas", "AU": "pacific"}
nadd = Counter()
for r in rows(D / "migration-law/incoming/laws-subnational-2026-12-07b.csv"):
    s, title, url = r["country"], r["title"], r["official_link"]
    if url in nhave or (s, norm(title)) in nhave:
        continue
    year = r["adopted"][:4]
    base = f"{s.lower()}-{year or 'nd'}-{slug(title, 60)}"[:60].rstrip("-")
    nids = {x["id"] for x in NL}; xid, k = base, 2
    while xid in nids: xid, k = f"{base[:57]}-{k}", k + 1
    t = r["topic"].lower()
    topic = "labor; recruitment" if ("licens" in t or "recruit" in t) else "protection"
    NL.append({"id": xid, "s": s, "region": REGION[s], "title": title, "orig": r["title_original"], "no": r["number"],
               "year": year, "amended": r["amended"], "type": r["type"], "topic": topic,
               "farm_domestic": r["covers_farm_or_domestic_work"], "url": url, "link": "text", "source_tier": r["source_tier"],
               "status": "Unverified",
               "note": f"Subnational rule ({r['subnational_unit']}). {r['topic']}. Found in the subnational crawl of {DATE} (round 2). {r['note']}".strip(),
               "last_checked": DATE})
    nhave |= {url, (s, norm(title))}; nadd[s] += 1
write(NLP, nfields, NL)
print("national laws added", sum(nadd.values()), dict(nadd))
