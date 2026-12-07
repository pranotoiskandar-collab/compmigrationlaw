"""Publish the 5 decisions found in the South Asia crawl of 7 December 2026 as unverified entries (status C).

Usage: python3 build/merge-incoming/decisions_south_asia_2026_12_07.py SITE OUT.json
Reads   data/countries-of-origin/incoming/court-decisions-south-asia-2026-12-07.csv
        (Nepal Kanoon Patrika: scan of judgment ids 9000-9799 by migration keywords, 3 rows;
         Islamabad High Court judgments search, 2 rows)
Writes  OUT.json for patch_site_decisions.py.

Listing only: the judgments have not been read. Nepal rows were scored by keyword counts in the judgment text.
The foreign national arrested by immigration at Kathmandu airport is coded "destination" (immigration detention).
The Pakistani prisoner transferred from Saudi Arabia and the airport offloading case are origin-side.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/countries-of-origin/incoming"
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


GENERIC = ("https://scr.sci.gov.in/scrsearch/",)  # search page, not the judgment: never use it to dedupe
seen_cite, seen_url, ids = set(), set(), {d["id"] for d in existing}
for d in existing:
    seen_cite |= {norm(d["cc"] + p) for p in d.get("cite", "").split(";") if len(norm(p)) > 4}
    seen_url |= {s["u"].rstrip("/") for s in d.get("src", [])}

NP_CAT = {"trafficking": "Human trafficking (jiu masne bechne)", "foreign employment": "Foreign employment",
          "citizenship": "Citizenship", "passport": "Passports", "immigration": "Immigration"}


def codes(cc, cat, court):
    c = cat.lower()
    issues, sit, stages = [], [], []
    crim = bool(re.search(r"traffick|jiu masne|smuggl|offence|criminal|bail", c))
    if re.search(r"traffick|jiu masne", c):
        issues += ["trafficking"]; sit += ["forced"]; stages += [1]
    if "smuggl" in c:
        issues += ["criminal"]; sit += ["arrest"]; stages += [1]
    if re.search(r"emigration|overseas|foreign employment|recruit|labour migration", c):
        issues += ["recruitment"]; sit += ["fees"]; stages += [1]
    if re.search(r"exit|right to leave|passport", c):
        issues += ["exit"]; sit += ["passport"]; stages += [1]
    if re.search(r"refugee|afghan", c):
        issues += ["asylum"]; sit += ["residence"]; stages += [3]
    if "deport" in c:
        issues += ["expulsion"]; sit += ["residence"]; stages += [5]
    if re.search(r"citizenship|nationality", c):
        issues += ["nationality"]; sit += ["residence"]; stages += [3]
    if re.search(r"foreign|visa|immigration|work permit", c) and "foreign employment" not in c:
        issues += ["residence"]; sit += ["residence"]; stages += [3]
    if crim and "criminal" not in issues:
        issues += ["criminal"]
    if crim and "arrest" not in sit and "forced" not in sit:
        sit += ["arrest"]
    issues = list(dict.fromkeys(issues)) or ["status"]
    sit = list(dict.fromkeys(sit)) or ["residence"]
    stages = sorted(set(stages)) or [3]
    origin_side = re.search(r"emigration|overseas|foreign employment|recruit|labour migration|exit|right to leave|smuggl|traffick|jiu masne", c)
    if cc in ("NP", "BD"):
        forum = "origin"
    elif cc in ("PK", "LK"):
        forum = "origin" if origin_side and not re.search(r"refugee|afghan|foreigner|deport", c) else "destination"
    else:
        forum = "destination"
    branch = "criminal" if crim else ("constitutional" if re.search(r"writ|fundamental|citizenship|w\.p", court.lower() + " " + c) else "administrative")
    level = "apex" if "Supreme Court" in court else "appeal"
    return dict(issues=issues, situations=sit, stages=stages, forum=forum, branch=branch, level=level)


def entry(**kw):
    base = dict(region="asia", tier="national", sector="", outcome="unknown", follow="unknown", status="C", q="", q_id="",
                held="", harvest=True, tools=[], args=[], after=[], plain_id=ID_TEXT)
    base.update(kw)
    return base


# Keyword hits that are not about migration (customs, vehicle registration, family law): not published.
EXCLUDE = {"Custom Reference 31-2015", "Writ Petition 4242-2025", "Petition for Special Leave to Appeal 4-2017"}


def clean(t):
    """The publish step 40_indonesian.py rewrites "Citation: ", "Type of case: " and "Outcome: " everywhere in a page,
    also inside the JSON-LD block, which then no longer parses. Keep those labels out of the listing text."""
    return re.sub(r"\b(Citation|Type of case|Outcome): ", lambda m: {"Citation": "Reported as ", "Type of case": "Case type ",
                                                                    "Outcome": "Result "}[m.group(1)], t)


out, skipped, held_back = [], [], 0
FILES = ["court-decisions-south-asia-2026-12-07.csv"]
for f in FILES:
    for r in csv.DictReader(open(INC / f, encoding="utf-8")):
        if "relevance to be checked" in r["category"]:
            held_back += 1; continue
        cc, cno, court, cat = r["country"], r["case_no"].strip(), r["court_local"], r["category"]
        if cno in EXCLUDE:
            held_back += 1; continue
        date, note = r["date"], clean(r["note"])
        # two Nepal rows have no date in the listing; they stay undated (the Bikram Sambat date is in the note when known)
        name = r["case_name_local"].strip()
        if cc == "NP" and False:  # names in this file are already English
            local = name
            topic = next((v for k, v in NP_CAT.items() if k in cat.lower() or k in local), cat)
            name = f"{cno}: {topic} (Supreme Court of Nepal)"
            note = f"Nepali case line: {local}. {note}"
        elif not name or name == cno:
            name = f"[parties not given] ({cno})"
        k = codes(cc, cat, court + " " + cno + " " + name)
        if cc == "NP" and re.search(r"forgery|corruption", name):
            k.update(branch="criminal", issues=list(dict.fromkeys(k["issues"] + ["criminal"])))
        if cc == "NP" and re.search(r"^(immigration|refugees|foreign national)", cat):
            k.update(forum="destination")
        if cc == "MV" and "labour claim by a foreign worker" in cat:
            k.update(issues=["wages"], situations=["wages"], stages=[3], forum="destination", branch="private", level="appeal")
        if cc == "MV" and re.search(r"^(immigration|foreign national)", cat):
            k.update(forum="destination", branch="administrative", level="appeal")
        if cc == "NP" and "immigration detention" in cat:
            k.update(forum="destination", issues=["detention", "residence"], situations=["residence"], stages=[4], branch="constitutional")
        if "transfer of prisoners" in cat:
            k.update(forum="origin", issues=["criminal", "repatriation"], situations=["arrest"], stages=[5], branch="constitutional")
        if "offloading" in r["search_term"]:
            k.update(forum="origin", issues=["exit"], situations=["passport"], stages=[1], branch="constitutional")
        url = r["official_link"].strip()
        stitle = re.sub(r"^[a-z0-9.\-]+ \((.*)\)$", r"\1", r["source"]) + f" ({r['source'].split(' ')[0]})"
        plain = f"Listing only; judgment not read. Category found by the crawl: {cat}. {note}".strip()
        e = entry(id=f"c-{cc.lower()}-{slug(court.split('(')[0])[:20]}-{slug(cno)}"[:80].rstrip("-"),
                  name=name, court=court if cc != "NP" else "Supreme Court of Nepal", cc=cc, date=date, cite=cno,
                  plain=plain, src=[{"t": stitle, "u": url}], **k)
        out.append(e)

kept = []
for e in out:
    u = e["src"][0]["u"].rstrip("/")
    key = norm(e["cc"] + e["cite"])
    if key in seen_cite or (u not in [g.rstrip("/") for g in GENERIC] and u in seen_url):
        skipped.append(e["id"]); continue
    base, n = e["id"], 2
    while e["id"] in ids:
        e["id"] = f"{base}-{n}"; n += 1
    seen_cite.add(key); ids.add(e["id"]); seen_url.add(u)
    kept.append(e)

json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(kept), Counter(e["cc"] for e in kept), "held back (relevance to check, or not about migration):", held_back,
      "skipped as already on site:", len(skipped), skipped[:10])
print("forum", Counter((e["cc"], e["forum"]) for e in kept))
