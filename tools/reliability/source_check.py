"""Source check: open each official link in the databases and compare it with our record.

These are MACHINE CHECKS. A flag means "a person should look at this entry", not "this entry is wrong".
Nothing in the data is changed by this script.

For every court decision (first link in `sources`) and every law or policy (`url`) it:
  1. opens the link and sorts the answer into one of these groups:
       live         the page or file opened
       broken       the site answered that the page does not exist (404 or 410)
       unreachable  the site did not answer, refused automated visitors (401, 403, 429, 451),
                    had a server error, or could not be found by name. Many government sites block
                    machines abroad; some open only from a browser in the country. Unreachable does
                    NOT mean the link is wrong.
  2. for a decision page that opened, looks for our case number, our decision date and our court in
     the text of the page (or PDF). Each is "yes", "no" or "not tested" (for example a scanned PDF
     with no text, or a court name in English on a page written in another script).
  3. for a decision coded won or lost, finds the operative part of the judgment (WHEREFORE, SO ORDERED,
     主文, 주문, RESUELVE, DECIDE, فلهذه الأسباب, ...) and records what it seems to say (dismissed or
     granted), with a short excerpt for a person to read.

Run on GitHub's machines (see .github/workflows/reliability-checks.yml), which can reach far more
official sites than IMR's cloud workspace.

  python3 tools/reliability/source_check.py [--root .] [--out reliability] [--limit N] [--sample N]
                                            [--only court-decisions|laws] [--hosts a.gov,b.org]
Writes reliability/source-results.csv (every link), reliability/source-flags.csv (only the ones a
person should look at) and reliability/source-summary.json.
"""
import argparse
import collections
import concurrent.futures as cf
import csv
import datetime
import html
import io
import json
import pathlib
import random
import re
import unicodedata
import sys
import threading
import time
import urllib.parse

import requests

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from rules import DECISION_FILES, LAW_FILES  # noqa: E402

UA = "IMR-data-check/1.0 (+https://theimr.org/data-quality/; checks that our links still work)"
MONTHS_EN = "January February March April May June July August September October November December".split()
MONTHS_PT = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
MONTHS_ES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
MONTHS_FR = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
ERAS = [("令和", 2019, 2018), ("平成", 1989, 1988), ("昭和", 1926, 1925)]

OPERATIVE = re.compile(
    r"WHEREFORE|SO ORDERED|主\s*文|주\s*문|RESUELVE|RESOLVE|DECIDE[:\s]|ACORDAM|فلهذه الأسباب|لهذه الأسباب|"
    r"For (?:these|the above|all these) reasons|ORDER(?:S)?\s*:|IT IS ORDERED|Accordingly,? (?:the|we|I)", re.I)
DISMISSED = re.compile(r"dismiss|denied|deny|reject|refuse|駁回|棄却|却下|기각|각하|improcedente|desprov|negar|"
                       r"nega provimento|non lieu|rejet|رفض|irrecevable|declined", re.I)
GRANTED = re.compile(r"\bgrant|allowed|allow the|set aside|quash|撤銷|取り消す|取消し|인용|취소|procedente|"
                     r"dar provimento|dá provimento|annul|قبول|نقض|in favou?r of the (?:petitioner|applicant|plaintiff|appellant)", re.I)

STOP = set("""court courts of the and in at for high supreme district division divisional local circuit appeal appeals
first second third instance final administrative constitutional labour labor civil criminal chamber bench full
section branch tribunal magistrate magistrates magistrate's sessions industrial employment relations authority
federal state national regional council as reported to be checked designated panel commercial family turma""".split())

