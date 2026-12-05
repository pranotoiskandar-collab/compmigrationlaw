"""Publish 45 more Indonesian laws and regulations found on 5 December 2026 in the legal database of the Audit Board of
Indonesia (peraturan.bpk.go.id), by title search for "perdagangan orang", "pekerja migran", "tenaga kerja indonesia",
"keimigrasian", "kewarganegaraan", "tenaga kerja asing", "warga negara asing" and "orang asing" (821 results read):
- trafficking: ratification of the Palermo Protocol and the ASEAN convention, the 2008 regulations on victim services
  and the national task force, two 2021/2024 women's ministry regulations, and 24 provincial, district and city rules
  from sending and border areas (Java, Bali, Nusa Tenggara, Sulawesi, North Sumatra, Riau Islands, Kalimantan);
- migrant workers: the 2013 regulation on coordinating returns, the 2011/2012 decisions on the integrated protection
  team and the task force for workers facing the death penalty abroad, the 2024 Manpower regulation on placement
  officers and families, the 2015 health-check fee regulation and the South Sulawesi one-stop service unit;
- immigration and citizenship: the 2011 Immigration Law and its 2024 amendment, the 2013 implementing regulation, the
  2025 rules on immigration supervision and administrative action and on diaspora visas, the 2006 Citizenship Law,
  the 2022 citizenship procedure amendment and the 2023 rule on children with dual citizenship.
Rules the database shows as repealed, and local levies on foreign worker permits, were left out.

Usage: python3 build/merge-incoming/laws_id_bpk_2026_12_05b.py SITE
Reads data/countries-of-origin/incoming/laws-id-bpk-2026-12-05b.csv; writes site/countries-of-origin/oc-data.js
and data/countries-of-origin/laws-policies.csv. Idempotent (rows already on the page by title are skipped).
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2026-12-05"
D = ROOT / "data"
TAG = f"(added {DATE}, unverified)"
J = lambda v: json.dumps(v, ensure_ascii=False)
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8-sig")))


def write(p, fields, rs):
    eol = "\r\n" if p.exists() and b"\r\n" in p.read_bytes()[:4000] else "\n"
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fields, extrasaction="ignore", restval="", lineterminator=eol); w.writeheader(); w.writerows(rs)


def kind(t):
    t = t.lower()
    if t in ("guidance", "policy", "constitution"):
        return t
    return "statute" if t in ("law", "code", "ordinance") else "regulation"


def title_of(r):
    t, n = r["title"], r["number"].strip()
    return f"{t} ({n})" if n and re.sub(r"\W", "", n.lower()) not in re.sub(r"\W", "", t.lower()) else t


def topic_of(r):
    t = r["topic"].strip()
    extra = "; official site of the government in power since February 2021" if "since February 2021" in r["source_tier"] else ""
    return f"{t[:1].upper()}{t[1:]} (added {DATE}, unverified{extra})"


def line(s, r, groups=None):
    d = dict(s=s, title=title_of(r), orig=r["title_original"], year=r["adopted"], amended=r["amended"], type=kind(r["type"]), topic=topic_of(r))
    parts = [f"{k}:{J(v)}" for k, v in d.items()] + ([f"groups:{J(groups)}"] if groups else []) + [f"url:{J(r['official_link'])}", 'link:"text"']
    return "    {" + ", ".join(parts) + "}"


def set_url(js, s, title_part, url):
    L = js.split("\n"); n = 0
    for i, ln in enumerate(L):
        if ln.lstrip().startswith("{s:" + J(s)) and f'title:"{title_part}' in ln:
            L[i] = re.sub(r'url:"[^"]*", link:"[^"]*"', f'url:{J(url)}, link:"text"', ln); n += 1
    assert n == 1, (s, title_part, n)
    return "\n".join(L)


def insert_after_state(js, s, ln, start_marker, end_markers):
    L = js.split("\n")
    a = next(i for i, x in enumerate(L) if x.strip() == start_marker)
    b = next(i for i in range(a, len(L)) if L[i].strip() in end_markers)
    last = max((i for i in range(a, b) if L[i].lstrip().startswith("{s:" + J(s))), default=b - 1)
    tail = L[last].rstrip()
    had_comma = tail.endswith(",")
    L[last] = tail if had_comma else tail + ","
    L.insert(last + 1, ln + ("," if had_comma else ""))
    return "\n".join(L)


def unique_id(base, used):
    rid = base[:48]; k = 2
    while rid in used:
        rid = f"{base[:45]}-{k}"; k += 1
    used.add(rid); return rid


def publish(js, csvrows, fields, items, upgrade, start, ends, groups_of):
    used = {r["id"] for r in csvrows}; added = up = 0
    for s, r in items:
        u = r["official_link"]
        old = upgrade.get((s, r["title"]))
        if old:
            if u not in js:
                js = set_url(js, s, old, u); up += 1
            for x in csvrows:
                if x["s"] == s and x["title"].startswith(old):
                    x["url"], x["link"], x["last_checked"] = u, "text", DATE
            continue
        if f"title:{J(title_of(r))}" in js:  # by title: some Cambodian amendments share the Royal Kram page link
            continue
        g = groups_of(r) if groups_of else None
        js = insert_after_state(js, s, line(s, r, g), start, ends); added += 1
        row = dict(id=unique_id(f"{s.lower()}-{r['adopted'] or 'nd'}-{slug(title_of(r))}", used), s=s, title=title_of(r),
                   orig=r["title_original"], year=r["adopted"], amended=r["amended"], type=kind(r["type"]), topic=topic_of(r),
                   url=u, link="text", last_checked=DATE)
        if "groups" in fields:
            row["groups"] = g
        csvrows.append(row)
    return js, added, up


# ---------------------------------------------------------------- 1. Thailand and Malaysia


# ---------------------------------------------------------------- Indonesia, JDIH Kemnaker
items = [(r["country"], r) for r in rows(D / "countries-of-origin/incoming/laws-id-bpk-2026-12-05b.csv")]
OCP = D / "countries-of-origin/laws-policies.csv"; OC = rows(OCP)
p = SITE / "countries-of-origin/oc-data.js"
js, a, u = publish(p.read_text(encoding="utf-8"), OC, list(OC[0].keys()), items, {}, "laws: [", ("],", "]"), None)
p.write_text(js, encoding="utf-8"); write(OCP, list(OC[0].keys()), OC)
print("Indonesia BPK database, trafficking, migrant workers, immigration and citizenship: added", a)
