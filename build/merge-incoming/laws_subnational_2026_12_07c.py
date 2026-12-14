"""Publish round 3 of the subnational crawl of 7 December 2026 ("10 more rounds", Global South first) as unverified rows.

Usage: python3 build/merge-incoming/laws_subnational_2026_12_07c.py
Idempotent: a row whose link, or whose country and title, is already in a table is not added again.

Reads three incoming files (same columns as other incoming law files, plus `subnational_unit`):
- data/gcc/incoming/laws-subnational-ae-2026-12-07c.csv: Sharjah Law No. 1 of 2022 (Labour Standards Development
  Authority) -> data/gcc/domestic-laws.csv and GCC.laws in site/gcc/gcc-data.js, after the last UAE row, checked = "no".
- data/migration-law/incoming/laws-subnational-2026-12-07c.csv: 48 Chinese provincial and city regulations
  (flk.npc.gov.cn: labour inspection, recruitment agencies, labour dispute mediation, rural migrant workers), 4 Brazilian
  state and city migrant policies, Bogota's migration policy decree and Gauteng's Township Economic Development Act
  -> data/migration-law/national-laws.csv.
- data/countries-of-origin/incoming/laws-subnational-2026-12-07c.csv: 23 Vietnamese provincial resolutions and
  decisions on workers going abroad (vbpl.vn), 21 Indonesian provincial and regency rules (peraturan.bpk.go.id), 7
  Pakistani provincial Acts and 5 Pangasinan municipal ordinances -> data/countries-of-origin/laws-policies.csv and
  site/countries-of-origin/oc-data.js.
Every title names the subnational unit. Every new row says "(added 2026-12-07, unverified)" in its topic or note.
Descriptive only: no scores or rankings.
"""
import csv, json, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data"
DATE = "2026-12-07"
TAG = f"(added {DATE}, unverified)"
J = lambda v: json.dumps(v, ensure_ascii=False)
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8-sig")))


def write(p, fields, rs):
    eol = "\r\n" if b"\r\n" in p.read_bytes()[:4000] else "\n"  # keep the file's own line endings
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fields, extrasaction="ignore", restval="", lineterminator=eol)
        w.writeheader(); w.writerows(rs)


def level(r):
    return f"Subnational rule ({r['subnational_unit']})."


# ---------------------------------------------------------------- 1. Gulf (Sharjah)
GCSV, GJS = D / "gcc/domestic-laws.csv", ROOT / "site/gcc/gcc-data.js"
g = rows(GCSV); gfields = list(g[0].keys())
src = GJS.read_text(encoding="utf-8"); m = re.search(r"GCC\.laws = (\[.*?\]);\n", src, re.S); gjs = json.loads(m.group(1))
ghave = {r["url"] for r in g} | {(r["s"], norm(r["title"])) for r in g}
GTOPIC = lambda t: "OSH/heat" if "safety" in t.lower() else "labor"
add_csv, add_js = [], []
for r in rows(D / "gcc/incoming/laws-subnational-ae-2026-12-07c.csv"):
    if r["official_link"] in ghave or (r["country"], norm(r["title"])) in ghave:
        continue
    year = r["adopted"][:4]
    rec = {"id": f"ae-{year}-{slug(r['title'])}"[:60].rstrip("-"), "s": "AE", "title": r["title"], "orig": r["title_original"],
           "no": r["number"], "year": year, "amended": r["amended"], "type": r["type"], "topic": GTOPIC(r["topic"]),
           "groups": f"{level(r)} {r['topic']}. Unverified (AI-gathered from an official site: lsda.shj.ae). {r['note']}",
           "url": r["official_link"], "link": "text", "checked": "no", "last_checked": DATE}
    add_csv.append(rec); add_js.append({k: rec.get(k, "") for k in gjs[0].keys()})
    ghave |= {rec["url"], ("AE", norm(rec["title"]))}


def ins(coll, add):
    i = max(k for k, x in enumerate(coll) if x["s"] == "AE"); return coll[:i + 1] + add + coll[i + 1:]


if add_csv:
    g, gjs = ins(g, add_csv), ins(gjs, add_js)
    write(GCSV, gfields, g)
    GJS.write_text(src[:m.start(1)] + json.dumps(gjs, ensure_ascii=False) + src[m.end(1):], encoding="utf-8")
print("Gulf laws: added", len(add_csv))

# ---------------------------------------------------------------- 2. national laws (CN, BR, CO, ZA)
NLP = D / "migration-law/national-laws.csv"
NL = rows(NLP); nfields = list(NL[0].keys())
nhave = {r["url"] for r in NL} | {(r["s"], norm(r["title"])) for r in NL}
REGION = {"CN": "asia", "BR": "americas", "CO": "americas", "ZA": "africa"}


