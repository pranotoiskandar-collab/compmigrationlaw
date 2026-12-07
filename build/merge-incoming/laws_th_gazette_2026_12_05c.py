"""Publish 43 Thai implementing rules found on 5 December 2026 by title search of the Royal Thai Government Gazette
(ratchakitcha.soc.go.th) for "การบริหารจัดการการทำงานของคนต่างด้าว" (the 2017 Royal Ordinance on foreign workers),
"ไปทำงานในต่างประเทศ" (working abroad) and "จัดหางานและคุ้มครองคนหางาน" (the Recruitment and Job-Seekers Protection Act):
- under the foreign workers law: fee rules, Foreign Workers Fund spending, assistance and repatriation-deposit rules,
  employer reporting, change of employer, work permit criteria, informant rewards, NCPO Order 33/2560;
- for Thai workers going abroad: the 1985 Act and its 1994 and 2001 amendments, ministerial regulations, Ministry of
  Labour and Department of Employment rules on the overseas workers fund, employers taking staff abroad, online
  permits, health examinations, skill tests, refunds of fees and administrative fines.
Appointment orders, audit reports, parliamentary notices and expired COVID-19 measures were left out. Titles translated
by IMR; texts not read; later amendment or repeal not checked.

Usage: python3 build/merge-incoming/laws_th_gazette_2026_12_05c.py SITE
Reads data/southeast-asia/incoming/laws-th-gazette-2026-12-05c.csv; writes site/southeast-asia/sea-data.js and
data/southeast-asia/domestic-laws.csv. Idempotent (rows already on the page by title are skipped).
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
    if t == "guidance":
        return "guidance"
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


# ---------------------------------------------------------------- Thailand, Royal Gazette
items = [(r["country"], r) for r in rows(D / "southeast-asia/incoming/laws-th-gazette-2026-12-05c.csv")]
SDP = D / "southeast-asia/domestic-laws.csv"; SD = rows(SDP)
p = SITE / "southeast-asia/sea-data.js"
js, a, u = publish(p.read_text(encoding="utf-8"), SD, list(SD[0].keys()), items, {}, "laws: [", ("],", "]"), lambda r: r["groups"])
p.write_text(js, encoding="utf-8"); write(SDP, list(SD[0].keys()), SD)
print("Thailand Royal Gazette, implementing rules: added", a)
