"""Data profiles for the most important decisions that do not have a researched story yet.

oto, 22 Dec 2026: "can you add to up 2500 decisions?", then chose "Data-built profiles now, research
after"; later the same day: "Add another 5000 more decisions" (7,500) and "can you do for the rest", so
every decision without a story now gets a profile built from IMR's own coding, labelled as such, while the
researched stories (45_afterlife.py) keep growing in batches of about 30.

The order below decides which decisions came first; with TOTAL = every decision, all are profiled:
first every decision with a written summary (status S or P), then the unchecked candidates with the
highest data score (court level, whether the court's holding is known, outcome known, links in the
web, few decisions from that country, the earliest on its issue in its country), at most 25 candidates
from one country on one main issue in a first pass; any room left is then filled by data score alone.

Each profile says, in English and Indonesian:
- what the decision is, in one paragraph written from the coded fields;
- where it sits: how many decisions from the same country share its main issue (with a small chart
  by year), the one before and after it, how the migrant side fared in its group of the web, and
  where else in the world the same issue comes up;
- a data score (1 to 5) with the reasons, kept apart from IMR's researched star rating.

It is clearly labelled as built automatically from IMR's coding. It runs after 45_afterlife.py
(which writes web-data.json and the help box) and after 92/93 (descriptions): the page's meta,
og and twitter descriptions get a short lead saying the page now has a data profile.
"""
import csv
import html
import json
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import DATA, SITE  # noqa: E402

CD = SITE / "court-decisions"
DEC = {r["id"]: r for r in csv.DictReader(open(DATA / "court-decisions" / "decisions.csv", encoding="utf-8"))}
# oto, 22 Dec 2026, after 7,500: "can you do for the rest": every decision gets a story or a profile.
TOTAL = len(DEC)
AL_SRC = DATA / "court-decisions" / "afterlife.json"
STORIED = {a["id"] for a in json.loads(AL_SRC.read_text(encoding="utf-8"))["entries"]} if AL_SRC.is_file() else set()
e = lambda s: html.escape(str(s or ""), quote=True)


def bi(en, id_):
    return '<span class="al-en" lang="en" data-noi18n>%s</span><span class="al-id" lang="id" data-noi18n>%s</span>' % (en, id_)


COUNTRY = {c["iso2"]: (c["en"], c["id"]) for c in json.loads((__import__("pathlib").Path(__file__).parent / "countries.json").read_text(encoding="utf-8"))}
COUNTRY.update({"XA": ("the Inter-American system", "sistem Inter-Amerika"), "XM": ("the Inter-American system", "sistem Inter-Amerika"),
                "XF": ("the African system", "sistem Afrika"), "XI": ("a global body", "badan global"), "HK": ("Hong Kong", "Hong Kong"),
                "MO": ("Macao", "Makau"), "TW": ("Taiwan", "Taiwan"), "PS": ("Palestine", "Palestina"), "XK": ("Kosovo", "Kosovo")})
REGION = {"asia": ("Asia", "Asia"), "africa": ("Africa", "Afrika"), "latam": ("Latin America", "Amerika Latin"),
          "americas": ("the Americas (comparison)", "Amerika (pembanding)"), "europe": ("Europe (comparison)", "Eropa (pembanding)"), "gulf": ("the Gulf", "Teluk"),
          "mideast": ("the Middle East", "Timur Tengah"), "intl": ("global bodies", "badan global"), "pacific": ("the Pacific", "Pasifik")}

