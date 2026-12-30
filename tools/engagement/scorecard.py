"""Weekly engagement scorecard for theimr.org, read from the public GoatCounter dashboard.

The measures, the cleaning rules and how to read the chance ranges are set out in
docs/engagement-measurement.md. No sign-in is needed: the dashboard is public.

    python3 tools/engagement/scorecard.py                  # the last full week, Monday to Sunday
    python3 tools/engagement/scorecard.py 2026-12-16        # the 7 days starting on that date
    python3 tools/engagement/scorecard.py 2026-12-16 --out scorecard.md

Dates are days in the dashboard's time zone (Dubai). Every count is a GoatCounter "visit": the first view of
a page, or the first time an event fired, in one visit.
"""
import argparse
import datetime as dt
import html
import json
import math
import re
import time
import urllib.parse
import urllib.request

BASE = "https://theimr.goatcounter.com"
names = {}  # location code -> name, filled by widget()

# Engagement events, in ladder order (docs/engagement-measurement.md, "The engagement ladder").
EVENTS = [
    ("Read 30 seconds", "event/read/30s"),
    ("Read 3 minutes", "event/read/3m"),
    ("Scrolled half way", "event/scroll/50"),
    ("Scrolled to 90%", "event/scroll/90"),
    ("Downloads", "event/download/"),
    ("Database tools", "event/tool/"),
    ("Ask IMR questions", "event/ask/"),
    ("Trafficking checks started", "event/trafficking-check/start"),
    ("Official or other website opened", "event/out/"),
    ("Searches with results", "event/search/found"),
    ("Searches with no results", "event/search/none"),
    ("Phone number tapped", "event/help/tel"),
    ("WhatsApp link tapped", "event/help/wa"),
    ("Email address tapped", "event/help/mail"),
    ("\"This page helped\": yes", "event/helpful/yes"),
    ("\"This page helped\": no", "event/helpful/no"),
    ("Suggestions sent (read them in Netlify > Forms > page-suggestion)", "event/helpful/suggested"),
    ("\"Who are you?\" chosen", "event/role/"),
    ("Page not found", "event/404"),
]
USE = ["event/download/", "event/tool/", "event/ask/", "event/trafficking-check/start", "event/out/"]
HELP = ["event/help/tel", "event/help/wa", "event/help/mail"]
FORMS = [("Legal Clinic forms sent", "/legal-clinic/thanks"), ("Volunteer forms sent", "/volunteer/thanks"), ("Work with us forms sent", "/support/thanks")]
SPAM_REFS = ("aocr.org",)       # sources that send visits but never link to us (cleaning rule 3)
TEAM_COUNTRY = "AE"             # cleaning rule 2: mostly Pranoto's own visits
SWARM_DAY = 200                 # cleaning rule 5: more court decision pages than this in one day = crawler


def get(path, **q):
    url = BASE + path + "?" + urllib.parse.urlencode(q)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read().decode("utf-8")
        except Exception:  # noqa: BLE001 - retry on any network error, then give up loudly
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def _total(start, end, flt):
    t = re.sub(r"<[^>]+>", " ", get("/", **{"period-start": start, "period-end": end, "filter": flt}))
    m = re.search(r"out of\s+([\d\s,\u202f\u00a0]+)\s+visits", t)
    return int(re.sub(r"\D", "", m.group(1))) if m else 0


_base = {}


def total(start, end, flt):
    """All visits that match a filter (terms are ANDed), e.g. 'is:pageview /report'.

    GoatCounter drops a filter that matches no page it has ever seen and then shows everything, so a
    result equal to the unfiltered total (or to the page-view total) means: nothing matched."""
    if (start, end) not in _base:
        _base[(start, end)] = {_total(start, end, ""), _total(start, end, "is:pageview")}
    n = _total(start, end, flt)
    if flt not in ("", "is:pageview") and n in _base[(start, end)]:
        return 0
    return n


