"""Make rights-discourse text features (rights-v1.2) for every decision whose full text IMR holds.
Usage: python3 -I features.py TEXTS_DIR OUT_CSV   (TEXTS_DIR = decrypted texts, searched recursively)
Machine-made text features, not checked by a person (Codebook 3.6). Ids listed in EXCLUDE_IDS (kept outside the repository) are skipped."""
import csv, glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lexicon_rights_v1_2 import L, TAIL, HEAD, STRIP, MASK_FOR_HR
import pathlib
REPO = str(pathlib.Path(__file__).resolve().parents[2] / "data/court-decisions/decisions.csv")
EXCL = os.environ.get("EXCLUDE_IDS", "exclude-ids.txt")  # optional list of ids to skip, kept outside the repository
C = {g: [re.compile(p, re.I) for p in ps] for g, ps in L.items()}
T = [re.compile(p) for p in TAIL]
X = [re.compile(p) for p in STRIP]
MK = [re.compile(p, re.I) for p in MASK_FOR_HR]
H = [(re.compile(a), re.compile(b)) for a, b in HEAD]

def lang(t):
    s = t[:20000]; n = lambda p: len(re.findall(p, s))
    c = {"zh": n(r"[\u4e00-\u9fff]"), "ko": n(r"[\uac00-\ud7af]"), "ar": n(r"[\u0600-\u06ff]"), "he": n(r"[\u0590-\u05ff]"), "lat": n(r"[A-Za-z]")}
    m = max(c, key=c.get)
    if m == "zh" and n(r"[\u3040-\u30ff]") > 200: return "ja"
    if m != "lat": return m
    tl = s.lower()
    if " ve " in tl and "ı" in tl: return "tr"
    if tl.count(" de la ") > 5 or " del " in tl and " que " in tl: return "es"
    if " não " in tl or " ação " in tl: return "pt"
    if tl.count(" le ") > 5 and " des " in tl: return "fr"
    if " yang " in tl: return "id"
    return "en"

def strip_operative(t):
    note = "none"
    for a, b in H:
        ma = a.search(t[:6000])
        if ma:
            mb = b.search(t, ma.end())
            if mb and mb.start() - ma.start() < 8000:
                return t[:ma.start()] + " [RESULT] " + t[mb.start():], "head"
    cut = None
    for p in T:
        for m in p.finditer(t):
            if m.start() > 0.4 * len(t) and (cut is None or m.start() < cut): cut = m.start()
    if cut: return t[:cut] + " [RESULT]", "tail"
    return t, note

def size(t, lg):
    if lg in ("zh", "ja"): return len(re.findall(r"[\u3040-\u30ff\u4e00-\u9fff]", t)) / 2.0  # ~2 characters per word
    if lg == "ko": return len(re.findall(r"[\uac00-\ud7af]+", t))
    return len(re.findall(r"\w+", t))

def main(src, out):
    ex = {l.strip() for l in open(EXCL) if l.strip()}
    d = {r["id"]: r for r in csv.DictReader(open(REPO, encoding="utf-8"))}
    files = {}
    for f in glob.glob(os.path.join(src, "**", "*.txt"), recursive=True):
        i = os.path.basename(f)[:-4]
        if i in files and os.path.getsize(files[i]) >= os.path.getsize(f): continue
        files[i] = f
    rows = []
    for i, f in sorted(files.items()):
        if i in ex or i not in d: continue
        t = open(f, encoding="utf-8", errors="ignore").read()
        lg = lang(t)
        for p in X: t = p.sub(" ", t)
        t2, cut = strip_operative(t); w = size(t2, lg)
        r = {"id": i, "text_language": lg, "words": round(w), "operative_removed": cut, "set": f.split(os.sep)[-3]}
        t3 = t2
        for p in MK: t3 = p.sub(" [NAME] ", t3)
        for g, ps in C.items():
            r[g.lower()] = sum(len(p.findall(t3 if g == "HR" else t2)) for p in ps)
        rows.append(r)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(len(rows), "decisions ->", out)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