# Issue labels in plain words (the codebook's 56 labels; older synonyms share a label).
ISSUE = {
    "residence": ("residence and staying on", "izin tinggal dan menetap"), "criminal": ("a criminal charge", "tuduhan pidana"),
    "work permission": ("permission to work", "izin kerja"), "work": ("permission to work", "izin kerja"),
    "asylum": ("asylum and refugee status", "suaka dan status pengungsi"), "wages": ("unpaid or underpaid wages", "upah yang tidak dibayar atau kurang dibayar"),
    "detention": ("immigration detention", "penahanan keimigrasian"), "nationality": ("nationality and citizenship", "kewarganegaraan"),
    "expulsion": ("expulsion and deportation", "pengusiran dan deportasi"), "contract": ("the work contract", "kontrak kerja"),
    "injury": ("injury, illness or death at work", "cedera, sakit, atau kematian karena kerja"),
    "nonrefoulement": ("protection from being sent back to danger (non-refoulement)", "perlindungan dari pemulangan ke tempat berbahaya (non-refoulement)"),
    "trafficking": ("human trafficking", "perdagangan orang"), "recruitment": ("recruitment and placement agencies", "perekrutan dan agen penempatan"),
    "disability": ("disability benefits after work", "tunjangan cacat akibat kerja"), "status": ("legal status", "status hukum"),
    "dismissal": ("dismissal", "pemecatan"), "dismissed": ("dismissal", "pemecatan"), "abuse": ("abuse by the employer", "kekerasan oleh majikan"),
    "equality": ("equal treatment", "perlakuan yang setara"), "welfare": ("social support", "bantuan sosial"), "family": ("family life and reunion", "kehidupan dan penyatuan keluarga"),
    "forced": ("forced labour", "kerja paksa"), "force": ("forced labour", "kerja paksa"), "exit": ("rules on leaving the country", "aturan keberangkatan ke luar negeri"),
    "punish": ("punishment for breaking immigration or work rules", "hukuman karena melanggar aturan imigrasi atau kerja"),
    "fees": ("recruitment fees", "biaya perekrutan"), "mobility": ("changing employer", "pindah majikan"), "access": ("access to courts and remedies", "akses ke pengadilan dan pemulihan"),
    "children": ("children", "anak"), "discrimination": ("discrimination", "diskriminasi"), "statusdisc": ("discrimination", "diskriminasi"),
    "repatriation": ("repatriation", "pemulangan"), "coverage": ("who the law protects", "siapa yang dilindungi hukum"),
    "violence": ("violence", "kekerasan"), "health": ("health care", "layanan kesehatan"), "hours": ("working hours and rest", "jam kerja dan istirahat"),
    "housing": ("housing", "tempat tinggal"), "death": ("death of a worker", "kematian pekerja"), "union": ("joining a union", "bergabung dengan serikat"),
    "registration": ("registration of births or status", "pencatatan kelahiran atau status"), "expression": ("freedom of expression", "kebebasan berpendapat"),
    "extradition": ("extradition", "ekstradisi"), "pregnancy": ("pregnancy", "kehamilan"), "investigation": ("the duty to investigate", "kewajiban menyelidiki"),
    "investigate": ("the duty to investigate", "kewajiban menyelidiki"), "consular": ("consular help", "bantuan konsuler"), "employment": ("employment", "hubungan kerja"),
    "study": ("study", "studi"), "retaliation": ("retaliation against workers", "pembalasan terhadap pekerja"), "debt": ("debt bondage", "jeratan utang"),
    "noncitizen": ("rights of non-citizens", "hak orang bukan warga negara"), "climate": ("climate and displacement", "iklim dan pengungsian"),
    "vote": ("the right to vote", "hak memilih"), "criminalisation": ("criminalisation of migrants", "pemidanaan migran"), "political": ("political rights", "hak politik"),
}
LEVEL = {"apex": ("the highest court", "pengadilan tertinggi"), "appeal": ("an appeal court", "pengadilan banding"),
         "first": ("a first-instance court or tribunal", "pengadilan atau tribunal tingkat pertama"),
         "regional": ("a regional human rights body", "badan hak asasi manusia kawasan"), "international": ("a global body", "badan global"),
         "advisory": ("a body giving an advisory opinion", "badan yang memberi pendapat nasihat (advisory opinion)")}
BRANCH = {"criminal": ("a criminal case", "perkara pidana"),
          "private": ("a dispute between private parties (work, contract or injury)", "sengketa antarpihak swasta (kerja, kontrak, atau ganti rugi)"),
          "administrative": ("a challenge to a government decision", "gugatan atas keputusan pemerintah"),
          "constitutional": ("a constitutional or human rights case", "perkara konstitusi atau hak asasi manusia")}