def widget(n, start, end, flt="", key="", pages=8):
    """Rows (name, count) of a dashboard widget: 2 sources, 3 campaigns, 6 locations."""
    rows, offset = [], 0
    for _ in range(pages):
        q = {"widget": n, "period-start": start, "period-end": end, "total": 1000, "offset": offset}
        if flt:
            q["filter"] = flt
        if key:
            q["key"] = key
        h = json.loads(get("/load-widget", **q)).get("html", "")
        found = re.findall(r'<div[^>]*data-key="([^"]*)"[^>]*>(.*?)</div>', h, re.S)
        if not found:
            break
        for k, row in found:
            m = re.search(r'class="col-name">(.*?)</span>\s*<span class="col-count">\s*([\d,\s]+?)\s*</span>\s*$', row, re.S)
            if not m:
                continue
            name = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))).strip() or "(unknown)"
            if n == 6:          # locations: keep the country or region code, remember its name
                names[k] = name
                name = k or name
            if any(r[0] == name for r in rows):
                continue
            rows.append((name, int(re.sub(r"\D", "", m.group(2)))))
        offset += len(found)
    return rows


def chance(n):
    """Rough range a count could move by chance alone: n plus or minus twice its square root."""
    s = 2 * math.sqrt(n)
    return f"{max(0, round(n - s))} to {round(n + s)}"


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "-"


def week(start):
    s = dt.date.fromisoformat(start)
    return s.isoformat(), (s + dt.timedelta(days=6)).isoformat()


def clean_views(s, e):
    """Page views after the five cleaning rules, and what each rule removed."""
    raw = total(s, e, "is:pageview")
    refs = widget(2, s, e, "is:pageview")
    previews = sum(c for k, c in refs if "deploy-preview" in k)
    spam = sum(c for k, c in refs if any(x in k for x in SPAM_REFS))
    team = next((c for k, c in widget(6, s, e, "is:pageview") if k == TEAM_COUNTRY), 0)
    report = total(s, e, "is:pageview /report")
    swarm, swarm_days = 0, []
    d = dt.date.fromisoformat(s)
    while d <= dt.date.fromisoformat(e):
        n = total(d.isoformat(), d.isoformat(), "is:pageview /court-decisions/d/")
        if n > SWARM_DAY:
            swarm += n
            swarm_days.append(f"{d.isoformat()} ({n})")
        d += dt.timedelta(days=1)
    removed = [("Test pages (deploy previews)", previews), ("Our team (United Arab Emirates)", team),
               ("Spam sources (" + ", ".join(SPAM_REFS) + ")", spam), ("/report page bots", report),
               ("Crawler swarms on court decision pages" + (": " + ", ".join(swarm_days) if swarm_days else ""), swarm)]
    real = max(0, raw - sum(c for _, c in removed))
    return raw, real, removed, refs


def event_counts(s, e):
    """Each event family, minus its visits from the team country."""
    out = {}
    for _, f in EVENTS:
        n = total(s, e, f)
        ae = next((c for k, c in widget(6, s, e, f, pages=3) if k == TEAM_COUNTRY), 0) if n else 0
        out[f] = max(0, n - ae)
    return out


