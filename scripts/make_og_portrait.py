# -*- coding: utf-8 -*-
"""
Rebuild both Open Graph cards with the real portrait on the right.

An OG card is the single most-seen image of the site — it is what appears in
LinkedIn, Telegram, WhatsApp and X previews. A card with a face converts far
better than a wordmark on a gradient, so the portrait is composited in with a
soft edge fade that blends into the dark background.

Persian text is drawn with Vazirmatn through Pillow's Raqm layout engine so the
letters actually join; the Latin card uses DejaVu.

Run:  python3 scripts/make_og_portrait.py
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTRAIT = os.path.join(ROOT, "public", "assets", "profile.png")
VAZIR = os.path.join(ROOT, "assets-src", "fonts", "Vazirmatn-%s.ttf")
DEJA = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"

W, H = 1200, 630


def bg():
    """Dark aurora field matching the site's own background."""
    img = Image.new("RGB", (W, H), (5, 6, 11))
    d = ImageDraw.Draw(img, "RGBA")
    for cx, cy, r, col in [
        (240, 520, 430, (76, 141, 255, 13)),
        (880, 540, 470, (139, 92, 246, 13)),
        (600, 700, 520, (34, 211, 238, 9)),
    ]:
        for i in range(30):
            rr = r * (1 - i / 30)
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)
    img = img.filter(ImageFilter.GaussianBlur(40))
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, 7))
    for y in range(0, H, 60):
        d.line([(0, y), (W, y)], fill=(255, 255, 255, 7))
    return img


def paste_portrait(img, side):
    """Composite the portrait, faded into the background at its inner edge."""
    p = Image.open(PORTRAIT).convert("RGB")
    # cover a 470x630 slot
    slot_w, slot_h = 470, H
    scale = max(slot_w / p.width, slot_h / p.height)
    p = p.resize((round(p.width * scale), round(p.height * scale)), Image.LANCZOS)
    left = (p.width - slot_w) // 2
    p = p.crop((left, 0, left + slot_w, slot_h))

    # horizontal alpha ramp so the inner edge dissolves into the aurora
    mask = Image.new("L", (slot_w, slot_h), 255)
    md = ImageDraw.Draw(mask)
    ramp = 190
    for i in range(ramp):
        a = int(255 * (i / ramp) ** 1.35)
        x = i if side == "right" else slot_w - 1 - i
        md.line([(x, 0), (x, slot_h)], fill=a)
    # soften the top and bottom a touch as well
    x0 = W - slot_w if side == "right" else 0
    img.paste(p, (x0, 0), mask)
    return img


def card(locale):
    img = bg()
    fa = locale == "fa"
    # portrait sits on the side the text reads away from
    img = paste_portrait(img, "left" if fa else "right")
    d = ImageDraw.Draw(img, "RGBA")

    def F(sz, bold=True):
        if fa:
            return ImageFont.truetype(VAZIR % ("Bold" if bold else "Regular"), sz)
        return ImageFont.truetype(DEJA % ("-Bold" if bold else ""), sz)

    if fa:
        anchor, tx = "ra", W - 80          # right-aligned, text block on the right
        name, role1, role2 = ("سالار حاویزری",
                              "مهندس سیستم‌های نهفته · اتوماسیون صنعتی",
                              "توسعه‌دهندهٔ فول‌استک · هوش مصنوعی لبه")
        tag = "از سیلیکون تا صفحهٔ نمایش."
    else:
        anchor, tx = "la", 80
        name, role1, role2 = ("SALAR HAVIZARI",
                              "Embedded Systems · Industrial Automation",
                              "Full-Stack Development · Edge AI")
        tag = "From silicon to screen."

    d.text((tx, 214), name, font=F(64), fill=(245, 247, 255), anchor=anchor)
    d.text((tx, 312), role1, font=F(27, False), fill=(150, 163, 195), anchor=anchor)
    d.text((tx, 356), role2, font=F(27, False), fill=(150, 163, 195), anchor=anchor)
    x2 = tx - 210 if fa else tx + 210
    d.line([(tx, 424), (x2, 424)], fill=(99, 140, 255, 225), width=3)
    d.text((tx, 452), tag, font=F(28, False), fill=(126, 142, 178), anchor=anchor)

    out_jpg = os.path.join(ROOT, f"og-image{'-fa' if fa else ''}.jpg")
    img.save(out_jpg, "JPEG", quality=90)
    img.save(os.path.join(ROOT, "media", f"og-image{'-fa' if fa else ''}.webp"),
             "WEBP", quality=88, method=6)
    if not fa:                                   # the Next.js app serves this one
        img.save(os.path.join(ROOT, "public", "og-image.jpg"), "JPEG", quality=90)
    print(f"og {locale}: {os.path.getsize(out_jpg) // 1024} KB")


for loc in ("fa", "en"):
    card(loc)
