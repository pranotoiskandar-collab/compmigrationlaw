"""Titles and descriptions that Google shows in its results, set at publish time.

Search Console (3 months to 2 December 2026) showed many impressions and few clicks:
- Decision pages had titles cut in the middle of a name ("United Philippin… v. Leobert S.…
  (Philippines, 2021)") because tools/seo_fixes.py keeps titles to 60 characters, and almost
  1,000 of them had our working note as their description ("topic guessed from keywords; not
  yet read").
- Brand searches ("imr", "imr indonesia", "legal clinic") showed titles that did not say
  "Institute for Migrant Rights", or said only "IMR Press · IMR".
- "labour migration law" was the one subject search with volume; the atlas title did not say it.

This step writes, before tools/seo_fixes.py runs:
1. Each decision page (/court-decisions/d/<id>/): a short title built from the parties as lawyers
   cite them (companies without "Inc.", people by surname, "People" for "People of the
   Philippines"), keeping "(Country, Year)"; and a description of what the page holds: court,
   year, case number and the summary, with the working notes left out of the snippet (the page
   itself still says what has not been read).
2. A fixed title and description for a few key pages (home, Legal Clinic, publications, contact,
   people, IMR Press, the migration law atlas, and since 26 Dec 2026 the court decision lists, free
   legal help and the Gulf, East Asia and Southeast Asia pages: many appearances, few clicks).
3. Corridor pages (English and Indonesian): a description that fits in Google's snippet and says
   what a worker finds there; pages with no recorded bilateral agreement do not promise one.

The full title stays in <title data-full="…">, so tools/seo_fixes.py leaves it alone and
/assets/lang.js still finds the Indonesian translation. Idempotent: pages that already carry
data-full are skipped.
"""
import html as H
import json
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import DATA, SITE  # noqa: E402

LIMIT = 60
BRAND = " · IMR"
ROOM = LIMIT - len(BRAND)
DESC_MAX = 158
TITLE_RE = re.compile(r"<title(?P<attrs>[^>]*)>(?P<t>.*?)</title>", re.S | re.I)
DESC_RE = re.compile(r'<meta name="description" content="[^"]*">')

# ------------------------------------------------------------------------------- key pages
PAGES = {
    "index.html": (
        "Institute for Migrant Rights (IMR) · Migrant worker law data",
        # Line under the slogan (Pranoto, 25 Dec 2026): "make Google index use these".
        "The law is there, scattered everywhere. IMR shows you where: free data on court decisions "
        "and labour laws for migrant workers in 100+ countries, and a legal clinic."),
    "legal-clinic/how-we-work/index.html": (
        "IMR Legal Clinic, Indonesia: free legal assistance",
        "The International Legal Clinic of the Institute for Migrant Rights (IMR), West Java, "
        "gives free legal assistance to non-citizens seeking international human rights remedies."),
    "publications.html": (
        "Publications: IJICL journal and IMR Press books · IMR",
        "Publications of the Institute for Migrant Rights (IMR): the Indonesian Journal of "
        "International & Comparative Law (IJICL) and IMR Press books on international law."),
    "contact.html": (
        "Contact IMR: Cianjur, Indonesia and Taipei, Taiwan",
        "Contact the Institute for Migrant Rights (IMR) in Cianjur, West Java, Indonesia, and "
        "Taipei, Taiwan: email and postal addresses."),
    "people.html": (
        "People · Institute for Migrant Rights (IMR), Indonesia",
        None),
    "press/index.html": (
        "IMR Press · Institute for Migrant Rights, Indonesia",
        "IMR Press, the publishing house of the Institute for Migrant Rights (IMR) in Cianjur, "
        "Indonesia: books in international and comparative law, and Indonesian translations."),
    # Pages with many Google appearances and few clicks (Search Console, 28 days to 24 Dec 2026;
    # Pranoto asked 26 Dec 2026). Each line says what the page holds, in the words people search.
    "court-decisions/all/index.html": (
        "Migrant worker court decisions by country: full list · IMR",
        "Find a court case about migrant workers: more than 12,000 decisions from courts around the "
        "world, listed by country with court and year, each linked to its own page."),
    "court-decisions/index.html": (
        "Court decisions on migrant workers: free database · IMR",
        "Search more than 12,000 court decisions on migrant workers from Asia, Africa, the Middle "
        "East and Latin America, with plain summaries and free data to download."),
    "legal-help/index.html": (
        "Free legal help for migrant workers: map and hotlines · IMR",
        "Can’t pay a lawyer? Find free legal assistance for migrant workers in Indonesia and other "
        "origin and destination countries, with checked official hotlines in the Gulf."),
    "gcc/index.html": (
        "Migrant worker law in the Gulf: six states compared · IMR",
        "Compare the labor and migration laws for migrant workers in Saudi Arabia, the UAE, Qatar, "
        "Kuwait, Oman and Bahrain: agreements, domestic work, wages and free data."),
    "east-asia/index.html": (
        "Migrant worker law in Taiwan, Korea, Japan, Hong Kong · IMR",
        "Rules for migrant fishers in Taiwan and South Korea, domestic helpers in Hong Kong and "
        "trainees in Japan: labor law and agreements compared, with free data."),
    "southeast-asia/index.html": (
        "Migrant worker law in Malaysia, Singapore, Thailand · IMR",
        "Labor law for migrant workers in Malaysia, Singapore, Thailand and Brunei, and the "
        "emigration law of Indonesia, the Philippines and their neighbours, compared."),
    "migration-law/index.html": (
        "Labour migration law atlas: compare countries · IMR",
        "Compare labour migration law across countries: global, regional and national rules on "
        "migrant workers, including farmworkers, with ratifications, country profiles and data."),
}

