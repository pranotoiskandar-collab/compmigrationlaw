"""Turn the Pacific crawl of 4 December 2026 into Court Decisions entries (status C, unchecked).

Usage: python3 build/merge-incoming/decisions_pacific_2026_12_04.py SITE OUT.json
       then MERGE_DATE=2026-12-04 python3 build/merge-incoming/patch_site_decisions.py SITE OUT.json
Reads   data/pacific/incoming/court-decisions-2026-12-04.csv (built by build/pacific-crawl/build_2026_12_04.py)
Only rows with site_status "new" are published: 61 PacLII cases found by title (PNG, Fiji, Vanuatu, Kiribati, Cook Islands),
275 more found later the same day by PacLII full-text search (coding from the coding_tag column), and
72 New Zealand Employment Relations Authority determinations (Labour Inspector cases, "migrant exploitation",
the RSE scheme, horticulture). The 31 ERA rows marked "to screen" stay in incoming/ until someone reads them.
Listing only: the summary is a one-line first read from the title, the parties or the opening of the judgment.
Rows already on the site (same citation or same link) are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
IN = ROOT / "data/pacific/incoming/court-decisions-2026-12-04.csv"
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."

src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def cite_keys(cite):
    neutral = re.findall(r"\[\d{4}\]\s*[A-Za-z]+(?:\s+[A-Z][a-z]+)?\s*\d+", cite)
    return {norm(n) for n in neutral} if neutral else {norm(p) for p in cite.split(";") if len(norm(p)) > 5}


seen, ids = set(), {d["id"] for d in existing}
for d in existing:
    seen |= cite_keys(d.get("cite", ""))
    seen |= {s["u"].rstrip("/") for s in d.get("src", [])}


def level(court):
    c = court.lower()
    if c.startswith(("supreme court of papua", "supreme court of fiji", "privy council", "high court of australia")):
        return "apex"
    if "court of appeal" in c:
        return "appeal"
    return "first"


TAGS = {  # coding for the full-text search rows: branch, issues
    "WP": ("administrative", ["work permission"]), "EMP": ("private", ["contract", "work permission"]),
    "OFF": ("criminal", ["work permission", "criminal"]), "DEP": ("administrative", ["expulsion"]),
    "DET": ("constitutional", ["detention", "expulsion"]), "REF": ("administrative", ["asylum"]),
    "TRAF": ("criminal", ["trafficking"]), "IMM": ("criminal", ["criminal", "expulsion"]),
    "CIT": ("administrative", ["nationality"]), "SOC": ("private", ["welfare"]), "RES": ("administrative", ["residence"]),
}


def coding(r):
    t = (r["topic_first_read"] + " " + r["name"]).lower()
    if r.get("coding_tag"):
        branch, iss = TAGS[r["coding_tag"]]
        iss = list(iss)
        if r["coding_tag"] == "DET" and re.search(r"asylum|refugee|manus|processing", t):
            iss.append("asylum")
        sits = [s for s in r["situations"].split(";") if s]
        return branch, sits, iss, [4] if "expulsion" in iss else [3]
    era = r["court"].startswith("Employment Relations Authority")
    if era:
        return "private", ["wages"], ["wages"], [4]
    if "seafarer" in t or "seamen" in t or "seaman" in t:
        return "private", ["wages", "injury"], ["wages", "contract"], [4]
    if "citizenship" in t:
        return "administrative", ["residence"], ["nationality"], [5]
    if "boochani" in t or "manus" in t:
        return "constitutional", ["arrest", "residence"], ["detention", "asylum"], [4]
    sits = [s for s in r["situations"].split(";") if s]
    iss = []
    if re.search(r"deport|remov|prohibited|landing", t):
        iss.append("expulsion")
    if re.search(r"protection|asylum|refugee", t):
        iss.append("asylum")
    if re.search(r"work permit|permit to work|vice-chancellor|chef", t):
        iss.append("work permission")
    if "habeas" in t or "arrest" in sits:
        iss.append("detention")
    if re.search(r"work permit.*new zealand|leaving fiji", t):
        iss = ["exit"]
    if not iss:
        iss = ["residence"]
    return "administrative", sits or ["residence"], list(dict.fromkeys(iss)), [4] if "expulsion" in iss else [3]


rows = list(csv.DictReader(open(IN, encoding="utf-8")))
new, skipped = [], []
for r in rows:
    if r["site_status"] != "new":
        continue
    branch, sits, iss, st = coding(r)
    first = r["case_no"].split(";")[0]
    eid = f"c-l-{r['country'].lower()}-{slug(first)}"
    if r["date"][:4] not in eid:
        eid += "-" + r["date"][:4]
    era = r["court"].startswith("Employment Relations Authority")
    label = ("Employment Relations Authority of New Zealand, determinations database (official)" if era
             else "PacLII (Pacific Islands Legal Information Institute) (secondary source)")
    plain = r["topic_first_read"].rstrip(".") + "."
    if not r["checked_on"]:
        plain += " Listing only; not yet read."
    e = dict(region="pacific", forum="origin" if r["country"] == "KI" else "destination", tier="national",
             sector=r["sector"], issues=iss, situations=sits, stages=st, outcome="unknown", follow="unknown",
             status="C", q="", q_id="", held="", plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[],
             id=eid, name=r["name"], court=r["court"], cc=r["country"], level=level(r["court"]), date=r["date"],
             cite=r["case_no"], branch=branch, plain=plain, src=[{"t": label, "u": r["official_link"]}])
    keys = cite_keys(e["cite"])
    u = r["official_link"].rstrip("/")
    if keys & seen or u in seen or eid in ids:
        skipped.append((eid, e["cite"])); continue
    seen.update(keys); seen.add(u); ids.add(eid)
    new.append(e)

json.dump({"new": new, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(new), Counter(e["cc"] for e in new))
print("skipped as already on the site:", len(skipped), skipped)
dup = [k for k, v in Counter(e["id"] for e in new).items() if v > 1]
assert not dup, dup