def ntopic(t):
    t = t.lower()
    if "inspection" in t: return "labor; inspection"
    if "intermediaries" in t or "recruitment" in t: return "labor; recruitment"
    if "dispute" in t: return "labor; disputes"
    if "wage arrears" in t: return "labor; wages"
    if "anti-traffi" in t: return "protection; trafficking"
    if "platform" in t or "rural migrant" in t: return "labor"
    if "migration policy" in t or "policy for" in t: return "protection; integration"
    if "township" in t: return "labor; economic activity"
    if "internal migrants" in t: return "mobility; internal migration"
    if "wage" in t: return "labor; wages"
    if "domestic" in t: return "labor; domestic work"
    if "forced labour" in t: return "trafficking; forced labour"
    return "protection"


nadd = Counter()
for r in rows(D / "migration-law/incoming/laws-subnational-2026-12-07c.csv"):
    s, title, url = r["country"], r["title"], r["official_link"]
    if url in nhave or (s, norm(title)) in nhave:
        continue
    year = r["adopted"][:4]
    base = f"{s.lower()}-{year or 'nd'}-{slug(title)}"[:60].rstrip("-")
    ids = {x["id"] for x in NL}; xid, k = base, 2
    while xid in ids: xid, k = f"{base[:57]}-{k}", k + 1
    NL.append({"id": xid, "s": s, "region": REGION[s], "title": title, "orig": r["title_original"], "no": r["number"],
               "year": year, "amended": r["amended"], "type": r["type"], "topic": ntopic(r["topic"]),
               "farm_domestic": r["covers_farm_or_domestic_work"], "url": url, "link": "text", "source_tier": r["source_tier"],
               "status": "Unverified", "note": f"{level(r)} {r['topic']}. Found in the subnational crawl of {DATE}. {r['note']}",
               "last_checked": DATE})
    nhave |= {url, (s, norm(title))}; nadd[s] += 1
write(NLP, nfields, NL)
print("National laws: added", sum(nadd.values()), dict(nadd))

# ---------------------------------------------------------------- 3. countries of origin (VN, ID, PK, PH)
OCP = D / "countries-of-origin/laws-policies.csv"
OC = rows(OCP); ofields = list(OC[0].keys())
ocp = ROOT / "site/countries-of-origin/oc-data.js"; js = ocp.read_text(encoding="utf-8")
ohave = {r["url"] for r in OC} | {(r["s"], norm(r["title"])) for r in OC}


def insert_js(js, s, line):
    """Insert a law line after the last line of the same state inside the laws: [ ... ] array."""
    L = js.split("\n")
    a = next(i for i, ln in enumerate(L) if ln.strip() == "laws: [")
    b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
    last = max((i for i in range(a, b) if L[i].lstrip().startswith("{s:" + J(s))), default=b - 1)
    if not L[last].rstrip().endswith(","):
        L[last] = L[last].rstrip() + ","
    L.insert(last + 1, line)
    return "\n".join(L)


oadd = Counter()
for r in rows(D / "countries-of-origin/incoming/laws-subnational-2026-12-07c.csv"):
    s, title, url = r["country"], r["title"], r["official_link"]
    if url in ohave or (s, norm(title)) in ohave:
        continue
    year = r["adopted"][:4]
    typ = r["type"]
    lk = "guidance" if r["source_tier"].startswith("official guidance") else "text"
    topic = f"{r['topic'][0].upper() + r['topic'][1:]} {TAG}"
    base = f"{s.lower()}-{year or 'nd'}-{slug(title)}"[:48].rstrip("-")
    ids = {x["id"] for x in OC}; xid, k = base, 2
    while xid in ids: xid, k = f"{base[:45]}-{k}", k + 1
    x = {"id": xid, "s": s, "title": title, "orig": r["title_original"], "year": year, "amended": r["amended"], "type": typ,
         "topic": topic, "url": url, "link": lk, "last_checked": DATE}
    pos = max((i for i, o in enumerate(OC) if o["s"] == s), default=len(OC) - 1)
    OC.insert(pos + 1, x); ohave |= {url, (s, norm(title))}; oadd[s] += 1
    js = insert_js(js, s, "    {s:%s, title:%s, orig:%s, year:%s, amended:%s, type:%s, topic:%s, url:%s, link:%s},"
                   % (J(s), J(title), J(x["orig"]), J(year), J(x["amended"]), J(typ), J(topic), J(url), J(lk)))
write(OCP, ofields, OC)
ocp.write_text(js, encoding="utf-8")
print("Countries of origin: added", sum(oadd.values()), dict(oadd))
