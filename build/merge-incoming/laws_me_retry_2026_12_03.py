"""Publish the 8 UAE laws of the Middle East crawl retry (3 December 2026) in the Gulf laws table, as unverified.

Usage: python3 build/merge-incoming/laws_me_retry_2026_12_03.py
Adds the rows of data/middle-east/incoming/laws-ae-2026-12-03.csv to data/gcc/domestic-laws.csv and to GCC.laws in
site/gcc/gcc-data.js (after the last UAE row, checked = "no"), and gives Federal Decree-Law 29/2021 its own official
link (link-upgrades-2026-12-03.csv). Idempotent: rows whose link is already in the table are skipped.
"""
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV = ROOT / "data/gcc/domestic-laws.csv"
JS = ROOT / "site/gcc/gcc-data.js"
INC = ROOT / "data/middle-east/incoming"
DATE = "2026-12-03"
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
TOPIC = {"1601": "residence/sponsorship", "1558": "labor", "1599": "social security", "3975": "social security",
         "1480": "domestic work", "3968": "labor", "1212": "residence/sponsorship", "1529": "residence/sponsorship"}
TYPE = {"Cabinet Resolution": "decision", "Federal Decree-Law": "statute"}


def short_no(no):
    m = re.match(r"(Cabinet Resolution|Federal Decree-Law) No\. (\d+) of (\d{4})", no)
    return ({"Cabinet Resolution": "CR", "Federal Decree-Law": "FDL"}[m.group(1)] + f" {m.group(2)}/{m.group(3)}") if m else no


rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
fields = list(rows[0].keys())
src = JS.read_text(encoding="utf-8")
m = re.search(r"GCC\.laws = (\[.*?\]);\n", src, re.S)
js = json.loads(m.group(1))
have = {r["url"] for r in rows}

new_csv, new_js = [], []
for r in csv.DictReader(open(INC / "laws-ae-2026-12-03.csv", encoding="utf-8")):
    url = r["official_link"]
    if url in have:
        continue
    lid = url.rstrip("/").rsplit("/", 1)[-1]
    year = r["adopted"][:4]
    title = r["title"]
    no = r["number"]
    full = f"{no} {title.split(' ', 2)[2] if title.startswith(('Cabinet Resolution ', 'Federal Decree-Law ')) else title}"
    groups = (f"Unverified (AI-gathered from an official portal: UAE Legislation, English translation; Arabic prevails). "
              f"{r['note']} Text not yet checked.")
    rec = {"id": f"ae-{year}-{slug(full)}"[:48].rstrip("-"), "s": "AE", "title": full, "orig": r["title_original"],
           "no": short_no(no), "year": year, "amended": r["amended"], "type": TYPE.get(r["type"], "decision"),
           "topic": TOPIC.get(lid, "labor"), "groups": groups, "url": url, "link": "text", "checked": "no",
           "last_checked": DATE}
    new_csv.append(rec)
    new_js.append({k: rec[k] for k in ["s", "title", "orig", "no", "year", "amended", "type", "topic", "groups", "url", "link", "checked"]})

# Federal Decree-Law 29/2021: its own page on the official portal instead of the portal's home page
FDL29 = "https://uaelegislation.gov.ae/en/legislations/1528"
for coll in (rows, js):
    for x in coll:
        if x["s"] == "AE" and x["no"] == "Federal Decree-Law 29" and x["year"] == "2021":
            x["url"], x["link"] = FDL29, "text"
            if "last_checked" in x:
                x["last_checked"] = DATE


def insert_after_last_ae(coll, add):
    i = max(k for k, x in enumerate(coll) if x["s"] == "AE")
    return coll[:i + 1] + add + coll[i + 1:]


rows = insert_after_last_ae(rows, new_csv)
js = insert_after_last_ae(js, new_js)
with open(CSV, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fields, extrasaction="ignore", lineterminator="\n"); w.writeheader(); w.writerows(rows)
src = src[:m.start(1)] + json.dumps(js, ensure_ascii=False) + src[m.end(1):]
JS.write_text(src, encoding="utf-8")
print("gulf laws:", len(rows), "added", len(new_csv), "| gcc-data.js laws:", len(js))