# Court names on the source as the source writes them (only for frequent courts whose pages are not in English).
COURT_NATIVE = [
    (re.compile(r"Superior Labour Court of Brazil"), ["tribunal superior do trabalho", "tst"]),
    (re.compile(r"Supreme Federal Court of Brazil"), ["supremo tribunal federal", "stf"]),
    (re.compile(r"Supreme Court of Chile"), ["corte suprema"]),
    (re.compile(r"Constitutional Tribunal of Peru"), ["tribunal constitucional"]),
    (re.compile(r"Constitutional Court of Colombia"), ["corte constitucional"]),
    (re.compile(r"Constitutional Court of Guatemala"), ["corte de constitucionalidad"]),
    (re.compile(r"Plurinational Constitutional Tribunal"), ["tribunal constitucional plurinacional"]),
    (re.compile(r"Constitutional Court of Türkiye"), ["anayasa mahkemesi"]),
    (re.compile(r"Court of Second Instance, Macau"), ["中級法院", "tribunal de segunda instância"]),
    (re.compile(r"Court of Final Appeal, Macau"), ["終審法院", "tribunal de última instância"]),
    (re.compile(r"Supreme Court of Japan"), ["最高裁判所"]),
    (re.compile(r"Supreme Court of Korea|Supreme Court, South Korea"), ["대법원"]),
    (re.compile(r"Constitutional Court of Korea"), ["헌법재판소"]),
    (re.compile(r"Seoul High Court"), ["서울고등법원"]),
    (re.compile(r"Seoul Administrative Court"), ["서울행정법원"]),
    (re.compile(r"Supreme Administrative Court, Taiwan"), ["最高行政法院"]),
    (re.compile(r"Taipei High Administrative Court"), ["臺北高等行政法院", "台北高等行政法院"]),
    (re.compile(r"Taichung High Administrative Court"), ["臺中高等行政法院", "台中高等行政法院"]),
    (re.compile(r"Kaohsiung High Administrative Court"), ["高雄高等行政法院"]),
    (re.compile(r"Supreme Court, Taiwan"), ["最高法院"]),
    (re.compile(r"Taiwan High Court"), ["高等法院"]),
    (re.compile(r"Court of Cassation of Bahrain"), ["محكمة التمييز"]),
    (re.compile(r"Court of Cassation, Qatar"), ["محكمة التمييز"]),
    (re.compile(r"Court of Cassation of Lebanon"), ["محكمة التمييز"]),
    (re.compile(r"State Shura Council, Lebanon"), ["مجلس شورى الدولة"]),
    (re.compile(r"Supreme Court of Israel"), ["בית המשפט העליון", "בג\"ץ", "בגץ"]),
]
TW_CITY = {"Taipei": "臺北", "New Taipei": "新北", "Taoyuan": "桃園", "Taichung": "臺中", "Tainan": "臺南",
           "Kaohsiung": "高雄", "Keelung": "基隆", "Hsinchu": "新竹", "Miaoli": "苗栗", "Changhua": "彰化",
           "Nantou": "南投", "Yunlin": "雲林", "Chiayi": "嘉義", "Pingtung": "屏東", "Yilan": "宜蘭",
           "Hualien": "花蓮", "Taitung": "臺東", "Penghu": "澎湖", "Kinmen": "金門", "Lienchiang": "連江",
           "Shilin": "士林", "Ciaotou": "橋頭"}
JP_CITY = {"Tokyo": "東京", "Osaka": "大阪", "Nagoya": "名古屋", "Fukuoka": "福岡", "Sapporo": "札幌",
           "Sendai": "仙台", "Hiroshima": "広島", "Takamatsu": "高松", "Yokohama": "横浜", "Kobe": "神戸",
           "Kyoto": "京都", "Chiba": "千葉", "Saitama": "さいたま", "Mito": "水戸", "Nagano": "長野"}


def compact(s):
    # NFKC turns full-width digits (３９０) into 390 and the radical forms that PDF readers
    # often give for Japanese and Chinese characters (⾼) into the usual ones (高).
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", s or "")).lower()


KANJI_DIGITS = "〇一二三四五六七八九"


def kanji_number(n):
    """30 -> 三十, 11 -> 十一, 2 -> 二 (the way older Japanese judgments write dates)."""
    tens, ones = divmod(n, 10)
    out = ("" if tens == 0 else ("十" if tens == 1 else KANJI_DIGITS[tens] + "十"))
    return out + (KANJI_DIGITS[ones] if ones else "") or "〇"


