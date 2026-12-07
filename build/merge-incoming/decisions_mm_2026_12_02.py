"""Turn the Myanmar Law Reports candidates (crawl of 2 December 2026) into Court Decisions entries (status C).

Usage: python3 build/merge-incoming/decisions_mm_2026_12_02.py SITE OUT.json
Reads   data/countries-of-origin/incoming/court-decisions-mm-2026-12-02.csv (49 rows from rcms.usc.gov.mm)
Writes  OUT.json for patch_site_decisions.py. Listing only: the reports have not been read. The name gives the law
report citation and the machine-tagged headnote topics; the Burmese headnote goes into the summary. The date is the
law report year. The Supreme Court's site is run by the government in power since February 2021 (said in the summary).
Rows already on the site (same link or id) are skipped.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
existing = json.loads((SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8").split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
ids = {d["id"] for d in existing}
urls = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}

COURT = {"ပြည်ထောင်စုတရားလွှတ်တော်ချုပ်ရုံး": "Supreme Court of the Union (Myanmar)", "နိုင်ငံတော်တရားရုံးချုပ်": "Chief Court (Myanmar)"}
TOPIC = {"citizenship": (["nationality"], ["residence"]), "foreigners registration": (["residence", "status"], ["residence"]),
         "deportation/expulsion": (["expulsion"], ["arrest"]), "Immigration Act offences": (["residence", "criminal"], ["arrest"]),
         "passports": (["status"], ["passport"]), "property restrictions on foreigners": (["status"], ["residence"]),
         "residents registration": (["residence"], ["residence"])}
out, skipped = [], []
for r in csv.DictReader(open(ROOT / "data/countries-of-origin/incoming/court-decisions-mm-2026-12-02.csv", encoding="utf-8-sig")):
    m = re.match(r"Myanmar Law Reports (\d{4}), pp\. ([\d-]+)", r["note"])
    year, pages = m.group(1), m.group(2)
    tags = re.search(r"machine-tagged\): ([^.]*)\.", r["note"]).group(1)
    tags = [] if tags == "none tagged" else [t.strip() for t in tags.split(",")]
    issues, sits = [], []
    for t in tags:
        i, s = TOPIC[t]; issues += [x for x in i if x not in issues]; sits += [x for x in s if x not in sits]
    if not issues:
        issues = ["residence"]
    cat = r["category"]
    branch = "criminal" if cat.startswith("ရာဇဝတ်") else "constitutional" if cat.startswith("စာချွန်") else "private"
    rid = r["official_link"].rstrip("/").rsplit("/", 1)[1]
    cite = f"Myanmar Law Reports {year}, pp. {pages}"
    e = dict(id=f"c-mm-mlr-{year}-{pages}", name=f"{cite} ({', '.join(tags) if tags else 'foreigners; topic to be read'})",
             court=COURT[r["court_local"]], cc="MM", region="asia", forum="origin", tier="national", level="apex", date=year,
             cite=cite, sector="", issues=issues, situations=sits[:2], stages=[3], outcome="unknown", follow="unknown", status="C",
             q="", q_id="", held="", harvest=True, tools=[], args=[], after=[], plain_id=ID_TEXT, branch=branch,
             plain=(f"Listing only; report not read. Date is the law report year. Burmese headnote: {r['case_name_local']} "
                    f"Search terms that found it: {r['search_term']}. Relevance to migration not yet checked. The court's site is run "
                    "by the government in power since February 2021."),
             src=[{"t": "Supreme Court of the Union, Myanmar Law Reports (rcms.usc.gov.mm); site of the government in power since February 2021",
                   "u": r["official_link"]}])
    if e["id"] in ids or r["official_link"].rstrip("/") in urls:
        skipped.append(e["id"]); continue
    ids.add(e["id"]); urls.add(r["official_link"].rstrip("/")); out.append(e)

json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out), Counter(e["branch"] for e in out), "skipped:", skipped)
