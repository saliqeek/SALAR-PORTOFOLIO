"""
Hero portrait + the older portrait (used in the About section).

Sources (assets-src/):
  portrait-new.png   new hero photo  -> media/profile-480.webp / profile-768.webp
  portrait-old.png   previous photo  -> media/portrait-alt-480.webp / -768.webp
Run: py scripts/gen_profile_assets.py
"""
import base64
import io
import json
import os
import shutil

from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets-src")
OUT = os.path.join(ROOT, "media")
MAN = os.path.join(OUT, "manifest.json")

PLAN = [
    # manifest key, source, output prefix, widths
    # -v2: /media/* is served immutable for a year, so the new hero photo needs
    # a fresh filename or returning visitors keep the old one.
    ("profile", "portrait-new.png", "profile-v2", [480, 768]),
    ("portrait-alt", "portrait-old.png", "portrait-alt", [480, 768]),
]


def lqip(im):
    small = im.copy()
    small.thumbnail((20, 20))
    small = small.filter(ImageFilter.GaussianBlur(0.6))
    buf = io.BytesIO()
    small.save(buf, "WEBP", quality=45)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def build(key, src_name, prefix, widths, man):
    im = Image.open(os.path.join(SRC, src_name)).convert("RGB")
    entry = {"lqip": lqip(im), "aspect": round(im.width / im.height, 4), "srcset": []}
    for w in widths:
        ww = min(w, im.width)
        h = round(im.height * (ww / im.width))
        rs = im.resize((ww, h), Image.LANCZOS)
        name = f"{prefix}-{ww}.webp"
        rs.save(os.path.join(OUT, name), "WEBP", quality=82, method=6)
        entry["srcset"].append({"w": ww, "src": f"media/{name}"})
    entry["src"] = entry["srcset"][-1]["src"]
    man[key] = entry
    print(key, "->", im.size, [v["src"] for v in entry["srcset"]])


def main():
    with open(MAN, encoding="utf-8") as f:
        man = json.load(f)
    for key, src_name, prefix, widths in PLAN:
        build(key, src_name, prefix, widths, man)
    with open(MAN, "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
    shutil.copyfile(os.path.join(SRC, "portrait-new.png"), os.path.join(SRC, "portrait-master.png"))
    shutil.copyfile(os.path.join(SRC, "portrait-new.png"), os.path.join(ROOT, "public", "assets", "profile.png"))
    print("manifest entries:", len(man))


if __name__ == "__main__":
    main()