class Fetcher:
    def __init__(self, per_host, timeout, delay):
        self.timeout = timeout
        self.delay = delay
        self.per_host = per_host
        self.locks = collections.defaultdict(lambda: threading.Semaphore(per_host))
        self.local = threading.local()

    def session(self):
        if not hasattr(self.local, "s"):
            s = requests.Session()
            s.headers.update({"User-Agent": UA, "Accept-Language": "en,*;q=0.5"})
            self.local.s = s
        return self.local.s

    def get(self, url):
        host = urllib.parse.urlsplit(url).hostname or ""
        with self.locks[host]:
            try:
                r = self.session().get(url, timeout=self.timeout, allow_redirects=True, stream=True)
                body = b""
                for chunk in r.iter_content(65536):
                    body += chunk
                    if len(body) > 15_000_000:
                        break
                r.close()
                return r.status_code, r.url, r.headers.get("content-type", ""), body, r.encoding, ""
            except requests.exceptions.SSLError as e:
                return None, url, "", b"", None, f"security certificate problem ({type(e).__name__})"
            except requests.exceptions.Timeout:
                return None, url, "", b"", None, "no answer in time"
            except requests.exceptions.ConnectionError as e:
                msg = str(e)
                why = "site name not found" if ("Name or service not known" in msg or "NameResolution" in msg
                                                or "getaddrinfo" in msg) else "connection refused or dropped"
                if "allowlist" in msg or "403 Forbidden" in msg and "Tunnel" in msg:
                    why = "blocked by the network this check ran on"
                return None, url, "", b"", None, why
            except Exception as e:  # noqa: BLE001
                return None, url, "", b"", None, f"error: {type(e).__name__}"
            finally:
                time.sleep(self.delay)


def html_text(raw, enc):
    text = None
    m = re.search(rb'<meta[^>]+charset=["\']?([A-Za-z0-9_-]+)', raw[:4000], re.I)
    # Try UTF-8 before the encoding the server reports: when a server names no charset, the HTTP library
    # assumes ISO-8859-1, which never fails and turned Japanese court pages into unreadable text.
    for e in [m.group(1).decode() if m else None, "utf-8", enc, "big5", "cp949", "shift_jis", "cp1256", "latin-1"]:
        if not e:
            continue
        try:
            text = raw.decode(e)
            break
        except (UnicodeDecodeError, LookupError):
            continue
    text = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", text or "")
    text = re.sub(r"(?s)<[^>]+>", " ", text)
    return html.unescape(re.sub(r"[ \t\r\f\v]+", " ", text))


def pdf_text(raw):
    try:
        from pypdf import PdfReader
    except ImportError:
        return "", "PDF reader not installed"
    try:
        rd = PdfReader(io.BytesIO(raw))
        pages = list(rd.pages)
        pick = pages if len(pages) <= 40 else pages[:30] + pages[-10:]
        return "\n".join((p.extract_text() or "") for p in pick), ""
    except Exception as e:  # noqa: BLE001
        return "", f"PDF could not be read ({type(e).__name__})"


def fetch_text(fetcher, url, depth=0):
    """Returns (category, code, final_url, text, note)."""
    code, final, ctype, body, enc, err = fetcher.get(url)
    if code is None:
        return "unreachable", "", final, "", err
    if code in (404, 410):
        return "broken", code, final, "", f"the site says the page does not exist ({code})"
    if code in (401, 403, 429, 451):
        return "unreachable", code, final, "", f"the site refused an automated visitor ({code})"
    if code >= 500:
        return "unreachable", code, final, "", f"the site had a server error ({code})"
    if code >= 400:
        return "unreachable", code, final, "", f"the site answered with error {code}"
    if b"%PDF" in body[:1024] or "pdf" in ctype:
        text, note = pdf_text(body)
        return "live", code, final, text, note
    text = html_text(body, enc)
    if depth == 0:  # framesets (Hong Kong LRS) and HTML redirects
        frames = re.findall(rb'<i?frame[^>]+src=["\']([^"\']+)', body, re.I)
        refresh = re.search(rb'http-equiv=["\']?refresh[^>]+url=([^"\'>]+)', body, re.I)
        targets = [urllib.parse.urljoin(final, f.decode("latin-1")) for f in frames]
        if refresh:
            targets.append(urllib.parse.urljoin(final, refresh.group(1).decode("latin-1").strip()))
        best = text
        for t in targets[:3]:
            c2, code2, _, text2, _ = fetch_text(fetcher, t, 1)
            if c2 == "live" and len(text2) > len(best):
                best = text2
        text = best
    return "live", code, final, text, ""


