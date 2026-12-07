"""Tag every court decision and national law in the IMR databases to the
international standards that address its subject.

    python3 tools/standards/tag_standards.py

Reads  data/court-decisions/decisions.csv and the national-law files listed in LAW_FILES,
       data/international-standards/review.csv (corrections made by hand; kept on every rerun).
Writes data/international-standards/standards.csv, rules.csv, decisions.csv, laws.csv.

The rules are in rules.py, the list of standards in codes.py. See
data/international-standards/README.md for the method.
"""
import csv
import datetime
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import codes  # noqa: E402
import rules  # noqa: E402

ROOT = HERE.parents[1]
DATA = ROOT / "data"
OUT = DATA / "international-standards"
TODAY = datetime.date.today().isoformat()

# database, file, columns that describe the law
LAW_FILES = [
    # The long verification notes in migration-law are left out: they mention other laws.
    # In east-asia and southeast-asia "groups" holds scheme codes, read separately below.
    ("migration-law", "national-laws.csv", ["title", "orig", "topic", "farm_domestic"]),
    ("gcc", "domestic-laws.csv", ["title", "orig", "topic", "groups"]),
    ("east-asia", "domestic-laws.csv", ["title", "orig", "topic"]),
    ("southeast-asia", "domestic-laws.csv", ["title", "orig", "topic"]),
    ("countries-of-origin", "laws-policies.csv", ["title", "orig", "topic"]),
]
# Scheme codes in the group columns (see each database's codebook). A law counts as a
# domestic-work, farm or fishing law only when every scheme it lists is of that kind.
DOMESTIC_GROUPS = {"HK-FDH", "SG-MDW", "MY-DW", "TW-DWF"}
AGRI_GROUPS = {"TH-AGR", "MY-PLT"}
FISH_GROUPS = {"TH-FSH", "KR-E10"}

# migration-law/national-laws.csv topic codes (see its codebook)
TOPIC_WORDS = {"labor": "labour law", "mobility": "immigration", "removal": "deportation",
               "exit and entry": "immigration exit permit", "border management": "border",
               "work permits": "work permit", "foreign workers": "foreign worker", "wages": "wage",
               "labour migration": "foreign worker", "residence": "residence", "entry": "entry"}

CODES = codes.all_codes()
ORDER = {c["code"]: i for i, c in enumerate(CODES)}
FAMILY = {c["code"]: c["family"] for c in CODES}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def split(s):
    return {x.strip() for x in (s or "").split(";") if x.strip()}


def load_review():
    """review.csv: record (decision|law), record_id, add, remove, note, reviewer, date."""
    path = OUT / "review.csv"
    out = {}
    if path.exists():
        for r in read(path):
            out.setdefault((r["record"], r["record_id"]), []).append(r)
    return out


def apply(rule_list, r):
    tags, fired = {}, []
    for rid, _desc, test, std in rule_list:
        try:
            ok = test(r)
        except Exception as e:  # a rule must never break the run silently
            raise RuntimeError(f"rule {rid} failed on {r.get('id')}: {e}")
        if ok:
            fired.append(rid)
            for s in std:
                tags.setdefault(s, rid)
    return tags, fired


def finish(tags, fired, review, key):
    method = "rule"
    for c in review.get(key, []):
        for s in split(c["add"]):
            if s not in ORDER:
                raise SystemExit(f"review.csv: unknown standard {s} for {key}")
            tags[s] = "review"
        for s in split(c["remove"]):
            tags.pop(s, None)
        method = "rule, reviewed"
    ordered = sorted(tags, key=lambda s: ORDER[s])
    fam = {f: "; ".join(s for s in ordered if FAMILY[s] == f) for f in ("ILO", "ICRMW", "GCM", "UN")}
    return fam, "; ".join(fired), method


def tag_decisions(review):
    rows = []
    for d in read(DATA / "court-decisions" / "decisions.csv"):
        text = " ".join(d.get(k, "") for k in ("name", "question", "holding", "plain_en"))
        I = split(d["issues"])
        A = {a.split("=")[0] for a in split(d["arguments"])}
        r = dict(id=d["id"], I=I, S=split(d["situations"]), A=A, sec=d["sector"].lower(), text=text,
                 forum=d["forum"], tier=d["tier"], stages=split(d["stages"]))
        # Asylum-only decisions: the ICRMW and the GCM do not cover refugees as such
        # (ICRMW Art. 3(d); GCM para. 4), so residence rules skip decisions whose only
        # subject is asylum. Refugee Convention tags come from rule D44.
        work = I - {"asylum", "nonrefoulement", "residence", "detention", "expulsion", "criminal", "extradition"}
        r["asylum_only"] = ("asylum" in I or "nonrefoulement" in I or "asylum" in d["sector"] or
                            rules.has("asylum", text)) and not work and not d["sector"].startswith("seaf")
        tags, fired = apply(rules.DECISION_RULES, r)
        if r["asylum_only"]:
            for s in [s for s in tags if s.startswith(("GCM-", "ICRMW-")) and s not in ("ICRMW-16", "ICRMW-17", "GCM-13", "ICRMW-10", "GCM-8", "GCM-11")]:
                tags.pop(s)
        if rules._seafarer(r) or rules._fishing(r):
            # Seafarers and fishers: ICRMW Art. 3(f) leaves out seafarers not admitted to reside in
            # the state of employment; C97 (Art. 11(2)) and C143 (Art. 11(2)) exclude seafarers.
            # Their standards are the MLC, 2006 and C188.
            tags = {s: v for s, v in tags.items() if not s.startswith("ICRMW-") and s not in ("ILO-C097", "ILO-C143")}
        if "internal migrants" in d["sector"]:
            tags = {s: v for s, v in tags.items() if not s.startswith(("ICRMW-", "GCM-", "ILO-C097", "ILO-C143"))}
        fam, fired_s, method = finish(tags, fired, review, ("decision", d["id"]))
        if d["status"] == "C" and method == "rule":
            method = "rule, candidate"
        rows.append([d["id"], fam["ILO"], fam["ICRMW"], fam["GCM"], fam["UN"], fired_s, method, TODAY])
    write(OUT / "decisions.csv", ["id", "ilo", "icrmw", "gcm", "other_un", "rules", "method", "last_checked"], rows)
    return rows


