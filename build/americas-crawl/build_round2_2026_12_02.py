"""Americas crawl, round 2 (2 December 2026): Peru, Guatemala and Bolivia constitutional courts -> incoming CSVs.

Usage (from the repository root): python3 build/americas-crawl/build_round2_2026_12_02.py
Reads   data/americas/incoming/raw/{pe_tc_raw,gt_cc_raw,bo_tcp_raw}.txt (search results copied from each court's own site
        through a browser on 2 December 2026; see the header of each file for the searches and what was left out)
Writes  data/americas/incoming/court-decisions-{pe,gt,bo}-2026-12-02.csv with the same columns as the round 1 files.
Pranoto asked to look beyond North America after round 1 (most rows were Canadian). Listing only: nobody has read these.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INC = ROOT / "data/americas/incoming"
COLS = ["country", "court", "level", "date", "case_no", "name", "topic_from_official_summary", "scope", "search_terms",
        "official_link", "source_tier", "status", "site_status", "checked_on", "note"]


def raw(name):
    for line in open(INC / "raw" / name, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        yield [p.strip() for p in line.rstrip("\n").split("¦")]


def write(name, rows):
    with open(INC / name, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, COLS); w.writeheader(); w.writerows(rows)
    print(name, len(rows))


BASE = dict(status="Unverified", site_status="new", checked_on="2026-12-02")

# ---------- Peru ----------
PE_SCOPE = {"imm": "migration status / expulsion", "mass": "migrants and refugees (collective or abstract)",
            "agr": "agrarian labour regime (farm work)", "forced": "forced labour / labour exploitation (criminal)"}
PE_KIND = {"HC": "habeas corpus", "AA": "amparo", "PA": "amparo", "AI": "unconstitutionality", "HD": "habeas data", "AC": "compliance"}
rows = []
for g, exp, sno, date, dist, dem, dd, flags, q, url in raw("pe_tc_raw.txt"):
    kind = PE_KIND.get(exp.rsplit("-", 1)[1], "")
    name = f"{dem} v. {dd}"
    rows.append(dict(country="PE", court="Constitutional Tribunal of Peru", level="apex", date=date,
                     case_no=f"Exp. {exp}" + (f" (Sentencia {sno})" if sno else ""), name=name[:200],
                     topic_from_official_summary=f"{kind}; judicial district: {dist}",
                     scope=PE_SCOPE[g], search_terms=q, official_link=url,
                     source_tier="official (Tribunal Constitucional, jurisprudence search)",
                     note="Listing only; judgment not read. Picked from the parties and the search terms that matched."
                          + (f" Words found in the excerpted grounds: {flags}." if flags else ""), **BASE))
write("court-decisions-pe-2026-12-02.csv", rows)

# ---------- Guatemala ----------
rows = []
for fid, exp, date, tipo, pdf, desc in raw("gt_cc_raw.txt"):
    if date:
        d, m, y = date.split("/"); iso = f"{y}-{int(m):02d}-{int(d):02d}"
    else:
        iso = "20" + exp.split("-")[-1][:2]
    rows.append(dict(country="GT", court="Constitutional Court of Guatemala", level="apex", date=iso, case_no=f"Exp. {exp}",
                     name=f"Expediente {exp} ({tipo})", topic_from_official_summary=desc or f"{tipo}; mentions the Migration Code (Decree 44-2016)",
                     scope="refugee status" if "refugee" in desc else "migration (Migration Code)", search_terms="Código de Migración",
                     official_link=pdf.replace(" ", "%20"), source_tier="official (Corte de Constitucionalidad, consultajur.cc.gob.gt)",
                     note="Listing only; judgment not read." + ("" if desc else " The Court's case sheet has no description yet."), **BASE))
write("court-decisions-gt-2026-12-02.csv", rows)

# ---------- Bolivia ----------
rows = []
for exp, res, date, topic, excerpt in raw("bo_tcp_raw.txt"):
    d, m, y = date.split("-")
    rows.append(dict(country="BO", court="Plurinational Constitutional Tribunal of Bolivia", level="apex", date=f"{y}-{m}-{d}",
                     case_no=f"SCP {res} (Exp. {exp})", name=f"SCP {res}", topic_from_official_summary=topic,
                     scope="farm work (seasonal harvest)" if "zafrero" in topic else ("migrant workers" if "worker" in topic or "work " in topic else "migration"),
                     search_terms="see raw/bo_tcp_raw.txt", official_link="https://buscador.tcpbolivia.bo/busqueda-jurisprudencia",
                     source_tier="official (Tribunal Constitucional Plurinacional, buscador Aletheia)",
                     note=f"Listing only; judgment not read. Topic is our reading of the excerpt the search returned: \"{excerpt[:200]}\". The buscador has no per-decision link; search by the resolution number.",
                     **BASE))
write("court-decisions-bo-2026-12-02.csv", rows)