def date_forms(date):
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", date):
        return []
    y, m, d = int(date[:4]), int(date[5:7]), int(date[8:10])
    f = [date, f"{d} {MONTHS_EN[m-1]} {y}", f"{MONTHS_EN[m-1]} {d}, {y}", f"{MONTHS_EN[m-1]} {d} {y}",
         f"{d:02d}/{m:02d}/{y}", f"{d}/{m}/{y}", f"{d:02d}.{m:02d}.{y}", f"{d}.{m}.{y}", f"{d:02d}-{m:02d}-{y}",
         f"{y}/{m:02d}/{d:02d}", f"{y}.{m:02d}.{d:02d}", f"{y}. {m}. {d}.", f"{y}.{m}.{d}.", f"{y}{m:02d}{d:02d}",
         f"{y}年{m}月{d}日", f"{y-1911}年{m}月{d}日", f"{y-1911:03d}年{m:02d}月{d:02d}日", f"{y}년{m}월{d}일",
         f"{d} de {MONTHS_PT[m-1]} de {y}", f"{d} de {MONTHS_ES[m-1]} de {y}", f"{d} {MONTHS_FR[m-1]} {y}",
         f"{d}er {MONTHS_FR[m-1]} {y}", f"{d}th {MONTHS_EN[m-1]} {y}", f"{d}st {MONTHS_EN[m-1]} {y}",
         f"{d}nd {MONTHS_EN[m-1]} {y}", f"{d}rd {MONTHS_EN[m-1]} {y}", f"{y}-{m}-{d}",
         # days written with a leading zero ("March 08, 2017", Philippines e-Library)
         f"{MONTHS_EN[m-1]} {d:02d}, {y}", f"{d:02d} {MONTHS_EN[m-1]} {y}", f"{MONTHS_EN[m-1]} {d:02d} {y}"]
    for era, start, base in ERAS:
        if y >= start:
            f.append(f"{era}{y-base}年{m}月{d}日")
            f.append(f"{era}{kanji_number(y-base)}年{kanji_number(m)}月{kanji_number(d)}日")
            if y - base == 1:
                f.append(f"{era}元年{m}月{d}日")
            break
    return [compact(x) for x in f]


def number_forms(citation):
    parts = [p.strip() for p in re.split(r";|\|", citation) if p.strip()]
    whole = [compact(p) for p in parts if len(compact(p)) >= 4]
    digits = []
    for p in parts:
        for g in re.findall(r"\d{3,}", p):
            if not re.fullmatch(r"(19|20)\d\d", g):
                digits.append(g)
    return whole, digits


def court_forms(court):
    out = []
    for rx, names in COURT_NATIVE:
        if rx.search(court):
            out += names
    for en, zh in TW_CITY.items():
        if court.startswith(en + " District Court") or court.startswith(en + " High"):
            out.append(zh)
    for en, ja in JP_CITY.items():
        if court.startswith(en + " ") and ("District" in court or "High" in court):
            out.append(ja + ("地方裁判所" if "District" in court else "高等裁判所"))
    words = [w for w in re.findall(r"[A-Za-zÀ-ÿ'’-]+", re.sub(r"\(.*?\)", "", court)) if w.lower() not in STOP and len(w) > 2]
    return [compact(x) for x in out], [w.lower() for w in words]


def latin_share(text):
    sample = text[:20000]
    letters = [c for c in sample if c.isalpha()]
    if not letters:
        return 0.0
    return sum(1 for c in letters if c < "ɏ") / len(letters)


