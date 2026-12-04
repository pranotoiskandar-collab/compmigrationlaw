"""Cohen's kappa for the data papers' second coding (see make_paper_sheets.py).

Usage:
  python3 build/second-coding/kappa_papers.py KEYS_DIR RETURNED_DIR [PAGES_ANSWER_KEY.csv]
  python3 build/second-coding/kappa_papers.py --selftest     (synthetic data; checks the arithmetic only)

KEYS_DIR holds answer-key-court.csv, answer-key-dw.csv and assignment.csv (or assignment-v2.csv from
add_coders.py, which is preferred when present). RETURNED_DIR holds the
coders' returned workbooks (any file name ending .xlsx; the coder is read from the Read me title).

Two comparisons are reported, and they mean different things:
  IMR vs second coder   the published code against an independent person who coded blind (the first
                        listed coder who returned the item, so each item counts once).
  coder vs coder        two second coders on the overlap items: agreement between two people.
For each: n (items both coded, 'unclear', blanks and items marked 'seen' left out), raw agreement,
Cohen's kappa, quadratic-weighted kappa for the ordered 0/1/2 codes, and a bootstrap 95% interval
(2,000 resamples). Kappa per feature is printed with its n; below n = 10 it is too unstable to publish.
Writes report.md and disagreements.csv into RETURNED_DIR.
"""
import csv, random, sys
from collections import Counter, defaultdict
from pathlib import Path


def kappa(pairs, weighted=False, cats=None):
    n = len(pairs)
    if n == 0:
        return None
    cats = cats or sorted({x for p in pairs for x in p}, key=str)
    if weighted:
        idx = {c: i for i, c in enumerate(cats)}; m = max(len(cats) - 1, 1)
        w = lambda a, b: 1 - ((idx[a] - idx[b]) / m) ** 2
    else:
        w = lambda a, b: 1.0 if a == b else 0.0
    po = sum(w(a, b) for a, b in pairs) / n
    pa, pb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(w(i, j) * pa[i] / n * pb[j] / n for i in cats for j in cats)
    return None if abs(1 - pe) < 1e-12 else (po - pe) / (1 - pe)


def boot(pairs, weighted=False, cats=None, reps=2000, seed=1):
    if len(pairs) < 5:
        return None
    r = random.Random(seed); ks = []
    for _ in range(reps):
        k = kappa([pairs[r.randrange(len(pairs))] for _ in pairs], weighted, cats)
        if k is not None:
            ks.append(k)
    ks.sort()
    return (ks[int(0.025 * len(ks))], ks[int(0.975 * len(ks)) - 1]) if ks else None


def line(label, pairs, ordinal=False, cats=None):
    f = lambda v: "n/a" if v is None else f"{v:.2f}"
    n = len(pairs)
    if n == 0:
        return f"| {label} | 0 | | | | |"
    agr = sum(a == b for a, b in pairs) / n
    k = kappa(pairs, cats=cats); ci = boot(pairs, cats=cats)
    kw = kappa(pairs, True, cats) if ordinal else None
    cis = "n/a" if ci is None else f"{ci[0]:.2f} to {ci[1]:.2f}"
    flag = " (n < 10: do not publish)" if n < 10 else ""
    return f"| {label}{flag} | {n} | {agr:.0%} | {f(k)} | {cis} | {f(kw) if ordinal else ''} |"


# Indonesian-language sheets (Bambang Suryowidodo, 4 Dec 2026): dropdown values, tab names and headers
ID_VALUES = {"pidana": "criminal", "perdata": "private", "administrasi": "administrative", "konstitusional": "constitutional",
             "menang": "won", "kalah": "lost", "nasihat": "advisory", "dilaksanakan": "carried", "sebagian": "partly",
             "tidak dilaksanakan": "not", "tidak diketahui": "unknown", "tidak ada": "none", "ya": "yes", "tidak": "no",
             "tidak jelas": "unclear"}
ID_TABS = {"Putusan pengadilan": "Court decisions", "Pekerja rumah tangga": "Domestic workers", "Halaman perbandingan": "Comparison pages",
           "Baca dulu": "Read me"}