STAGE = {"1": ("recruitment at home", "perekrutan di dalam negeri"), "2": ("leaving the country", "keberangkatan ke luar negeri"),
         "3": ("work abroad", "masa bekerja di luar negeri"), "4": ("changing or losing the job", "pindah atau kehilangan pekerjaan"),
         "5": ("return and after", "kepulangan dan sesudahnya")}
SECTOR = {"domestic work": "pekerjaan rumah tangga", "care work": "pekerjaan perawatan", "agriculture": "pertanian", "fishing": "perikanan",
          "seafaring": "pelayaran", "construction": "konstruksi", "manufacturing": "manufaktur", "mining": "pertambangan",
          "hospitality": "perhotelan dan restoran", "health": "kesehatan", "entertainment": "hiburan", "sex work (forced)": "pekerjaan seks (paksa)",
          "all sectors": "semua sektor", "fishing and shipping": "perikanan dan pelayaran"}
OUTCOME = {"won": ("The migrant side won in this court.", "Pihak migran menang di pengadilan ini."),
           "lost": ("The migrant side lost in this court.", "Pihak migran kalah di pengadilan ini."),
           "advisory": ("It is an advisory opinion, which affirmed rights rather than deciding a dispute.", "Ini adalah pendapat nasihat yang menegaskan hak, bukan putusan atas sebuah sengketa."),
           "unknown": ("IMR has not yet confirmed the outcome: someone still has to read the judgment.", "IMR belum memastikan hasilnya: putusan ini masih perlu dibaca.")}


def issues(d):
    out = []
    for x in (d["issues"] or "").split(";"):
        x = x.strip()
        if x and x not in out:
            out.append(x)
    return out


def iss(x, k):
    return ISSUE.get(x, (x, x))[k]


def joinl(xs, k):
    xs = list(dict.fromkeys(xs))
    if not xs:
        return ""
    if len(xs) == 1:
        return xs[0]
    return ", ".join(xs[:-1]) + (" and " if k == 0 else " dan ") + xs[-1]


def year(d):
    m = re.match(r"(\d{4})", d["date"] or "")
    return int(m.group(1)) if m else None


def cname(d, k):
    return COUNTRY.get(d["country"], (d["country"], d["country"]))[k]


# ---- the web: links per decision (web-data.json is written by 45_afterlife.py) ----
degree = Counter()
wd = CD / "web-data.json"
if wd.is_file():
    W = json.loads(wd.read_text(encoding="utf-8"))
    ids = [n[0] for n in W["n"]]
    for a, b, _ in W["e"]:
        degree[ids[a]] += 1
        degree[ids[b]] += 1

# ---- groups ----
main = {i: (issues(d) or ["other"])[0] for i, d in DEC.items()}
per_country = Counter(d["country"] for d in DEC.values())
by_cc_issue = defaultdict(list)          # (country, main issue) -> ids by date
for i, d in DEC.items():
    by_cc_issue[(d["country"], main[i])].append(i)
for v in by_cc_issue.values():
    v.sort(key=lambda i: (DEC[i]["date"] or "", i))
by_region_issue = defaultdict(list)       # (region, main issue) -> ids: the groups of the web
for i, d in DEC.items():
    by_region_issue[(d["region"] or "intl", main[i])].append(i)
issue_regions = defaultdict(Counter)      # issue -> region -> decisions that have it at all
for i, d in DEC.items():
    for x in issues(d):
        issue_regions[x][d["region"] or "intl"] += 1
court_count = Counter(d["court"] for d in DEC.values())


