"""Publish the 10 December 2026 theme rounds (Pranoto's Chrome): labour migration crossing other themes, in regions the
earlier theme rounds had not covered. Africa (AfricanLII cross-LII search: foreign employees, localisation, recruitment for
the Gulf, refugees' right to work, trafficking), Brazil (Superior Labour Court headnotes: immigrant and refugee workers,
Brazilians posted abroad under Law 7.064/1982, cruise-ship crews), and further regions as rows are added.
Unverified Court Decisions entries (status C).

Usage: python3 build/merge-incoming/decisions_themes_2026_12_10.py SITE OUT.json
Reads  data/court-decisions/incoming/themes-2026-12-10/*.tsv (each row has a "kind" column mapped below to issue and
       situation codes, and a short English topic). Writes OUT.json for patch_site_decisions.py.

Listing only: nobody has read these judgments in full. Rows already on the site are skipped, so the script is safe to rerun.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/court-decisions/incoming/themes-2026-12-10"
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^0-9a-z\u3040-\u9fff\uac00-\ud7af]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def rows(name):
    p = INC / name
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")) if p.exists() else []


def namekey(cc, name, date):
    parts = re.split(r" v\.? | vs\.? ", name, maxsplit=1)
    first = parts[0]
    if len(parts) > 1 and norm(first) in ("s", "r", "republic", "uganda", "thepeople", "people", "state", "rex", "thestate"):
        first = parts[1]  # criminal cases: key on the accused, not the State
    return cc + norm(first)[:25] + date[:4]


seen_cite, seen_url, seen_name, ids = set(), set(), set(), {d["id"] for d in existing}
for d in existing:
    seen_cite |= {norm(d["cc"] + p) for p in d.get("cite", "").split(";") if len(norm(p)) > 4}
    seen_url |= {s["u"].rstrip("/") for s in d.get("src", [])}
    seen_name.add(namekey(d["cc"], d.get("name", ""), d.get("date", "")))

# issue / situation / stage codes per kind of case
K = {"pregnancy": (["pregnancy", "criminal"], ["health"], [3]),
     "recruitment": (["recruitment"], ["fees"], [1]),
     "welfare": (["welfare", "equality"], ["welfare"], [3]),
     "pension": (["welfare", "equality"], ["welfare", "discrimination"], [3]),
     "health": (["health", "welfare"], ["health"], [3]),
     "social": (["welfare", "coverage"], ["coverage", "welfare"], [3]),
     "detention": (["detention"], ["arrest"], [4]),
     "expulsion": (["expulsion"], ["arrest"], [4]),
     "family": (["family", "residence"], ["residence"], [3]),
     "children": (["children", "family"], ["residence"], [3]),
     "stateless": (["nationality", "status"], ["residence"], [3]),
     "discrimination": (["discrimination", "equality"], ["discrimination"], [3]),
     "education": (["children", "equality", "discrimination"], ["discrimination"], [3]),
     "repatriation": (["repatriation"], [], [4]),
     "forced": (["forced"], ["forced"], [3]),
     "registration": (["registration", "criminal"], ["arrest"], [3]),
     "skills": (["work permission", "equality"], [], [1]),
     "students": (["study", "residence"], ["residence"], [2]),
     "domestic": (["wages", "contract"], ["wages"], [3]),
     "union": (["union"], ["union"], [3]),
     "injury": (["injury", "welfare"], ["injury"], [3]),
     "wages": (["wages"], ["wages"], [3]),
     "fees": (["fees", "recruitment"], ["fees"], [2]),
     "trafficking": (["trafficking", "criminal"], ["forced"], [3]),
     "housing": (["housing", "residence"], ["housing"], [3]),
     "permit": (["work permission", "contract"], ["employer"], [3]),
     # 8 December 2026 themes
     "agriculture": (["recruitment", "contract", "criminal"], ["employer"], [3]),
     "trainee-crime": (["criminal"], [], [3]),
     "legal-services": (["access", "criminal"], [], [3]),
     "interpreting": (["access", "criminal"], ["arrest"], [4]),
     "dv": (["expulsion", "family", "abuse"], ["residence"], [4]),
     "corruption": (["recruitment", "criminal"], [], [1]),
     "sexual": (["abuse", "violence", "criminal"], [], [3]),
     "fishing": (["wages", "forced", "recruitment"], ["wages"], [3]),
     "irregular": (["work permission", "punish"], ["employer"], [3]),
     "passport": (["abuse", "contract"], ["passport"], [3]),
     "absconding": (["mobility", "work permission"], ["employer"], [3]),
     "illegal-recruitment": (["recruitment", "criminal", "fees"], ["fees"], [1]),
     "ofw-dismissal": (["dismissal", "contract", "wages"], ["dismissed"], [3]),
     "seafarer-death": (["injury", "death", "welfare"], ["injury"], [3]),
     "vote": (["vote", "nationality"], [], [5]),
     "caregiver": (["wages", "contract", "work permission"], ["employer"], [3]),
     "employer-crime": (["work permission", "punish", "criminal"], ["employer"], [3])}
SECTOR = {"caregiver": "care work (live-in caregivers)", "employer-crime": "work, sector not specified", "agriculture": "agriculture (foreign trainee scheme)", "trainee-crime": "technical intern training (sector not specified)",
          "sexual": "domestic and care work", "fishing": "fishing", "domestic": "domestic work"}


K.update({
    # 10 December 2026 themes
    "foreign-employee": (["dismissal", "contract", "wages"], ["dismissed"], [3]),
    "localisation": (["work permission", "discrimination", "equality"], ["discrimination"], [3]),
    "domestic-abroad": (["contract", "wages"], ["wages"], [3]),
    "health-licence": (["work permission", "equality"], [], [1]),
    "exit": (["exit", "criminal"], ["passport"], [1]),
    "abroad-employment": (["contract", "dismissal"], ["dismissed"], [3]),
    "death-abroad": (["death", "welfare"], ["injury"], [4]),
    "refugee-work": (["work permission", "asylum"], [], [3]),
    "posted-abroad": (["contract", "wages"], ["wages"], [3]),
    "cruise": (["contract", "wages"], ["wages"], [3]),
    "slave-labour": (["forced", "wages", "abuse"], ["forced"], [3]),
    "migrant-labour": (["wages", "contract"], ["wages"], [3]),
})
SECTOR.update({"domestic-abroad": "domestic work", "health-licence": "health care", "cruise": "seafaring (cruise ships)",
               "posted-abroad": "work abroad (posted by a Brazilian employer)"})



def entry(kind, **kw):
    iss, sit, st = K[kind]
    base = dict(region="asia", forum="destination", tier="national", sector=SECTOR.get(kind, ""), outcome="unknown", follow="unknown",
                status="C", q="", q_id="", held="", harvest=True, tools=[], args=[], after=[], plain_id=ID_TEXT,
                issues=list(iss), situations=list(sit), stages=list(st))
    base.update(kw)
    return base


out = []

# ---------- Africa (AfricanLII cross-LII search; documents live on the national LIIs) ----------
LII = {"ke": ("https://new.kenyalaw.org", "Kenya Law (National Council for Law Reporting)"),
       "za": ("https://lawlibrary.org.za", "LawLibrary (Laws.Africa, South Africa); secondary, not the court's own site"),
       "ug": ("https://ulii.org", "ULII (Uganda Legal Information Institute)"), "tz": ("https://tanzlii.org", "TanzLII"),
       "zm": ("https://zambialii.org", "ZambiaLII"), "na": ("https://namiblii.org", "NamibLII"),
       "mw": ("https://malawilii.org", "MalawiLII"), "gh": ("https://ghalii.org", "GhaLII (Ghana)"),
       "sc": ("https://seylii.org", "SeyLII (Seychelles Legal Information Institute)"), "zw": ("https://zimlii.org", "ZimLII"),
       "ls": ("https://lesotholii.org", "LesothoLII")}
for r in rows("africa_lii.tsv"):
    href = r["href"]
    cc = href.split("/")[2].split("-")[0]
    host, label = LII[cc]
    cite = re.search(r"\[\d{4}\] [A-Za-z]+ \d+$", r["title"]).group(0)
    name = re.sub(r" \[\d{4}\] [A-Za-z]+ \d+$", "", r["title"])
    ct = r["court"]
    level = "apex" if ("Supreme Court" in ct and "Seychelles" not in ct) or "Court of Appeal" in ct else (
        "appeal" if "Labour Appeal" in ct else "first")
    if cc == "sc" and "Court of Appeal" in ct:
        level = "apex"
    branch = "criminal" if r["kind"] in ("trafficking", "exit", "irregular") or name.startswith(("Republic v", "S v", "R v", "Uganda v")) else (
        "administrative" if "Attorney General" in name or "Council" in name else "private")
    out.append(entry(r["kind"], id="c-l-" + cc + "-" + slug(cite), name=name, court=ct, cc=cc.upper(), region="africa",
                     forum=r["forum"], level=level, date=r["date"], cite=cite, branch=branch,
                     plain=f"Listing only; judgment not read in full. Found in theme searches on labour migration (10 Dec 2026). Subject: {r['topic']}.",
                     src=[{"t": label, "u": host + href}]))

# ---------- Brazil (Superior Labour Court, headnote search) ----------
for r in rows("br_tst.tsv"):
    m = re.search(r"(\d+)-(\d+)\.(\d{4})\.5\.(\d+)\.(\d+)", r["case"])
    num, dig, year, trt, vara = m.groups()
    link = ("https://consultaprocessual.tst.jus.br/consultaProcessual/consultaTstNumUnica.do?consulta=Consultar"
            f"&conscsjt=&numeroTst={int(num)}&digitoTst={dig}&anoTst={year}&orgaoTst=5&tribunalTst={trt}&varaTst={vara}")
    out.append(entry(r["kind"], id="c-l-br-tst-" + slug(r["case"]), name=f"TST, {r['case']} ({r['topic'].split(';')[0]})",
                     court=f"Superior Labour Court of Brazil ({r['organ']})", cc="BR", region="americas",
                     forum=r.get("forum") or "destination", level="apex", date=r["date"], cite=r["case"], branch="private",
                     plain=f"Listing only; the official headnote (ementa) was read, not the full judgment. Subject: {r['topic']}.",
                     src=[{"t": "Superior Labour Court case record (tst.jus.br)", "u": link}]))

# ---------- de-duplicate ----------
kept, skipped = [], Counter()
for e in out:
    u = e["src"][0]["u"].rstrip("/")
    c = norm(e["cc"] + e["cite"])
    nk = namekey(e["cc"], e["name"], e["date"])
    if e["id"] in ids or u in seen_url or c in seen_cite or (e["cc"] != "BR" and nk in seen_name):
        skipped[e["cc"]] += 1
        continue
    seen_url.add(u); seen_cite.add(c); ids.add(e["id"]); seen_name.add(nk)
    kept.append(e)

json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(kept), Counter(e["cc"] for e in kept))
print("skipped as already on the site or repeated:", dict(skipped))
