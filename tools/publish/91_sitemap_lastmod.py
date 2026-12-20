"""Give every sitemap address the date its page last changed in the repository.

Why: Google and Bing only trust <lastmod> when it is accurate. Many entries kept
the date they were first added (the home page said 2026-10-31 in December), so a
changed description or text did not tell search engines to look again.

How: one pass over the git history of site/ finds the last commit date of each
page file's <lastmod> becomes that date when it is newer than the one
written in sitemap.xml. Entries are never moved back in time.

Netlify may clone the repository shallowly. The step then fetches the full
history (about a minute at most); if that fails it leaves the dates as they are
and says so in the build log.
"""
import re
import subprocess
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, SITE  # noqa: E402

ROOT = SITE.parent


def git(*args, timeout=180):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=timeout)


def history_dates():
    try:
        if git("rev-parse", "--is-shallow-repository").stdout.strip() == "true":
            if git("fetch", "--unshallow", "--quiet", "origin", timeout=240).returncode != 0:
                return None
        out = git("log", "--first-parent", "-m", "--format=@%cs", "--name-only", "--no-renames", "--", "site")
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode != 0:
        return None
    dates, day = {}, None
    for line in out.stdout.splitlines():
        if line.startswith("@"):
            day = line[1:]
        elif line and line not in dates:
            dates[line] = day  # newest commit comes first
    return dates


def page_file(url):
    rel = url[len(BASE):].lstrip("/")
    if rel == "" or rel.endswith("/"):
        rel += "index.html"
    return "site/" + rel


dates = history_dates()
if dates is None:
    print("  sitemap lastmod: git history not available, dates left as they are")
else:
    path = SITE / "sitemap.xml"
    xml = path.read_text(encoding="utf-8")
    changed = 0

    def fix(m):
        global changed
        url, old = m.group(1), m.group(2)
        new = dates.get(page_file(url))
        if new and new > old:
            changed += 1
            return f"<loc>{url}</loc><lastmod>{new}</lastmod>"
        return m.group(0)

    xml = re.sub(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", fix, xml)
    path.write_text(xml, encoding="utf-8")
    print(f"  sitemap lastmod: {changed} addresses moved to their last change date")