def score(i):
    """Data score and its reasons (English, Indonesian)."""
    d, pts, why = DEC[i], 0, []
    lv = d["level"]
    if lv in ("apex", "regional", "international", "advisory"):
        pts += 3
        why.append(("Decided by %s." % LEVEL[lv][0], "Diputus oleh %s." % LEVEL[lv][1]))
    elif lv == "appeal":
        pts += 2
        why.append(("Decided on appeal.", "Diputus di tingkat banding."))
    else:
        pts += 1
    if d["status"] == "P":
        pts += 2
        why.append(("IMR's summary has been checked against the judgment.", "Ringkasan IMR sudah diperiksa terhadap teks putusan."))
    elif d["status"] == "S":
        pts += 2
        why.append(("IMR has a written summary of it.", "IMR sudah memiliki ringkasan tertulisnya."))
    elif d["holding"].strip():
        pts += 1
        why.append(("The court's own summary of what it held is known.", "Ringkasan resmi pengadilan tentang putusannya sudah diketahui."))
    if d["outcome"] in ("won", "lost", "advisory"):
        pts += 1
    if degree[i] >= 4:
        pts += 1
        why.append(("It is linked to %d other decisions in the web." % degree[i], "Putusan ini terhubung dengan %d putusan lain dalam jaring putusan." % degree[i]))
    if per_country[d["country"]] < 40 and d["tier"] == "national":
        pts += 1
        why.append(("One of only %d decisions IMR has from %s." % (per_country[d["country"]], cname(d, 0)),
                    "Satu dari hanya %d putusan dari %s dalam koleksi IMR." % (per_country[d["country"]], cname(d, 1))))
    grp = by_cc_issue[(d["country"], main[i])]
    if len(grp) >= 3 and grp[0] == i and main[i] != "other":
        pts += 1
        why.append(("The earliest decision IMR has from %s on %s." % (cname(d, 0), iss(main[i], 0)),
                    "Putusan paling awal dari %s tentang %s dalam koleksi IMR." % (cname(d, 1), iss(main[i], 1))))
    return pts, why


SC = {i: score(i) for i in DEC}
pool = [i for i in DEC if i not in STORIED and (CD / "d" / i / "index.html").is_file()]
pool.sort(key=lambda i: (DEC[i]["status"] == "C", -SC[i][0], -degree[i], -(year(DEC[i]) or 0), i))
# At most PER_GROUP from one country on one main issue, so the profiles spread over countries and
# questions instead of filling up with one busy court's routine rulings.
PER_GROUP = 25
CHOSEN, taken = [], Counter()
for i in pool:
    g = (DEC[i]["country"], main[i])
    if DEC[i]["status"] == "C" and taken[g] >= PER_GROUP:
        continue
    taken[g] += 1
    CHOSEN.append(i)
    if len(CHOSEN) >= TOTAL - len(STORIED):
        break
# When the cap leaves room (oto, 22 Dec 2026: "Add another 5000 more decisions", so 7,500 in all),
# fill the rest by data score without the cap.
if len(CHOSEN) < TOTAL - len(STORIED):
    have = set(CHOSEN)
    CHOSEN += [i for i in pool if i not in have][:TOTAL - len(STORIED) - len(CHOSEN)]


def stars(pts):
    return max(1, min(5, round(pts / 2)))


