"""Ink-wash (shan shui) style hills banner, warm palette. Usage: python3 inkhills.py OUT.svg SEED"""
import math, random, sys

out = sys.argv[1]
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
random.seed(seed)
W, H = 2400, 340
INK = "#2E2116"


def ridge(base, amp, peaks, rough, x0=0, x1=W, step=6):
    pts = []
    ph = [random.uniform(0, 6.28) for _ in range(4)]
    for x in range(x0, x1 + step, step):
        t = x / W
        y = base
        for cx, h, w in peaks:
            y -= h * math.exp(-((x - cx) / w) ** 2)
        y -= amp * (0.5 * math.sin(t * 9 + ph[0]) + 0.3 * math.sin(t * 23 + ph[1]) + 0.2 * math.sin(t * 57 + ph[2]))
        y += random.uniform(-rough, rough)
        pts.append((x, y))
    return pts


def path(pts):
    d = "M%d,%d " % (pts[0][0], H)
    d += " ".join("L%.1f,%.1f" % p for p in pts)
    d += " L%d,%d Z" % (pts[-1][0], H)
    return d


def peaks_for(xs, hmin, hmax, wmin, wmax):
    return [(x + random.uniform(-40, 40), random.uniform(hmin, hmax), random.uniform(wmin, wmax)) for x in xs]

layers = [
    # base, amp, peaks, rough, opacity
    (250, 6, peaks_for([1500, 1640, 1760, 1900, 2050], 120, 200, 45, 95) + peaks_for([250, 420], 60, 110, 60, 110), 0.8, 0.16),
    (275, 8, peaks_for([700, 820, 960, 2200, 2330], 90, 160, 40, 90), 1.0, 0.30),
    (300, 8, peaks_for([1150, 1290, 1380, 120], 70, 120, 50, 100), 1.4, 0.48),
    (335, 4, peaks_for([1980, 2120, 2260, 380, 520], 40, 75, 35, 80), 1.8, 0.70),
]
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="xMaxYMax slice">',
       '<defs>',
       '<filter id="brush" x="-5%" y="-20%" width="110%" height="140%">'
       f'<feTurbulence type="fractalNoise" baseFrequency="0.012 0.09" numOctaves="3" seed="{seed}" result="n"/>'
       '<feDisplacementMap in="SourceGraphic" in2="n" scale="14" xChannelSelector="R" yChannelSelector="G"/></filter>',
       '<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/>'
       '<feColorMatrix values="0 0 0 0 0.18  0 0 0 0 0.13  0 0 0 0 0.09  0 0 0 0.05 0"/></filter>']
for i, (*_, op) in enumerate(layers):
    svg.append(f'<linearGradient id="g{i}" x1="0" y1="0" x2="0" y2="1">'
               f'<stop offset="0" stop-color="{INK}" stop-opacity="{op}"/>'
               f'<stop offset=".45" stop-color="{INK}" stop-opacity="{op*0.55:.3f}"/>'
               f'<stop offset="1" stop-color="{INK}" stop-opacity="0"/></linearGradient>')
svg.append('</defs>')
svg.append(f'<rect width="{W}" height="{H}" fill="#F7F0E3"/>')
svg.append('<linearGradient id="mist" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#F7F0E3" stop-opacity=".95"/><stop offset="1" stop-color="#F7F0E3" stop-opacity="0"/></linearGradient>')
for i, (base, amp, peaks, rough, op) in enumerate(layers):
    pts = ridge(base, amp, peaks, rough)
    svg.append(f'<path d="{path(pts)}" fill="url(#g{i})" filter="url(#brush)"/>')
    svg.append(f'<rect x="0" y="{base-70}" width="{W}" height="{H-base+70}" fill="url(#mist)"/>')
    # dry-brush outline along the crest
    crest = " ".join("%s%.1f,%.1f" % ("M" if k == 0 else "L", x, y) for k, (x, y) in enumerate(pts))
    svg.append(f'<path d="{crest}" fill="none" stroke="{INK}" stroke-opacity="{min(1, op + 0.15):.2f}" '
               f'stroke-width="{0.8 + i * 0.5:.1f}" stroke-linecap="round" filter="url(#brush)"/>')
# a few pines on the nearest ridge
for cx, by in [(2090, 285), (2118, 280), (2150, 288), (470, 290), (500, 294)]:
    by += random.uniform(-4, 4)
    hgt = random.uniform(28, 44)
    svg.append(f'<path d="M{cx},{by} L{cx},{by-hgt}" stroke="{INK}" stroke-width="2.2" stroke-opacity=".75" filter="url(#brush)"/>')
    for k in range(5):
        yy = by - hgt + k * hgt / 5.5
        wdt = 5 + k * 3.2
        svg.append(f'<path d="M{cx-wdt:.1f},{yy+4:.1f} Q{cx},{yy-3:.1f} {cx+wdt:.1f},{yy+4:.1f}" fill="none" stroke="{INK}" '
                   f'stroke-width="2.6" stroke-opacity=".7" stroke-linecap="round" filter="url(#brush)"/>')
# birds
for bx, byy in [(1180, 70), (1215, 58), (1240, 76)]:
    svg.append(f'<path d="M{bx},{byy} q8,-7 14,0 q6,-7 14,0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-opacity=".6"/>')
# vermilion seal (rust from the Clinic box)
svg.append('<g transform="translate(2290,40)"><rect width="46" height="46" rx="4" fill="#8F4422" opacity=".88" filter="url(#brush)"/>'
           '<text x="23" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="17" fill="#F7F0E3" letter-spacing="1">IMR</text></g>')
svg.append(f'<rect width="{W}" height="{H}" filter="url(#paper)"/>')
svg.append('</svg>')
open(out, "w").write("\n".join(svg))
print("wrote", out)
