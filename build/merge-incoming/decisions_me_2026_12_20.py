"""Turn the Middle East crawl of 20 December 2026 into Court Decisions entries.

Usage: python3 build/merge-incoming/decisions_me_2026_12_20.py SITE OUT.json   then patch_site_decisions.py SITE OUT.json
Reads
  data/middle-east/incoming/court-decisions-2026-12-20.csv   Egypt: Supreme Constitutional Court (and its predecessor,
      the Supreme Court) on Law 15/1963 banning foreigners from owning agricultural land; from the court's own
      rulings database (sccourt.gov.eg), subject line and operative part.
  data/gcc/incoming/court-decisions-qa-2026-12-20.csv        Qatar: Court of Cassation rulings on Al Meezan
      (almeezan.qa, Ministry of Justice), read in full.
  data/gcc/incoming/court-decisions-bh-2026-12-20.csv        Bahrain: Court of Cassation principles on the
      Supreme Judicial Council's site (ahkam.sjc.bh), if the file exists.
Every new entry has status C (unverified). Neutral, flat wording (Gulf). Rows already on the site (same citation
and court, or same link, or same id) are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
bycite = {norm(d.get("cite", "")) + "|" + norm(d.get("court", "")) for d in existing}
cites = {norm(d.get("cite", "")) for d in existing if d.get("cc") == "EG"}
urls = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}
ids = {d["id"] for d in existing}
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
SRC = {"EG": "Supreme Constitutional Court of Egypt, rulings database (official, Arabic)",
       "QA": "Al Meezan, Qatar Legal Portal, Ministry of Justice, rulings (official, Arabic)",
       "BH": "Supreme Judicial Council of Bahrain, Court of Cassation rulings (official, Arabic)"}
new, skipped = [], []


def add(e, url, key):
    if key in bycite or url.rstrip("/") in urls or e["id"] in ids:
        skipped.append(e["cite"]); return
    bycite.add(key); urls.add(url.rstrip("/")); ids.add(e["id"])
    new.append(e)


def base(r, region, forum):
    return dict(region=region, forum=forum, tier="national", level="apex", status="C", q="", q_id="",
                plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[], follow="unknown", sector="",
                outcome=r.get("outcome") or "unknown", cc=r["country"], date=r["date"], branch=r["branch"])


for r in csv.DictReader(open(ROOT / "data/middle-east/incoming/court-decisions-2026-12-20.csv", encoding="utf-8")):
    m = re.match(r"Case (\d+) of Judicial Year (\d+)", r["case_no"])
    if norm(r["case_no"]) in cites:
        skipped.append(r["case_no"]); continue
    iss = [x for x in r["issues"].split(";") if x]
    e = dict(base(r, "mideast", r["level"]), id="c-l-eg-scc-%s-%s" % m.groups(), name=r["topic_from_official_summary"],
             cite=r["case_no"], court=r["court"], issues=iss, situations=["residence"],  # as for the earlier Law 15/1963 rulings
             stages=[int(x) for x in r["stages"].split(";") if x], held=r["holding_from_official_principles"],
             plain=r["holding_from_official_principles"], src=[{"t": SRC["EG"], "u": r["official_link"]}])
    add(e, r["official_link"], norm(r["case_no"]) + "|" + norm(r["court"]))

for name, prefix in (("court-decisions-qa-2026-12-20.csv", "c-l-qa-cassation"), ("court-decisions-bh-2026-12-20.csv", "c-l-bh-cass")):
    path = ROOT / "data/gcc/incoming" / name
    if not path.exists():
        continue
    for r in csv.DictReader(open(path, encoding="utf-8")):
        m = re.search(r"Appeals? (\d+)/(\d{4})", r["case_no"])
        did = "%s-%s-%s" % (prefix, *m.groups())
        if r["country"] == "BH" or did in ids:
            ch = re.search(r"\((\w+)", r["court"]).group(1).lower()
            ch = {"civil": "civ", "criminal": "crim", "commercial": "com", "sharia": "shar"}.get(ch, ch[:4])
            did = "%s-%s-%s-%s" % (prefix, ch, *m.groups()) if r["country"] == "BH" else did + "-" + ch
        e = dict(base(r, "gulf", "destination"), id=did, name=r["name"], court=r["court"], cite=r["case_no"],
                 issues=[x for x in r["issues"].split(";") if x], situations=[x for x in r["situations"].split(";") if x],
                 stages=[int(x) for x in r["stages"].split(";") if x], held=r["holding_from_official_principles"],
                 plain=r["name"] + ". Summary drawn from the court's published text; not yet checked by a person.",
                 src=[{"t": SRC[r["country"]], "u": r["official_link"]}])
        add(e, r["official_link"], norm(r["case_no"]) + "|" + norm(r["court"]))

json.dump({"new": new, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new", len(new), {c: sum(e["cc"] == c for e in new) for c in ("EG", "QA", "BH")}, "skipped", skipped)