def build(start, compare=True):
    s, e = week(start)
    raw, real, removed, refs = clean_views(s, e)
    ev = event_counts(s, e)
    listed = sum(c for _, c in refs)
    onward = max(0, raw - listed)
    use = sum(ev[f] for f in USE)
    help_n = sum(ev[f] for f in HELP)
    forms = [(name, total(s, e, "is:pageview " + p)) for name, p in FORMS]
    read30 = dict(widget(2, s, e, "event/read/30s")) if ev["event/read/30s"] else {}
    camp = widget(3, s, e, "is:pageview")
    places = widget(6, s, e, "is:pageview", pages=2)[:10]
    provinces = widget(6, s, e, "is:pageview", key="ID", pages=2)[:6]

    L = [f"# theimr.org engagement scorecard, {s} to {e} (Dubai time)", "",
         "How to read it: docs/engagement-measurement.md. A \"chance range\" is how far a count could move by chance alone; "
         "if this week's and last week's ranges overlap, treat it as no clear change.", ""]
    if compare:
        ps = (dt.date.fromisoformat(s) - dt.timedelta(days=7)).isoformat()
        _, prev_real, _, _ = clean_views(*week(ps))
        L += [f"**Real page views: {real}** (chance range {chance(real)}). Week before: {prev_real} ({chance(prev_real)}).", ""]
    else:
        L += [f"**Real page views: {real}** (chance range {chance(real)}).", ""]
    L += ["## 1. Cleaning", "", f"All page views: {raw}.", "", "| Rule | Page views removed |", "| --- | --- |"]
    L += [f"| {name} | {n} |" for name, n in removed]
    L += ["", "Rules can overlap (a team visit to a test page counts under both), so real page views are a slight undercount.", ""]
    L += ["## 2. The ladder", "", "| Step | Measure | Count | Share of real page views |", "| --- | --- | --- | --- |",
          f"| 1 Arrive | Real page views | {real} | 100% |",
          f"| 2 Read | Read 30 seconds | {ev['event/read/30s']} | {pct(ev['event/read/30s'], real)} |",
          f"| 2 Read | Read 3 minutes | {ev['event/read/3m']} | {pct(ev['event/read/3m'], real)} |",
          f"| 3 Explore | Came from another of our pages (onward) | {onward} | {pct(onward, real)} |",
          f"| 4 Use | Downloads, tools, Ask IMR, trafficking check, website opened | {use} | {pct(use, real)} |",
          f"| 5 Act | Phone, WhatsApp or email tapped | {help_n} | {pct(help_n, real)} |"]
    L += [f"| 5 Act | {name} | {n} | {pct(n, real)} |" for name, n in forms]
    L += ["", "Every event this week (team visits removed):", "", "| Event | Count | Chance range |", "| --- | --- | --- |"]
    L += [f"| {name} | {ev[f]} | {chance(ev[f])} |" for name, f in EVENTS]
    yes, no = ev["event/helpful/yes"], ev["event/helpful/no"]
    if yes + no:
        L += ["", f"\"Did this page help you?\": {pct(yes, yes + no)} yes, from {yes + no} answers."]
    L += ["", "## 3. Sources", "", "Read rate = visits from that source that read 30 seconds, divided by its page views.", "",
          "| Source | Page views | Read 30 seconds | Read rate |", "| --- | --- | --- | --- |"]
    for k, c in refs[:15]:
        r = read30.get(k, 0)
        L.append(f"| {k} | {c} | {r} | {pct(r, c)} |")
    L += [f"| Our own pages (onward clicks) | {onward} | | |", ""]
    if camp:
        L += ["Tagged-link series (utm_campaign):", "", "| Series | Page views |", "| --- | --- |"]
        L += [f"| {k} | {c} |" for k, c in camp] + [""]
    L += ["## 4. Places", "", "| Country | Page views |", "| --- | --- |"] + [f"| {names.get(k, k)} | {c} |" for k, c in places]
    if provinces:
        L += ["", "Indonesia by province:", "", "| Province | Page views |", "| --- | --- |"] + [f"| {names.get(k, k)} | {c} |" for k, c in provinces]
    L += ["", "## 5. Worth a look", ""]
    L.append(f"- Pages not found: {ev['event/404']} (find the addresses with the dashboard filter event/404).")
    L.append(f"- Searches with no results: {ev['event/search/none']} of {ev['event/search/none'] + ev['event/search/found']}.")
    L.append("- Downloads by file: dashboard filter event/download/.")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("start", nargs="?", help="first day, YYYY-MM-DD (default: last Monday a full week ago)")
    ap.add_argument("--out", help="write the scorecard to this file instead of printing it")
    ap.add_argument("--no-compare", action="store_true", help="skip the week-before figure")
    a = ap.parse_args()
    if not a.start:
        today = dt.date.today()
        a.start = (today - dt.timedelta(days=today.weekday() + 7)).isoformat()
    text = build(a.start, compare=not a.no_compare)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    else:
        print(text)


if __name__ == "__main__":
    main()