# (folder, heading pattern, description, description when no bilateral agreement is recorded,
#  the page's own words for that case)
CORRIDORS = [
    ("corridors", re.compile(r"^(?P<n>.+) migrant workers in (?P<x>.+): law, court decisions and legal assistance$"),
     "Rights of {n} workers in {x}: the law on both sides, agreements between the two states, "
     "court decisions and where to get free legal help.",
     "Rights of {n} workers in {x}: labor and migration law on both sides, the treaties each has "
     "joined, court decisions and free legal help.",
     "No bilateral agreement or memorandum"),
    ("id/koridor", re.compile(r"^Pekerja migran (?P<n>.+) di (?P<x>.+): hukum, putusan pengadilan, dan bantuan hukum$"),
     "Hak pekerja migran {n} di {x}: hukum di kedua negara, perjanjian antara kedua negara, "
     "putusan pengadilan, dan bantuan hukum gratis.",
     "Hak pekerja migran {n} di {x}: hukum ketenagakerjaan dan migrasi di kedua negara, perjanjian "
     "internasional, putusan pengadilan, dan bantuan hukum gratis.",
     "Belum ada perjanjian atau nota"),
]

# ---------------------------------------------------------------------------- decision pages
CORP = r"(?:,?\s+(?:Inc\.?|Incorporated|Ltd\.?|Limited|LLC|Corp\.?|Corporation|Co\.|Pte\.?(?:\s+Ltd\.?)?|Sdn\.?\s+Bhd\.?|Bhd\.?|S\.A\.|N\.V\.|PLC|Pty\.?(?:\s+Ltd\.?)?))+\.?$"
ALSO = re.compile(r"\s*(?:,?\s+and/or\s+|\s*/\s*|,?\s+et\s+al\.?|,?\s+and\s+(?:others|another|\d+\s+others)\b|\s+&\s+(?:others|ors)\b|\s+\((?:suing|trading)[^)]*\)?).*$", re.I)
SMALL = {"of", "the", "and", "for", "in", "on", "to", "by", "a", "an", "de", "del", "la", "dan", "bin", "binti", "van", "von", "da", "dos", "das"}


def tidy_case(s):
    """'KETUA PENGARAH PENDAFTARAN NEGARA' -> 'Ketua Pengarah Pendaftaran Negara'."""
    letters = re.sub(r"[^A-Za-z]", "", s)
    if len(letters) < 6 or letters != letters.upper():
        return s
    words = []
    for i, w in enumerate(s.split()):
        lw = w.lower()
        if re.fullmatch(r"[A-Z]{2,4}\.?", w) and len(s.split()) > 1 and w.rstrip(".") in {"YAB", "DR", "PTE", "SDN", "BHD", "UK", "USA"}:
            words.append(w if w.rstrip(".") not in {"DR", "PTE", "SDN", "BHD"} else w.capitalize())
        elif i and lw in SMALL:
            words.append(lw)
        else:
            words.append("-".join(p[:1].upper() + p[1:] for p in lw.split("-")))
    return " ".join(words)


