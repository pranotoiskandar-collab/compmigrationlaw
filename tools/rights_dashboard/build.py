"""Build dashboard.theimr.org/rights/ (site/dashboard/rights/index.html) from
data/text-features/rights-v1.2.csv, data/text-features/country-context-rights.csv and
data/court-decisions/decisions.csv. Machine-made text features, not checked by a person (Codebook 3.6).
Run from the repository root: python3 tools/rights_dashboard/build.py"""
import csv, json, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = {r["id"]: r for r in csv.DictReader(open(ROOT / "data/court-decisions/decisions.csv", encoding="utf-8"))}
F = collections.defaultdict(dict)
meta = {}
for r in csv.DictReader(open(ROOT / "data/text-features/rights-v1.2.csv", encoding="utf-8")):
    F[r["decision_id"]][r["feature"]] = int(r["value"])
    meta[r["decision_id"]] = r
ctx = {r["iso2"]: r for r in csv.DictReader(open(ROOT / "data/text-features/country-context-rights.csv", encoding="utf-8"))}
rows = []
for i, f in sorted(F.items()):
    d = D[i]; m = meta[i]
    w = max(int(m["words_counted"]), 1)
    rows.append({"id": i, "c": d["country"], "t": d["tier"], "b": d["branch"], "l": d["level"], "f": d["forum"],
                 "y": int(d["date"][:4]) if d["date"][:4].isdigit() else 0,
                 "s": int(f["hr"] + f["fund"] > 0), "h": int(f["hr"] > 0), "k": int(f["fund"] > 0 and f["hr"] == 0), "o": int(f["any"] > 0 and f["hr"] + f["fund"] == 0), "i": int(f["std_global"] + f["std_regional"] + f["std_generic"] > 0),
                 "n": int(f["std_global"] + f["std_regional"] > 0), "a": int(f["any"] > 0), "ar": round(1000 * f["any"] / w, 2)})
C = {c: {"v": r["vdem_libdem_2025"], "r": int(r["migrant_instruments_binding"]), "rl": r["migrant_instruments_list"],
         "u": r["can_ratify_un_treaties"], "g": r["religion_group"], "gb": r["religion_basis"]} for c, r in ctx.items()}
cl = json.load(open(ROOT / "tools/publish/countries.json", encoding="utf-8"))
used = {r["c"] for r in rows}
N = {x["iso2"]: [x["en"], x["id"]] for x in cl if x["iso2"] in used}
for k, v in {"TW": ["Taiwan", "Taiwan"], "MO": ["Macao", "Makau"], "XA": ["Inter-American system", "Sistem Inter-Amerika"], "XM": ["Inter-American system", "Sistem Inter-Amerika"], "XF": ["African system", "Sistem Afrika"], "XI": ["Global body", "Badan global"]}.items():
    if k in used: N.setdefault(k, v)
tpl = (pathlib.Path(__file__).parent / "template.html").read_text(encoding="utf-8")
html = tpl.replace("/*DATA*/", "const R=" + json.dumps(rows, separators=(",", ":")) + ";const CN=" + json.dumps(N, separators=(",", ":"), ensure_ascii=False) + ";const CX=" + json.dumps(C, separators=(",", ":"), ensure_ascii=False) + ";")
out = ROOT / "site/dashboard/rights/index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding="utf-8")
print(len(rows), "decisions ->", out)
