"""Copy data/court-decisions/codebook.csv into the copies of the codebook that the
Court Decisions page and the JSON download carry (decisions.json and
site/court-decisions/cd-data.js, key "codebook", entries {v, def, vals}).

Run after any change to codebook.csv:
    python3 build/codebook/sync_court_codebook.py
Only the "codebook" entry changes; every decision is written back unchanged.
"""
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
CSV = ROOT / "data/court-decisions/codebook.csv"
JSN = ROOT / "data/court-decisions/decisions.json"
JS = ROOT / "site/court-decisions/cd-data.js"

cb = [{"v": r["variable"], "def": r["definition"], "vals": r["values"]}
      for r in csv.DictReader(open(CSV, encoding="utf-8"))]

j = json.loads(JSN.read_text(encoding="utf-8"))
j["codebook"] = cb
JSN.write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8")

src = JS.read_text(encoding="utf-8")
pre, body = src.split("window.CD=", 1)
data = json.loads(body.rstrip().rstrip(";"))
data["codebook"] = cb
JS.write_text(pre + "window.CD=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
print(f"codebook: {len(cb)} variables written to decisions.json and cd-data.js")
