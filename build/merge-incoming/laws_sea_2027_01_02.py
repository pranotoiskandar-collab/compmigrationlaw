"""Publish the rules found in the Southeast Asia crawl of 2 January 2027 (official sources only, through oto's built-in
browser):

- Viet Nam, National Database of Legal Documents (vbpl.vn), title searches for người lao động Việt Nam đi làm việc ở
  nước ngoài, xuất cảnh, mua bán người, lao động nước ngoài and người Việt Nam ở nước ngoài: 20 instruments, among them
  Decree 451/2026 on complaints by workers abroad (22 December 2026), Decree 445/2026 amending the anti-trafficking
  decree, the expulsion decree 59/2026, Ministry of Public Security circulars on foreigners' residence, and provincial
  rules on support for outgoing workers and on foreigners' entry and residence;
- Indonesia, JDIH BPK (peraturan.bpk.go.id): 4 rules (labour attaché rule revoked, two regional levies on employers of
  foreign workers, a local-worker protection regulation);
- Philippines, DMW issuances API (dmw.gov.ph): Department Order 03-2026 on seasonal workers going to Korea.

Titles translated by IMR; texts not read; later amendment or repeal not checked.

Usage: python3 build/merge-incoming/laws_sea_2027_01_02.py SITE
Reads data/countries-of-origin/incoming/laws-oc-2027-01-02.csv; writes site/countries-of-origin/oc-data.js and
data/countries-of-origin/laws-policies.csv. Idempotent (rows already on the page by title are skipped).
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2027-01-02"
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


# ---------------------------------------------------------------- Viet Nam, Indonesia and the Philippines (countries of origin)
p = SITE / "countries-of-origin/oc-data.js"
items = [(r["country"], r) for r in rows(D / "countries-of-origin/incoming/laws-oc-2027-01-02.csv")]
items = [(s, r) for s, r in items if r["official_link"] + '"' not in p.read_text(encoding="utf-8")]
OCP = D / "countries-of-origin/laws-policies.csv"; OC = rows(OCP)
js, a, u = publish(p.read_text(encoding="utf-8"), OC, list(OC[0].keys()), items, {}, "laws: [", ("],", "]"), None)
p.write_text(js, encoding="utf-8"); write(OCP, list(OC[0].keys()), OC)
print("Viet Nam, Indonesia and the Philippines: added", a)
