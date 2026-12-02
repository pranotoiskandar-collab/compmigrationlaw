"""Turn the East Asia crawl of 2 December 2026 into Court Decisions entries (status C, unverified).

Usage: python3 build/merge-incoming/decisions_east_asia_2026_12_02.py SITE OUT.json
Reads   data/east-asia/incoming/court-decisions-tw-2026-12-02.csv   (821 Taiwan judgments, listing only; PR #65)
        data/east-asia/incoming/tw-apex-first-pass-2026-12-02.csv   (AI first pass on the 84 apex judgments; PR #67)
        data/east-asia/incoming/court-decisions-kr-2026-12-02.csv   (179 Korean decisions, listing only; PR #69)
        data/east-asia/incoming/court-decisions-mo-2026-12-02.csv   (93 Macau decisions, listing only; PR #70)
        data/east-asia/incoming/court-decisions-jp-2026-12-02.csv   (28 Japanese candidates from titles; PR #70)
Writes  OUT.json with {"new": [...], "links": {}, "cites": {}} for patch_site_decisions.py.

Pranoto chose on 2 December 2026 to publish all of them at once, marked unchecked, so the homepage map
counts them. Every entry has status C ("Unverified: unchecked candidate"). Nobody has read these judgments:
the topic line comes from the court's own cause line or headnote keywords (or, for the 84 Taiwan apex
judgments, from an AI first pass that a person still has to check). Two apex judgments the first pass found
to be about something other than migrant workers are left out. Indonesian lines are a placeholder.
Rows already on the site (same citation or same link) are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/east-asia/incoming"
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."

src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^0-9a-z぀-鿿가-힯]", "", s.lower())


seen, ids = set(), {d["id"] for d in existing}
for d in existing:
    seen |= {norm(p) for p in re.split(r";", d.get("cite", "")) if len(norm(p)) > 4}
    seen |= {s["u"].rstrip("/") for s in d.get("src", [])}

# topic -> (issues, situations, stages, sector)
T = {
    # Taiwan (cause line or statute from the official summary)
    "Employment Service Act": (["work permission"], ["residence"], [3], ""),
    "Human Trafficking Prevention Act": (["trafficking"], ["forced"], [1, 3], ""),
    "damages": (["injury"], ["injury"], [3], ""),
    "Immigration Act": (["residence"], ["residence"], [3], ""),
    "extension of immigration detention": (["detention"], ["arrest"], [4], ""),
    "immigration detention": (["detention"], ["arrest"], [4], ""),
    "objection to immigration detention": (["detention"], ["arrest"], [4], ""),
    "release from immigration detention": (["detention"], ["arrest"], [4], ""),
    "annulment of immigration detention": (["detention"], ["arrest"], [4], ""),
    "habeas corpus (Habeas Corpus Act)": (["detention"], ["arrest"], [4], ""),
    "offences against personal liberty": (["forced"], ["forced"], [3], ""),
    "unpaid wages": (["wages"], ["wages"], [3], ""),
    "overtime pay": (["wages", "hours"], ["wages"], [3], ""),
    "severance pay": (["dismissal", "wages"], ["dismissed"], [4], ""),
    "existence of employment relationship": (["contract"], ["employer"], [3], ""),
    "negligent homicide": (["injury"], ["injury"], [3], ""),
    "homicide": (["criminal"], ["injury"], [3], ""),
    "indecent assault": (["abuse"], ["forced"], [3], ""),
    "occupational injury compensation": (["injury"], ["injury"], [3], ""),
    "Occupational Safety and Health Act": (["injury"], ["injury"], [3], ""),
    "labour insurance": (["welfare"], ["welfare"], [3], ""),
    "Labor Standards Act": (["wages"], ["wages"], [3], ""),
    "Act for Distant Water Fisheries": (["recruitment"], ["fees"], [1, 3], "seafarers"),
    "residence permit": (["residence"], ["residence"], [3], ""),
    "state compensation": (["detention"], ["arrest"], [4], ""),
    "civil service pension": (["welfare"], ["welfare"], [5], ""),
    "enforcement": (["wages"], ["wages"], [5], ""),
    # Korea
    "work injury or death (industrial accident insurance)": (["injury"], ["injury"], [3], ""),
    "wages, severance or dismissal": (["wages", "dismissal"], ["wages", "dismissed"], [3, 4], ""),
    "stay, visa or status": (["residence"], ["residence"], [3], ""),
    "foreign workers (general)": (["work permission"], ["residence"], [3], ""),
    "seafarers or fishers": (["injury"], ["injury"], [3], "seafarers"),
    "refugee status": (["asylum"], ["residence"], [3], "asylum seekers and refugees"),
    "trafficking": (["trafficking"], ["forced"], [1, 3], ""),
    "deportation or immigration detention": (["expulsion", "detention"], ["arrest"], [4], ""),
    # Macau
    "illegal immigration (criminal)": (["criminal", "residence"], ["arrest"], [2, 4], ""),
    "hiring of non-resident workers": (["work permission"], ["residence"], [1, 3], ""),
    "illegal work": (["work permission"], ["arrest"], [3, 4], ""),
    "entry ban": (["mobility"], ["residence"], [2], ""),
    "stay or residence permit": (["residence"], ["residence"], [3], ""),
    "harbouring": (["criminal"], ["arrest"], [3], ""),
}

JP_COURT = {"最高裁判所": "Supreme Court of Japan", "東京": "Tokyo", "大阪": "Osaka", "札幌": "Sapporo", "横浜": "Yokohama",
            "広島": "Hiroshima", "富山": "Toyama", "前橋": "Maebashi", "福岡": "Fukuoka"}


def jp_court(local):
    if local.startswith("最高裁判所"):
        return "Supreme Court of Japan", "apex"
    city = next((v for k, v in JP_COURT.items() if local.startswith(k)), local)
    if "高等裁判所" in local:
        return f"{city} High Court", "appeal"
    return f"{city} District Court", "first"


def tw_level(court):
    if court.startswith("Supreme"):
        return "apex"
    if court.startswith("Taiwan High Court"):
        return "appeal"
    return "first"


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def entry(**kw):
    base = dict(region="asia", forum="destination", tier="national", sector="", issues=[], situations=[], stages=[],
                outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
                tools=[], args=[], after=[], plain_id=ID_TEXT)
    base.update(kw)
    return base


def topic_codes(topic, default=(["work permission"], ["residence"], [3], "")):
    iss, sits, st, sector = T.get(topic, default)
    return dict(issues=list(iss), situations=list(sits), stages=list(st), sector=sector)


new, skipped, dropped = [], [], []

# ---------- Taiwan ----------
fp = {r["official_link"]: r for r in csv.DictReader(open(INC / "tw-apex-first-pass-2026-12-02.csv", encoding="utf-8"))}
BR = {"civil": "private", "criminal": "criminal", "administrative": "administrative"}
for r in csv.DictReader(open(INC / "court-decisions-tw-2026-12-02.csv", encoding="utf-8")):
    u = r["official_link"].strip()
    a = fp.get(u)
    if a and a["scope"].startswith("out of scope"):
        dropped.append(r["case_no"]); continue
    jid = unquote(u.split("id=", 1)[1]).split(",")  # court code, year, word, number, yyyymmdd, n
    topic = r["topic_from_official_summary"]
    codes = topic_codes(topic)
    if r["farm_or_fishing"] == "yes" and "fish" in (r["search_terms"] + topic).lower() or "船員" in r["search_terms"] or "漁" in r["search_terms"]:
        codes["sector"] = "seafarers"
    court = r["court"]
    if a:
        plain = f"AI first pass, not yet checked by a person. {a['question']} {a['holding']}"
        held = a["holding"]
    else:
        plain = f"Listing only; judgment not read. The court's cause line: {r['cause_zh']} ({topic})."
        held = ""
    e = entry(id=f"c-l-tw-{jid[0].lower()}-{jid[1]}-{jid[3]}-{jid[4]}"[:80], name=f"{court.replace(', Taiwan', '')}, {r['case_no']} ({topic})",
              court=court, cc="TW", level=tw_level(court), date=r["date"], cite=r["case_no"] + " " + jid[0],
              branch=BR.get(r["branch"], "private"), plain=plain, held=held,
              src=[{"t": "Judicial Yuan Law and Regulations Retrieving System (judgment.judicial.gov.tw)", "u": u}], **codes)
    new.append(e)

# ---------- Korea ----------
KL = {"first instance": "first", "appellate": "appeal", "supreme": "apex"}
for r in csv.DictReader(open(INC / "court-decisions-kr-2026-12-02.csv", encoding="utf-8")):
    u = r["official_link"].strip()
    codes = topic_codes(r["topic"])
    branch = "administrative" if re.search(r"[구누두]", r["case_no"]) else ("criminal" if re.search(r"[고노도]", r["case_no"]) else "private")
    e = entry(id=f"c-l-kr-{slug(u.rsplit('=', 1)[1])}", name=f"{r['court']}, {r['case_no']} ({r['case_name_gloss'] or r['topic']})",
              court=r["court"], cc="KR", level=KL.get(r["level"], "first"), date=r["date"], cite=r["case_no"] + " " + r["court"],
              branch=branch, plain=f"Listing only; judgment not read. Topic from the case title: {r['topic']}.",
              src=[{"t": "National Law Information Center (law.go.kr)", "u": u}], **codes)
    new.append(e)

# ---------- Macau ----------
ML = {"appellate": "appeal", "supreme": "apex"}
for r in csv.DictReader(open(INC / "court-decisions-mo-2026-12-02.csv", encoding="utf-8")):
    u = r["official_link"].strip()
    codes = topic_codes(r["topic"])
    branch = "criminal" if "criminal" in r["topic"] or r["topic"] == "harbouring" or "Criminal" in r["proceeding"] else "administrative"
    e = entry(id=f"c-l-mo-{slug(r['court'][:12])}-{slug(r['case_no'])}", name=f"{r['court']}, Macau, case {r['case_no']} ({r['topic']})",
              court=r["court"] + ", Macau", cc="MO", level=ML.get(r["level"], "appeal"), date=r["date"], cite=f"Proc. {r['case_no']} ({r['court']})",
              branch=branch, plain=f"Listing only; judgment not read. Topic from the court's own headnote keywords: {r['topic']}.",
              src=[{"t": "Courts of Macau (court.gov.mo)", "u": u}], **codes)
    new.append(e)

# ---------- Japan ----------
for r in csv.DictReader(open(INC / "court-decisions-jp-2026-12-02.csv", encoding="utf-8")):
    u = r["official_link"].strip()
    court, level = jp_court(r["court_local"])
    lab = "labour" if r["category"] == "労働事件" else ("administrative" if r["category"] == "行政事件" else "")
    e = entry(id=f"c-l-jp-{slug(u.rsplit('-', 1)[1].split('.')[0])}", name=f"{court}, {r['case_no']} ({r['case_name_local']})",
              court=court, cc="JP", level=level, date=r["date"], cite=r["case_no"],
              branch="administrative" if "行" in r["case_no"] else ("criminal" if re.search(r"\(あ|\(う|\(わ", r["case_no"]) else "private"),
              plain=f"Candidate found by the search term {r['search_term']} on courts.go.jp; picked from the title only and not yet read{', a ' + lab + ' case' if lab else ''}.",
              src=[{"t": "Courts in Japan (courts.go.jp)", "u": u}], **topic_codes(""))
    new.append(e)

out = []
for e in new:
    u = e["src"][0]["u"].rstrip("/")
    if u in seen or norm(e["cite"]) in seen or e["id"] in ids:
        skipped.append(e["id"]); continue
    seen.add(u); ids.add(e["id"])
    out.append(e)

json.dump({"new": out, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(out), Counter(e["cc"] for e in out), Counter(e["level"] for e in out))
print("skipped as already on the site:", len(skipped), "left out by the first pass:", dropped)
dup = [k for k, v in Counter(e["id"] for e in out).items() if v > 1]
assert not dup, dup
