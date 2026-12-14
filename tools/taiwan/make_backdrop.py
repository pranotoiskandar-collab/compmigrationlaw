"""Chinese ink-wash (水墨) brush-painting version of oto's photo, for the IMR Taiwan hero backdrop.
python3 make_inkwash.py source.jpeg out_dir      (needs numpy, pillow, scipy, scikit-image)

Steps: simplify the photo into flat masses, lay graded ink washes with bleeding edges on rice paper,
then draw the main lines as calligraphic strokes (pressure-varying width, dry-brush breaks), take out
the shop sign, and fade everything into the site's paper colour.
"""
import sys
import numpy as np
from PIL import Image, ImageOps, ImageFilter
from scipy import ndimage as ndi
from skimage import filters, morphology, measure

src, out = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(7)
# v2 (Pranoto 2026-12-07: bolder, more detailed, more empty space)
BOLD, NSEG, PAD = 1.5, 320, 0.16
W = 1600
im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
im = im.resize((W, int(W * im.height / im.width)), Image.LANCZOS)
H = im.height
k = W / 2016

# 1. take out the shop sign before anything else (brand name): fill with the wall colour around it
arr = np.asarray(im).astype(np.float32)
cy, cx, ry, rx = int(482 * k), int(1308 * k), int(80 * k), int(86 * k)
yy, xx = np.ogrid[:H, :W]
disc = ((yy - cy) / ry) ** 2 + ((xx - cx) / rx) ** 2 <= 1
ring = (((yy - cy) / (ry * 1.5)) ** 2 + ((xx - cx) / (rx * 1.5)) ** 2 <= 1) & ~disc
arr[disc] = np.median(arr[ring], axis=0)
im = Image.fromarray(arr.astype(np.uint8))