def party(s):
    s = s.strip().strip(",")
    s = re.sub(r"\s*\((?:[^()]|\([^()]*\))*\)", "", s)        # "(Citizenship and Immigration)", "(Exp. …)"
    s = re.split(r"\s*;\s*|\s+And\s+|\s+@\s+|\s+s/o\s+|\s+d/o\s+", s)[0]
    s = re.sub(r"\s+y\s+[A-Z][a-z]+$", "", s)                    # "Argie Bolagot y Pineda" -> "Argie Bolagot"
    s = ALSO.sub("", s)
    s = re.sub(r",\s+(?!(?:Inc|Ltd|Jr|Sr|Corp|Co|S\.A|LLC|N\.?V)\b).*$", "", s)  # first of a list
    s = re.sub(CORP, "", s, flags=re.I).strip(" ,")
    s = tidy_case(s)
    s = re.sub(r",?\s+(?:Jr|Sr)\.?$", "", s)
    if re.fullmatch(r"(?:The )?People of the Philippines", s, re.I):
        return "People"
    # A person with a middle initial is cited by surname: "Leobert S. Ramos" -> "Ramos".
    m = re.fullmatch(r"(?:[A-Z][a-zñ'’-]+\.?\s+){1,3}(?:[A-Z]\.\s*){1,2}(?P<sur>(?:(?:de|dela|del|de la|van|von|da|dos)\s+)?[A-Z][A-Za-zñÑ'’-]+(?:\s+(?:Jr\.|Sr\.|II|III|IV))?)", s)
    if m:
        return m.group("sur")
    return s