ID_HEAD = {"Butir": "Item", "Jenis perkara": "Type of case", "Hasil bagi pihak migran": "Outcome for migrant side",
           "Yang terjadi sesudahnya": "What happened afterwards", "Tahap 1 perekrutan": "Stage 1 recruitment",
           "Tahap 2 keberangkatan": "Stage 2 leaving", "Tahap 3 bekerja di luar negeri": "Stage 3 working abroad",
           "Tahap 4 pindah atau kehilangan pekerjaan": "Stage 4 changing or losing job",
           "Tahap 5 kepulangan dan sesudahnya": "Stage 5 return and after",
           "Argumen (kode=1 diterima, kode=0 ditolak)": "Arguments (code=1 accepted, code=0 rejected)",
           "Catatan atau keraguan": "Notes or doubts", "Menit yang dipakai": "Minutes spent", "Kode anda": "Your code"}


def norm(v):
    v = "" if v is None else str(v).strip().lower()
    v = v[:-2] if v.endswith(".0") else v
    return ID_VALUES.get(v, v)


ARG_CODES, ARG_MAP, UNKNOWN = set(), {}, Counter()


def load_arg_codes(returned):
    """Argument codes from the public codebook, plus RETURNED_DIR/argument-map.csv (columns written,code)
    for labels a coder typed instead of a code (for example 'international law application')."""
    f = Path(__file__).resolve().parents[2] / "data/court-decisions/argument-codes.csv"
    if f.exists():
        ARG_CODES.update(r["code"].strip().lower() for r in csv.DictReader(open(f, encoding="utf-8")))
    m = Path(returned) / "argument-map.csv"
    if m.exists():
        for r in csv.DictReader(open(m, encoding="utf-8")):
            ARG_MAP[r["written"].strip().lower()] = r["code"].strip().lower()


def args_map(s):
    out = {}
    for part in str(s or "").replace(",", ";").split(";"):
        if "=" in part:
            k, v = part.split("=", 1); k = k.strip().lower(); k = ARG_MAP.get(k, k)
            if ARG_CODES and k not in ARG_CODES:
                UNKNOWN[k] += 1  # not a code: listed in the report for a person to map, never scored
                continue
            out[k] = v.strip()[:1]
    return out


def read_returned(folder):
    from openpyxl import load_workbook
    got = defaultdict(dict)  # coder -> item -> dict
    for p in sorted(Path(folder).glob("*.xlsx")):
        wb = load_workbook(p, data_only=True)
        for t in wb.sheetnames:
            if t in ID_TABS:
                wb[t].title = ID_TABS[t]
        title = str(wb["Read me"]["A1"].value or "").replace("lembar kerja untuk", "worksheet for")
        coder = title.split("worksheet for", 1)[-1].strip() or p.stem
        for name in ("Court decisions", "Domestic workers", "Comparison pages"):
            if name not in wb.sheetnames:
                continue
            ws = wb[name]; head = [ID_HEAD.get(c.value, c.value) for c in ws[1]]
            for row in ws.iter_rows(min_row=2, values_only=True):
                if row[0]:
                    got[coder][row[0]] = dict(zip(head, row))
    return got


