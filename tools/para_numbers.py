"""Number the paragraphs of the site's reading text, as on the Gulf States page (oto, December 2026).

The Gulf page ("annotated commentary" layout) puts a small number before each paragraph of
its sections: 1.1, 1.2, 2.1 ... so a reader can cite a precise passage. This step applies the
same idea to the prose of every page: introductions, analysis, method notes, statements.

Runs at publish time (see netlify.toml), AFTER warm_look.py (so the colours below are the
warm ones) and BEFORE optimize_site.py. Nothing in site/ is changed in the repository, so build
scripts need no rerun step and pages rebuilt later are numbered too.

How a paragraph is numbered
* Pages whose sections carry a numbered label (the Gulf "§ 4 · PEOPLE AND JOBS", the Roman
  "III · INTERNATIONAL LAYER" of East Asia, Southeast Asia, Countries of Origin, Domestic
  Workers, the I, II, III of the AI statement) number paragraphs within each section with the
  section's own numeral: 4.1, 4.2 ... or III.1, III.2 ... Text before the first section
  (the introduction) is not numbered, as on the Gulf page.
* Other pages number their paragraphs straight through: 1, 2, 3 ...
* The number is written into the paragraph as data-pn="..." and shown by CSS, so it is not
  part of the text: the Indonesian switch (lang.js translates text nodes) is unaffected and
  the number is the same in English and Indonesian. Each numbered paragraph also gets an id
  (para-4-2), so a passage can be linked: /gcc/#para-4-2.

What is never numbered
* Data tables, forms, menus, header and footer, lists, cards, notes (.g-note), captions,
  citation boxes, labels and eyebrows, buttons, the Legal Clinic form and its steps, and
  text written by scripts after the page loads.
* Short lines (under 40 characters), lines made mostly of links, and introductions styled as
  a lede.
* Pages listed in SKIP_PAGES (homepage, forms, thank-you pages, the Clinic, single court
  decision pages, the generated country/corridor/topic pages), and any page with fewer than
  MIN_PARAS numbered paragraphs.
* A page or element can opt out with data-pn-skip.

Idempotent. Usage:
    python3 tools/para_numbers.py [SITE_DIR] [--report]
"""
import fnmatch
import pathlib
import re
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
SITE = pathlib.Path(ARGS[0]).resolve() if ARGS else ROOT / "site"
REPORT = "--report" in sys.argv
MARK = "<!-- imr-pn -->"
MIN_PARAS = 3
MIN_CHARS = 40

# Paths relative to SITE, as glob patterns.
SKIP_PAGES = [
    "index.html",                      # homepage: teasers and charts, no running text
    "offline.html", "contact.html", "news-thanks.html", "*thanks*.html", "*/thanks/index.html",
    "app/*", "embed/*", "follow/*", "report/*", "legal-help/*", "compare/*",
    "legal-clinic/index.html", "legal-clinic/review.html", "legal-clinic/after-return.html",
    "legal-clinic/trafficking-check/*", "rights-checklist/*",
    "court-decisions/d/*", "court-decisions/highlights/*", "court-decisions/all/*",
    "people.html", "publications.html", "press/*",   # bios and book blurbs, not running text
    "databases/index.html",            # list of the databases with one-line taglines
    "countries/*", "corridors/*", "topics/*/index.html",
    "id/*",                            # generated Indonesian country, corridor and topic pages
    "assets/*", "images/*",
]

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}
NO_ANCESTOR = {"table", "form", "nav", "header", "footer", "li", "ul", "ol", "dl", "figure",
               "figcaption", "blockquote", "aside", "button", "label", "select", "summary",
               "svg", "template", "noscript", "script", "style", "pre", "dialog"}
SKIP_CLASS = re.compile(r"(^|[\s-])(g-note|note|card|cite|citeas|foot|eye|eyebrow|kicker|meta|"
                        r"toch|mono|empty|lede|sp-lang|crumb|caption|legend|imr-ai-note|ed-|"
                        r"wm-|imr-bq|tag|pill|badge|btn|stat|chart|map|tip|step|journey|warn|signup|num)", re.I)
SKIP_STYLE = re.compile(r"monospace|uppercase|font-size:\s*(1[0-4](\.\d+)?|[0-9](\.\d+)?)px", re.I)
SKIP_IDS = {"imr-research"}   # the "For researchers" box added to many pages
NUMERAL = re.compile(r"^\s*(?:§\s*(\d+)|([IVXLC]+))\s*(?:[·.:\-–]|$)")

CSS = (MARK + "<style>"
       "[data-pn]::before{content:attr(data-pn);font-family:'Figtree',system-ui,sans-serif;"
       "font-weight:500;font-size:12.5px;font-style:normal;letter-spacing:.02em;"
       "font-variant-numeric:tabular-nums;color:#5B5446;margin-right:10px}"
       "[data-pn]{scroll-margin-top:16px}"
       "[data-pn]:target{background:rgba(244,196,107,.22);box-shadow:0 0 0 6px rgba(244,196,107,.22);"
       "border-radius:2px}"
       ".g-sec .g-lead::before{content:none}"          # the Gulf page's own CSS counter
       ".g-sec .g-lead[data-pn]::before{content:attr(data-pn)}"
       "@media print{[data-pn]::before{color:#000}}"
       "</style>")


