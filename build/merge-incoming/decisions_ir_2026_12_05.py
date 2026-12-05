"""Turn Middle East round 21 (5 December 2026, Iran) into Court Decisions entries.

Usage: python3 build/merge-incoming/decisions_ir_2026_12_05.py SITE OUT.json
Reads   data/middle-east/incoming/court-decisions-ir-2026-12-05.csv (3: Court of Administrative Justice of Iran,
        rulings listed on qavanin.ir; holdings from the portal's title of each ruling). Copied from decisions_me_round6_2026_12_04.py.
Writes  OUT.json with {"new": [...], "links": {}, "cites": {}} for patch_site_decisions.py.

Every new entry has status C ("Unverified: unchecked candidate"). Egyptian rows carry the Supreme Constitutional
Court's own subject line and operative part; Iraqi rows the Federal Supreme Court's published principle. Turkish rows
come from the court's search list only (applicant, number, date, outcome); that the applicant is a foreign national is
inferred from the name and must be checked. Rows already on the site (same citation or link) are skipped.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
INC = ROOT / "data/middle-east/incoming"

src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


seen, ids = set(), {d["id"] for d in existing}
for d in existing:
    for p in re.split(r";", d.get("cite", "")):
        if len(norm(p)) > 5:
            seen.add(norm(p))
    seen |= {s["u"].rstrip("/") for s in d.get("src", [])}

ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
SIT = {"nationality": "residence", "detention": "arrest", "residence": "residence", "exit": "passport", "wages": "wages", "work permission": "employer", "family": "residence", "birth registration": "residence"}

new, skipped = [], []
for r in csv.DictReader(open(INC / "court-decisions-ir-2026-12-05.csv", encoding="utf-8")):
    cc, u = r["country"], r["official_link"]
    iss = r["issues"].split(";")
    base = dict(region="mideast", forum=r["level"], tier="national", level="apex", status="C", q="", q_id="",
                plain_id=ID_TEXT, harvest=True, tools=[], args=[], after=[], follow="unknown", cc=cc, date=r["date"],
                branch=r["branch"], sector="", issues=iss, situations=[SIT.get(iss[0], "residence")],
                stages=[int(r["stages"])], outcome=r["outcome"])
    if cc == "IR":
        m = re.search(r"Vote No\. (\d+) of (\d+)/", r["case_no"]) or re.search(r"Judgment No\. (\d+)", r["case_no"])
        tail = "-".join(m.groups())
        e = dict(base, id="c-l-ir-caj-" + tail, name=r["topic_from_official_summary"], cite=r["case_no"],
                 court="Court of Administrative Justice of Iran" + (f" ({r['chamber']})" if r["chamber"] else ""),
                 held=r["holding_from_official_principles"],
                 plain=r["holding_from_official_principles"] + " Summary drawn from the ruling's Persian text; not yet checked by a person.",
                 src=[{"t": "Court of Administrative Justice of Iran, ruling text on the National Laws and Regulations Portal (qavanin.ir, official, Persian)", "u": u}])
    elif cc == "BH":
        m = re.match(r"Case ([A-Z-]+)/(\d+) of (\d{4})", r["case_no"])
        pre, no, yr = m.groups()
        plain = ("An employer prosecuted under the Labour Market Regulation Law for employing a foreign worker without "
                 "a work permit challenged the rule that the fine cannot be suspended. The Constitutional Court rejected "
                 "the challenge.") if pre == "D" else (
                 "A request asked the Constitutional Court to review the 2011 royal decree declaring a State of National "
                 "Safety, including the measures it allowed on revoking nationality and on removal from the country. "
                 "The Court rejected the request and held the decree consistent with the Constitution.")
        e = dict(base, region="gulf", id=f"c-l-bh-cc-{pre.lower()}-{no}-{yr}", name=r["topic_from_official_summary"],
                 cite=f"Case No. {pre}/{no}/{yr}", court="Constitutional Court of Bahrain",
                 held=r["holding_from_official_principles"],
                 plain=plain + " Summary drawn from the judgment's text; not yet checked by a person.",
                 src=[{"t": "Constitutional Court of Bahrain, judgments list (official, Arabic; the PDF opens from the list entry)", "u": u}])
    elif cc == "EG":
        m = re.match(r"Case (\d+) of Judicial Year (\d+)", r["case_no"])
        e = dict(base, id=f"c-l-eg-scc-{m.group(1)}-{m.group(2)}", name=r["topic_from_official_summary"], cite=r["case_no"],
                 court="Supreme Constitutional Court of Egypt", held=r["holding_from_official_principles"],
                 plain=r["holding_from_official_principles"],
                 src=[{"t": "Supreme Constitutional Court of Egypt, rulings database (official, Arabic)", "u": u}])
    elif cc == "TR":
        m = re.match(r"Application no\. (\S+) \((.*)\)$", r["case_no"])
        no, name = m.group(1), m.group(2)
        viol = r["outcome"] == "won"
        e = dict(base, id="c-l-tr-aym-" + slug(no), name=f"{name.title()} (individual application)", cite=f"Application no. {no}",
                 court="Constitutional Court of Türkiye" + (" (Plenary)" if r["chamber"] == "Plenary" else f" ({r['chamber']})"),
                 held="Violation found." if viol else "No violation found.",
                 plain=("Individual application found by a search for the administrative detention of foreigners "
                        "(\"idari gözetim\", \"geri gönderme merkezi\"); the Court found "
                        + ("a violation of the applicant's rights." if viol else "no violation.")
                        + " Topic and the applicant's nationality inferred from the court's search list; the judgment has not yet been read."),
                 src=[{"t": "Constitutional Court of Türkiye, decisions database (official, Turkish)", "u": u}])
    else:  # IQ
        e = dict(base, id="c-l-iq-fsc-" + slug(r["case_no"]), name=r["topic_from_official_summary"], cite=r["case_no"],
                 court=r["court"], held=r["holding_from_official_principles"], plain=r["holding_from_official_principles"],
                 src=[{"t": "Federal Supreme Court of Iraq (official, Arabic)", "u": u}])
    k = norm(e["cite"])
    if k in seen or (cc != "BH" and u.rstrip("/") in seen) or e["id"] in ids:  # BH rows share the court's list URL
        skipped.append((e["id"], e["cite"])); continue
    seen.add(k); seen.add(u.rstrip("/")); ids.add(e["id"])
    new.append(e)

json.dump({"new": new, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(new), Counter(e["cc"] for e in new))
print("skipped as already on the site:", len(skipped), skipped)
dup = [k for k, v in Counter(e["id"] for e in new).items() if v > 1]
assert not dup, dup
