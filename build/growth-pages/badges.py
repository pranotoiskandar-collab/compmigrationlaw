"""Draw the "Data from IMR" partner badges (SVG) in four versions: English/Indonesian x light/dark.
PNG copies are made by render_png.js (Playwright) for sites that cannot use SVG.

2026-12-02: redrawn in the site's magazine look (cream and warm ink, the Borobudur boat icon,
the name in Libre Caslon Display, the small label in Figtree). All lettering is turned into
outlines with fontTools, so the badge looks the same on any partner site without web fonts.
Needs: pip install fonttools brotli
"""
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

from common import SITE

FONTS = SITE / "assets" / "fonts"
VERSIONS = {
    "data-from-imr": ("DATA FROM", "light"),
    "data-from-imr-dark": ("DATA FROM", "dark"),
    "data-dari-imr": ("DATA DARI", "light"),
    "data-dari-imr-dark": ("DATA DARI", "dark"),
}
LOOKS = {
    #        background, border,   label,     name,      icon tile, boat,      wave
    "light": ("#FBF6EC", "#2E2116", "#1E6B4A", "#2E2116", "#F2EADB", "#2E2116", "#1E6B4A"),
    "dark": ("#2A2119", "#5B5446", "#C9B898", "#FBF6EC", "#F2EADB", "#2E2116", "#1E6B4A"),
}


def load(name, wght=None):
    font = TTFont(FONTS / name)
    if wght and "fvar" in font:
        font = instancer.instantiateVariableFont(font, {"wght": wght})
    return font


def outline(font, text, size, x, baseline, track=0.0):
    """SVG path data for text set at font size `size`, starting at x; track in em."""
    gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
    sc, out = size / upm, []
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, x, baseline)))
        out.append(pen.getCommands())
        x += gs[g].width * sc + track * size
    return " ".join(c for c in out if c), x


def svg(top, look, caslon, figtree):
    bg, border, small, big, tile, boat, wave = LOOKS[look]
    label = "Data from IMR, Institute for Migrant Rights" if top == "DATA FROM" else "Data dari IMR, Institute for Migrant Rights"
    lab, _ = outline(figtree, top, 9.5, 58, 23, track=0.16)
    name, _ = outline(caslon, "Institute for Migrant Rights", 17.5, 58, 43)
    # The site icon (Borobudur boat), drawn in a 40 x 40 tile at (8, 8): 64-unit icon scaled by 0.625.
    icon = (f'<g transform="translate(8 8) scale(.625)"><clipPath id="imr-badge-tile"><rect width="64" height="64" rx="10"/></clipPath><g clip-path="url(#imr-badge-tile)"><rect width="64" height="64" fill="{tile}"/>'
            f'<path d="M10 41 Q32 50 54 41 L51 46 Q32 54 13 46 Z" fill="{boat}"/>'
            f'<path d="M30 40 L24 12 L39 37 Z" fill="{boat}"/><path d="M34 40 L42 18 L47 38 Z" fill="{boat}"/>'
            f'<path d="M7 49 H57" stroke="{boat}" stroke-width="1.6"/>'
            f'<path d="M4 56 Q12 52 20 56 T36 56 T52 56 T68 56" stroke="{wave}" stroke-width="2.2" fill="none"/></g></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="264" height="56" viewBox="0 0 264 56" role="img" aria-label="{label}">
<title>{label}</title>
<rect x="0.5" y="0.5" width="263" height="55" rx="3" fill="{bg}" stroke="{border}"/>
{icon}
<path fill="{small}" d="{lab}"/>
<path fill="{big}" d="{name}"/>
</svg>
"""


def build():
    caslon = load("libre-caslon-display-latin.woff2")
    figtree = load("figtree-latin.woff2", wght=700)
    for name, (top, look) in VERSIONS.items():
        (SITE / "partners" / "badge" / f"{name}.svg").write_text(svg(top, look, caslon, figtree), encoding="utf-8")
    print("wrote", len(VERSIONS), "badges")


if __name__ == "__main__":
    build()