def analyse(court_key, dw_key, pages_key, assign, got):
    rep, dis = [], []
    H = "| Variable | n | Agreement | Cohen's κ | 95% interval | Weighted κ |\n|---|---|---|---|---|---|"
    seen = lambda r: "seen" in norm(r.get("Notes or doubts"))

    def pairs_for(items, key, getter_ours, getter_coder, mode):
        out = []
        for it in items:
            coders = assign.get(it, [])
            if mode == "imr":
                # the first listed coder who returned the item, so each item counts once
                back = [c for c in coders if it in got.get(c, {}) and not seen(got[c][it])]
                if not back:
                    continue
                a, b = getter_ours(key[it]), getter_coder(got[back[0]][it])
            else:
                back = [c for c in coders if it in got.get(c, {}) and not seen(got[c][it])]
                if len(back) < 2:
                    continue
                r1, r2 = got[back[0]][it], got[back[1]][it]
                a, b = getter_coder(r1), getter_coder(r2)
            if a in ("", "unclear", "none_given") or b in ("", "unclear", "none_given"):
                continue
            out.append((it, a, b))
        return out

    for mode, title in (("imr", "IMR vs second coder"), ("hh", "Coder vs coder (overlap items)")):
        rep.append(f"\n## {title}\n")
        # court
        rep.append("### Court decisions\n\n" + H)
        items = list(court_key)
        for var, col in (("branch", "Type of case"), ("outcome", "Outcome for migrant side"), ("follow_up", "What happened afterwards")):
            ps = pairs_for(items, court_key, lambda k, v=var: norm(k[v]), lambda r, c=col: norm(r.get(c)), mode)
            rep.append(line(var, [(a, b) for _, a, b in ps]))
            if mode == "imr":
                dis += [["court", it, var, a, b] for it, a, b in ps if a != b]
        for s in range(1, 6):
            col = [c for c in ("Stage 1 recruitment", "Stage 2 leaving", "Stage 3 working abroad", "Stage 4 changing or losing job", "Stage 5 return and after")][s - 1]
            ours = lambda k, s=s: "yes" if str(s) in k["stages"].split(";") else "no"
            theirs = lambda r, c=col: "yes" if norm(r.get(c)) == "yes" else ("no" if any(norm(r.get(x)) for x in ("Stage 1 recruitment", "Stage 2 leaving", "Stage 3 working abroad", "Stage 4 changing or losing job", "Stage 5 return and after")) else "")
            ps = pairs_for(items, court_key, ours, theirs, mode)
            rep.append(line(f"stage {s}", [(a, b) for _, a, b in ps]))
        # arguments: each code either side named, state absent / 1 / 0
        ap = []
        col = "Arguments (code=1 accepted, code=0 rejected)"
        for it in items:
            coders = assign.get(it, [])
            if mode == "imr":
                back = [c for c in coders if it in got.get(c, {}) and not seen(got[c][it])]
                if not back:
                    continue
                A, B = args_map(court_key[it]["arguments"]), args_map(got[back[0]][it].get(col))
                if not court_key[it]["arguments"] or not B:
                    continue
            else:
                back = [c for c in coders if it in got.get(c, {}) and not seen(got[c][it])]
                if len(back) < 2:
                    continue
                A, B = args_map(got[back[0]][it].get(col)), args_map(got[back[1]][it].get(col))
                if not A or not B:
                    continue
            for code in set(A) | set(B):
                ap.append((A.get(code, "absent"), B.get(code, "absent")))
        rep.append(line("arguments (per code named by either)", ap))
        # domestic workers
        rep.append("\n### Domestic workers (C189 features)\n\n" + H)
        items = list(dw_key)
        ps = pairs_for(items, dw_key, lambda k: norm(k["our_value"]), lambda r: norm(r.get("Your code")), mode)
        rep.append(line("all features", [(a, b) for _, a, b in ps], True, ["0", "1", "2"]))
        if mode == "imr":
            dis += [["domestic-workers", it, dw_key[it]["feature"], a, b] for it, a, b in ps if a != b]
        byf = defaultdict(list)
        for it, a, b in ps:
            byf[dw_key[it]["feature"]].append((a, b))
        for f in sorted(byf):
            rep.append(line(f"  {f}", byf[f], True, ["0", "1", "2"]))
        # comparison pages
        if pages_key:
            rep.append("\n### Comparison pages (East Asia, Southeast Asia, Countries of Origin)\n\n" + H)
            items = list(pages_key)
            ps = pairs_for(items, pages_key, lambda k: norm(k["our_value"]), lambda r: norm(r.get("Your code")), mode)
            rep.append(line("all pages", [(a, b) for _, a, b in ps], True, ["0", "1", "2"]))
            if mode == "imr":
                dis += [["pages", it, pages_key[it]["feature"], a, b] for it, a, b in ps if a != b]
            for pg in ("East Asia", "Southeast Asia", "Countries of Origin"):
                rep.append(line(f"  {pg}", [(a, b) for it, a, b in ps if pages_key[it]["page"] == pg], True, ["0", "1", "2"]))
    return "\n".join(rep), dis