def chart(d, grp):
    """Bars: decisions from this country on this main issue, by year; this decision's year in orange."""
    ys = [year(DEC[j]) for j in grp if year(DEC[j])]
    if len(ys) < 2:
        return ""
    y0, y1 = min(ys), max(ys)
    if y1 - y0 < 4:
        y0, y1 = y0 - 2, y1 + 2
    c = Counter(ys)
    mx = max(c.values())
    W, H, L, B = 560, 96, 8, 20
    bw = (W - 2 * L) / (y1 - y0 + 1)
    me = year(d)
    bars = []
    for y in range(y0, y1 + 1):
        if not c[y]:
            continue
        h = max(2.0, (H - B - 8) * c[y] / mx)
        bars.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1.5" fill="%s"/>' % (
            L + (y - y0) * bw + bw * 0.1, H - B - h, max(1.0, bw * 0.8), h, "#B8612A" if y == me else "#1E6B4A"))
    ticks = '<text x="%d" y="%d" font-size="11" fill="#5C5248">%d</text><text x="%d" y="%d" font-size="11" fill="#5C5248" text-anchor="end">%d</text>' % (
        L, H - 4, y0, W - L, H - 4, y1)
    lab_en = "Decisions from %s on %s in IMR's collection, by year. The orange bar is the year of this decision." % (cname(d, 0), iss(main[d["id"]], 0))
    lab_id = "Putusan dari %s tentang %s dalam koleksi IMR, per tahun. Batang oranye adalah tahun putusan ini." % (cname(d, 1), iss(main[d["id"]], 1))
    return ('<figure class="pf-fig"><svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s" style="max-width:560px;font-family:Figtree,system-ui,sans-serif">'
            '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#C8BCB1"/>%s%s</svg><figcaption class="al-note">%s</figcaption></figure>') % (
        W, H, e(lab_en), L, H - B, W - L, H - B, "".join(bars), ticks, bi(e(lab_en), e(lab_id)))


def link(j):
    d = DEC[j]
    return '<a href="/court-decisions/d/%s/">%s</a> (%s)' % (e(j), e(d["name"][:110] + ("…" if len(d["name"]) > 110 else "")), e((d["date"] or "")[:4]))


