"""Build data/health-care-workers/incoming/middle-east.csv from rows_gulf.py and rows_wider.py.

Usage (from the repo root): python3 -I data/health-care-workers/incoming/raw/middle-east/build.py
"""
import csv, re, runpy, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "middle-east.csv"
COLS = ["id", "region", "country_iso2", "subnational_unit", "type", "title_original", "title_en",
        "issuer_or_court", "date", "status", "url_official", "source_tier", "topics", "occupation",
        "summary_en", "notes"]
TYPES = {"law", "regulation", "guidance", "agreement", "decision", "report"}
STATUS = {"in force", "repealed", "unknown"}


def j2g(jy, jm, jd):
    """Jalali (Iranian) date to ISO Gregorian."""
    jy += 1595
    days = -355668 + 365 * jy + (jy // 33) * 8 + ((jy % 33) + 3) // 4 + jd + (31 * (jm - 1) if jm < 7 else (jm - 7) * 30 + 186)
    gy = 400 * (days // 146097); days %= 146097
    if days > 36524:
        days -= 1; gy += 100 * (days // 36524); days %= 36524
        if days >= 365: days += 1
    gy += 4 * (days // 1461); days %= 1461
    if days > 365:
        gy += (days - 1) // 365; days = (days - 1) % 365
    gd = days + 1
    ml = [31, 29 if (gy % 4 == 0 and gy % 100 != 0) or gy % 400 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    gm = 0
    while gd > ml[gm]:
        gd -= ml[gm]; gm += 1
    return f"{gy:04d}-{gm + 1:02d}-{gd:02d}"


def slug(s, n=48):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:n].rstrip("-")


def main():
    rows = []
    for f in ("rows_gulf.py", "rows_wider.py"):
        g = runpy.run_path(str(HERE / f))
        rows += g["ROWS"] + g["DECISIONS"]
    out, seen = [], set()
    for r in rows:
        (cc, sub, typ, t_orig, t_en, issuer, date, status, url, tier, topics, occ, summ, notes) = r
        assert typ in TYPES, (t_en, typ)
        assert status in STATUS, (t_en, status)
        if re.fullmatch(r"1[23]\d\d/\d\d/\d\d", date):  # Jalali
            notes = (notes + " " if notes else "") + f"Jalali date {date}."
            date = j2g(*map(int, date.split("/")))
        year = date[:4] if date else "nd"
        base = f"me-hcw-{cc.lower()}-{(slug(sub, 10) + '-') if sub else ''}{year}-{slug(t_en)}"
        rid, k = base, 2
        while rid in seen:
            rid = f"{base}-{k}"; k += 1
        seen.add(rid)
        out.append(dict(zip(COLS, [rid, "middle-east", cc, sub, typ, t_orig, t_en, issuer, date, status,
                                   url, tier, topics, occ, summ, notes])))
    out.sort(key=lambda d: (d["country_iso2"], d["subnational_unit"], d["type"] != "law", d["date"]))
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader(); w.writerows(out)
    print(f"{len(out)} rows -> {OUT}")


if __name__ == "__main__":
    main()