def cut(s, n):
    if len(s) <= n:
        return s
    s = s[:n - 1]
    if " " in s[n // 2:]:
        s = s[:s.rindex(" ")]
    s = re.sub(r"(?:\s+(?:of|the|and|or|for|in|on|to|by|a|an|de|del|la|dan|di|v\.?))+$", "", s.rstrip(" ,;:·–-(&/"), flags=re.I)
    return s.rstrip(" ,;:·–-(&/") + "…"


SHORT_COUNTRY = {"Brunei Darussalam": "Brunei", "Papua New Guinea": "PNG", "United Kingdom": "UK",
                 "United States": "US", "United Arab Emirates": "UAE", "Dominican Republic": "Dominican Rep.",
                 "Democratic Republic of the Congo": "DR Congo", "Trinidad and Tobago": "Trinidad",
                 "Bosnia and Herzegovina": "Bosnia", "Central African Republic": "CAR", "Hong Kong SAR": "Hong Kong",
                 "Saint Vincent and the Grenadines": "St Vincent", "Antigua and Barbuda": "Antigua"}


def decision_title(name, cite, tail):
    """Short title (without the brand) for a decision, or None to leave the page to seo_fixes."""
    for a, b in SHORT_COUNTRY.items():
        tail = tail.replace("(" + a + ",", "(" + b + ",").replace("(" + a + ")", "(" + b + ")")
    budget = ROOM - len(tail) - 1
    if budget < 14:
        return None
    vs = re.split(r"\s+(?:v\.?|vs\.?|V\.|versus)\s+", name, maxsplit=1)
    if len(vs) != 2:
        return None
    left, right = party(vs[0]), party(vs[1])
    if not left or not right:
        return None
    pair = left + " v. " + right
    tries = []
    if cite and len(cite) <= 22:
        tries.append(pair + ", " + cite)
    tries.append(pair)
    for t in tries:
        if len(t) <= budget:
            return t + " " + tail
    # Too long: keep the shorter party whole and cut the other at a word end.
    if len(left) <= len(right):
        r = budget - len(left) - 4
        if r >= 10:
            return left + " v. " + cut(right, r) + " " + tail
    else:
        l = budget - len(right) - 4
        if l >= 10:
            return cut(left, l) + " v. " + right + " " + tail
    h = budget // 2
    return cut(left, h) + " v. " + cut(right, budget - min(len(cut(left, h)), h) - 4) + " " + tail


NOTES = [
    r"\s*\((?:topic|scope)[^()]*(?:guessed|not yet read)[^()]*\)",
    r"\s*Listing only;[^.]*\.",
    r"\s*Summary (?:drawn|taken) from[^.]*;[^.]*not (?:yet )?(?:been )?read\.?",
    r"\s*(?:The )?full (?:judgment|decision|text) (?:has )?not (?:yet )?(?:been )?read\.?",
    r"\s*Category found by the crawl:\s*",
    r"\s*(?:Topic|Scope) (?:guessed )?from (?:the )?(?:case title|keywords|search)[^:]*:\s*",
    r"\s*Author:.*$",
    r"\s*Found by (?:a )?(?:full-text )?search[^.]*?(?:matched:.*)?$",
    r"\s*Laws discussed:.*$",
]


def clean_plain(p):
    p = H.unescape(p or "")
    for rx in NOTES:
        p = re.sub(rx, " ", p, flags=re.I)
    p = re.sub(r"\s+", " ", p).strip(" ;,")
    p = re.sub(r"\s+([.,;:])", r"\1", p)
    if p and p[0].islower():
        p = p[0].upper() + p[1:]
    return p


def cut_desc(s, n=DESC_MAX):
    if len(s) <= n:
        return s
    s = s[:n - 1]
    s = s[:s.rindex(" ")] if " " in s[n // 2:] else s
    return s.rstrip(" ,;:–-(") + "…"


def decision_desc(d, country):
    year = (d.get("date") or "")[:4]
    court = d.get("court") or ""
    head = ", ".join(x for x in [court if country.lower() in court.lower() else (court + ", " + country if court else country),
                                 year, d.get("cite") or ""] if x)
    plain = clean_plain(d.get("plain"))
    for tail in ("From IMR's database of migrant worker court decisions, with the official source.",
                 "IMR database of migrant worker court decisions."):
        room = DESC_MAX - len(head) - len(tail) - 3
        if not plain and room >= 0:
            return head + ". " + tail
        if plain and room >= 40:
            p = cut_desc(plain, room)
            if not p.endswith((".", "?", "!", "…")):
                p += "."
            return head + ". " + p + " " + tail
    return cut_desc(head + ". " + (plain + " " if plain else "") + tail)


def set_title(html, short):
    m = TITLE_RE.search(html)
    if not m or "data-full=" in m.group("attrs"):
        return html, False
    full = H.unescape(re.sub(r"\s+", " ", m.group("t"))).strip()
    if full == short:
        return html, False
    tag = '<title%s data-full="%s">%s</title>' % (m.group("attrs"), H.escape(full, quote=True), H.escape(short, quote=False))
    return html[:m.start()] + tag + html[m.end():], True


def set_desc(html, desc):
    new = '<meta name="description" content="%s">' % H.escape(desc, quote=True)
    if DESC_RE.search(html):
        return DESC_RE.sub(lambda _: new, html, count=1)
    return html.replace("</title>", "</title>\n" + new, 1)


def main():
    n_pages = 0
    for rel, (title, desc) in PAGES.items():
        p = SITE / rel
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8")
        s2, _ = set_title(s, title)
        if desc:
            s2 = set_desc(s2, desc)
        if s2 != s:
            p.write_text(s2, encoding="utf-8")
            n_pages += 1

    # Corridor pages (/corridors/<a>-to-<b>/ and /id/koridor/<a>-ke-<b>/): the built description
    # ran past what Google shows and was cut mid-sentence; say plainly what a worker finds there.
    n_corr = 0
    for rel, rx, fmt, fmt_none, none_mark in CORRIDORS:
        for page in (SITE / rel).glob("*/index.html"):
            s = page.read_text(encoding="utf-8")
            m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
            fm = rx.match(H.unescape(re.sub(r"<[^>]+>|\s+", " ", m.group(1))).strip()) if m else None
            if not fm:
                continue
            s2 = set_desc(s, (fmt_none if none_mark in s else fmt).format(**fm.groupdict()))
            if s2 != s:
                page.write_text(s2, encoding="utf-8")
                n_corr += 1

    src = DATA / "court-decisions" / "decisions.json"
    data = json.loads(src.read_text(encoding="utf-8")) if src.exists() else {}
    recs = data.get("decisions", data) if isinstance(data, dict) else data
    by_id = {r["id"]: r for r in recs if isinstance(r, dict) and r.get("id")}
    n_t = n_d = 0
    for page in (SITE / "court-decisions" / "d").glob("*/index.html"):
        d = by_id.get(page.parent.name)
        if not d:
            continue
        s = page.read_text(encoding="utf-8")
        m = TITLE_RE.search(s)
        if not m or "data-full=" in m.group("attrs"):
            continue
        full = H.unescape(re.sub(r"\s+", " ", m.group("t"))).strip()
        tm = re.search(r"(\((?P<c>[^()]+?)(?:,\s*\d{4})?\))\s*(?:·[^·]*)?$", full)
        country = tm.group("c") if tm else ""
        tail = tm.group(1) if tm else ""
        s2 = s
        if tail:
            core = re.sub(r"\s*·\s*Institute for Migrant Rights.*$", "", full)
            if len(core) + len(BRAND) > LIMIT:
                short = decision_title(d.get("name") or "", d.get("cite") or "", tail)
                if short:
                    s2, ch = set_title(s2, short + BRAND)
                    n_t += ch
        if country:
            s2 = set_desc(s2, decision_desc(d, country))
            n_d += 1
        if s2 != s:
            page.write_text(s2, encoding="utf-8")
    print(f"  search snippets: {n_pages} key pages, {n_corr} corridor descriptions, {n_t} decision titles, {n_d} decision descriptions")


if __name__ == "__main__":
    main()