def profile(i):
    d = DEC[i]
    y = year(d)
    xs = issues(d)
    m = main[i]
    lv = LEVEL.get(d["level"], (d["level"], d["level"]))
    br = BRANCH.get(d["branch"])
    # 1. What it is
    en = ["In %s, %s, %s for %s, decided" % (y or "a year still to confirm", e(d["court"]), lv[0], e(cname(d, 0)))]
    id_ = ["Pada %s, %s, %s untuk %s, memutus" % (y or "tahun yang masih perlu dipastikan", e(d["court"]), lv[1], e(cname(d, 1)))]
    en[0] += " %s" % (br[0] if br else "a case")
    id_[0] += " %s" % (br[1] if br else "sebuah perkara")
    if xs:
        en[0] += " about %s." % e(joinl([iss(x, 0) for x in xs[:4]], 0))
        id_[0] += " tentang %s." % e(joinl([iss(x, 1) for x in xs[:4]], 1))
    else:
        en[0] += "."
        id_[0] += "."
    st = [s for s in (d["stages"] or "").split(";") if s in STAGE]
    if st:
        en.append("The events in dispute happened during %s." % joinl([STAGE[s][0] for s in st], 0))
        id_.append("Peristiwa yang disengketakan terjadi pada tahap %s." % joinl([STAGE[s][1] for s in st], 1))
    sec = (d["sector"] or "").strip()
    if sec and sec not in ("not specified", "work, sector not specified"):
        secs = [s.strip() for s in sec.split(",") if s.strip()]
        en.append("The work involved: %s." % e(", ".join(secs)))
        if all(s in SECTOR for s in secs):
            id_.append("Jenis pekerjaan: %s." % e(", ".join(SECTOR[s] for s in secs)))
    o = OUTCOME.get(d["outcome"] or "unknown", OUTCOME["unknown"])
    en.append(o[0])
    id_.append(o[1])
    if d["holding"].strip() and d["status"] == "C":
        en.append("The court's own summary of its holding is quoted above; IMR has not yet checked it against the full judgment.")
        id_.append("Ringkasan resmi pengadilan tentang putusannya tercantum di atas; IMR belum memeriksanya terhadap teks putusan lengkap.")

    # 2. Where it sits
    sit_en, sit_id = [], []
    grp = by_cc_issue[(d["country"], m)]
    if m != "other" and len(grp) > 1:
        k = grp.index(i)
        sit_en.append("IMR has %d decisions from %s whose main issue is %s; this is number %d in time." % (len(grp), e(cname(d, 0)), e(iss(m, 0)), k + 1))
        sit_id.append("IMR memiliki %d putusan dari %s dengan isu utama %s; menurut urutan waktu, putusan ini adalah yang ke-%d." % (len(grp), e(cname(d, 1)), e(iss(m, 1)), k + 1))
        nb = []
        if k > 0:
            nb.append((bi("Before it", "Sebelumnya"), grp[k - 1]))
        if k + 1 < len(grp):
            nb.append((bi("After it", "Sesudahnya"), grp[k + 1]))
    else:
        nb = []
    rg = by_region_issue[(d["region"] or "intl", m)]
    won = sum(1 for j in rg if DEC[j]["outcome"] == "won")
    lost = sum(1 for j in rg if DEC[j]["outcome"] == "lost")
    reg = REGION.get(d["region"] or "intl", (d["region"], d["region"]))
    if m != "other" and won + lost >= 3:
        sit_en.append("In its group of the web (%s, main issue %s: %d decisions), IMR has confirmed the outcome of %d. The migrant side won %d of them and lost %d." % (
            reg[0], e(iss(m, 0)), len(rg), won + lost, won, lost))
        sit_id.append("Dalam kelompoknya di jaring putusan (%s, isu utama %s: %d putusan), IMR sudah memastikan hasil %d putusan. Pihak migran menang dalam %d dan kalah dalam %d." % (
            reg[1], e(iss(m, 1)), len(rg), won + lost, won, lost))
    elif m != "other":
        sit_en.append("Its group in the web (%s, main issue %s) has %d decisions. Too few outcomes are confirmed yet to say how the migrant side usually fares." % (reg[0], e(iss(m, 0)), len(rg)))
        sit_id.append("Kelompoknya di jaring putusan (%s, isu utama %s) berisi %d putusan. Hasil yang sudah dipastikan masih terlalu sedikit untuk mengatakan bagaimana biasanya nasib pihak migran." % (reg[1], e(iss(m, 1)), len(rg)))
    if m != "other":
        other = [(r, n) for r, n in issue_regions[m].most_common() if r != (d["region"] or "intl")]
        if other:
            sit_en.append("The same issue also comes up in %s." % joinl(["%s (%d)" % (REGION.get(r, (r, r))[0], n) for r, n in other[:5]], 0))
            sit_id.append("Isu yang sama juga muncul di %s." % joinl(["%s (%d)" % (REGION.get(r, (r, r))[1], n) for r, n in other[:5]], 1))
        else:
            sit_en.append("No decision from another region in the collection shares this issue yet.")
            sit_id.append("Belum ada putusan dari kawasan lain dalam koleksi yang memiliki isu ini.")
    if court_count[d["court"]] > 1:
        sit_en.append("IMR has %d decisions from this court in all." % court_count[d["court"]])
        sit_id.append("Secara keseluruhan, IMR memiliki %d putusan dari pengadilan ini." % court_count[d["court"]])

    pts, why = SC[i]
    s = stars(pts)
    rows = ['<section class="al pf" id="profile" aria-labelledby="pf-h">',
            '<h2 id="pf-h">%s</h2>' % bi("Profile from IMR's data", "Profil dari data IMR"),
            '<p class="pf-label">%s</p>' % bi(
                "Built automatically from how IMR coded this decision and the rest of the collection. Nobody has written it up by hand yet, so read it as a starting point. A researched story will replace it.",
                "Profil ini disusun otomatis dari pengodean (coding) IMR atas putusan ini dan atas seluruh koleksi. Belum ada orang yang menuliskannya secara langsung, jadi bacalah sebagai titik awal. Nanti, kisah hasil penelitian akan menggantikannya."),
            "<h3>%s</h3>" % bi("What it is", "Tentang putusan ini"),
            "<p>%s</p>" % bi(" ".join(en), " ".join(id_)),
            "<h3>%s</h3>" % bi("Where it sits", "Posisinya"),
            "<p>%s</p>" % bi(" ".join(sit_en), " ".join(sit_id)) if sit_en else "",
            chart(d, grp) if m != "other" else ""]
    if nb:
        rows.append('<ul class="al-kin">%s</ul>' % "".join("<li>%s: %s</li>" % (lab, link(j)) for lab, j in nb))
    rows.append('<p><a href="/court-decisions/web/#%s">%s</a></p>' % (e(i), bi("See its group in the web of decisions", "Lihat kelompoknya dalam jaring putusan")))
    rows.append("<h3>%s</h3>" % bi("Data score", "Skor data"))
    rows.append('<p><span class="pf-dots" aria-label="%d of 5">%s</span> %s</p>' % (s, "●" * s + "○" * (5 - s), bi(
        "%d of 5, counted from the data, not IMR's researched rating." % s, "%d dari 5, dihitung dari data, bukan penilaian IMR hasil penelitian." % s)))
    if why:
        rows.append('<ul>%s</ul>' % "".join("<li>%s</li>" % bi(e(a), e(b)) for a, b in why))
    rows.append('<p class="al-note">%s</p>' % bi(
        "How it is counted: court level (up to 3 points), a written or checked summary (2) or the court's own summary (1), a known outcome (1), four or more links in the web (1), few decisions from the country (1), the earliest on its issue in its country (1); halved and rounded. You can give your own rating below.",
        "Cara menghitungnya: tingkat pengadilan (sampai 3 poin), ringkasan tertulis atau yang sudah diperiksa (2) atau ringkasan resmi pengadilan (1), hasil yang sudah diketahui (1), empat tautan atau lebih dalam jaring putusan (1), sedikit putusan dari negara itu (1), putusan paling awal tentang isunya di negara itu (1); jumlahnya dibagi dua lalu dibulatkan. Anda dapat memberi penilaian sendiri di bawah."))
    rows.append("</section>")
    lead = "Data profile: %s %s " % (
        {"won": "the migrant side won.", "lost": "the migrant side lost.", "advisory": "advisory opinion."}.get(d["outcome"], "outcome still to confirm."),
        ("One of %d decisions from %s on %s in IMR's collection." % (len(grp), cname(d, 0), iss(m, 0))) if m != "other" and len(grp) > 1 else "")
    return "".join(rows), lead.strip() + " "