def tag_laws(review):
    rows, seen = [], set()
    for db, fname, cols in LAW_FILES:
        for l in read(DATA / db / fname):
            groups = set((l.get("groups") or "").split())
            text = " ".join(l.get(c, "") or "" for c in cols)
            if db == "migration-law":  # topic codes into words the rules read
                text += " " + " ".join(TOPIC_WORDS.get(t.strip(), "") for t in (l.get("topic") or "").split(";"))
            if db == "countries-of-origin" and re.search(r"labou?r migration", text, re.I):
                text += " migrant workers protection"
            if db in ("east-asia", "southeast-asia", "gcc") and re.search(r"labou?r migration", text, re.I):
                text += " foreign worker"
            fd = (l.get("farm_domestic") or "").lower()
            r = dict(id=l["id"], db=db, text=text, type=l.get("type", ""),
                     domestic=(bool(groups) and groups <= DOMESTIC_GROUPS) or (fd.startswith(("domestic", "farm; domestic")) and "excludes" not in fd),
                     agri=(bool(groups) and groups <= AGRI_GROUPS) or (fd.startswith("farm") and "excludes" not in fd),
                     fishing=(bool(groups) and groups <= FISH_GROUPS))
            r["asylum_only"] = rules.has("asylum", text) and not rules.has("workpermit", text) and not rules.has("labourlaw", text)
            tags, fired = apply(rules.LAW_RULES, r)
            key = f"{db}/{l['id']}"
            if key in seen:
                raise SystemExit(f"duplicate law id {key}")
            seen.add(key)
            fam, fired_s, method = finish(tags, fired, review, ("law", key))
            rows.append([key, db, l["id"], l.get("s", ""), l["title"], fam["ILO"], fam["ICRMW"], fam["GCM"], fam["UN"], fired_s, method, TODAY])
    write(OUT / "laws.csv", ["id", "database", "law_id", "country", "title", "ilo", "icrmw", "gcm", "other_un", "rules", "method", "last_checked"], rows)
    return rows


# Indonesian for the fixed text that tools/publish/38_standards.py writes on the decision pages,
# and for each standard's short label. Added to tools/publish/id-extra.json (the site dictionary).
ID_TEXT = {
    "International standards": "Standar internasional",
    "Which international standards speak to the subject of this decision. The tags come from rules applied to the coded "
    "issues and the summary, with AI assistance; they do not mean that the court cited these standards or that they bind the state.":
        "Standar internasional yang berkaitan dengan pokok perkara putusan ini. Tag ini berasal dari aturan yang diterapkan pada isu "
        "yang dikodekan dan ringkasan putusan, dengan bantuan AI; tag ini tidak berarti bahwa pengadilan mengutip standar tersebut "
        "atau bahwa standar itu mengikat negara yang bersangkutan.",
    "This decision is an unchecked candidate, so the tags follow its guessed topic and are provisional.":
        "Putusan ini masih kandidat yang belum diperiksa, sehingga tagnya mengikuti perkiraan pokok perkara dan bersifat sementara.",
    "How the tags are made": "Cara tag dibuat",
    "ILO conventions": "Konvensi ILO",
    "UN Migrant Workers Convention (1990)": "Konvensi Pekerja Migran PBB (1990)",
    "Global Compact for Migration (2018)": "Kesepakatan Global untuk Migrasi (2018)",
    "Other UN treaties": "Perjanjian PBB lainnya",
    "Ratification, as recorded in IMR’s ratification data": "Ratifikasi menurut data ratifikasi IMR",
    "UN Migrant Workers Convention": "Konvensi Pekerja Migran PBB",
    "ratified": "diratifikasi",
    "not ratified": "belum diratifikasi",
    "signed, not ratified": "ditandatangani, belum diratifikasi",
    "Ratification tracker": "Pelacak ratifikasi",
}


def update_id_extra():
    import json
    path = ROOT / "tools" / "publish" / "id-extra.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    d.update(ID_TEXT)
    for c in CODES:
        d[c["short_en"]] = c["short_id"]
    path.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    OUT.mkdir(exist_ok=True)
    write(OUT / "standards.csv", ["code", "family", "short_en", "short_id", "title_en", "title_id", "reference", "url"],
          [[c["code"], c["family"], c["short_en"], c["short_id"], c["title_en"], c["title_id"], c["ref"], c["url"]] for c in CODES])
    write(OUT / "rules.csv", ["rule", "applies_to", "when", "standards"],
          [[rid, "decision", desc, "; ".join(std)] for rid, desc, _t, std in rules.DECISION_RULES] +
          [[rid, "law", desc, "; ".join(std)] for rid, desc, _t, std in rules.LAW_RULES])
    update_id_extra()
    review = load_review()
    d = tag_decisions(review)
    l = tag_laws(review)
    for name, rows, k in (("decisions", d, 1), ("laws", l, 5)):
        tagged = sum(1 for r in rows if any(r[k:k + 4]))
        print(f"{name}: {len(rows)} rows, {tagged} with at least one standard")


if __name__ == "__main__":
    main()