def assess(rec, text):
    """What the page text says about our record."""
    t = compact(text)
    res = {"number_found": "not tested", "date_found": "not tested", "court_found": "not tested",
           "operative": "", "operative_excerpt": ""}
    if len(t) < 300:
        res["note"] = "page has too little text to check (a search page, a page built by script, or a scanned PDF)"
        return res
    whole, digits = number_forms(rec["citation"])
    if whole or digits:
        if any(w in t for w in whole):
            res["number_found"] = "yes"
        elif digits and all(re.search(r"(?<!\d)" + d + r"(?!\d)", t) for d in digits):
            res["number_found"] = "yes"
        else:
            res["number_found"] = "no"
    forms = date_forms(rec["date"])
    if forms:
        res["date_found"] = "yes" if any(f in t for f in forms) else "no"
    elif re.fullmatch(r"\d{4}", rec["date"] or ""):
        res["date_found"] = "year only: " + ("yes" if rec["date"] in t else "no")
    native, words = court_forms(rec["court"])
    if native and any(n in t for n in native):
        res["court_found"] = "yes"
    elif words and latin_share(text) > 0.5:
        res["court_found"] = "yes" if all(w.replace(" ", "") in t for w in words) else "no"
    elif native:
        res["court_found"] = "no"
    if rec.get("outcome") in ("won", "lost"):
        ms = list(OPERATIVE.finditer(text))
        if ms:
            late = [x for x in ms if x.start() > len(text) * 0.6]
            m = late[0] if late else ms[-1]  # the operative part is near the end of a judgment
            ex = re.sub(r"\s+", " ", text[m.start(): m.start() + 700]).strip()
            res["operative_excerpt"] = ex
            d, g = bool(DISMISSED.search(ex)), bool(GRANTED.search(ex))
            res["operative"] = "dismissed or rejected" if d and not g else "granted or allowed" if g and not d else "mixed or unclear"
        else:
            res["operative"] = "operative part not found"
    return res