# 2. graded ink washes from the dark masses (roof shadow, foliage), bled into the paper
from skimage import feature
mid = im.resize((W // 2, H // 2), Image.LANCZOS)
gm = np.asarray(ImageOps.grayscale(mid)).astype(np.float32) / 255
dark = 1 - filters.gaussian(ndi.median_filter(gm, size=7), 2.5)
def bleed(mask, sigma, rough=0.3):
    m = filters.gaussian(mask.astype(np.float32), sigma)
    noise = filters.gaussian(rng.random(m.shape), 2.0)
    return np.clip((m + (noise - 0.5) * rough - 0.42) * 2.6, 0, 1)
ds = filters.gaussian(dark, 3.5)
q0, q1 = np.quantile(ds, [0.5, 0.985])
wash = np.clip((ds - q0) / (q1 - q0), 0, 1) ** 1.35
mott = filters.gaussian(rng.random(ds.shape), 6); mott = (mott - mott.min()) / (np.ptp(mott) + 1e-6)
wash = wash * (0.55 + 0.7 * mott) * 0.62
# keep the ground mostly empty paper (留白): washes thin out below the building
ys2 = np.linspace(0, 1, wash.shape[0])[:, None]
wash *= np.clip((0.86 - ys2) / 0.22, 0.15, 1)
wash = np.asarray(Image.fromarray((np.clip(wash, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
wash = filters.gaussian(wash, 1.5)

# 3. brush lines: only the long structural edges of the building, drawn with a width that swells,
#    thins and breaks like a brush; background buildings, bikes and ground are left as empty paper
hh, ww = gm.shape
yb, xb = np.ogrid[:hh, :ww]
yb = yb / hh; xb = xb / ww
house = ((((xb - 0.48) / 0.33) ** 2 + ((yb - 0.42) / 0.42) ** 2) <= 1) & (yb > 0.04) & ~((xb < 0.29) & (yb > 0.40))          # the kiosk, not the bike rack
gs = filters.gaussian(gm, 2.0)
edges = feature.canny(gs, sigma=1.8, low_threshold=0.05, high_threshold=0.13) & house
from skimage.transform import probabilistic_hough_line
segs = probabilistic_hough_line(edges, threshold=12, line_length=26, line_gap=6, rng=3)
lines = np.zeros_like(gm)
def stroke(p0, p1, wmax):
    (x0, y0), (x1, y1) = p0, p1
    L = max(2, int(np.hypot(x1 - x0, y1 - y0) * 1.5))
    t = np.linspace(0, 1, L)
    wob = filters.gaussian(rng.normal(0, 1, L), 6) * 0.8                 # hand tremor
    nx, ny = -(y1 - y0), (x1 - x0); nn = np.hypot(nx, ny) + 1e-6; nx, ny = nx / nn, ny / nn
    w = wmax * (np.sin(np.pi * np.clip(t, 0.02, 0.98)) ** 0.45)          # thin in, full, thin out
    w += wmax * 0.5 * np.exp(-((t - 0.04) / 0.05) ** 2)                  # pressed entry (起筆)
    tone = 0.75 + 0.25 * rng.random()
    for ti, wi, d in zip(t, w, wob):
        x = x0 + (x1 - x0) * ti + nx * d; y = y0 + (y1 - y0) * ti + ny * d
        r = 0.4 + wi
        ya, yb_ = max(0, int(y - r - 1)), min(hh, int(y + r + 2)); xa, xb_ = max(0, int(x - r - 1)), min(ww, int(x + r + 2))
        if ya >= yb_ or xa >= xb_:
            continue
        sy, sx = np.ogrid[ya:yb_, xa:xb_]
        dd = np.sqrt((sy - y) ** 2 + (sx - x) ** 2)
        lines[ya:yb_, xa:xb_] = np.maximum(lines[ya:yb_, xa:xb_], np.clip(r - dd + 0.5, 0, 1) * tone)
segs.sort(key=lambda sg: -np.hypot(sg[1][0] - sg[0][0], sg[1][1] - sg[0][1]))
for sg in segs[:NSEG]:
    ln = np.hypot(sg[1][0] - sg[0][0], sg[1][1] - sg[0][1])
    stroke(sg[0], sg[1], np.clip(ln / 32, 0.9, 4.6) * BOLD * rng.uniform(0.75, 1.2))
# 4. foliage as dabbed ink dots (點葉): blots scattered over the dark tree masses outside the house
tree = (dark > np.quantile(dark, 0.6)) & ~house & (yb < 0.75)
dabs = np.zeros_like(gm)
ys_, xs_ = np.nonzero(tree)
pick = rng.choice(len(ys_), size=min(420, len(ys_)), replace=False)
for i in pick:
    y, x = ys_[i], xs_[i]
    ry, rx = rng.uniform(2.5, 6.0), rng.uniform(4.0, 11.0)
    ang = rng.uniform(-0.9, 0.9)
    y0, y1 = max(0, int(y - 14)), min(hh, int(y + 15)); x0, x1 = max(0, int(x - 14)), min(ww, int(x + 15))
    sy, sx = np.ogrid[y0:y1, x0:x1]
    dy, dx = sy - y, sx - x
    u = dx * np.cos(ang) + dy * np.sin(ang); v = -dx * np.sin(ang) + dy * np.cos(ang)
    blot = np.clip(1.3 - np.sqrt((u / rx) ** 2 + (v / ry) ** 2), 0, 1) * rng.uniform(0.25, 0.7)
    dabs[y0:y1, x0:x1] = np.maximum(dabs[y0:y1, x0:x1], blot)
dabs = filters.gaussian(dabs, 1.6)
house_big = np.asarray(Image.fromarray((house * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
# washes: also thin them out inside the house so its face stays light, and keep a soft dark edge (墨暈)
lines = np.asarray(Image.fromarray((np.clip(lines, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
streak = filters.gaussian(rng.random((H, W)), (0.7, 6.0))
streak = (streak - streak.min()) / (np.ptp(streak) + 1e-6)
dabs_big = np.asarray(Image.fromarray((np.clip(dabs, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
lines = np.maximum(lines, dabs_big * 0.9)
strokes = lines * np.clip(0.45 + streak * 1.05, 0, 1)
strokes = filters.gaussian(strokes, 0.7)
wash *= 1 - 0.45 * filters.gaussian(house_big, 20)
edge_dark = filters.sobel(wash); wash = np.clip(wash + edge_dark * 2.2, 0, 1)

# 5. rice paper and composition
paper = np.array([251, 246, 236], np.float32)
ink = np.array([46, 33, 22], np.float32)             # site ink #2E2116
fibre = filters.gaussian(rng.random((H, W)), (0.4, 3.0)) - 0.5
amt = np.clip(wash * 0.95 + strokes * 0.9 + fibre * 0.05, 0, 1)
amt = 1 - (1 - amt) ** 1.0
# empty space (留白) on the left for the headline, and soft fade at the bottom and top
xs = np.linspace(0, 1, W)[None, :]
ys = np.linspace(0, 1, H)[:, None]
fade = np.clip((1 - ys) / 0.3, 0, 1) * np.clip(ys / 0.06 + 0.4, 0, 1)
amt *= fade * 0.82
# more empty paper all round: set the drawing smaller on a wider sheet, edges dissolving
ex0 = np.linspace(0, 1, W)[None, :]; ey0 = np.linspace(0, 1, H)[:, None]
sm = lambda v: v * v * (3 - 2 * v)
amt *= sm(np.clip(ex0 / 0.22, 0, 1)) * sm(np.clip((1 - ex0) / 0.22, 0, 1)) * sm(np.clip(ey0 / 0.18, 0, 1))
ph, pw = int(H * PAD), int(W * PAD)
amt = np.pad(amt, ((ph, ph), (pw, pw)))
H2, W2 = amt.shape
ey = np.linspace(-1, 1, H2)[:, None]; ex = np.linspace(-1, 1, W2)[None, :]
fibre2 = filters.gaussian(rng.random((H2, W2)), (0.4, 3.0)) - 0.5
amt = np.clip(amt + fibre2 * 0.015, 0, 1)
H, W = H2, W2
rgb = paper * (1 - amt[..., None]) + ink * amt[..., None]
out_img = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
out_img.save(f"{out}/tw-backdrop.jpg", quality=74, optimize=True, progressive=True)
out_img.resize((800, int(800 * H / W)), Image.LANCZOS).save(f"{out}/tw-backdrop-800.jpg", quality=72, optimize=True, progressive=True)
# full-strength proof (no fade) for checking the drawing
proof = paper * (1 - np.clip(wash * 0.95 + strokes * 0.9, 0, 1)[..., None]) + ink * np.clip(wash * 0.95 + strokes * 0.9, 0, 1)[..., None]
Image.fromarray(np.clip(proof, 0, 255).astype(np.uint8)).save(f"{out}/tw-inkwash-proof.jpg", quality=80)
