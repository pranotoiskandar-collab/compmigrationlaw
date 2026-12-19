"""Keep every count written into page text in step with the published data.

Pages state counts in their text: the lead of /court-decisions/, the cards and lead on /databases/,
the status list on /data-quality/, the figures on /impact/, and llms.txt. Each data update used to
leave those sentences behind (the site said "more than 1,500 decisions" after 4,212 were published).
This step recounts from data/ on every publish and rewrites the English sentence together with its
Indonesian string, so the i18n keys still match. Safe to run more than once.

Other steps keep their own numbers current: 60_home_cases.py (homepage figure, "N decisions" on the
homepage, /court-decisions/ and /court-decisions/all/), 14_origin_courts.py (Countries of Origin,
"Courts at home"), build/merge-incoming/national_laws_page.py ("N national laws from ..."), and
20_open_api.py (/open-data/).

To add a sentence: write it once with the current number, then add a (pattern, value) pair below for
the page and, if it is translated, for the file holding its Indonesian string. The pattern keeps the
words around the number in groups 1 and 2. A pattern that stops matching is reported in the build
log ("not found"), so a reworded sentence never goes stale silently.
"""
import csv
import json
import re
import subprocess
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import DATA, ROOT, SITE  # noqa: E402


def rows(rel):
    with open(DATA / rel, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- the counts
dec = rows("court-decisions/decisions.csv")
n = len(dec)
cand = sum(1 for r in dec if r.get("status") == "C")
coded = sum(1 for r in dec if r.get("status") in ("S", "P"))
# countries whose courts decided (two-letter codes; X* are regional and international bodies)
dec_countries = len({r["country"] for r in dec if len(r["country"]) == 2 and not r["country"].startswith("X")})
laws = sum(len(rows(p)) for p in ("southeast-asia/domestic-laws.csv", "east-asia/domestic-laws.csv",
                                  "gcc/domestic-laws.csv", "countries-of-origin/laws-policies.csv",
                                  "migration-law/national-laws.csv"))
norms = len(rows("migration-law/migration-norms.csv"))
# "more than N international and regional instruments" in the Atlas: N is rounded down to ten
atlas_intl = sum(1 for r in rows("atlas/farmworker-norms.csv") if r.get("tier") != "national")
atlas_more = atlas_intl // 10 * 10
atlas_countries = len({r["country"] for r in rows("atlas/ratifications.csv") if r.get("country")})
dw_instruments = len(rows("domestic-workers/instruments.csv"))
dw_jurisdictions = len({r["country"] for r in rows("domestic-workers/codings.csv") if r.get("country")})

# coded rules and legal assistance contacts come from the Ask IMR index; rebuild it first so it is current
subprocess.run([sys.executable, str(ROOT / "build" / "growth-pages" / "build_ask_index.py")],
               check=True, stdout=subprocess.DEVNULL)
_idx = json.loads((SITE / "legal-clinic" / "ask" / "ask-index.json").read_text(encoding="utf-8"))
rules, help_n = _idx["totals"][0], _idx["totals"][3]


def en(x):
    return f"{x:,}"


def ind(x):
    return f"{x:,}".replace(",", ".")


N = r"[\d,]+"   # an English number (4,212)
NI = r"[\d.]+"  # an Indonesian number (4.212)

# ---------------------------------------------------------------- where they are written
DECISIONS_DB = [  # /databases/ lead; the same sentence is a key in lang.js (two names of the database)
    (rf"((?:Court Decisions|Jurisprudence from the South) database holds ){N}( decisions from Asia)", en(n)),
]
DECISIONS_DB_CARD = [(rf"(<span>){N}( court decisions from Asia)", en(n))]
DECISIONS_DB_KEYS = [
    (rf"(\"){N}( court decisions from Asia)", en(n)),
    (rf"(\"){N}( court decisions on migrant workers from Asia)", en(n)),
    (rf"(memuat ){NI}( putusan dari Asia)", ind(n)),
    (rf"(\"){NI}( putusan pengadilan (?:tentang pekerja migran )?dari Asia)", ind(n)),
]
ATLAS = [
    (rf"(records? more than ){N}( international and regional instruments)", en(atlas_more)),
    (rf"(international and regional instruments and their ratification status in ){N}( countries)", en(atlas_countries)),
    (rf"(ratifications for ){N}( countries)", en(atlas_countries)),
]
ATLAS_ID = [
    (rf"(mencatat lebih dari ){NI}( instrumen internasional dan kawasan)", ind(atlas_more)),
    (rf"(status ratifikasinya di ){NI}( negara)", ind(atlas_countries)),
    (rf"(dengan data ratifikasi ){NI}( negara)", ind(atlas_countries)),
]

EDITS = {
    "court-decisions/index.html": [(rf"(version [\d.]+ \([^)]*\), with ){N}( decisions\.)", en(n))],
    "court-decisions/cd-i18n.js": [(rf"(version [\d.]+ \([^)]*\), with ){N}( decisions\.)", en(n)),
                                   (rf"(\(\d+ \w+ \d{{4}}\) dengan ){NI}( putusan\.)", ind(n))],
    "databases/index.html": DECISIONS_DB + DECISIONS_DB_CARD + ATLAS,
    "assets/lang.js": DECISIONS_DB + DECISIONS_DB_KEYS + ATLAS + ATLAS_ID,
    "llms.txt": [(rf"(\): ){N}( court decisions on migrants)", en(n))],
    "data-quality/index.html": [(rf"(These figures describe the ){N}( decisions)", en(n)),
                                (rf"(not yet coded it\. ){N}( decisions are at this stage)", en(cand)),
                                (rf"(full judgment\. ){N}( decisions are at this stage)", en(coded))],
    "data-quality/i18n.js": [(rf"(These figures describe the ){N}( decisions)", en(n)),
                             (rf"(menggambarkan ){NI}( putusan)", ind(n)),
                             (rf"(not yet coded it\. ){N}( decisions are at this stage)", en(cand)),
                             (rf"(C, kandidat:[^\"]*?Sebanyak ){NI}( putusan)", ind(cand)),
                             (rf"(S, telah dikodekan:[^\"]*?Sebanyak ){NI}( putusan)", ind(coded)),
                             (rf"(full judgment\. ){N}( decisions are at this stage)", en(coded))],
    "impact/index.html": [(rf"(<b>){N}(</b><span>court decisions</span>)", en(n)),
                          (rf"(From courts in ){N}( countries, and from regional)", str(dec_countries)),
                          (rf"(<b>){N}(</b><span>decisions fully coded</span>)", en(coded)),
                          (rf"(<b>){N}(</b><span>national laws and regulations with source links</span>)", en(laws)),
                          (rf"(<b>){N}(</b><span>coded rules, country by country</span>)", en(rules)),
                          (rf"(<b>){N}(</b><span>global, regional and national norms in the Atlas</span>)", en(norms)),
                          (rf"(<b>){N}(</b><span>free legal assistance contacts</span>)", en(help_n))],
    "assets/lang-growth.js": [(rf"(From courts in ){N}( countries, and from regional)", str(dec_countries)),
                              (rf"(Dari pengadilan di ){NI}( negara, serta)", str(dec_countries))],
}

changed, missing = 0, []
for rel, subs in EDITS.items():
    p = SITE / rel
    if not p.exists():
        missing.append(f"{rel} (file)")
        continue
    s0 = s = p.read_text(encoding="utf-8")
    for pat, val in subs:
        s, k = re.subn(pat, lambda m, v=val: m.group(1) + v + m.group(2), s)
        if not k:
            missing.append(f"{rel}: {pat}")
    if s != s0:
        p.write_text(s, encoding="utf-8")
        changed += 1

# Domestic workers page: "115 instruments and 44 jurisdictions coded" (meta description and JSON-LD)
for rel in ("domestic-workers/index.html",):
    p = SITE / rel
    if p.exists():
        s0 = p.read_text(encoding="utf-8")
        s = re.sub(rf"(compared: ){N}( instruments and ){N}( jurisdictions coded)",
                   lambda m: f"{m.group(1)}{dw_instruments}{m.group(2)}{dw_jurisdictions}{m.group(3)}", s0)
        if s != s0:
            p.write_text(s, encoding="utf-8")
            changed += 1

print(f"  page counts: {n:,} decisions ({cand:,} candidates, {coded:,} coded) from {dec_countries} countries, "
      f"{laws:,} laws, {norms} Atlas norms, {rules} rules, {help_n} help contacts; {changed} files updated")
for m in missing:
    print(f"  page counts: not found, check the wording: {m}")