def progress(assign, got):
    """Per coder: items on the sheet, items with a code, 'unclear', 'seen', median minutes."""
    rows = ["\n## Progress per coder\n", "| Coder | Items | Coded | Unclear | Seen | Median minutes |", "|---|---|---|---|---|---|"]
    cols = ("Type of case", "Your code")
    for coder in sorted({c for cs in assign.values() for c in cs}):
        mine = [it for it, cs in assign.items() if coder in cs]
        rs = [got.get(coder, {}).get(it) for it in mine]
        coded = [r for r in rs if r and any(norm(r.get(c)) for c in cols)]
        unclear = sum(1 for r in coded if "unclear" in (norm(r.get(c)) for c in cols))
        seenn = sum(1 for r in coded if "seen" in norm(r.get("Notes or doubts")))
        mins = sorted(float(r["Minutes spent"]) for r in coded if str(r.get("Minutes spent") or "").replace(".", "", 1).isdigit())
        med = f"{mins[len(mins) // 2]:.0f}" if mins else ""
        rows.append(f"| {coder} | {len(mine)} | {len(coded)} | {unclear} | {seenn} | {med} |")
    return "\n".join(rows) + "\n"


def load_keys(kd, pk):
    rd = lambda p: {r["item"]: r for r in csv.DictReader(open(p, encoding="utf-8"))}
    court, dw = rd(Path(kd) / "answer-key-court.csv"), rd(Path(kd) / "answer-key-dw.csv")
    assign = {}
    af = Path(kd) / "assignment-v2.csv"
    af = af if af.exists() else Path(kd) / "assignment.csv"
    for r in csv.DictReader(open(af, encoding="utf-8")):
        extra = [c.strip() for c in (r.get("extra_coders") or "").split(";") if c.strip()]
        assign[r["item"]] = [c for c in (r["primary_coder"], r["overlap_coder"]) if c] + extra
    pages = rd(pk) if pk else {}
    return court, dw, pages, assign


def selftest():
    # Arithmetic check against a textbook case: 50 items, 2 categories.
    # Agree yes 20, agree no 15, A yes/B no 5, A no/B yes 10 -> po .70, pe .50, kappa .40.
    pairs = [("y", "y")] * 20 + [("n", "n")] * 15 + [("y", "n")] * 5 + [("n", "y")] * 10
    k = kappa(pairs); assert abs(k - 0.40) < 1e-9, k
    assert kappa([("1", "1"), ("2", "2"), ("0", "0")]) == 1.0
    kw = kappa([("0", "1"), ("1", "2"), ("2", "2"), ("0", "0")], True, ["0", "1", "2"])
    assert kw > kappa([("0", "1"), ("1", "2"), ("2", "2"), ("0", "0")], cats=["0", "1", "2"])
    ARG_CODES.update({"status", "equality"}); ARG_MAP["international law application"] = "status"
    assert args_map("status=1; Equality=0; made up=1") == {"status": "1", "equality": "0"} and UNKNOWN["made up"] == 1
    assert args_map("international law application=1") == {"status": "1"}
    ARG_CODES.clear(); ARG_MAP.clear(); UNKNOWN.clear()
    print("selftest passed: kappa", round(k, 2), "weighted", round(kw, 2), "(synthetic numbers, not results)")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest(); sys.exit()
    court, dw, pages, assign = load_keys(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else None)
    load_arg_codes(sys.argv[2])
    got = read_returned(sys.argv[2])
    report, dis = analyse(court, dw, pages, assign, got)
    report = progress(assign, got) + report
    if UNKNOWN:
        report += ("\n\n## Argument labels that are not codes (left out of the scores)\n\nMap each to a code in "
                   "RETURNED_DIR/argument-map.csv (columns written,code) and run again:\n\n"
                   + "\n".join(f"- {k} ({n})" for k, n in sorted(UNKNOWN.items())))
    head = ("# Second coding: agreement report\n\nComputed by build/second-coding/kappa_papers.py from the returned sheets of: "
            + ", ".join(sorted(got)) + ". Kappa: 1 = perfect agreement, 0 = no better than chance; above about 0.6 is usually read as substantial.\n")
    out = Path(sys.argv[2]); (out / "report.md").write_text(head + report + "\n", encoding="utf-8")
    with open(out / "disagreements.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["dataset", "item", "variable", "imr_code", "second_coder"]); w.writerows(dis)
    print(head + report)