PF_CSS = """<style id="imr-pf">.pf-label{border-left:4px solid #B8612A;background:#FFF8F0;padding:8px 12px;font-size:.92rem;margin:8px 0 14px}
.pf-fig{margin:12px 0}.pf-dots{color:#B8612A;font-size:1.1rem;letter-spacing:2px}</style>"""
n = 0
for i in CHOSEN:
    page = CD / "d" / i / "index.html"
    h = page.read_text(encoding="utf-8")
    if 'id="profile"' in h:
        continue
    sec, lead = profile(i)
    for anchor in ['<section class="al" id="story"', "<h2>Sources</h2>", '<p><a href="/court-decisions/#d/']:
        if anchor in h:
            h = h.replace(anchor, sec + anchor, 1)
            break
    else:
        h = h.replace("</main>", sec + "</main>", 1)
    if 'id="imr-al"' not in h:  # language CSS from 45_afterlife.py
        h = h.replace("</head>", '<style>html[lang="id"] .al-en{display:none}html:not([lang="id"]) .al-id{display:none}</style></head>', 1)
    h = h.replace("</head>", PF_CSS + "</head>", 1)
    le = html.escape(lead, quote=True)

    def fix(mm):
        body = mm.group(2)
        if body.startswith(le):
            return mm.group(0)
        return mm.group(1) + le + body[:150].rstrip() + ("…" if len(body) > 150 else "") + mm.group(3)

    h = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")([^"]*)(")', fix, h)
    page.write_text(h, encoding="utf-8")
    n += 1
regions = Counter(DEC[i]["region"] for i in CHOSEN)
print("  decision profiles: %d pages (+%d stories = %d); S/P %d, candidates %d; by region %s" % (
    n, len(STORIED), n + len(STORIED), sum(1 for i in CHOSEN if DEC[i]["status"] != "C"), sum(1 for i in CHOSEN if DEC[i]["status"] == "C"), dict(regions)))
