"""
Project covers built from the REAL app screenshots (assets-src/shots/).
The screenshots were pulled from the public repos' own store/README folders:
  tabriz-metro-website  public/images/screenshots/fa-dark-*.webp
  tabriz-metro          docs/screenshots/ldplayer/*.png
  tabriz-metro-myket    docs/store-files/myket/*.png
  DILBIL                store/screenshots/*.jpg

Each cover is a 1200x675 webp: dark backdrop + the real screenshots side by
side (or one wide screenshot, e.g. this site itself).
Run: py scripts/gen_project_shots.py
"""
import base64
import io
import json
import os

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets-src", "shots")
OUT = os.path.join(ROOT, "media", "covers")
MAN = os.path.join(ROOT, "media", "manifest.json")
W, H = 1200, 675

SHOTS = [
    # manifest key, output file, accent, screenshots
    ("cover-p-portfolio", "p-portfolio.webp", (76, 141, 255), ["portfolio.png"]),
    ("cover-p-tabriz-web", "p-tabriz-web.webp", (34, 211, 238), ["tabriz-web-home.webp", "tabriz-web-trip.webp"]),
    ("cover-p-tabriz-app", "p-tabriz-app.webp", (76, 141, 255), ["tabriz-app-home.png", "tabriz-app-stations.png"]),
    ("cover-p-tabriz-myket", "p-tabriz-myket.webp", (96, 165, 250), ["tabriz-myket-home.png", "tabriz-myket-map.png"]),
    ("cover-p-dilbil", "p-dilbil.webp", (139, 92, 246), ["dilbil-home.jpg", "dilbil-learning-path.jpg"]),
]


def lqip(im):
    small = im.copy()
    small.thumbnail((20, 20))
    small = small.filter(ImageFilter.GaussianBlur(0.6))
    buf = io.BytesIO()
    small.save(buf, "WEBP", quality=45)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def rounded_mask(size, radius):
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return mask


def paste_card(canvas, shot, box, radius=26):
    """Draw the screenshot inside box=(x, y, w, h) with a shadow and hairline."""
    x, y, w, h = box
    im = shot.copy()
    im.thumbnail((w, h), Image.LANCZOS)
    px = x + (w - im.width) // 2
    py = y + (h - im.height) // 2
    mask = rounded_mask(im.size, radius)
    # soft drop shadow
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle(
        [px, py + 14, px + im.width - 1, py + im.height + 13], radius=radius, fill=(0, 0, 0, 190))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    canvas.paste(im, (px, py), mask)
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle([px, py, px + im.width - 1, py + im.height - 1], radius=radius,
                        outline=(255, 255, 255, 46), width=2)


def backdrop(accent):
    bg = Image.new("RGB", (W, H), (8, 10, 18))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse([int(W * .52), int(-H * .55), int(W * 1.18), int(H * .9)],
              fill=tuple(int(c * .34) for c in accent))
    d.ellipse([int(-W * .22), int(H * .48), int(W * .5), int(H * 1.45)],
              fill=tuple(int(c * .10) for c in accent))
    glow = glow.filter(ImageFilter.GaussianBlur(130))
    return ImageChops.add(bg, glow)


def build(key, fn, accent, files):
    canvas = backdrop(accent).convert("RGBA")
    shots = []
    for f in files:
        p = os.path.join(SRC, f)
        if not os.path.exists(p):
            print("missing screenshot:", f)
            return None
        shots.append(Image.open(p).convert("RGB"))

    if len(shots) == 1:
        paste_card(canvas, shots[0], (40, 34, W - 80, H - 68), radius=22)
    else:
        ph = 590
        gap = 44
        thumbs = []
        for s in shots:
            s2 = s.copy()
            s2.thumbnail((10000, ph), Image.LANCZOS)
            thumbs.append(s2)
        total = sum(t.width for t in thumbs) + gap * (len(thumbs) - 1)
        x = (W - total) // 2
        y = (H - ph) // 2
        for t in thumbs:
            paste_card(canvas, t, (x, y, t.width, ph), radius=28)
            x += t.width + gap

    out = canvas.convert("RGB")
    out.save(os.path.join(OUT, fn), "WEBP", quality=84, method=6)
    # the svg placeholder for this project is no longer needed
    stale = os.path.join(OUT, fn.rsplit(".", 1)[0] + ".svg")
    if os.path.exists(stale):
        os.remove(stale)
    print(key, "->", fn, os.path.getsize(os.path.join(OUT, fn)) // 1024, "KB")
    return {"src": "media/covers/" + fn, "lqip": lqip(out), "aspect": round(W / H, 4)}


def main():
    with open(MAN, encoding="utf-8") as f:
        man = json.load(f)
    os.makedirs(OUT, exist_ok=True)
    for key, fn, accent, files in SHOTS:
        entry = build(key, fn, accent, files)
        if entry:
            man[key] = entry
    with open(MAN, "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
    print("manifest entries:", len(man))


if __name__ == "__main__":
    main()
