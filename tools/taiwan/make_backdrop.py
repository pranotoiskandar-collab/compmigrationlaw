"""Turn oto's photo into a faded pencil/ink illustration for the IMR Taiwan hero backdrop.
python3 make_backdrop.py source.jpeg out_dir"""
import sys, numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src); im = ImageOps.exif_transpose(im).convert("RGB")
im = im.resize((1600, int(1600 * im.height / im.width)), Image.LANCZOS)
g = ImageOps.grayscale(im)
g = ImageEnhance.Contrast(g).enhance(1.3)
inv = ImageOps.invert(g).filter(ImageFilter.GaussianBlur(14))
a = np.asarray(g, dtype=np.float32); b = np.asarray(inv, dtype=np.float32)
sketch = np.clip(a * 255.0 / np.maximum(255.0 - b, 1), 0, 255)       # colour dodge
sketch = 255 - (255 - sketch) * 0.9
line = (255 - sketch) / 255.0                                          # 0 paper .. 1 ink
line = np.clip((line - 0.04) * 1.6, 0, 1) ** 1.15
# soft wash from the dark masses, for an ink-wash feel
wash = (255 - np.asarray(g.filter(ImageFilter.GaussianBlur(6)), dtype=np.float32)) / 255.0
amt = np.clip(line * 0.85 + wash * 0.22, 0, 1)
paper = np.array([251, 246, 236], np.float32); ink = np.array([110, 76, 48], np.float32)  # warm sepia ink
rgb = paper * (1 - amt[..., None]) + ink * amt[..., None]
# fade out towards the left (text side) and bottom
h, w = amt.shape
xs = np.linspace(0, 1, w)[None, :]; ys = np.linspace(0, 1, h)[:, None]
fade = np.clip((xs - 0.05) / 0.55, 0, 1) * np.clip((1 - ys) / 0.25, 0, 1)
fade = fade ** 1.2 * 0.55
rgb = paper * (1 - fade[..., None]) + rgb * fade[..., None]
img = Image.fromarray(rgb.astype(np.uint8))
# take out the shop sign (a brand name): cover its disc with a soft blur of the wall around it
from PIL import ImageDraw
k = 1600 / 2016
box = [int(1210 * k), int(388 * k), int(1405 * k), int(575 * k)]
blur = img.crop([box[0] - 40, box[1] - 40, box[2] + 40, box[3] + 40]).filter(ImageFilter.GaussianBlur(28))
mask = Image.new("L", blur.size, 0); ImageDraw.Draw(mask).ellipse([40, 40, blur.size[0] - 40, blur.size[1] - 40], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(10))
img.paste(blur, (box[0] - 40, box[1] - 40), mask)
img.save(f"{out}/tw-backdrop.jpg", quality=72, optimize=True, progressive=True)
img.resize((800, int(800 * h / w)), Image.LANCZOS).save(f"{out}/tw-backdrop-800.jpg", quality=70, optimize=True, progressive=True)
