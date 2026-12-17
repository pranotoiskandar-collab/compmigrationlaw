"""Write the IndexNow page list for this build (last step of the Netlify build).

IndexNow lets the site tell Bing (and Yandex, Seznam, Naver) the moment a page is new
or changed, instead of waiting for their crawlers. Google does not use IndexNow.

This step writes two files into the published site:

* /indexnow/build.txt     the Git commit of this build (a few bytes, so the GitHub
                           workflow can check cheaply when the new version is live)
* /indexnow/manifest.json  every address in sitemap.xml with a short fingerprint of
                           its page, so the workflow can tell which pages changed
                           since the last published version

The fingerprint ignores things that change on every build without the reader seeing
a different page: today's date and the ?v=... version tags on stylesheets, scripts
and icons. The workflow .github/workflows/indexnow.yml does the sending; the key
file (the long hex name ending in .txt at the site root) proves the site is ours.

Run after every other build step (see netlify.toml).
"""
import datetime
import hashlib
import json
import os
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parents[1] / "site"
BASE = "https://theimr.org"

today = datetime.date.today()
DATE_FORMS = {
    today.isoformat(),
    f"{today.day} {today:%B %Y}",
    f"{today:%B} {today.day}, {today.year}",
}
VERSION_TAG = re.compile(r"\?v=[A-Za-z0-9_.-]+")


def page_file(path):
    """The file Netlify serves for an address path such as /court-decisions/ or /people.html."""
    target = SITE / path.lstrip("/")
    if path.endswith("/"):
        target = target / "index.html"
    elif not target.suffix:
        target = target / "index.html"
    return target


def fingerprint(file):
    text = file.read_text(encoding="utf-8", errors="replace")
    for d in DATE_FORMS:
        text = text.replace(d, "")
    text = VERSION_TAG.sub("", text)
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
pages = {}
missing = 0
for url in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", sitemap):
    if not url.startswith(BASE + "/"):
        continue
    path = url[len(BASE):]
    file = page_file(path)
    if file.is_file():
        pages[path] = fingerprint(file)
    else:
        missing += 1

build = os.environ.get("COMMIT_REF", "local")
out = SITE / "indexnow"
out.mkdir(exist_ok=True)
(out / "manifest.json").write_text(json.dumps({"build": build, "pages": pages}, separators=(",", ":")), encoding="utf-8")
(out / "build.txt").write_text(build + "\n", encoding="utf-8")
print(f"indexnow: {len(pages)} pages fingerprinted ({missing} sitemap addresses without a file), build {build[:10]}")
