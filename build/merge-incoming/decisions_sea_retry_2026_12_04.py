"""Turn the Southeast Asia retry (4 December 2026) into Court Decisions entries (status C, unchecked).

Usage: python3 build/merge-incoming/decisions_sea_retry_2026_12_04.py SITE OUT.json [SCREEN.csv]
Reads   data/southeast-asia/incoming/court-decisions-my-2026-12-02.csv  (530 e-Judgment candidates, screened here)
        data/southeast-asia/incoming/court-decisions-sg-2026-12-04.csv  (5 Singapore judgments, Oct-Dec 2026)
        data/countries-of-origin/incoming/court-decisions-id-ph-2026-12-04.csv (7 Indonesian Constitutional
        Court decisions, 1 Philippine Supreme Court decision)
Writes  OUT.json for patch_site_decisions.py, and optionally SCREEN.csv with the keep/drop decision for every
        Malaysian row. Listing only: no judgment has been read; the summary is the court's own published
        summary (Malaysia) or a short description from the search page. Rows already on the site are skipped.

Malaysian screen (machine, from the e-Judgment summary and party names):
  keep  - summary names immigration, trafficking or smuggling, foreign workers, refugees, citizenship of
          children born in Malaysia, passport offences, or the Director General of Immigration is a party
          (staff discipline cases of immigration officers excluded);
  drop  - drug-trafficking cases where the only link is a foreign accused's passport, and cases where the
          search term matched only a passport number or a word in the party names.
Charges against the same accused decided on the same day in the same court are merged into one entry.
"""
import csv, json, re, sys
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
ID_TEXT = "Ringkasan bahasa Indonesia sedang disiapkan. Perkara ini baru ditemukan dan belum dibaca."
src = (SITE / "court-decisions/cd-data.js").read_text(encoding="utf-8")
existing = json.loads(src.split("window.CD=", 1)[1].rstrip().rstrip(";"))["decisions"]


