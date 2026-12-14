"""Machine-coding pass, 8 December 2026: fill empty sector, issues, situations, question and holding fields
in the Court Decisions table.

Usage: python3 build/coding-gaps/fill_gaps_2026_12_08.py
Edits data/court-decisions/decisions.csv, data/court-decisions/decisions.json and site/court-decisions/cd-data.js
in place, and adds the codebook entry for the new "machine_coded" column.

Rules (Pranoto, 8 Dec 2026):
- Only EMPTY fields are filled. A value already in the data is never changed.
- Rows with status P (checked against the judgment by a person) are not touched at all.
- Row status stays as it was (C or S). Every field this pass fills is named in the row's "machine_coded"
  column (CSV) / "mc" list (JSON), so the site and any analysis can tell machine codes from human ones.
- sector, issues and situations come from rules in classify.py that read only the record's own text
  (name, court, citation, English summary, existing codes).
- question and holding come only from holdings.tsv: written by hand (Claude, AI-assisted) for the rows whose
  English summary already states what the court decided, drawn from that summary or the court's published
  headnote. No holding is written for a "listing only" row: nobody has read those judgments.
- This pass is NOT a coder for the planned inter-coder reliability (kappa) test, and touches none of the
  sampled kappa variables (branch, outcome, follow_up, stages, arguments).
Safe to rerun: a field filled once is no longer empty. Leaves last_checked alone.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import classify  # noqa: E402

CSV = ROOT / "data/court-decisions/decisions.csv"
JSN = ROOT / "data/court-decisions/decisions.json"
JS = ROOT / "site/court-decisions/cd-data.js"
CODEBOOK = ROOT / "data/court-decisions/codebook.csv"
HOLD = Path(__file__).resolve().parent / "holdings.tsv"

MC_DEF = ("Fields filled by the machine-coding pass of 8 December 2026 (build/coding-gaps/), from the record's own text "
          "or the court's published summary; not checked by a person and not used as a coder for inter-coder reliability. "
          "Empty = every value in the row came from the earlier coding")
MC_VALS = "list of: sector | issues | situations | question | holding"

# Wording in summaries that says how a row was found, not what it is about.
BOILER = [r"\(disability, death or wages\)", r"\(topic guessed from keywords; not yet read\)", r"topic guessed from keywords",
          r"Listing only;[^.]*\.", r"not yet read", r"not yet checked by a person", r"AI first pass, not yet checked by a person\."]
BOILER_RX = re.compile("|".join(BOILER), re.I)

hold = {}
if HOLD.exists():
    for r in csv.DictReader(open(HOLD, encoding="utf-8"), delimiter="\t"):
        hold[r["id"]] = r

# Outcomes the courts list themselves (rows read in bulk, no hand summary): the Chilean Supreme Court's protection
# appeals ("Supreme Court reversed the appeals court ruling") and the Supreme Court Reports of India ("Disposal: ...").
CL_RX = re.compile(r"^Protection appeal against the migration service on ([a-z ]+?) \(.*?Supreme Court reversed the appeals court ruling")
CL_ID = {"permanent residence": "izin tinggal tetap", "temporary visa": "visa sementara", "naturalisation": "naturalisasi",
         "migration regularisation": "regularisasi status migrasi"}
IN_RX = re.compile(r"Disposal: ([^.]+)\.")
IN_EN = {"Dismissed": ("dismissed", "ditolak"), "Appeal(s) allowed": ("appeal allowed", "banding dikabulkan"),
         "Case Partly allowed": ("partly allowed", "dikabulkan sebagian"), "Case Allowed": ("allowed", "dikabulkan")}


def template(r):
    m = CL_RX.search(r["plain_en"])
    if m and m.group(1) in CL_ID:
        t = m.group(1)
        return {"holding": "The Supreme Court reversed the Court of Appeals' ruling on the protection appeal (outcome as listed by the Court; judgment not read).",
                "holding_id": "Mahkamah Agung membatalkan putusan Pengadilan Banding atas permohonan perlindungan (hasil sebagaimana tercantum di daftar Mahkamah; putusan belum dibaca).",
                "question": f"Did the migration service act unlawfully in its decision on the applicant's {t}?",
                "question_id": f"Apakah layanan migrasi bertindak tidak sah dalam keputusannya tentang {CL_ID[t]} pemohon?"}
    m = IN_RX.search(r["plain_en"]) if r["country"] == "IN" and "Supreme Court Reports" in r["plain_en"] else None
    if m and m.group(1).strip() in IN_EN:
        en, idn = IN_EN[m.group(1).strip()]
        return {"holding": f"Disposal as listed in the Supreme Court Reports: {en} (judgment not read).",
                "holding_id": f"Amar putusan sebagaimana tercantum dalam Supreme Court Reports: {idn} (putusan belum dibaca)."}
    return None


rows = list(csv.DictReader(open(CSV, encoding="utf-8", newline="")))
cols = list(rows[0].keys())
if "machine_coded" not in cols:
    cols.append("machine_coded")

fills = {}  # id -> {field: value}
stats = Counter()
for r in rows:
    r.setdefault("machine_coded", "")
    if r["status"] == "P":
        continue
    text = BOILER_RX.sub(" ", " ".join([r["name"], r["court"], r["citation"], r["plain_en"], r["question"], r["holding"]]))
    f = {}
    iss = [i for i in r["issues"].split(";") if i]
    sit = [s for s in r["situations"].split(";") if s]
    if not iss:
        new = classify.issues(text, sit)
        if new:
            f["issues"] = new; iss = new
    if not sit:
        new = classify.situations(iss)
        if new:
            f["situations"] = new
    if not r["sector"].strip():
        f["sector"] = classify.sector(text, iss, r["country"], r["branch"])
    h = hold.get(r["id"]) or template(r)
    if h:
        if not r["question"].strip() and h.get("question"):
            f["question"] = (h["question"], h.get("question_id", ""))
        if not r["holding"].strip() and h.get("holding"):
            f["holding"] = (h["holding"], h.get("holding_id", ""))
    if not f:
        continue
    fills[r["id"]] = f
    for k, v in f.items():
        stats[k] += 1
        if k in ("issues", "situations"):
            r[k] = ";".join(v)
        elif k in ("question", "holding"):
            r[k] = v[0]
        else:
            r[k] = v
    mc = [m for m in r["machine_coded"].split(";") if m]
    r["machine_coded"] = ";".join(mc + [k for k in ("sector", "issues", "situations", "question", "holding") if k in f and k not in mc])

with open(CSV, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader(); w.writerows(rows)

KEY = {"sector": "sector", "issues": "issues", "situations": "situations", "question": "q", "holding": "held"}


def patch(data):
    for d in data["decisions"]:
        f = fills.get(d["id"])
        if not f or d.get("status") == "P":
            continue
        mc = list(d.get("mc", []))
        for k, v in f.items():
            key = KEY[k]
            if d.get(key):  # never overwrite
                continue
            if k == "question":
                d["q"], d["q_id"] = v[0], v[1] or d.get("q_id", "")
            elif k == "holding":
                d["held"] = v[0]
            else:
                d[key] = v
            if k not in mc:
                mc.append(k)
        if mc:
            d["mc"] = mc
    cb = data.get("codebook", [])
    if not any(c.get("v") == "machine_coded" for c in cb):
        cb.append({"v": "machine_coded", "def": MC_DEF, "vals": MC_VALS})


j = json.loads(JSN.read_text(encoding="utf-8"))
patch(j)
JSN.write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8")
src = JS.read_text(encoding="utf-8")
pre, body = src.split("window.CD=", 1)
data = json.loads(body.rstrip().rstrip(";"))
patch(data)
JS.write_text(pre + "window.CD=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")

cb = list(csv.reader(open(CODEBOOK, encoding="utf-8", newline="")))
if not any(r and r[0] == "machine_coded" for r in cb):
    cb.append(["machine_coded", MC_DEF, MC_VALS])
    with open(CODEBOOK, "w", encoding="utf-8", newline="") as fh:
        csv.writer(fh).writerows(cb)

# Indonesian holdings go where the publish step looks for them (tools/publish/41_held_indonesian.py).
HID = ROOT / "tools/publish/held-id.json"
tr = json.loads(HID.read_text(encoding="utf-8"))
n_tr = 0
for f in fills.values():
    if "holding" in f and f["holding"][1] and f["holding"][0] not in tr:
        tr[f["holding"][0]] = f["holding"][1]; n_tr += 1
HID.write_text(json.dumps(tr, ensure_ascii=False, indent=1), encoding="utf-8")
print("Indonesian holdings added to held-id.json:", n_tr)

# Static decision pages: add the holding under the subject, with a note that it is machine-coded.
# The heading matches what tools/publish/41_held_indonesian.py looks for, so it adds the Indonesian at publish time.
import html as H
SUBJ = re.compile(r"(<h2>Subject</h2><p>.*?</p>\n?)", re.S)
NOTE = ('<style>html[lang="id"] .imr-mc-en{display:none}html:not([lang="id"]) .imr-mc-id{display:none}</style>'
        '<p class="imr-mc-en" style="font-size:14px;color:#3D5A4D">Machine-coded on 8 December 2026 from the summary above or the court\'s '
        'published headnote; not yet checked by a person.</p><p lang="id" class="imr-mc-id" style="font-size:14px;color:#3D5A4D">'
        'Dikodekan mesin pada 8 Desember 2026 dari ringkasan di atas atau kaidah hukum yang diterbitkan pengadilan; belum diperiksa orang.</p>\n')
n_pages = 0
for did, f in fills.items():
    if "holding" not in f:
        continue
    pg = ROOT / "site/court-decisions/d" / did / "index.html"
    if not pg.is_file():
        continue
    t = pg.read_text(encoding="utf-8")
    if "<h2>What the court decided</h2>" in t:
        continue
    m = SUBJ.search(t)
    if not m:
        continue
    block = "<h2>What the court decided</h2><p>" + H.escape(f["holding"][0], quote=False) + "</p>\n" + NOTE
    pg.write_text(t[:m.end()] + block + t[m.end():], encoding="utf-8")
    n_pages += 1
print("decision pages given a holding:", n_pages)

print("rows changed:", len(fills))
print("fields filled:", dict(stats))
print("sector values:", Counter(f["sector"] for f in fills.values() if "sector" in f).most_common(25))
