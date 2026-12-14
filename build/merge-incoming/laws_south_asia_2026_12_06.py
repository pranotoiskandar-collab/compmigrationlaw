"""Publish the laws and lower-level rules of the South Asia crawl of 6 December 2026 (ten rounds) as unverified rows.

Usage: python3 build/merge-incoming/laws_south_asia_2026_12_06.py SITE
Idempotent: rows already in a table (same link, or same country and title) are not added twice.
Reads data/countries-of-origin/incoming/laws-south-asia-2026-12-06.csv and
      data/countries-of-origin/incoming/instruments-in-emigrate-2026-12-06.csv.

Countries of origin (laws-policies.csv + oc-data.js): Bangladesh (16: Ministry of Expatriates' Welfare laws and
policies pages; 2025 recruiting-agent licence rules and amendments, classification rules amendments, welfare board
rules amendments, insurance circular and policy, reintegration policy 2025, health-check, housekeeping-training and
remains-transport policies, Japan SSW/TITP sending guidelines, Lebanon guideline), Nepal (6: Foreign Employment Board
procedures and directives, DoFE Qatar minimum wage), Pakistan (5: BEOE procedures and SOPs), Sri Lanka (4: SLBFE
standard forms), India (2: Immigration and Foreigners Rules and Order 2025, Bureau of Immigration).
Maldives (11: Government Gazette; Employment Act amendments 5-6, wage-enforcement regulation, worker housing
standards, Employment Agencies Regulation 2022 + amendment, Employment Tribunal rules) -> national-laws.csv.
India (17 bilateral labour mobility agreements and protocols posted on eMigrate) -> instruments.csv + oc-data.js
frameworks (signing dates from the MEA list of labour mobility agreements).
Every new law row says "(added 2026-12-06, unverified)" in its topic. Descriptive only: no scores or rankings.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2026-12-06"
D = ROOT / "data"
TAG = f"(added {DATE}, unverified)"
J = lambda v: json.dumps(v, ensure_ascii=False)
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8-sig")))


def write(p, fields, rs):
    eol = "\r\n" if p.exists() and b"\r\n" in p.read_bytes()[:4000] else "\n"  # keep the file's own line endings
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fields, extrasaction="ignore", restval="", lineterminator=eol); w.writeheader(); w.writerows(rs)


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


def set_js_url(js, s, title, url, link):
    L, n = js.split("\n"), 0
    for i, ln in enumerate(L):
        if ln.lstrip().startswith("{s:" + J(s)) and "title:" + J(title) in ln:
            L[i] = re.sub(r'url:"[^"]*", link:"[^"]*"', f"url:{J(url)}, link:{J(link)}", ln); n += 1
    return "\n".join(L), n


TYPE = {"act": "statute", "ordinance": "statute", "rules": "regulation", "regulations": "regulation", "order": "regulation", "notification": "regulation",
        "policy": "policy", "guidance": "guidance"}
INC = D / "countries-of-origin/incoming"
GENERIC = {"https://documents.gov.lk/web/acts"}
NEW = rows(INC / "laws-south-asia-2026-12-06.csv")


def kind(r):
    t = r["source_tier"].lower()
    return "guidance" if (r["type"].lower() == "guidance" or "policy" in r["type"].lower() and "agency" in t) else "text"


def topic_of(r):
    t = (r["topic"] or "Migration-related law").replace(";", ",")
    return f"{t[0].upper() + t[1:]} {TAG}"


# ---------------------------------------------------------------- 1. countries of origin (IN, BD, PK, NP, LK)
OCP = D / "countries-of-origin/laws-policies.csv"
OC = rows(OCP); fields = list(OC[0].keys())
ocp = SITE / "countries-of-origin/oc-data.js"; js = ocp.read_text(encoding="utf-8")
have = {r["url"] for r in OC} | {(r["s"], norm(r["title"])) for r in OC}
add, up = Counter(), []
for r in NEW:
    s, title, url = r["country"], r["title"], r["official_link"]
    if s not in ("IN", "BD", "PK", "NP", "LK"):
        continue
    if r["site_status"].startswith("ON SITE"):
        m = re.search(r"laws-policies\.csv ([a-z0-9-]+)", r["site_status"])
        for x in OC:
            if m and x["id"] == m.group(1) and x["url"] != url:
                js, n = set_js_url(js, s, x["title"], url, "text")
                x["url"], x["link"], x["last_checked"] = url, "text", DATE
                up.append((x["id"], n))
        have.add(url); continue
    if (url in have and url not in GENERIC) or (s, norm(title)) in have:
        continue
    year = (r.get("adopted") or "")[:4]
    typ = TYPE.get(r["type"].lower(), "statute")
    lk = kind(r)
    x = {"id": f"{s.lower()}-{year or 'nd'}-{slug(title)}"[:48].rstrip("-"), "s": s, "title": title, "orig": r["title_original"],
         "year": year, "amended": r["amended"], "type": typ, "topic": topic_of(r), "url": url, "link": lk, "last_checked": DATE}
    base, n = x["id"], 2  # titles can share their first 48 characters
    while x["id"] in {o["id"] for o in OC}:
        x["id"] = f"{base[:45]}-{n}"; n += 1
    pos = max((i for i, o in enumerate(OC) if o["s"] == s), default=len(OC) - 1)  # after the state's last row; no re-sorting
    OC.insert(pos + 1, x); have |= {url, (s, norm(title))}; add[s] += 1
    js = insert_js(js, s, "    {s:%s, title:%s, orig:%s, year:%s, amended:%s, type:%s, topic:%s, url:%s, link:%s},"
                   % (J(s), J(title), J(x["orig"]), J(year), J(x["amended"]), J(typ), J(x["topic"]), J(url), J(lk)))
write(OCP, fields, OC)
ocp.write_text(js, encoding="utf-8")
print("Countries of origin: added", sum(add.values()), dict(add), "links upgraded:", up)

# ---------------------------------------------------------------- 2. national laws (BT, MV)
NLP = D / "migration-law/national-laws.csv"
NL = rows(NLP); nfields = list(NL[0].keys())
nhave = {r["url"] for r in NL} | {(r["s"], norm(r["title"])) for r in NL}
nadd = Counter()
TOPIC = {"citizenship": "nationality", "trafficking": "trafficking", "immigration": "mobility", "labour": "labour",
         "passport": "mobility", "child": "children"}
for r in NEW:
    s, title, url = r["country"], r["title"], r["official_link"]
    if s not in ("BT", "MV") or url in nhave or (s, norm(title)) in nhave:
        continue
    year = (r.get("adopted") or "")[:4]
    low = (r["topic"] + " " + title).lower()
    topic = next((v for k, v in TOPIC.items() if k in low), "mobility")
    x = {"id": f"{s.lower()}-{year or 'nd'}-{slug(title)}"[:60].rstrip("-"), "s": s, "region": "asia", "title": title,
         "orig": r["title_original"], "no": r["number"], "year": year, "amended": r["amended"], "type": TYPE.get(r["type"].lower(), "statute"),
         "topic": topic, "farm_domestic": r["covers_farm_or_domestic_work"], "url": url, "link": "text",
         "source_tier": r["source_tier"], "status": "Unverified",
         "note": f"Found in the South Asia crawl of {DATE}; the text was not read. {r['note']}".strip(), "last_checked": DATE}
    NL.append(x); nhave |= {url, (s, norm(title))}; nadd[s] += 1
write(NLP, nfields, NL)
print("National laws: added", sum(nadd.values()), dict(nadd))


# ---------------------------------------------------------------- 3. India's bilateral labour agreements (eMigrate)
INP = D / "countries-of-origin/instruments.csv"
INS = rows(INP); ifields = list(INS[0].keys())
fjs = ocp.read_text(encoding="utf-8")
ihave = {(r["s"], r["partner"], norm(r["title"])) for r in INS}
iadd = 0
for r in rows(INC / "instruments-in-emigrate-2026-12-06.csv"):
    key = (r["s"], r["partner"], norm(r["title"]))
    if key in ihave:
        continue
    scope = f"{r['term']}. Text: {r['official_link']}"
    x = {"id": f"in-{r['signed'][:4] or 'nd'}-{slug(r['partner'] + ' ' + r['title'])}"[:48].rstrip("-"), "s": "IN", "partner": r["partner"],
         "title": r["title"], "level": "bilateral", "nature": r["nature"], "signed": r["signed"], "in_force": "", "scope": scope,
         "last_checked": DATE}
    pos = max(i for i, o in enumerate(INS) if o["s"] == "IN")
    INS.insert(pos + 1, x); ihave.add(key); iadd += 1
    L = fjs.split("\n")
    a = next(i for i, ln in enumerate(L) if ln.strip() == "frameworks: [")
    last = max(i for i in range(a, len(L)) if L[i].lstrip().startswith('{s:"IN", partner:'))
    L.insert(last + 1, "    {s:%s, partner:%s, title:%s, level:\"bilateral\", nature:%s, signed:%s, in_force:\"\", scope:%s},"
             % (J("IN"), J(r["partner"]), J(r["title"]), J(r["nature"]), J(r["signed"]), J(scope)))
    fjs = "\n".join(L)
write(INP, ifields, INS)
ocp.write_text(fjs, encoding="utf-8")
print("Instruments: added", iadd)
