"""Resize bag photos for the web and compute a color swatch (hex) per variant."""
import os, json, glob, colorsys
try:
    from PIL import Image
except ImportError:
    from pil import Image

BASE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE, "static", "images", "bags")
BAGS_FILE = os.path.join(BASE, "data", "bags.json")

Image.MAX_IMAGE_PIXELS = None
SIZE = 800
QUALITY = 82


def swatch_hex(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    box = (int(w * 0.3), int(h * 0.25), int(w * 0.7), int(h * 0.75))
    im = im.crop(box).resize((80, 80))
    px = list(im.getdata())
    n = len(px)
    r = sum(p[0] for p in px) // n
    g = sum(p[1] for p in px) // n
    b = sum(p[2] for p in px) // n
    # lighten slightly so dots look nice on white cards
    r = min(255, int(r * 0.85 + 255 * 0.15))
    g = min(255, int(g * 0.85 + 255 * 0.15))
    b = min(255, int(b * 0.85 + 255 * 0.15))
    return "#{:02x}{:02x}{:02x}".format(r, g, b)


def resize(path):
    im = Image.open(path)
    im = im.convert("RGB")
    w, h = im.size
    if max(w, h) > SIZE:
        ratio = SIZE / max(w, h)
        im = im.resize((int(w * ratio), int(h * ratio)), Image.LANCZOS)
    im.save(path, "JPEG", quality=QUALITY, optimize=True, progressive=True)


with open(BAGS_FILE, encoding="utf-8") as f:
    bags = json.load(f)

for bag in bags:
    for v in bag["variants"]:
        rel = v["image"]
        path = os.path.join(BASE, rel)
        if not os.path.exists(path):
            print("MISSING", path)
            continue
        size_before = os.path.getsize(path)
        resize(path)
        sw = swatch_hex(path)
        v["swatch"] = sw
        print(f"{os.path.basename(path):14s} {size_before//1024:5d}KB -> {os.path.getsize(path)//1024:4d}KB  {sw}")

with open(BAGS_FILE, "w", encoding="utf-8") as f:
    json.dump(bags, f, ensure_ascii=False, indent=2)
print("updated", BAGS_FILE)
