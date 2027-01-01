"""
Persian OpenGraph card (1200×630).
Pillow + Raqm/HarfBuzz shapes the Persian text and applies bidi correctly.
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets-src", "fonts")
OUT = os.path.join(ROOT, "media")
os.makedirs(OUT, exist_ok=True)

W, H = 1200, 630


def fa(sz, weight="Bold"):
    return ImageFont.truetype(os.path.join(FONTS, f"Vazirmatn-{weight}.ttf"), sz)


img = Image.new("RGB", (W, H), (5, 6, 10))
d = ImageDraw.Draw(img, "RGBA")

# aurora glows (mirrored vs. the English card so the composition reads RTL)
# keep glows low + left of the RTL text column so type stays high-contrast
for cx, cy, r, col in [
    (240, 610, 380, (56, 130, 246, 6)),
    (560, 660, 400, (139, 92, 246, 6)),
    (900, 700, 340, (34, 211, 238, 4)),
]:
    for i in range(24):
        rr = r * (1 - i / 24)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)
img = img.filter(ImageFilter.GaussianBlur(46))
d = ImageDraw.Draw(img, "RGBA")

for x in range(0, W, 60):
    d.line([(x, 0), (x, H)], fill=(255, 255, 255, 7))
for y in range(0, H, 60):
    d.line([(0, y), (W, y)], fill=(255, 255, 255, 7))

# monogram, top-right for RTL reading order
cx, cy = W - 150, 130
d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], outline=(120, 160, 255, 150), width=2)
d.polygon([(cx, cy - 30), (cx + 30, cy), (cx, cy + 30), (cx - 30, cy)],
          outline=(180, 210, 255, 230))
d.polygon([(cx, cy - 15), (cx + 15, cy), (cx, cy + 15), (cx - 15, cy)],
          fill=(139, 92, 246, 200))

RIGHT = W - 92
kw = {"direction": "rtl", "language": "fa", "anchor": "ra"}

d.text((RIGHT, 246), "سالار حاویزری", font=fa(80), fill=(245, 247, 255), **kw)
d.text((RIGHT, 356), "توسعه‌دهندهٔ فول‌استک · معمار نرم‌افزار",
       font=fa(32, "Regular"), fill=(150, 163, 195), **kw)
d.text((RIGHT, 404), "فناور خلاق · حل‌کنندهٔ مسئله",
       font=fa(32, "Regular"), fill=(150, 163, 195), **kw)

d.line([(RIGHT - 208, 478), (RIGHT, 478)], fill=(99, 140, 255, 220), width=3)
d.text((RIGHT, 506), "ساختن تجربه‌های دیجیتالی که اهمیت دارند",
       font=fa(28, "Regular"), fill=(120, 135, 170), **kw)

img.save(os.path.join(OUT, "og-image-fa.webp"), "WEBP", quality=88, method=6)
img.save(os.path.join(ROOT, "og-image-fa.jpg"), "JPEG", quality=88)
print("og-image-fa: built")
