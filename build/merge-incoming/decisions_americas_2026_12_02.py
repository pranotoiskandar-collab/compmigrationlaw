"""Turn the Americas crawl of 2 December 2026 (PR #74) into Court Decisions entries (status C, unverified).

Usage: python3 build/merge-incoming/decisions_americas_2026_12_02.py SITE OUT.json
Reads   data/americas/incoming/court-decisions-{ca,br,ec,iacthr}-2026-12-02.csv (+ raw/ca_fc_raw.txt for the
        Canadian search-term tags)
Writes  OUT.json with {"new": [...], "links": {}, "cites": {}} for patch_site_decisions.py.

Same method as the East Asia batch (PR #73): every entry has status C ("Unverified: unchecked candidate"),
nobody has read the decisions, and the topic line comes from the court's own headnote or from the search
terms that matched. Clearly irrelevant hits are left out (see DROP_* below):
- Canada: rows that matched only "agricultural worker"/"farmworker" in passing, rows that only quote an
  IRPR provision, Tax Court rows other than Godoy Enriquez, routine refusals of work permits to applicants
  abroad (visa-officer cases that say nothing about migrant workers' rights), and three SCC cases that are
  context only (Nevsun, SFL, Health Services).
- Brazil: RE 161243 (Brazilian worker of a foreign company, not migration); the 2 rows already on the site.
- Inter-American Court: the 8 general labour cases (no migrant or rural worker); Habbal, Fireworks Factory
  and Miskito Divers are kept.
Rows already on the site (same citation or same link) are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/americas/incoming"
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."

src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())


seen, ids = set(), {d["id"] for d in existing}
for d in existing:
    seen |= {norm(p) for p in re.split(r";", d.get("cite", "")) if len(norm(p)) > 4}
    seen |= {s["u"].rstrip("/") for s in d.get("src", [])}


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def entry(**kw):
    base = dict(region="latam", forum="destination", tier="national", sector="", issues=[], situations=[], stages=[],
                outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
                tools=[], args=[], after=[], plain_id=ID_TEXT)
    base.update(kw)
    return base


new, dropped = [], Counter()

# ---------- Canada ----------
DROP_CA = {
    # quote the IRPR provision or otherwise unrelated
    "2010 FC 879", "2009 FC 53", "2006 FC 1479", "2017 FC 782", "2022 FC 1091", "2022 FC 1544", "2025 FC 1873",
    "2005 FC 1378", "2007 FC 486", "2009 FC 938", "2026 FC 461",
    # routine refusals of initial work permits to applicants abroad
    "2022 FC 1004", "2024 FC 1612", "2022 FC 1486", "2025 FC 887", "2022 FC 1144", "2021 FC 790", "2024 FC 792",
    "2026 FC 1221", "2017 FC 894", "2023 FC 1036", "2024 FC 1631", "2025 FC 1852", "2025 FC 1851", "2022 FC 1344",
    "2025 FC 130", "2021 FC 854", "2025 FC 413", "2026 FC 659", "2025 FC 539", "2025 FC 537", "2023 FC 197",
    "2026 FC 806", "2024 FC 660",
}
DROP_SCC_WORDS = ("Nevsun", "Saskatchewan Federation of Labour", "Health Services")
tags = {}
for line in open(INC / "raw/ca_fc_raw.txt", encoding="utf-8"):
    p = line.rstrip("\n").split("|")
    if len(p) >= 6:
        tags[p[0]] = {int(t) for t in p[5].split(".") if t.strip().isdigit()}
LEVEL_CA = {"Supreme Court of Canada": "apex", "Federal Court of Appeal, Canada": "appeal"}
for r in csv.DictReader(open(INC / "court-decisions-ca-2026-12-02.csv", encoding="utf-8")):
    cit, court, scope, name = r["case_no"].strip(), r["court"], r["scope"], r["name"]
    t = tags.get(cit, set())
    if cit in DROP_CA:
        dropped["CA listed"] += 1; continue
    if court == "Supreme Court of Canada" and any(w in name for w in DROP_SCC_WORDS):
        dropped["CA SCC context"] += 1; continue
    if court == "Tax Court of Canada" and "Godoy" not in name:
        dropped["CA Tax Court"] += 1; continue
    if t and t <= {10, 11}:
        dropped["CA passing mention"] += 1; continue
    if scope.startswith("farm"):
        sector = "agriculture (seasonal workers)" if t & {0, 1, 3} else "agriculture"
        codes = dict(issues=["work permission"], situations=["residence"], stages=[3], sector=sector)
    elif scope.startswith("caregiver"):
        codes = dict(issues=["work permission", "abuse"] if t & {7, 14} else ["work permission"], situations=["residence"],
                     stages=[3], sector="domestic work")
    elif scope.startswith("TFWP employer"):
        codes = dict(issues=["work permission"], situations=["employer"], stages=[3], sector="")
    else:
        codes = dict(issues=["work permission", "abuse"] if t & {9, 12} else ["work permission"], situations=["residence"],
                     stages=[3], sector="")
    branch = "private" if court == "Tax Court of Canada" else "administrative"
    e = entry(id=f"c-ca-{slug(cit)}", name=name, court=court, cc="CA", region="americas",
              level=LEVEL_CA.get(court, "first"), date=r["date"], cite=cit, branch=branch,
              plain=f"Listing only; decision not read. Found by full-text search on the court's own database; it matched: {r['search_terms']}. Scope guessed from the search terms: {scope}.",
              src=[{"t": "Supreme Court of Canada judgments (decisions.scc-csc.ca)" if "scc-csc" in r["official_link"]
                    else "Federal Court / Federal Court of Appeal / Tax Court decisions (decisions.fct-cf.gc.ca)",
                    "u": r["official_link"].strip()}], **codes)
    new.append(e)

# ---------- Brazil ----------
BR_CODES = {
    "forced-labour": dict(issues=["forced", "punish"], situations=["forced"], stages=[3, 4], sector=""),
    "migrant workers": dict(issues=["equality", "wages"], situations=["employer"], stages=[3], sector=""),
    "migration": dict(issues=["residence"], situations=["residence"], stages=[2, 3], sector=""),
    "labour-migration": dict(issues=["welfare"], situations=["welfare"], stages=[3], sector=""),
    "migration-trafficking": dict(issues=["trafficking", "recruitment"], situations=["fees"], stages=[1], sector=""),
}
for r in csv.DictReader(open(INC / "court-decisions-br-2026-12-02.csv", encoding="utf-8")):
    cn, scope, topic = r["case_no"].strip(), r["scope"], r["topic_from_official_summary"]
    if r["site_status"].strip().upper().startswith("ON SITE"):
        dropped["BR on site"] += 1; continue
    if cn == "RE 587970 RG":  # on the site as RE 587.970 (br-stf-re-587970-2017)
        dropped["BR on site"] += 1; continue
    if cn == "RE 161243":
        dropped["BR not migration"] += 1; continue
    codes = dict(BR_CODES.get(scope, BR_CODES["migration"]))
    if scope == "migrant workers":
        low = topic.lower()
        if "accident" in low or "injury" in low:
            codes = dict(issues=["injury"], situations=["injury"], stages=[3], sector="")
        elif "discriminat" in low or "harass" in low or "humiliat" in low:
            codes = dict(issues=["discrimination"], situations=["discrimination"], stages=[3], sector="")
        elif "lodging" in low:
            codes = dict(issues=["contract"], situations=["housing"], stages=[3], sector="")
        if "rural" in low:
            codes["sector"] = "agriculture"
    tst = r["court"].startswith("Superior Labour") or "TST" in r["court"] or re.search(r"\.5\.\d\d\.", cn)
    if tst:
        branch = "private"
    elif scope == "forced-labour":
        branch = "constitutional" if cn.startswith(("ADI", "ADPF")) else "criminal"
    else:
        branch = "constitutional" if cn.startswith(("ADI", "ADPF", "RE", "ARE", "ACO")) else "administrative"
    e = entry(id=f"c-br-{'tst' if tst else 'stf'}-{slug(cn)}"[:80], name=f"{cn} ({topic.split(' (origin')[0][:90]})",
              court=r["court"], cc="BR", level="apex", date=r["date"], cite=cn + (" (TST)" if tst else " (STF)"),
              branch=branch, plain=f"Listing only; full text not read. Topic from the official headnote (ementa): {topic}",
              src=[{"t": "Superior Labour Court case search (tst.jus.br)" if tst else "Supreme Federal Court jurisprudence search (jurisprudencia.stf.jus.br)",
                    "u": r["official_link"].strip()}], **codes)
    new.append(e)

# ---------- Ecuador ----------
for r in csv.DictReader(open(INC / "court-decisions-ec-2026-12-02.csv", encoding="utf-8")):
    cn, topic = r["case_no"].strip(), r["topic_from_official_summary"]
    low = topic.lower()
    if "deport" in low or "expul" in low:
        codes = dict(issues=["expulsion"], situations=["arrest"], stages=[4], sector="")
    elif "refug" in low or "asylum" in low:
        codes = dict(issues=["asylum"], situations=["residence"], stages=[3], sector="asylum seekers and refugees")
    elif "work" in low or "labour" in low or "employ" in low:
        codes = dict(issues=["work permission", "equality"], situations=["employer"], stages=[3], sector="")
    else:
        codes = dict(issues=["residence"], situations=["residence"], stages=[2, 3], sector="")
    e = entry(id=f"c-ec-cc-{slug(cn)}", name=f"Constitutional Court of Ecuador, {cn}", court=r["court"], cc="EC",
              level="apex", date=r["date"], cite=cn, branch="constitutional", forum="destination",
              plain=f"Listing only; judgment not read. Topic from the Court's own search summary: {topic}",
              src=[{"t": "Constitutional Court of Ecuador decision search (corteconstitucional.gob.ec)", "u": r["official_link"].strip()}], **codes)
    new.append(e)

# ---------- Inter-American Court ----------
IA_KEEP = {
    "Serie C No. 463": dict(issues=["residence", "nationality"], situations=["residence"], stages=[3, 4], sector=""),
    "Serie C No. 407": dict(issues=["injury", "discrimination"], situations=["injury"], stages=[3], sector="fireworks manufacture (informal work)"),
    "Serie C No. 432": dict(issues=["injury", "health"], situations=["injury"], stages=[3], sector="fishing (lobster diving)"),
}
for r in csv.DictReader(open(INC / "court-decisions-iacthr-2026-12-02.csv", encoding="utf-8")):
    cn = r["case_no"].strip()
    if cn not in IA_KEEP:
        dropped["IACtHR labour context"] += 1; continue
    n = cn.rsplit(" ", 1)[1]
    e = entry(id=f"c-iacthr-seriec-{n}", name=r["name"], court="Inter-American Court of Human Rights", cc=r["country"],
              region="latam", forum="regional", tier="regional", level="regional", date=r["date"], cite=cn,
              branch="constitutional", plain=f"Not yet read in full. The Court's own description: {r['topic_from_official_summary']}",
              src=[{"t": "Inter-American Court of Human Rights (corteidh.or.cr)", "u": r["official_link"].strip()}], **IA_KEEP[cn])
    new.append(e)

out, skipped = [], []
for e in new:
    u = e["src"][0]["u"].rstrip("/")
    if u in seen or norm(e["cite"]) in seen or e["id"] in ids:
        skipped.append(e["id"]); continue
    seen.add(u); ids.add(e["id"])
    out.append(e)

json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out), Counter(e["cc"] for e in out), "dropped:", dict(dropped), "already on site:", skipped)
