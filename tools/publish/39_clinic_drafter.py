"""Data for the Legal Clinic drafting tool (/legal-clinic/): site/legal-clinic/drafter-data.json.

The tool pre-fills a draft communication from IMR's own data. It reads, in the visitor's browser only:
- iso:  UN country name (as in legal-clinic/procedures.js) -> ISO 3166-1 alpha-2, to open /features/c/<ISO2>.json
- prec: decisions of international and regional bodies (UN committees, regional courts and commissions), to
        suggest similar decisions; [id, name, body, country, year, citation, issues, outcome, holding, plain_en,
        plain_id, url, standards]
- std:  the international standards codes [code, short_en, short_id, url]
- rat:  ILO migrant-worker conventions and the ICRMW per country [instrument, status, year, binding_now]
and site/legal-clinic/drafter-laws.json (fetched only once a country is known):
- standards tags of national laws, keyed "database|ISO2|title" like the laws in /features/c/<ISO2>.json

Nothing the visitor types is sent anywhere by this file; it is a static download.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import DATA, SITE, iso2, read_csv, write_json  # noqa: E402

STD = DATA / "international-standards"
out = {"iso": {}, "prec": [], "std": [], "rat": {}}
lt = {}

# 1. Country names used by procedures.js
proc = (SITE / "legal-clinic" / "procedures.js").read_text(encoding="utf-8")
import json  # noqa: E402
import re  # noqa: E402

m = re.search(r"window\.CLINIC_PROC\s*=\s*(\{.*?\});", proc, re.S)
EXTRA = {"Hong Kong SAR, China": "HK", "Taiwan": "TW", "Türkiye": "TR", "Côte d'Ivoire": "CI",
         "Democratic People's Republic of Korea": "KP", "Republic of Korea": "KR", "Lao People's Democratic Republic": "LA",
         "Micronesia (Federated States of)": "FM", "Republic of Moldova": "MD", "State of Palestine": "PS",
         "Holy See": "VA", "Naoero": "NR", "Viet Nam": "VN", "United Republic of Tanzania": "TZ", "Bolivia (Plurinational State of)": "BO",
         "Venezuela (Bolivarian Republic of)": "VE", "Iran (Islamic Republic of)": "IR", "Syrian Arab Republic": "SY"}
names = list(json.loads(m.group(1)).keys()) if m else []
for n in names + list(EXTRA):
    c = EXTRA.get(n) or iso2(n)
    if c:
        out["iso"][n] = c

# 2. Standards codes
codes = read_csv(STD / "standards.csv") if (STD / "standards.csv").exists() else []
IDX = {c["code"]: i for i, c in enumerate(codes)}
out["std"] = [[c["code"], c["short_en"], c["short_id"], c["url"]] for c in codes]


def tags(row, cols=("ilo", "icrmw", "gcm", "other_un")):
    return [IDX[s] for k in cols for s in (row.get(k) or "").split("; ") if s in IDX]


dec_tags = {r["id"]: r for r in read_csv(STD / "decisions.csv")} if (STD / "decisions.csv").exists() else {}

def cut(s, n=420):
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"


# 3. International and regional decisions
for d in read_csv(DATA / "court-decisions" / "decisions.csv"):
    if d.get("tier") not in ("international", "regional"):
        continue
    url = (d.get("sources") or "").split(" | ")[0].strip()
    out["prec"].append([d["id"], d["name"], d["court"], d["country"], (d.get("date") or "")[:4], d.get("citation", ""),
                        d.get("issues", ""), d.get("outcome", ""), cut(d.get("holding", "")), cut(d.get("plain_en", "")),
                        cut(d.get("plain_id", "")), url, tags(dec_tags.get(d["id"], {}))])

# 4. Ratifications (ILO C097, C143, C189, C190, ICRMW)
rp = DATA / "ratifications" / "ratifications.csv"
if rp.exists():
    for r in read_csv(rp):
        y = (r.get("date_ratified") or r.get("date_signed") or "")[:4]
        out["rat"].setdefault(r["iso2"], []).append([r["instrument"], r["status"], y, r.get("binding_now", "")])

# 5. Standards tags of national laws
lp = STD / "laws.csv"
if lp.exists():
    for r in read_csv(lp):
        t = tags(r)
        if t:
            lt[f"{r['database']}|{r['country']}|{r['title']}"] = t

write_json(SITE / "legal-clinic" / "drafter-data.json", out)
write_json(SITE / "legal-clinic" / "drafter-laws.json", lt)
print(f"39_clinic_drafter: {len(out['prec'])} decisions of international bodies, {len(lt)} tagged laws, "
      f"{len(out['iso'])} country names")
