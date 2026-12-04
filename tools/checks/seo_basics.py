#!/usr/bin/env python3
"""The three things Bing Webmaster Tools' site scan warned about (4 December 2026), checked on the
built site so they cannot come back unnoticed:

1. every <img> has alt text that is not empty (decorative pictures belong in CSS instead);
2. every page title is at most 60 characters (tools/seo_fixes.py shortens them at publish time);
3. no page is larger than 1 MB of HTML (split long lists, as tools/seo_fixes.py does for
   /court-decisions/all/). Pages over 800 KB are listed as a warning, so there is time to act.

Usage: python3 tools/checks/seo_basics.py --site site
Exits with 1 if any page breaks a rule.
"""
import argparse
import html as H
import pathlib
import re
import sys

TITLE_MAX = 60
HARD, SOFT = 1_000_000, 800_000
IMG = re.compile(r"<img\b[^>]*>", re.I)
ALT = re.compile(r"""\balt\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)
TITLE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
# Text inside <script>, <noscript> and <template> is not part of the page Bing reads as images.
SKIP = re.compile(r"<(script|template)\b.*?</\1>", re.S | re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="site")
    a = ap.parse_args()
    site = pathlib.Path(a.site)
    bad_alt, bad_title, big, warn = [], [], [], []
    for p in sorted(site.rglob("*.html")):
        raw = p.read_bytes()
        rel = p.relative_to(site).as_posix()
        s = raw.decode("utf-8", errors="replace")
        if len(raw) > HARD:
            big.append((len(raw), rel))
        elif len(raw) > SOFT:
            warn.append((len(raw), rel))
        if re.search(r'<meta[^>]+http-equiv="refresh"', s, re.I) and len(raw) < 3000:
            continue   # redirect stubs
        for tag in IMG.findall(SKIP.sub("", s)):
            m = ALT.search(tag)
            if not m or not (m.group(1) or m.group(2) or m.group(3) or "").strip():
                bad_alt.append((rel, tag[:140]))
        t = TITLE.search(s)
        if t:
            tt = H.unescape(re.sub(r"\s+", " ", t.group(1))).strip()
            if len(tt) > TITLE_MAX:
                bad_title.append((len(tt), rel, tt))
    for n, rel in warn:
        print("warning: %s is %d KB (the limit is 1,000 KB)" % (rel, n // 1000))
    for rel, tag in bad_alt[:30]:
        print("image without alt text: %s: %s" % (rel, tag))
    for n, rel, tt in bad_title[:30]:
        print("title of %d characters (max %d): %s: %s" % (n, TITLE_MAX, rel, tt))
    for n, rel in big:
        print("page too large: %s is %d KB (max 1,000 KB)" % (rel, n // 1000))
    print("seo_basics: %d images without alt text, %d titles over %d characters, %d pages over 1 MB" % (
        len(bad_alt), len(bad_title), TITLE_MAX, len(big)))
    return 1 if (bad_alt or bad_title or big) else 0


if __name__ == "__main__":
    sys.exit(main())
