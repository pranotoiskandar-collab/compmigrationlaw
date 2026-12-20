"""Give every sitemap address the date its page last changed in the repository.

Runs as the last build step before tools/indexnow_manifest.py, after every other
step that adds addresses (some add them without a <lastmod>).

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
import datetime
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
BASE = "https://theimr.org"
today = datetime.date.today().isoformat()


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


SKIP_TOP = {"id", "api", "embed", "tw", "app", "press"}


def missing_entries(xml):
    """Indexable pages and /materials/ PDFs that have no <loc> in the sitemap."""
    have = set(re.findall(r"<loc>([^<]+)</loc>", xml))
    found = []
    for f in sorted(SITE.rglob("*.html")):
        rel = f.relative_to(SITE).as_posix()
        if rel.split("/")[0] in SKIP_TOP or rel in ("404.html", "offline.html"):
            continue
        head = f.read_text(encoding="utf-8", errors="ignore")[:6000]
        if re.search(r'name="robots"[^>]*noindex', head) or 'http-equiv="refresh"' in head:
            continue
        url = f"{BASE}/" + (rel[: -len("index.html")] if rel.endswith("index.html") else rel)
        if url not in have:
            found.append((url, "site/" + rel))
    for f in sorted((SITE / "materials").rglob("*.pdf")):
        rel = f.relative_to(SITE).as_posix()
        url = f"{BASE}/{rel}"
        if url not in have:
            found.append((url, "site/" + rel))
    return found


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

    xml = re.sub(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", fix, xml)

    def add_date(m):
        global changed
        changed += 1
        return f"<loc>{m.group(1)}</loc><lastmod>{dates.get(page_file(m.group(1))) or today}</lastmod></url>"

    xml = re.sub(r"<loc>([^<]+)</loc>\s*</url>", add_date, xml)
    extra = missing_entries(xml)
    lines = "".join(f"  <url><loc>{u}</loc><lastmod>{dates.get(f) or today}</lastmod></url>\n" for u, f in extra)
    xml = xml.replace("</urlset>", lines + "</urlset>")
    path.write_text(xml, encoding="utf-8")
    print(f"  sitemap lastmod: {changed} addresses moved to their last change date, {len(extra)} missing addresses added")
