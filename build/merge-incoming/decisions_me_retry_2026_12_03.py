"""Turn the Middle East crawl retry of 3 December 2026 (PR #94) into Court Decisions entries.

Usage: python3 build/merge-incoming/decisions_me_retry_2026_12_03.py SITE OUT.json
Reads   data/middle-east/incoming/court-decisions-2026-12-03.csv (189: Israel 76, Türkiye 109, Iraq 4)
        data/middle-east/incoming/link-upgrades-2026-12-03.csv (official links for Israeli decisions on the site)
Writes  OUT.json with {"new": [...], "links": {...}, "cites": {}} for patch_site_decisions.py.

Published on 3 December 2026 under the standing rule to publish all incoming rows. Every new entry has status C
("Unverified: unchecked candidate"). Iraqi rows carry the court's own one-line principle. Israeli and Turkish rows
come from the courts' search lists only: the topic was inferred from the parties and the search term, and the
plain-language line says so. Turkish outcomes (violation / no violation) are as shown in the court's database.
Rows already on the site (same citation or link) are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/middle-east/incoming"

src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


seen, ids, bycite = set(), {d["id"] for d in existing}, {}
for d in existing:
    for p in re.split(r";", d.get("cite", "")):
        if len(norm(p)) > 5:
            seen.add(norm(p)); bycite[norm(p)] = d["id"]
    seen |= {s["u"].rstrip("/") for s in d.get("src", [])}

ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
GUESS = " Topic inferred from the court's search list (parties and search term); the judgment has not yet been read."


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def il_code(topic, term):
    t = (topic + " " + term).lower()
    if re.search(r"asylum|infiltrat|refugee|sudanese|eritrea", t):
        sits, iss = ["residence"], ["asylum"]
        if re.search(r"custody|detention|holot|prison", t):
            sits, iss = ["arrest"], ["detention", "asylum"]
        if "employ" in t:
            iss = iss + ["work permission"]
        return sits, iss, [4], "asylum seekers and refugees"
    if re.search(r"caregiver|care home|old-age|older people", t):
        return ["residence"], ["residence"], [3], "care work"
    if re.search(r"labour|overtime|wage|manpower|recruit|construction|levy|tax|social", t):
        sec = "construction" if "construction" in t else ""
        return ["employer"], ["contract"], [3], sec
    if re.search(r"return|border", t):
        return ["residence"], ["expulsion"], [4], ""
    return ["residence"], ["residence"], [3], ""


rows = list(csv.DictReader(open(INC / "court-decisions-2026-12-03.csv", encoding="utf-8")))
new, skipped = [], []
for r in rows:
    cc, u = r["country"], r["official_link"]
    base = dict(region="mideast", forum="destination", tier="national", level="apex", status="C", q="", q_id="",
                plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[], follow="unknown", cc=cc, date=r["date"],
                court=r["court"])
    if cc == "IL":
        m = re.match(r"^((?:FHHCJ|HCJ|AAA|LAA|CA) [\d/-]+) (.*)$", r["case_no"])
        cite, parties = m.group(1), m.group(2)
        topic = r["topic_from_official_summary"].split(". Found by", 1)[0]
        term = re.search(r'for "([^"]+)"', r["topic_from_official_summary"]).group(1)
        sits, iss, st, sec = il_code(topic, term)
        e = dict(base, id="c-l-il-" + slug(cite), name=parties, cite=cite,
                 court="Supreme Court of Israel" + (" (sitting as High Court of Justice)" if cite.startswith(("HCJ", "FHHCJ")) else ""),
                 branch="private" if cite.startswith("CA") else "administrative", sector=sec, issues=iss, situations=sits,
                 stages=st, outcome="unknown", held="", plain=topic.rstrip(".") + "." + GUESS,
                 src=[{"t": "Supreme Court of Israel, judgments database (official, Hebrew)", "u": u}])
    elif cc == "TR":
        m = re.match(r"Application no\. (\S+) \((.*)\)$", r["case_no"])
        no, name = m.group(1), m.group(2)
        viol = "violation found" in r["topic_from_official_summary"]
        e = dict(base, id="c-l-tr-aym-" + slug(no), name=f"{name.title()} (individual application)", cite=f"Application no. {no}",
                 court="Constitutional Court of Türkiye" + (" (Plenary)" if "Plenary" in r["chamber"] else f" ({r['chamber']})"),
                 branch="constitutional", sector="", issues=["expulsion"], situations=["residence"], stages=[4],
                 outcome="won" if viol else "lost", held="Violation found." if viol else "No violation found.",
                 plain=("Individual application concerning deportation; the Court found a violation of the applicant's rights."
                        if viol else "Individual application concerning deportation; the Court found no violation.") + GUESS,
                 src=[{"t": "Constitutional Court of Türkiye, decisions database (official, Turkish)", "u": u}])
    else:  # IQ
        t = r["topic_from_official_summary"].lower()
        iss = ["nationality"] if "nationality" in t else (["expulsion", "residence"] if "deport" in t else ["residence"])
        e = dict(base, id="c-l-iq-fsc-" + slug(r["case_no"]), name=r["topic_from_official_summary"], cite=r["case_no"],
                 court=r["court"], branch="constitutional", sector="asylum seekers and refugees" if "Palestin" in r["topic_from_official_summary"] else "",
                 issues=iss, situations=["residence"], stages=[4], outcome="unknown",
                 held=r["holding_from_official_principles"], plain=r["holding_from_official_principles"],
                 src=[{"t": "Federal Supreme Court of Iraq (official, Arabic)", "u": u}])
    k = norm(e["cite"])
    if k in seen or u.rstrip("/") in seen or e["id"] in ids:
        skipped.append((e["id"], e["cite"])); continue
    seen.add(k); seen.add(u.rstrip("/")); ids.add(e["id"])
    new.append(e)

links = {}
for r in csv.DictReader(open(INC / "link-upgrades-2026-12-03.csv", encoding="utf-8")):
    if r["country"] != "IL":
        continue
    did = bycite.get(norm(r["citation_on_site"]))
    if did:
        links[did] = [{"t": "Supreme Court of Israel, judgments database (official, Hebrew)", "u": r["official_link"]}]
    else:
        print("no match for link upgrade", r["citation_on_site"])

json.dump({"new": new, "links": links, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(new), Counter(e["cc"] for e in new))
print("links upgraded:", len(links))
print("skipped as already on the site:", len(skipped), skipped)
dup = [k for k, v in Counter(e["id"] for e in new).items() if v > 1]
assert not dup, dup
