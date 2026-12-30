"""Court Decisions entries from the crawl of the thinnest countries on 25 December 2026 (status C, unchecked).

Usage: python3 build/merge-incoming/decisions_central_asia_2026_12_25.py SITE OUT.json
Adds the first national court decisions for Uzbekistan and Kyrgyzstan, found on the official legal databases while
crawling laws (data/migration-law/incoming/laws-central-asia-mn-2026-12-25.tsv):
  - 2 Constitutional Court of Uzbekistan interpretations of the earlier Law on Citizenship (lex.uz, marked in force);
  - 1 Constitutional Chamber of the Supreme Court of Kyrgyzstan decision striking down article 46(1)(8) of the Law on
    External Migration (exit ban while a civil claim is pending; cbd.minjust.gov.kg). Its official text was read
    (outcome coded "won"). The applicant is a private person and is not named.
Writes OUT.json for patch_site_decisions.py. The two Uzbek entries are listings only (not read).
"""
import json, re, sys
from pathlib import Path

SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]
ids = {d["id"] for d in existing}
urls = {s["u"].rstrip("/") for d in existing for s in d.get("src", [])}


def entry(**kw):
    base = dict(region="asia", forum="origin", tier="national", level="apex", sector="", issues=["nationality"],
                situations=["residence"], stages=[5], outcome="unknown", follow="unknown", status="C", q="", q_id="",
                held="", harvest=True, tools=[], args=[], after=[], plain_id=ID_TEXT, branch="constitutional")
    base.update(kw)
    return base


LEX = "National Database of Legislation of Uzbekistan (lex.uz)"
out = [
    entry(id="c-uz-cc-2014-citizenship-art21", cc="UZ", court="Constitutional Court of Uzbekistan", date="2014-04-22",
          name="Interpretation of article 21(1)(2) of the Law on Citizenship (loss of citizenship)",
          cite="Constitutional Court of Uzbekistan, resolution of 22 April 2014",
          plain="Listing only; decision not read. The Constitutional Court interpreted a ground for losing citizenship "
                "in the Law on Citizenship then in force (replaced by the Law on Citizenship of 2020). Title translated "
                "by IMR; unverified.",
          src=[{"t": LEX, "u": "https://lex.uz/ru/docs/4622814"}]),
    entry(id="c-uz-cc-1998-citizenship-art4", cc="UZ", court="Constitutional Court of Uzbekistan", date="1998-09-29",
          name="Interpretation of article 4(1) of the Law on Citizenship (who is a citizen)",
          cite="Constitutional Court of Uzbekistan, resolution of 29 September 1998",
          plain="Listing only; decision not read. The Constitutional Court interpreted the article of the Law on "
                "Citizenship then in force that defines who is a citizen of Uzbekistan (the law was replaced in 2020). "
                "Title translated by IMR; unverified.",
          src=[{"t": LEX, "u": "https://lex.uz/ru/docs/4623682"}]),
    entry(id="c-kg-cc-2018-external-migration-art46", cc="KG", court="Constitutional Chamber of the Supreme Court of Kyrgyzstan",
          date="2018-05-30", issues=["exit", "mobility"], situations=["passport"], stages=[2], outcome="won",
          name="Exit ban during a pending civil claim (article 46(1)(8) of the Law on External Migration)",
          cite="Constitutional Chamber of the Supreme Court of the Kyrgyz Republic, decision of 30 May 2018",
          plain="The Law on External Migration let the authorities temporarily refuse a citizen permission to leave "
                "Kyrgyzstan while a civil claim against them was pending in court. On an individual complaint, the "
                "Constitutional Chamber held that this rule breaches the Constitution's guarantees of freedom of "
                "movement and the right to leave the country, and declared it unconstitutional with immediate, final "
                "effect. Read by IMR from the official text (operative part); summary unverified.",
          src=[{"t": "Central Database of Legal Information, Ministry of Justice of the Kyrgyz Republic (cbd.minjust.gov.kg)",
                "u": "https://cbd.minjust.gov.kg/9646/edition/932526/ru"}]),
]
kept = [e for e in out if e["id"] not in ids and e["src"][0]["u"] not in urls]
json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("new entries:", len(kept))
