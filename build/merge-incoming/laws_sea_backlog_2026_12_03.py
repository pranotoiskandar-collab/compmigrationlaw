"""Publish the Southeast Asian law files of 2 December 2026 that were still incoming, as unverified rows.

Usage: python3 build/merge-incoming/laws_sea_backlog_2026_12_03.py SITE
Idempotent: rows whose link is already on the page are not added twice.

1. Thailand (51, Royal Gazette PDFs) and Malaysia (47, Laws of Malaysia portal) from
   data/southeast-asia/incoming/laws-{th,my}-2026-12-02.csv -> site/southeast-asia/sea-data.js and
   data/southeast-asia/domestic-laws.csv. Rows that are already on the page with only the portal front page
   ("db") get the direct link instead (UPGRADE below); rows already linked to a text are left alone.
2. Cambodia (21) and Myanmar (19) from data/countries-of-origin/incoming/laws-kh-mm-2026-12-02.csv
   -> site/countries-of-origin/oc-sea.js and data/countries-of-origin/laws-policies.csv. Myanmar links are to the
   Ministry of Labour site run by the government in power since February 2021; the topic says so.
Every new row says "(added 2026-12-03, unverified)" in its topic.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2026-12-03"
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
SEA_UP = {("TH", "Anti-Trafficking in Persons Act B.E. 2551 (2008)"): "Anti-Trafficking in Persons Act B.E. 2551",
          ("TH", "Work in Fishing Act B.E. 2562 (2019)"): "Work in Fishing Act",
          ("MY", "Employment Act 1955"): "Employment Act 1955",
          ("MY", "Private Employment Agencies Act 1981"): "Private Employment Agencies Act 1981",
          ("MY", "Anti-Trafficking in Persons and Anti-Smuggling of Migrants Act 2007"): "Anti-Trafficking in Persons and Anti-Smuggling of Migrants Act 2007",
          ("MY", "Trade Unions Act 1959"): "Trade Unions Act 1959",
          ("MY", "Employees' Social Security Act 1969"): "Employees' Social Security Act 1969",
          ("MY", "National Wages Consultative Council Act 2011"): "National Wages Consultative Council Act 2011",
          ("MY", "Labour Ordinance [Sarawak Cap. 76]"): "Sarawak Labour Ordinance",
          ("MY", "Labour Ordinance of Sabah"): "Sabah Labour Ordinance",
          ("MY", "Workers' Minimum Standards of Housing and Amenities Act 1990"): "Employees' Minimum Standards of Housing"}
SKIP = {("TH", "Royal Ordinance on the Management of Foreign Workers' Employment, B.E. 2560 (2017)"), ("MY", "Immigration Act 1959/63")}
inc = D / "southeast-asia/incoming"
items = []
for cc in ("th", "my"):
    for r in rows(inc / f"laws-{cc}-2026-12-02.csv"):
        if (r["country"], r["title"]) in SKIP or (r["country"], r["title"].split(",")[0]) in SKIP:
            continue
        if r["country"] == "TH" and "labour protection in agricultural work, B.E. 2557" in r["title"]:
            SEA_UP[("TH", r["title"])] = "Ministerial Regulation on Labour Protection in Agricultural Work"
        if r["country"] == "TH" and "labour protection in sea fishing work, B.E. 2557" in r["title"]:
            SEA_UP[("TH", r["title"])] = "Ministerial Regulation on Labour Protection in Sea Fishing Work"
        items.append((r["country"], r))
skipped = [r["title"] for s, r in items if "Already on the site" in r["note"] and (s, r["title"]) not in SEA_UP]
items = [(s, r) for s, r in items if (s, r["title"]) in SEA_UP or "Already on the site" not in r["note"]]


def sea_groups(r):
    if r["country"] == "MY":
        return "MY-PLT MY-DW"
    t = (r["title"] + r["topic"]).lower()
    return "TH-AGR" if "agricultur" in t else "TH-FSH" if "fishing" in t else "TH-MOU TH-AGR TH-FSH"


SDP = D / "southeast-asia/domestic-laws.csv"; SD = rows(SDP)
p = SITE / "southeast-asia/sea-data.js"
js, a, u = publish(p.read_text(encoding="utf-8"), SD, list(SD[0].keys()), items, SEA_UP, "laws: [", ("],", "]"), sea_groups)
p.write_text(js, encoding="utf-8"); write(SDP, list(SD[0].keys()), SD)
print("Thailand and Malaysia: added", a, "| links upgraded", u, "| already on site, left alone:", skipped)

# ---------------------------------------------------------------- 2. Cambodia and Myanmar
OC_UP = {("KH", "Law on Suppression of Human Trafficking and Sexual Exploitation"): "Law on Suppression of Human Trafficking",
         ("KH", "Sub-Decree on the Management of Sending Cambodian Workers Abroad through Private Recruitment Agencies"): "Sub-Decree No. 190",
         ("MM", "Overseas Employment Law, 1999"): "Law Relating to Overseas Employment"}
items = [(r["country"], r) for r in rows(D / "countries-of-origin/incoming/laws-kh-mm-2026-12-02.csv")]
OCP = D / "countries-of-origin/laws-policies.csv"; OC = rows(OCP)
p = SITE / "countries-of-origin/oc-sea.js"
js, a, u = publish(p.read_text(encoding="utf-8"), OC, list(OC[0].keys()), items, OC_UP, "[].push.apply(G.laws, [", ("]);",), None)
if a and f'"{DATE}","1.5"' not in js:
    js = re.sub(r'(  if \(G\.changelog\) G\.changelog\.unshift\(\["2026-12-03","1\.4".*\n)', lambda m: m.group(1) +
                f'  if (G.changelog) G.changelog.unshift(["{DATE}","1.5","Added {a} laws of Cambodia and Myanmar from the labour ministries\' sites '
                '(unverified; the Myanmar site is run by the government in power since February 2021); three existing laws now link to their texts.",'
                f'"Menambahkan {a} peraturan Kamboja dan Myanmar dari situs kementerian ketenagakerjaan (belum diverifikasi; situs Myanmar dikelola '
                'oleh pemerintah yang berkuasa sejak Februari 2021); tiga peraturan yang sudah ada kini bertaut ke teksnya."]);\n', js, count=1)
p.write_text(js, encoding="utf-8"); write(OCP, list(OC[0].keys()), OC)
print("Cambodia and Myanmar: added", a, "| links upgraded", u)