def load_records(root, only):
    recs = []
    if only in (None, "court-decisions"):
        for rel in DECISION_FILES:
            p = root / rel
            if not p.exists():
                continue
            with open(p, encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    srcs = [s.strip() for s in r.get("sources", "").split("|") if s.strip()]
                    if not srcs:
                        continue
                    recs.append({"database": "court-decisions", "file": rel, "id": r["id"], "url": srcs[0],
                                 "citation": r.get("citation", ""), "date": r.get("date", ""),
                                 "court": r.get("court", ""), "outcome": r.get("outcome", ""),
                                 "status": r.get("status", "")})
    if only in (None, "laws"):
        for rel in LAW_FILES:
            p = root / rel
            if not p.exists():
                continue
            with open(p, encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    if r.get("url", "").strip():
                        recs.append({"database": rel.split("/")[1], "file": rel, "id": r["id"], "url": r["url"].strip(),
                                     "citation": "", "date": "", "court": "", "outcome": "", "status": ""})
    return recs


RESULT_FIELDS = ["database", "file", "id", "url", "category", "http_code", "final_url", "number_found", "date_found",
                 "court_found", "outcome", "operative", "operative_excerpt", "note"]


def flag_reasons(row):
    why = []
    if row["category"] == "broken":
        why.append("Link broken: " + row["note"])
    if row.get("number_found") == "no":
        why.append("Our case number was not found in the source text.")
    if row.get("date_found") == "no":
        why.append("Our decision date was not found in the source text.")
    if row.get("court_found") == "no":
        why.append("Our court name was not found in the source text.")
    op, oc = row.get("operative", ""), row.get("outcome", "")
    if (oc == "won" and op == "dismissed or rejected") or (oc == "lost" and op == "granted or allowed"):
        why.append(f"Coded '{oc}', but the operative part reads '{op}'. Check which side brought the case.")
    return why


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="reliability")
    ap.add_argument("--only", choices=["court-decisions", "laws"])
    ap.add_argument("--hosts", help="comma-separated host names to check (default: all)")
    ap.add_argument("--limit", type=int, help="check at most this many links (in file order)")
    ap.add_argument("--sample", type=int, help="check a random sample of this many links")
    ap.add_argument("--workers", type=int, default=48)
    ap.add_argument("--per-host", type=int, default=3)
    ap.add_argument("--timeout", type=float, default=25)
    ap.add_argument("--delay", type=float, default=0.3)
    a = ap.parse_args()
    root = pathlib.Path(a.root).resolve()
    out = root / a.out
    out.mkdir(parents=True, exist_ok=True)

    recs = load_records(root, a.only)
    if a.hosts:
        keep = {h.strip() for h in a.hosts.split(",")}
        recs = [r for r in recs if urllib.parse.urlsplit(r["url"]).hostname in keep]
    if a.sample and a.sample < len(recs):
        random.seed(datetime.date.today().isoformat())
        recs = random.sample(recs, a.sample)
    if a.limit:
        recs = recs[: a.limit]

    fetcher = Fetcher(a.per_host, a.timeout, a.delay)
    cache, cache_lock = {}, threading.Lock()
    url_locks = collections.defaultdict(threading.Lock)

    def work(rec):
        url = rec["url"]
        if not url.startswith(("http://", "https://")):
            return {**rec, "category": "unreachable", "http_code": "", "final_url": "", "text": "",
                    "note": "not a web address"}
        with url_locks[url]:
            with cache_lock:
                hit = cache.get(url)
            if hit is None:
                hit = fetch_text(fetcher, url)
                with cache_lock:
                    cache[url] = hit
        cat, code, final, text, note = hit
        row = {**rec, "category": cat, "http_code": code, "final_url": final if final != url else "", "note": note}
        if cat == "live" and rec["database"] == "court-decisions":
            res = assess(rec, text)
            if res.get("note"):
                row["note"] = (row["note"] + "; " if row["note"] else "") + res.pop("note")
            row.update(res)
        return row

    rows = []
    start = time.time()
    hosts = collections.Counter(urllib.parse.urlsplit(r["url"]).hostname for r in recs)
    # Interleave hosts so one slow site does not hold up the rest.
    by_host = collections.defaultdict(list)
    for r in recs:
        by_host[urllib.parse.urlsplit(r["url"]).hostname].append(r)
    order = []
    while any(by_host.values()):
        for h in list(by_host):
            if by_host[h]:
                order.append(by_host[h].pop(0))
    print(f"Checking {len(order)} links on {len(hosts)} sites…", flush=True)
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for i, row in enumerate(ex.map(work, order), 1):
            rows.append(row)
            if i % 500 == 0:
                print(f"  {i}/{len(order)} done ({time.time() - start:.0f} s)", flush=True)

    rows.sort(key=lambda r: (r["database"], r["id"]))
    with open(out / "source-results.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=RESULT_FIELDS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in RESULT_FIELDS})

    flags = []
    for r in rows:
        for why in flag_reasons(r):
            flags.append({"database": r["database"], "file": r["file"], "id": r["id"], "url": r["url"],
                          "explanation": why, "operative_excerpt": r.get("operative_excerpt", "")[:500]})
    with open(out / "source-flags.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["database", "file", "id", "url", "explanation", "operative_excerpt"])
        w.writeheader()
        w.writerows(flags)

    cat = collections.Counter(r["category"] for r in rows)
    dec = [r for r in rows if r["database"] == "court-decisions" and r["category"] == "live"]
    unreachable_hosts = collections.Counter(urllib.parse.urlsplit(r["url"]).hostname for r in rows if r["category"] == "unreachable")
    summary = {
        "run": datetime.date.today().isoformat(),
        "kind": "machine check (source links), not human verification",
        "links_checked": len(rows),
        "seconds": round(time.time() - start),
        "by_category": dict(cat),
        "by_database": {db: dict(collections.Counter(r["category"] for r in rows if r["database"] == db))
                        for db in sorted({r["database"] for r in rows})},
        "decisions_live_text_checks": {
            k: dict(collections.Counter(r.get(k, "not tested") for r in dec))
            for k in ("number_found", "date_found", "court_found", "operative")},
        "flags": len(flags),
        "flags_by_kind": dict(collections.Counter(f["explanation"].split(":")[0].split(",")[0][:60] for f in flags)),
        "unreachable_sites": dict(unreachable_hosts.most_common(40)),
    }
    with open(out / "source-summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