class Scan(HTMLParser):
    """Find candidate paragraphs and section labels, with their offsets in the source."""

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.lines = [0]
        for line in text.splitlines(keepends=True):
            self.lines.append(self.lines[-1] + len(line))
        self.stack = []        # (tag, attrs dict)
        self.events = []       # ("h2", None) / ("label", numeral) / ("p", info)
        self.cur = None        # open paragraph being collected
        self.label = None      # open eyebrow candidate

    def pos(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "p" and self.cur is not None:      # implicit close
            self._close_p()
        if tag in ("h1", "h2", "h3", "h4"):
            self.events.append((tag, None))
        if tag == "p" and self.cur is None:
            self.cur = {"start": self.pos(), "end_tag": self.get_starttag_text(), "attrs": a,
                        "anc": list(self.stack), "text": [], "link": [], "in_a": 0}
        if tag == "a" and self.cur is not None:
            self.cur["in_a"] += 1
        if tag not in VOID:
            self.stack.append((tag, a))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag == "a" and self.cur is not None and self.cur["in_a"]:
            self.cur["in_a"] -= 1
        if tag == "p" and self.cur is not None:
            self._close_p()
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.cur is not None:
            self.cur["text"].append(data)
            if self.cur["in_a"]:
                self.cur["link"].append(data)

    def _close_p(self):
        c, self.cur = self.cur, None
        if self.stack and self.stack[-1][0] == "p":
            self.stack.pop()
        text = " ".join("".join(c["text"]).split())
        m = NUMERAL.match(text)
        if m and len(text) < 80 and (text.isupper() or len(text) < 6 or "·" in text or "§" in text):
            self.events.append(("label", m.group(1) or m.group(2)))
            return
        c["plain"] = text
        c["linkchars"] = len(" ".join("".join(c["link"]).split()))
        self.events.append(("p", c))


def eligible(c, page_lang):
    a, text = c["attrs"], c["plain"]
    if len(text) < MIN_CHARS or not re.search(r"[.?!:;)]['’”\"]?\s*$|[.?!]\s", text):
        return False
    if c["linkchars"] > 0.5 * len(text):
        return False
    if "data-pn-skip" in a or "hidden" in a or a.get("lang"):
        return False
    if SKIP_CLASS.search(a.get("class") or "") or SKIP_STYLE.search(a.get("style") or ""):
        return False
    for tag, aa in c["anc"]:
        if tag in NO_ANCESTOR or "data-pn-skip" in aa or "hidden" in aa:
            return False
        if aa.get("id") in SKIP_IDS:
            return False
        if aa.get("role") in ("group", "dialog", "navigation", "complementary", "contentinfo",
                              "note", "alert", "status"):
            return False
        cls = aa.get("class") or ""
        if SKIP_CLASS.search(cls) and tag != "body":
            return False
        if tag == "section" and "g-note" in cls:
            return False
    return True


def plan(text):
    """Return [(offset_of_p_start_tag, start_tag_text, number)]."""
    page_lang = (re.search(r'<html[^>]*\blang="([^"]+)"', text) or [None, "en"])[1]
    s = Scan(text)
    s.feed(text)
    s.close()
    ev = s.events
    sectioned = any(e[0] == "label" and ev[i + 1][0] == "h2" for i, e in enumerate(ev[:-1]))
    out, sec, pending, card = [], None, None, False
    count = {}             # one count per language block, so EN and ID copies match
    for kind, val in s.events:
        if kind == "label":
            pending = val
        elif kind == "h2":
            # A section starts at an h2; its numeral is the label right before it, if any.
            sec, pending, card = pending, None, False
            count = {k: v for k, v in count.items() if not sectioned}
        elif kind in ("h1", "h3", "h4"):
            card, pending = bool(pending), None   # "I · ..." over an h3 labels a card: skip its text
        elif kind == "p" and card:
            card = False
        elif kind == "p" and eligible(val, page_lang):
            lang = block_lang(val, page_lang)
            if sectioned and sec is None:
                continue
            count[lang] = count.get(lang, 0) + 1
            out.append((val, f"{sec}.{count[lang]}" if sectioned else str(count[lang])))
    return out


def block_lang(c, page_lang):
    for tag, aa in reversed(c["anc"]):
        if aa.get("lang"):
            return aa["lang"]
    return page_lang


def apply(text, items):
    for c, num in sorted(items, key=lambda x: -x[0]["start"]):
        i = c["start"]
        tag = c["end_tag"]
        assert text[i:i + len(tag)] == tag, (text[i:i + 40], tag)
        add = f' data-pn="{num}"'
        if "id" not in c["attrs"]:
            add += ' id="para-' + num.replace(".", "-") + '"'
        new = tag[:2] + add + tag[2:]
        text = text[:i] + new + text[i + len(tag):]
    return text.replace("</head>", CSS + "</head>", 1)


def skipped(rel):
    return any(fnmatch.fnmatchcase(rel, p) for p in SKIP_PAGES)


def main():
    pages = done = paras = 0
    for path in sorted(SITE.rglob("*.html")):
        rel = path.relative_to(SITE).as_posix()
        if skipped(rel):
            continue
        text = path.read_text(encoding="utf-8")
        if MARK in text or "data-pn-skip" in text[:text.find("<body") + 200]:
            continue
        pages += 1
        items = plan(text)
        if len(items) < MIN_PARAS:
            continue
        path.write_text(apply(text, items), encoding="utf-8")
        done += 1
        paras += len(items)
        if REPORT:
            print(f"{rel}: {len(items)} ({items[0][1]} … {items[-1][1]})")
            for c, num in items:
                print(f"   {num:>7}  {c['plain'][:90]}")
    print(f"para_numbers: {paras} paragraphs numbered on {done} of {pages} pages checked")


if __name__ == "__main__":
    main()
