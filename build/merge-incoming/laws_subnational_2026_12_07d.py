"""Publish round 4 of the subnational crawl of 7 December 2026 ("five more rounds" on subnational and implementing rules) as unverified rows.

Usage: python3 build/merge-incoming/laws_subnational_2026_12_07d.py
Idempotent: a row whose link, or whose country and title, is already in a table is not added again.

Reads two incoming files (same columns as other incoming law files, plus `subnational_unit`):
- data/migration-law/incoming/laws-subnational-2026-12-07d.csv: Medellin's migration policy (Acuerdo 012 de 2024) and two
  Ecuadorian cantonal human mobility ordinances -> data/migration-law/national-laws.csv.
- data/countries-of-origin/incoming/laws-subnational-2026-12-07d.csv: 39 Vietnamese provincial rules (vbpl.vn) on foreign
  workers (work permit delegation under Decree 219/2025, coordination, fees) and trafficking victim support; 14 Indonesian
  provincial and regency manpower and local-hiring rules (peraturan.bpk.go.id); India's OSH (Central) Rules 2026
  -> data/countries-of-origin/laws-policies.csv and site/countries-of-origin/oc-data.js.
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


# ---------------------------------------------------------------- 2. national laws (CO, EC)
NLP = D / "migration-law/national-laws.csv"
NL = rows(NLP); nfields = list(NL[0].keys())
nhave = {r["url"] for r in NL} | {(r["s"], norm(r["title"])) for r in NL}
REGION = {"CO": "americas", "EC": "americas"}


def ntopic(t):
    t = t.lower()
    if "inspection" in t: return "labor; inspection"
    if "intermediaries" in t or "recruitment" in t: return "labor; recruitment"
    if "dispute" in t: return "labor; disputes"
    if "wage arrears" in t: return "labor; wages"
    if "anti-traffi" in t: return "protection; trafficking"
    if "platform" in t or "rural migrant" in t: return "labor"
    if "migration policy" in t or "policy for" in t or "human mobility" in t: return "protection; integration"
    if "township" in t: return "labor; economic activity"
    if "internal migrants" in t: return "mobility; internal migration"
    if "wage" in t: return "labor; wages"
    if "domestic" in t: return "labor; domestic work"
    if "forced labour" in t: return "trafficking; forced labour"
    return "protection"


nadd = Counter()
for r in rows(D / "migration-law/incoming/laws-subnational-2026-12-07d.csv"):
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

# ---------------------------------------------------------------- 3. countries of origin (VN, ID, IN)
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
for r in rows(D / "countries-of-origin/incoming/laws-subnational-2026-12-07d.csv"):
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
