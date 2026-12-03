"""Publish the laws of the Southeast Asia re-crawl (3 December 2026, PR #92) as unverified rows.

Usage: python3 build/merge-incoming/laws_sea_recrawl_2026_12_03.py SITE
Idempotent: rows already in a table (same link, or same country and title) are not added twice.

1. Laos (32) and Timor-Leste (18) from data/countries-of-origin/incoming/laws-{la,tl}-2026-12-03.csv
   -> site/countries-of-origin/oc-sea.js (the Southeast Asian origin states block) and
      data/countries-of-origin/laws-policies.csv. Five laws already on the page pointed at the gazette's front page;
      they now link to the text itself and are not added again.
2. Brunei (22) from data/southeast-asia/incoming/laws-bn-2026-12-03.csv
   -> site/southeast-asia/sea-data.js and data/southeast-asia/domestic-laws.csv. Four rows marked
      "ON SITE (link upgrade)" replace the BRULAW front page link of the row already there.
Every new row says "(added 2026-12-03, unverified)" in its topic. Descriptive only: no scores or rankings.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2026-12-03"
D = ROOT / "data"
TAG = f"(added {DATE}, unverified)"


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8-sig")))


def write(p, fields, rs):
    eol = "\r\n" if p.exists() and b"\r\n" in p.read_bytes()[:4000] else "\n"  # keep the file's own line endings
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fields, extrasaction="ignore", restval="", lineterminator=eol); w.writeheader(); w.writerows(rs)


slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
J = lambda v: json.dumps(v, ensure_ascii=False)


def kind(t):
    t = t.lower()
    if t in ("law", "code", "decree-law"):
        return "statute"
    if "instruction" in t:
        return "guidance"
    return "regulation"


def title_of(r):
    t, n = r["title"], r["number"].strip()
    return f"{t} ({n})" if n and norm(n) not in norm(t) else t


def topic_of(r):
    t = r["topic"].strip()
    return f"{t[:1].upper()}{t[1:]} {TAG}"


def js_line(s, r, groups=None):
    d = dict(s=s, title=title_of(r), orig=r["title_original"], year=r["adopted"], amended=r["amended"], type=kind(r["type"]),
             topic=topic_of(r))
    parts = [f"{k}:{J(v)}" for k, v in d.items()]
    if groups:
        parts.append(f"groups:{J(groups)}")
    parts += [f"url:{J(r['official_link'])}", 'link:"text"']
    return "    {" + ", ".join(parts) + "}"


def set_url(js, s, title_part, url):
    L = js.split("\n"); n = 0
    for i, ln in enumerate(L):
        if ln.lstrip().startswith("{s:" + J(s)) and f'title:"{title_part}' in ln and "url:" in ln:
            L[i] = re.sub(r'url:"[^"]*", link:"[^"]*"', f'url:{J(url)}, link:"text"', ln); n += 1
    assert n == 1, (s, title_part, n)
    return "\n".join(L)


# ---------------------------------------------------------------- 1. Laos and Timor-Leste
INC = D / "countries-of-origin/incoming"
OCP = D / "countries-of-origin/laws-policies.csv"
OC = rows(OCP); oc_fields = list(OC[0].keys())
p = SITE / "countries-of-origin/oc-sea.js"; js = p.read_text(encoding="utf-8")
# incoming title -> title of the row already on the page
UPGRADE = {("LA", "Labour Law (amended)"): "Labour Law (No. 43/NA)",
           ("LA", "Decree on sending Lao workers to work abroad"): "Decree on the Dispatch of Lao Workers to Work Abroad",
           ("LA", "Law on Anti-Human Trafficking"): "Law on Anti-Trafficking in Persons",
           ("TL", "Labour Law"): "Labour Code (Law No. 4/2012)",
           ("TL", "Law on Preventing and Combating Trafficking in Persons, and fourth amendment to the Penal Code"): "Law No. 3/2017"}
have = {r["url"] for r in OC} | {(r["s"], norm(r["title"])) for r in OC}
new_lines, added_oc = [], 0
for cc in ("la", "tl"):
    for r in rows(INC / f"laws-{cc}-2026-12-03.csv"):
        s = r["country"]; key = (s, r["title"])
        up = next((v for k, v in UPGRADE.items() if k[0] == s and (r["title"] == k[1] or r["title"].startswith(k[1] + ","))), None)
        if up:
            if r["official_link"] not in js:
                js = set_url(js, s, up, r["official_link"])
            title, orig, year, typ, topic = up, "", r["adopted"], kind(r["type"]), topic_of(r)
        else:
            title, orig, year, typ, topic = title_of(r), r["title_original"], r["adopted"], kind(r["type"]), topic_of(r)
            if r["official_link"] not in js:
                new_lines.append(js_line(s, r))
        if r["official_link"] in have or (s, norm(title)) in have:
            continue
        rid = f"{s.lower()}-{year}-{slug(title)}"[:48]
        while rid in {x["id"] for x in OC}:
            rid = rid[:46] + "-" + str(int(rid[-1]) + 1 if rid[-2] == "-" and rid[-1].isdigit() else 2)
        OC.append(dict(id=rid, s=s, title=title, orig=orig, year=year, amended=r["amended"],
                       type=typ, topic=topic, url=r["official_link"], link="text", last_checked=DATE))
        have |= {r["official_link"], (s, norm(title))}; added_oc += 1
if new_lines:
    L = js.split("\n")
    a = next(i for i, ln in enumerate(L) if ln.strip() == "[].push.apply(G.laws, [")
    b = next(i for i in range(a, len(L)) if L[i].strip() == "]);")
    L[b - 1] = L[b - 1].rstrip().rstrip(",") + ","
    L[b:b] = [ln + "," for ln in new_lines[:-1]] + [new_lines[-1]]
    js = "\n".join(L)
    # the newest changelog entry is unshifted last, so it goes after the 1.3 line
    js = re.sub(r'(  if \(G\.changelog\) G\.changelog\.unshift\(\["2026-11-13".*\n)', lambda m: m.group(1) +
                    f"  if (G.changelog) G.changelog.unshift([\"{DATE}\",\"1.4\",\"Added {len(new_lines)} laws of Laos and Timor-Leste from the "
                    "Lao Official Gazette and the Jornal da República (unverified); five existing laws now link to their texts.\","
                    "\"Menambahkan " + str(len(new_lines)) + " peraturan Laos dan Timor-Leste dari Lembaran Resmi Laos dan Jornal da República "
                    "(belum diverifikasi); lima peraturan yang sudah ada kini bertaut ke teksnya.\"]);\n", js, count=1) if f'"{DATE}","1.4"' not in js else js
p.write_text(js, encoding="utf-8")
write(OCP, oc_fields, OC)
print("countries of origin: new page lines", len(new_lines), "| csv rows added", added_oc)

# ---------------------------------------------------------------- 2. Brunei
SDP = D / "southeast-asia/domestic-laws.csv"
SD = rows(SDP); sd_fields = list(SD[0].keys())
p = SITE / "southeast-asia/sea-data.js"; js = p.read_text(encoding="utf-8")
BN_UP = {"Employment Act (Chapter 278)": "Employment Order 2009", "Employment (Minimum Wage) Order": "Minimum Wage Order 2023",
         "Employment Agencies Order, 2004": "Employment Agencies Order 2004",
         "Workmen's Compensation Act (Chapter 74)": "Workmen's Compensation Act (Cap. 74)"}
have = {r["url"] for r in SD} | {(r["s"], norm(r["title"])) for r in SD}
added_js = added_sd = 0
for r in rows(D / "southeast-asia/incoming/laws-bn-2026-12-03.csv"):
    u = r["official_link"]
    if r["title"] in BN_UP:
        old = BN_UP[r["title"]]
        if u not in js:
            js = set_url(js, "BN", old, u)
        for x in SD:
            if x["s"] == "BN" and x["title"] == old:
                x["url"], x["link"], x["last_checked"] = u, "text", DATE
        continue
    if u not in js:
        line = js_line("BN", r, "BN-FW").strip()
        L = js.split("\n")
        a = next(i for i, ln in enumerate(L) if ln.strip() == "laws: [")
        b = next(i for i in range(a, len(L)) if L[i].strip() in ("],", "]"))
        last = max(i for i in range(a, b) if L[i].lstrip().startswith('{s:"BN"'))
        L[last] = L[last].rstrip().rstrip(",") + ","
        L.insert(last + 1, "    " + line + ("," if last + 1 < b - 0 and L[last + 1].strip() not in ("],", "]") else ""))
        js = "\n".join(L); added_js += 1
    if u in have or ("BN", norm(title_of(r))) in have:
        continue
    SD.append(dict(id=f"bn-{r['adopted'] or 'nd'}-{slug(title_of(r))}"[:48], s="BN", title=title_of(r), orig=r["title_original"],
                   year=r["adopted"], amended=r["amended"], type=kind(r["type"]), topic=topic_of(r), groups="BN-FW", url=u,
                   link="text", last_checked=DATE))
    have.add(u); added_sd += 1
p.write_text(js, encoding="utf-8")
write(SDP, sd_fields, SD)
print("Brunei: new page lines", added_js, "| csv rows added", added_sd)
