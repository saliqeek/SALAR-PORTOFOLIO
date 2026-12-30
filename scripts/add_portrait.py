# -*- coding: utf-8 -*-
"""
Add (or replace) the real portrait + header avatar in the media manifest.

Why this is separate from optimize_assets.py: that script rebuilds
media/manifest.json from scratch by globbing public/assets/*.png. The
workspace does not keep the original PNGs for the testimonial avatars or the
50 SVG covers, so a full run would silently drop 53 manifest entries and break
every cover on the page. This script only touches the two keys it owns and
merges into the existing manifest.

Run:  python3 scripts/add_portrait.py
"""
import base64
import io
import json
import os

from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "public", "assets")
OUT = os.path.join(ROOT, "media")
MANIFEST = os.path.join(OUT, "manifest.json")

# key -> (source png, widths, webp quality)
JOBS = {
    "profile":   ("profile.png",   [480, 768], 84),
    "avatar-me": ("avatar-me.png", [72, 144, 256], 86),
}


def lqip(im):
    """Tiny blurred base64 preview so the slot is never an empty rectangle."""
    small = im.copy()
    small.thumbnail((20, 20))
    small = small.filter(ImageFilter.GaussianBlur(0.6))
    buf = io.BytesIO()
    small.save(buf, "WEBP", quality=45)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


with open(MANIFEST, encoding="utf-8") as f:
    manifest = json.load(f)
before = len(manifest)

for key, (fname, widths, q) in JOBS.items():
    path = os.path.join(SRC, fname)
    if not os.path.exists(path):
        raise SystemExit(f"missing source: {path}")
    im = Image.open(path).convert("RGB")
    entry = {"lqip": lqip(im), "aspect": round(im.width / im.height, 4), "srcset": []}
    for w in widths:
        w = min(w, im.width)
        h = round(im.height * (w / im.width))
        out_name = f"{key}-{w}.webp"
        im.resize((w, h), Image.LANCZOS).save(
            os.path.join(OUT, out_name), "WEBP", quality=q, method=6)
        entry["srcset"].append({"w": w, "src": f"media/{out_name}"})
    entry["src"] = entry["srcset"][-1]["src"]
    manifest[key] = entry
    sizes = ", ".join(f"{s['w']}px" for s in entry["srcset"])
    print(f"{key}: {sizes}  (aspect {entry['aspect']})")

# the manifest must only ever grow here — losing a key means a broken image
assert len(manifest) >= before, "manifest shrank"
with open(MANIFEST, "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=1)
print(f"manifest: {before} -> {len(manifest)} entries")