def norm(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


seen_cite, seen_url, ids = set(), set(), {d["id"] for d in existing}
for d in existing:
    seen_cite |= {norm(d["cc"] + p) for p in d.get("cite", "").split(";") if len(norm(p)) > 4}
    seen_url |= {s["u"].rstrip("/") for s in d.get("src", [])}


def entry(**kw):
    base = dict(region="asia", forum="destination", tier="national", level="first", sector="", issues=[], situations=[],
                stages=[3], outcome="unknown", follow="unknown", status="C", q="", q_id="", held="", harvest=True,
                tools=[], args=[], after=[], plain_id=ID_TEXT, branch="criminal")
    base.update(kw)
    return base


# ---------------------------------------------------------------- Malaysia
P = OrderedDict([
    ("trafficking", r"pemerdagangan orang|trafficking in persons|anti-trafficking|atipsom|antipemerdagangan|anti pemerdagangan"
                    r"|human trafficking|forced labour|buruh paksa"),
    ("smuggling", r"penyeludupan migran|antipenyeludupan|smuggling of migrants|migrant smuggling|smuggled migrant|migran yang diseludup"),
    ("protection", r"protection order|perintah perlindungan"),
    ("refugee", r"unhcr|refugee|pelarian|rohingya|asylum|suaka"),
    ("stateless", r"stateless|tanpa kerakyatan|kewarganegaraan|citizenship|kerakyatan|perkara 14|article 14"),
    ("detention", r"habeas corpus|depot imigresen|immigration depot|detention under|tahanan imigresen"),
    ("expulsion", r"deport|pengusiran|banish|buang negeri|removal order"),
    ("immigration", r"akta imigresen|immigration act|imigresen 1959|immigration regulations|peraturan-peraturan imigresen"
                    r"|pendatang asing|pendatang tanpa izin|\bpati\b|illegal immigrant|imigran haram|overstay|tinggal lebih masa"
                    r"|pas lawatan|visit pass|kesalahan imigresen|dokumen perjalanan sah|55b"),
    ("worker", r"pekerja asing|foreign workers?|foreign employee|migrant workers?|pekerja migran|work permit|permit kerja|pas kerja"
               r"|employment pass|pembantu rumah|domestic (worker|helper|servant|maid)"),
    ("passport", r"passports? act|akta pasport|travel document|forged passport|pasport palsu|pasport orang lain|passport orang lain"),
])
DRUG = re.compile(r"dangerous drugs|dadah berbahaya|39b|methamphetamine|cannabis|heroin|syabu|ganja", re.I)
IMM_PARTY = re.compile(r"ketua pengarah (jabatan )?imigresen|jabatan imigresen|director general of immigration|pengarah imigresen", re.I)
STAFF = re.compile(r"tatatertib|disciplinary|pegawai imigresen|immigration officer|buang kerja|probation|perkhidmatan awam"
                   r"|public service|corruption|rasuah|kastam|customs|penjawat awam", re.I)
ROLE = re.compile(r"\b(PERAYU|PLAINTIF|PEMOHON|PENDAKWA ?RAYA|PENDAKWARAYA|TERTUDUH|RESPONDEN|DEFENDAN|PEMPETISYEN|PEMIUTANG PENGHAKIMAN"
                  r"|PENGHUTANG PENGHAKIMAN|OKT)\b")
IDNO = re.compile(r"[\(\[][^\)\]]*(passport|pasport|nric|k/p|kp|i/c|no\.|b/c|w/|warganegara|citizen|company|syarikat|co\.)[^\)\]]*[\)\]]", re.I)
LEVEL = {"Mahkamah Persekutuan": ("apex", "Federal Court of Malaysia"), "Mahkamah Rayuan": ("appeal", "Court of Appeal of Malaysia"),
         "Mahkamah Tinggi": ("first", "High Court of Malaya / Sabah and Sarawak"), "Mahkamah Sesyen": ("first", "Sessions Court, Malaysia"),
         "Mahkamah Majistret": ("first", "Magistrates' Court, Malaysia")}


# Read by hand after the machine screen: the migration word is incidental (a helper named as a witness, a
# road-accident claim for a home nurse, a flat rented to house workers, a homicide between two workers, a bribe).
HAND_DROP = {"c-my-da-12b-35-08-2019", "c-my-ba-45b-7-03-2019", "c-my-ma-12bncvc-18-08-2023", "c-my-w-05-h-566-12-2024",
             "c-my-ba-61r-14-04-2021"}
NAME_FIX = {"c-my-wa-34-11-11-2021": "VAX (a child, through the father) v Ketua Pendaftar Kelahiran dan Kematian Malaysia and others"}
PROSECUTOR = re.compile(r"^(puan|tuan|encik|en\.?|cik|dpp|tpr|timbalan pendakwa raya|tuan hakim)\b", re.I)


def tidy(text):
    text = re.sub(r"\b\d+\s*[\.\]]\s*\)?\s*", " ", text)          # list numbers "1. )", "2]"
    text = re.sub(r"\((telah mengaku salah|umur[^)]*)\)?|;?\s*umur\s*:?\s*\d+\s*tahun\)?", " ", text, flags=re.I)
    text = re.sub(r"\s*/\s*[A-Z ]+\s*/\s*(LELAKI|PEREMPUAN)\s*/.*$", "", text)
    text = re.sub(r"…\s*\w+|\.\.\.\s*\w+", " ", text)
    text = re.sub(r"\s+", " ", text).strip(" .,;:-–)(")
    return text


def sanitize(name):
    """Remove identity details left in party names (ages, sex, ID or passport numbers, notes)."""
    name = re.sub(r"\([^)]*$", "", name)                                   # unclosed bracket to the end
    name = re.sub(r"\((lelaki|perempuan|l|p|\d+ ?(tahun|thn)|india|nigeria|pakistan|akuan lisan|rayuan[^)]*|paparan[^)]*)\)", "", name, flags=re.I)
    name = re.sub(r"\s*/.*?(?=\s+v\s+|$)", "", name)                      # "/ P/ IND/ 23 THN/ U7864250"
    name = re.sub(r"\b[A-Z]{0,3}\d{5,}\b", "", name)                         # stray ID numbers
    name = re.sub(r",?\s*\(?\b(lelaki|perempuan)\b\)?,?", "", name, flags=re.I)
    name = re.sub(r"\s+v\s+\d*\s*$", "", name)
    return re.sub(r"\s+", " ", name).strip(" ,;:-–")


def party_name(raw):
    raw = re.sub(r"\b(PERAYU|PENDAKWARAYA|PEMOHON|RESPONDEN|TERTUDUH)\s+PENDAKWA ?RAYA\b", r"\1 Public Prosecutor", raw)
    return sanitize(_party_name(raw))


def _party_name(raw):
    s = re.sub(r"\[[^\]]*\]|\((akuan lisan|telah mengaku salah)\)", "", IDNO.sub("", raw), flags=re.I)
    s = re.sub(r"\s*\.\.\.\s*\w+", "", s)
    pairs, cur = [], None
    for tok in ROLE.split(s):
        tok = tok.strip(" .,:;-–")
        if ROLE.fullmatch(tok or "x"):
            cur = tok
        elif tok and cur:
            pairs.append((cur, tok)); cur = None
        elif cur and not tok:
            continue
    names = []
    for role, text in pairs:
        if role in ("TERTUDUH", "OKT", "RESPONDEN", "PERAYU", "PEMOHON", "PLAINTIF", "DEFENDAN") and re.search(r"\b2\s*[\.\]]", text):
            first = re.split(r"\b2\s*[\.\]]", text)[0]
            text = first + " and others"
        text = tidy(re.sub(r"\[[^\]]*\]", "", text))
        if re.fullmatch(r"(pendakwa raya|public prosecutor|pp)", text, re.I) or not text or \
                (role.replace(" ", "") == "PENDAKWARAYA" and PROSECUTOR.match(text)):
            text = "Public Prosecutor"
        if text not in names:
            names.append(text[:90])
    if not names:
        return raw[:120]
    if "Public Prosecutor" in names and names[0] != "Public Prosecutor" and len(names) == 2:
        return f"{names[0]} v Public Prosecutor"
    return " v ".join(names[:2]) if len(names) > 1 else names[0]


def my_codes(hit, s, name_low):
    issues, sit, stages, branch, sector = [], [], [3], "criminal", ""
    if "trafficking" in hit or "smuggling" in hit or "protection" in hit:
        issues += ["trafficking", "criminal"]; sit += ["forced"]; stages = [1]
    if "stateless" in hit:
        issues += ["nationality"]; sit += ["residence"]; stages = [5]; branch = "constitutional"
    if "refugee" in hit:
        issues += ["asylum"]; sector = "asylum seekers and refugees"; sit += ["arrest"]
    if "detention" in hit:
        issues += ["detention"]; sit += ["arrest"]; branch = "administrative"
    if "expulsion" in hit:
        issues += ["expulsion"]; sit += ["residence"]
    if "immigration" in hit or "immigration-party" in hit:
        issues += ["residence"]; sit += ["arrest"]
    if "worker" in hit:
        if re.search(r"gaji|salary|wages|upah|overtime|lebih masa|ketua pengarah tenaga kerja|director general of (labour|manpower)|mahkamah buruh|labour court", s):
            issues += ["wages"]; sit += ["wages"]; branch = "private"; stages = [4]
        elif re.search(r"workmen|pampasan|injur|kecederaan", s):
            issues += ["injury"]; sit += ["injury"]; branch = "private"; stages = [4]
        elif re.search(r"recruitment|pengambilan|agensi pekerjaan|employment agenc", s):
            issues += ["recruitment"]; sit += ["fees"]; branch = "private"; stages = [1]
        else:
            issues += ["work permission"]; sit += ["employer"]
        if re.search(r"pembantu rumah|domestic", s):
            sector = "domestic work"
    if "passport" in hit:
        issues += ["criminal", "residence"]; sit += ["passport"]
    if re.search(r"semakan kehakiman|judicial review|certiorari|habeas corpus|order 53|aturan 53", s) and branch == "criminal":
        branch = "administrative"
    if "immigration-party" in hit and branch == "criminal" and "pendakwa" not in name_low:
        branch = "administrative"
    if branch != "criminal" and "criminal" in issues and not ({"trafficking", "smuggling", "passport"} & set(hit)):
        issues.remove("criminal")
    dedup = lambda xs: list(OrderedDict.fromkeys(xs))
    return dict(issues=dedup(issues) or ["residence"], situations=dedup(sit) or ["residence"], stages=stages, branch=branch, sector=sector)


groups, screen = OrderedDict(), []
for x in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-my-2026-12-02.csv", encoding="utf-8")):
    summ = x["note"].split("Summary:", 1)[-1].strip() if "Summary:" in x["note"] else ""
    s = (summ + " " + x["category"]).lower()
    nm = x["case_name_local"].lower()
    hit = [k for k, p in P.items() if re.search(p, s)]
    if IMM_PARTY.search(nm) and not STAFF.search(s + " " + nm):
        hit.append("immigration-party")
    if re.search(r"citizen|warganegara", s) and re.search(r"indonesia|philippin|filipin|bangladesh|myanmar|foreign|asing|mother|ibu", s) \
            and re.search(r"birth|lahir|child|anak", s) and "stateless" not in hit:
        hit.append("stateless")
    if STAFF.search(s) and not set(hit) - {"immigration-party", "passport"}:
        hit = []
    if DRUG.search(s) and not set(hit) - {"passport"}:
        dec = "drop: drug case"
    elif hit:
        dec = "keep"
    else:
        dec = "drop: no migration subject in summary"
    screen.append({"case_no": x["case_no"], "date": x["date"] if x["date"] <= "2026-12-04" else "", "court": x["court_local"], "decision": dec,
                   "topics": ";".join(hit), "official_link": x["official_link"]})
    if dec != "keep":
        continue
    name = party_name(x["case_name_local"])
    key = (norm(name), x["date"], x["court_local"])
    g = groups.setdefault(key, {"rows": [], "hit": [], "summ": summ, "name": name, "s": s, "nm": nm})
    g["rows"].append(x); g["hit"] += [h for h in hit if h not in g["hit"]]

out, skipped = [], []
for g in groups.values():
    x = g["rows"][0]
    lvl, court = LEVEL.get(x["court_local"], ("first", x["court_local"] + ", Malaysia"))
    if x["court_local"] == "Mahkamah Tinggi" and re.search(r"\bPERAYU\b|rayuan|appeal", x["case_name_local"] + " " + g["summ"], re.I):
        lvl = "appeal"
    cites = list(OrderedDict.fromkeys(r["case_no"].strip() for r in g["rows"]))
    summ = re.sub(r"\s+", " ", g["summ"]).strip() or "no summary published"
    if len(summ) > 600:
        summ = summ[:597].rsplit(" ", 1)[0] + "..."
    more = f" Merged {len(cites)} case numbers decided together." if len(cites) > 1 else ""
    date = x["date"] if x["date"] <= "2026-12-04" else ""
    e = entry(id=f"c-my-{slug(cites[0])}"[:80], name=g["name"], court=court, cc="MY", level=lvl, date=date,
              cite="; ".join(cites[:6]),
              plain=f"Listing only; judgment not read. Summary published on the e-Judgment portal: {summ}{more}",
              src=[{"t": "Judiciary of Malaysia, e-Judgment portal (grounds of judgment)", "u": x["official_link"]}],
              **my_codes(g["hit"], g["s"], g["nm"]))
    e["name"] = NAME_FIX.get(e["id"], e["name"])
    if e["id"] in HAND_DROP:
        continue
    out.append(e)

# ---------------------------------------------------------------- Singapore
SG = {"[2026] SGHC 209": dict(level="appeal", issues=["criminal"], situations=["arrest"], sector="domestic work", stages=[3]),
      "[2026] SGECT 18": dict(level="first", branch="private", issues=["wages", "dismissal"], situations=["wages", "dismissed"], stages=[4]),
      "[2026] SGECT 17": dict(level="first", branch="private", issues=["wages"], situations=["wages"], stages=[4]),
      "[2026] SGDC 357": dict(level="first", issues=["criminal", "work permission"], situations=["arrest"], sector="construction", stages=[3]),
      "[2026] SGCA 42": dict(level="apex", branch="private", issues=["family", "residence"], situations=["residence"], stages=[5])}
COURT_SG = {"High Court": "High Court of Singapore", "Employment Claims Tribunal": "Employment Claims Tribunals, Singapore",
            "District Court": "District Court of Singapore", "Court of Appeal": "Court of Appeal of Singapore"}
for r in csv.DictReader(open(ROOT / "data/southeast-asia/incoming/court-decisions-sg-2026-12-04.csv", encoding="utf-8")):
    e = entry(id=f"c-sg-{slug(r['case_no'])}", name=r["case_name_local"], court=COURT_SG[r["court_local"]], cc="SG",
              date=r["date"], cite=r["case_no"], plain=f"Listing only; judgment not read. {r['note']}",
              src=[{"t": "Singapore Courts, judgments (elitigation.sg)", "u": r["official_link"]}], **SG[r["case_no"]])
    out.append(e)

# ---------------------------------------------------------------- Indonesia (Constitutional Court) and the Philippines
for r in csv.DictReader(open(ROOT / "data/countries-of-origin/incoming/court-decisions-id-ph-2026-12-04.csv", encoding="utf-8")):
    if r["country"] == "PH":
        e = entry(id=f"c-ph-{slug(r['case_no'])}", name=r["case_name_local"], court="Supreme Court of the Philippines", cc="PH",
                  level="apex", date=r["date"], cite=r["case_no"], branch="administrative", issues=["nationality"],
                  situations=["residence"], stages=[5], plain=f"Listing only; decision not read. {r['note']}",
                  src=[{"t": "Supreme Court E-Library (elibrary.judiciary.gov.ph)", "u": r["official_link"]}])
    else:
        low = r["note"].lower() + r["search_term"]
        if "kewarganegaraan" in r["search_term"]:
            codes = dict(issues=["nationality"], situations=["residence"], stages=[5])
        elif "voter" in low:
            codes = dict(issues=["equality"], situations=["discrimination"], stages=[3])
        elif "tenaga kerja asing" in low:
            codes = dict(issues=["work permission", "dismissal", "wages"], situations=["employer"], stages=[3], forum="destination")
        else:
            codes = dict(issues=["recruitment"], situations=["fees"], stages=[1])
        e = entry(id=f"c-id-mk-{slug(r['case_no'])}", name=f"Putusan Nomor {r['case_no']}: {r['case_name_local']}",
                  court="Constitutional Court of Indonesia", cc="ID", level="apex", date=r["date"], cite=f"Putusan Nomor {r['case_no']}",
                  branch="constitutional", forum=codes.pop("forum", "origin"),
                  plain=f"Listing only; decision not read. {r['note']}",
                  src=[{"t": "Constitutional Court of Indonesia, decisions (mkri.id)", "u": r["official_link"]}], **codes)
    out.append(e)

kept = []
for e in out:
    u = e["src"][0]["u"].rstrip("/")
    keys = [norm(e["cc"] + c) for c in e["cite"].split(";") if len(norm(c)) > 4]
    if any(k in seen_cite for k in keys) or e["id"] in ids or u in seen_url:
        skipped.append(e["id"]); continue
    seen_cite.update(keys); ids.add(e["id"]); seen_url.add(u)
    kept.append(e)

json.dump({"new": kept, "links": {}, "cites": {}}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
if len(sys.argv) > 3:
    with open(sys.argv[3], "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(screen[0])); w.writeheader(); w.writerows(screen)
print("new entries:", len(kept), Counter(e["cc"] for e in kept), "skipped:", len(skipped), skipped[:10])
print("MY screen:", Counter(r["decision"] for r in screen))
