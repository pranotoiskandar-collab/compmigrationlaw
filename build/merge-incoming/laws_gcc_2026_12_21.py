"""GCC crawl of 21 December 2026: laws and lower-level rules (QA, BH, AE, SA) into the Gulf laws table, as unverified.

Usage: python3 build/merge-incoming/laws_gcc_2026_12_21.py
Reads every data/gcc/incoming/laws-*-2026-12-21*.csv written in this round (not the subnational file of
PR #162) and adds new rows to data/gcc/domestic-laws.csv and GCC.laws in site/gcc/gcc-data.js, right
after the last row of the same country, checked = "no". Idempotent (skips links already present).

Incoming columns: country, subnational_unit (may be empty), title, title_original, number, type,
topic (free text, kept in the note), adopted (YYYY or YYYY-MM-DD), official_link, source_tier,
site_status, note, and optionally category (one of the table's topic values) and link.
"""
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV, JS = ROOT / "data/gcc/domestic-laws.csv", ROOT / "site/gcc/gcc-data.js"
DATE = "2026-12-21"
FILES = sorted((ROOT / "data/gcc/incoming").glob("laws-*-2026-12-21*.csv"))
FILES = [f for f in FILES if "subnational" not in f.name]
TYPES = {"law": "statute", "statute": "statute", "regulation": "regulation", "decision": "decision",
         "policy": "policy", "guide": "policy", "guidance": "policy", "decree": "decision", "agreement": "decision"}


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def category(r):
    if r.get("category"):
        return r["category"]
    t = (r["topic"] + " " + r["title"]).lower()
    for key, cat in (("health insurance", "social security"), ("social insurance", "social security"),
                     ("occupational", "OSH/heat"), ("osh", "OSH/heat"), ("safety", "OSH/heat"), ("heat", "OSH/heat"),
                     ("domestic", "domestic work"), ("recruit", "recruitment"), ("wage", "wages"),
                     ("traffick", "trafficking"), ("dispute", "disputes"), ("residen", "residence/sponsorship"),
                     ("visa", "residence/sponsorship"), ("entry", "residence/sponsorship")):
        if key in t:
            return cat
    return "labor"


def portal(r):
    m = re.search(r"\(([^)]*)\)", r["source_tier"])
    return m.group(1).split(";")[0] if m else r["source_tier"]


rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
fields = list(rows[0].keys())
src = JS.read_text(encoding="utf-8")
m = re.search(r"GCC\.laws = (\[.*?\]);\n", src, re.S)
js = json.loads(m.group(1))
have_url = {r["url"] for r in rows}
have_id = {r["id"] for r in rows}
added = 0
for f in FILES:
    for r in csv.DictReader(open(f, encoding="utf-8")):
        if r["official_link"] in have_url:
            continue
        s = r["country"]
        if r["site_status"] == "link upgrade":  # same country + original title: replace the link
            for coll in (rows, js):
                for x in coll:
                    if x["s"] == s and x["orig"] == r["title_original"]:
                        x["url"], x["link"] = r["official_link"], "text"
                        if "last_checked" in x:
                            x["last_checked"] = DATE
            continue
        year = r["adopted"][:4]
        rid = f"{s.lower()}-{year or 'nd'}-{slug(r['title'])}"[:60].rstrip("-")
        k = 2
        while rid in have_id:
            rid = f"{s.lower()}-{year or 'nd'}-{slug(r['title'])}"[:57].rstrip("-") + f"-{k}"; k += 1
        sub = f"Subnational rule ({r['subnational_unit']}). " if r.get("subnational_unit") else ""
        groups = (f"{sub}{r['topic']}. Unverified (AI-gathered from an official portal: {portal(r)}). {r['note']}").strip()
        rec = {"id": rid, "s": s, "title": r["title"], "orig": r["title_original"], "no": r["number"], "year": year,
               "amended": "", "type": TYPES.get(r["type"], r["type"]), "topic": category(r), "groups": groups,
               "url": r["official_link"], "link": r.get("link") or ("guidance" if r["type"] in ("guidance", "guide", "policy") else "text"), "checked": "no", "last_checked": DATE}
        i = max(k for k, x in enumerate(rows) if x["s"] == s)
        rows.insert(i + 1, rec)
        j = max(k for k, x in enumerate(js) if x["s"] == s)
        js.insert(j + 1, {key: rec.get(key, "") for key in js[0].keys()})
        have_url.add(rec["url"]); have_id.add(rid); added += 1

# The 2023 Saudi domestic workers regulation is replaced by the one published on 18 Dec 2026.
OLD_SA = "sa-2023-domestic-workers-and-those-in-their-posi"
NOTE = (" Replaced by the Regulation of Domestic Workers and Those in Their Position published in Umm Al-Qura"
        " on 18 Dec 2026 (in force 90 days after issue, around mid-March 2027).")
old_url = next((x["url"] for x in rows if x["id"] == OLD_SA), None)
for coll in (rows, js):  # the JS rows carry no id, so match them by link
    for x in coll:
        if old_url and x["url"] == old_url and x["s"] == "SA" and NOTE.strip() not in x["groups"]:
            x["groups"] = x["groups"].rstrip().rstrip(".") + "." + NOTE

with open(CSV, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fields, extrasaction="ignore", lineterminator="\n")
    w.writeheader(); w.writerows(rows)
JS.write_text(src[:m.start(1)] + json.dumps(js, ensure_ascii=False) + src[m.end(1):], encoding="utf-8")
print("gulf laws:", len(rows), "added", added, "from", [f.name for f in FILES])
