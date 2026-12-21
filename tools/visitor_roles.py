"""Publish step: "Who are you visiting as?" on every page (oto, 21 December 2026).

Adds one <script> tag for /assets/roles.js to every page that has the site language switch
(/assets/lang.js). That script puts the homepage "Start here" box, the main menu and a
"Next, for you" band in order for the kind of visitor (worker or family, lawyer or NGO,
lecturer or researcher, student, government or international organisation, journalist,
supporter). What it does and why is written at the top of /assets/roles.js.

Left out: the embeddable boxes (/embed/, shown inside other websites), the press subdomain
pages (/press/) and the Clinic staff review page.

The address carries ?v=<first 10 characters of the file's hash>, so phones never keep an old
copy (see site/sw.js). Runs after geo_lang.py in the Netlify build command. Safe to run more
than once. The HTML in the repository is not changed.
Run locally: python3 tools/visitor_roles.py"""
import hashlib
import pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
JS = SITE / "assets" / "roles.js"
SKIP = ("embed/", "press/", "tw/", "legal-clinic/review.html")


def main():
    v = hashlib.sha256(JS.read_bytes()).hexdigest()[:10]
    tag = '<script src="/assets/roles.js?v=%s" defer></script>' % v
    n = 0
    for p in SITE.rglob("*.html"):
        rel = p.relative_to(SITE).as_posix()
        if rel.startswith(SKIP):
            continue
        s = p.read_text(encoding="utf-8", errors="surrogateescape")
        if "/assets/roles.js" in s or "/assets/lang.js" not in s:
            continue
        i = s.lower().find("</head>")
        if i < 0:
            continue
        p.write_text(s[:i] + tag + s[i:], encoding="utf-8", errors="surrogateescape")
        n += 1
    print("visitor_roles: role switch added to", n, "pages")


if __name__ == "__main__":
    main()
