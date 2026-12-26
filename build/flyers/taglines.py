"""IMR taglines for printed and online outreach materials (oto, 25 December 2026).

Each material carries ONE tagline, chosen for its readers, so the taglines do not compete.
It sits right under the main headline, in italic Caslon with a rust rule on the left, the same
look as the tagline on the homepage. On print, tagline 1 carries a short line under it
(oto chose "tagline + short line" for print); the website keeps the longer line.

  1  overview flyer, governments, international organisations, media kit, annual report
  2  researchers, students, volunteers
  3  law schools and universities, teaching material
  4  migrant workers, families, worker groups, field staff, country sheets
  5  supporters and funders, open data
"""
import html

TAGLINES = {
    1: {"en": ("Scattered wide, now side by side.", "We show you where, and how to read it."),
        "id": ("Dulu berserakan, kini berdampingan.", "Kami tunjukkan tempatnya, dan cara membacanya.")},
    2: {"en": ("Not missing, just unread. We help you find the thread.", ""),
        "id": ("Bukan tidak ada, hanya belum terbaca.", "")},
    3: {"en": ("Every ruling has its place. We help you find and read each case.", ""),
        "id": ("Setiap putusan ada tempatnya. Kami bantu menemukan dan membacanya.", "")},
    4: {"en": ("From many lands, the law in your hands.", ""),
        "id": ("Hukum dari banyak negara, kini di tangan anda.", "")},
    5: {"en": ("The law is out there. We map where.", ""),
        "id": ("Hukumnya nyata. Kami buatkan petanya.", "")},
}

# Which tagline each sector flyer carries (slugs as in build.py SECTORS).
SECTOR_TAGLINE = {
    "governments": 1,
    "international-organisations": 1,
    "ngos": 4,
    "workers-and-families": 4,
    "students": 2,
    "universities": 3,
}

RUST = "#8F4422"  # same rust as the homepage tagline (tools/warm_look.py .wm-slogan)

# Print (A4) style; the web style is in build.py WEB_CSS.
PRINT_CSS = (
    f".imr-tagline{{border-left:1.6pt solid {RUST};padding:.3mm 0 .5mm 3mm;margin:0 0 2.4mm}}"
    ".imr-tagline b{display:block;font-family:'Libre Caslon Display',Georgia,serif;font-style:italic;"
    "font-weight:400;font-size:13pt;line-height:1.15;color:var(--ink)}"
    ".imr-tagline span{display:block;font-family:'Libre Caslon Display',Georgia,serif;font-size:9pt;"
    "line-height:1.3;margin-top:.5mm;color:var(--ink)}"
)


def tagline_html(num, lang, cls="imr-tagline"):
    """The tagline block, or "" when num is falsy."""
    if not num:
        return ""
    text, sub = TAGLINES[num][lang]
    inner = f"<b>{html.escape(text)}</b>" + (f"<span>{html.escape(sub)}</span>" if sub else "")
    return f'<div class="{cls}">{inner}</div>'
