# -*- coding: utf-8 -*-
"""Cover art for the real, publicly listed works.

Each cover is an abstract diagram in the site's visual language — no metrics,
no invented facts. Titles come from the real project names.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "media", "covers")
MAN = os.path.join(ROOT, "media", "manifest.json")

COVERS = [
    # key, file, title, kicker, accent, accent2, motif
    # cover-p-portfolio, -tabriz-web, -tabriz-app, -tabriz-myket and -dilbil are
    # real app screenshots built by scripts/gen_project_shots.py instead.
    ("cover-p-vasl", "p-vasl", "VASL CRM", "CUSTOMER RELATIONSHIP PLATFORM", "#8b5cf6", "#d946ef", "flow"),
    ("cover-p-line", "p-line", "LINE FOLLOWER", "ROBOTICS · ELECTRONICS", "#34d399", "#22d3ee", "track"),
    ("cover-p-fire", "p-fire", "FIREFIGHTER BOT", "ROBOTICS · ELECTRONICS + MECHANICS", "#f97316", "#ef4444", "flame"),
    ("cover-p-hand", "p-hand", "ROBOTIC HAND", "ROBOTICS · CONTROL", "#4c8dff", "#8b5cf6", "hand"),
    ("cover-p-vision", "p-vision", "MACHINE VISION", "VISION · IMAGE PROCESSING", "#d946ef", "#4c8dff", "eye"),
]

MOTIF = {
    "layers": '<g transform="translate(600 350)"><path d="M0 -95 L150 -20 L0 55 L-150 -20 Z" fill="none" stroke="{a}" stroke-width="3"/><path d="M-150 25 L0 100 L150 25" fill="none" stroke="{b}" stroke-width="2.5" opacity=".8"/><path d="M-150 70 L0 145 L150 70" fill="none" stroke="{b}" stroke-width="2" opacity=".5"/><circle cx="0" cy="-20" r="18" fill="{a}"/></g>',
    "map": '<g transform="translate(600 350)" fill="none" stroke-width="3"><path d="M-170 70 L-60 -80 L50 30 L170 -70" stroke="{b}" opacity=".7"/><circle cx="-170" cy="70" r="11" fill="{a}" stroke="none"/><circle cx="-60" cy="-80" r="9" fill="{b}" stroke="none"/><circle cx="50" cy="30" r="9" fill="{b}" stroke="none"/><circle cx="170" cy="-70" r="11" fill="{a}" stroke="none"/><path d="M-60 -80 Q10 -130 170 -70" stroke="{a}" stroke-dasharray="6 10" opacity=".6"/></g>',
    "flow": '<g transform="translate(600 350)" fill="none" stroke-width="2.5"><rect x="-190" y="-70" width="120" height="70" rx="16" stroke="{a}"/><rect x="70" y="-90" width="120" height="70" rx="16" stroke="{b}"/><rect x="-40" y="60" width="120" height="70" rx="16" stroke="{b}"/><path d="M-70 -35 H70 M10 -20 V60" stroke="{a}" opacity=".7"/><circle cx="0" cy="-35" r="6" fill="{a}" stroke="none"/><circle cx="10" cy="20" r="5" fill="{b}" stroke="none"/></g>',
    "phone": '<g transform="translate(600 350)" fill="none" stroke-width="3"><rect x="-80" y="-130" width="160" height="260" rx="28" stroke="{a}"/><path d="M-50 70 H50" stroke="{b}" stroke-width="2"/><path d="M-50 -40 L0 -80 L50 -40" stroke="{b}" opacity=".8"/><circle cx="0" cy="20" r="12" fill="{a}" stroke="none"/></g>',
    "store": '<g transform="translate(600 350)" fill="none" stroke-width="3"><path d="M-130 -40 L-100 -120 H100 L130 -40 Z" stroke="{a}"/><path d="M-130 -40 H130 V130 H-130 Z" stroke="{b}" opacity=".7"/><path d="M-30 130 V40 H30 V130" stroke="{a}"/><circle cx="-85" cy="-80" r="8" fill="{a}" stroke="none"/><circle cx="85" cy="-80" r="8" fill="{b}" stroke="none"/></g>',
    "book": '<g transform="translate(600 350)" fill="none" stroke-width="3"><path d="M0 -90 C-60 -110 -140 -110 -170 -90 V110 C-140 90 -60 90 0 110 Z" stroke="{a}"/><path d="M0 -90 C60 -110 140 -110 170 -90 V110 C140 90 60 90 0 110 Z" stroke="{b}"/><path d="M0 -90 V110" stroke="{b}" opacity=".7"/><path d="M-120 -40 H-45 M-120 0 H-45 M45 -40 H120 M45 0 H120" stroke="{a}" opacity=".5" stroke-width="2"/></g>',
    "track": '<g transform="translate(600 350)" fill="none" stroke-width="3"><path d="M-200 90 C-120 -110 120 -110 200 90" stroke="{b}" opacity=".6" stroke-dasharray="4 12"/><rect x="-70" y="30" width="140" height="80" rx="18" stroke="{a}"/><circle cx="-40" cy="118" r="16" stroke="{a}"/><circle cx="40" cy="118" r="16" stroke="{a}"/><path d="M-28 70 H28" stroke="{b}"/><circle cx="0" cy="70" r="9" fill="{b}" stroke="none"/></g>',
    "flame": '<g transform="translate(600 350)" fill="none" stroke-width="3"><path d="M0 -130 C70 -60 95 -10 60 50 C40 95 15 115 0 125 C-15 115 -40 95 -60 50 C-95 -10 -70 -60 0 -130 Z" stroke="{a}"/><path d="M0 -40 C35 0 40 35 20 65 C10 82 5 90 0 96 C-5 90 -10 82 -20 65 C-40 35 -35 0 0 -40 Z" stroke="{b}"/><path d="M-150 120 H150" stroke="{b}" opacity=".5" stroke-width="2"/></g>',
    "hand": '<g transform="translate(600 350)" fill="none" stroke-width="3"><rect x="-75" y="50" width="150" height="95" rx="20" stroke="{b}"/><path d="M-70 -10 V-120 M-28 -20 V-145 M15 -20 V-135 M56 -5 V-105" stroke="{a}"/><path d="M-95 15 L-140 -20 M95 15 L140 -20" stroke="{a}" opacity=".8"/><circle cx="0" cy="95" r="12" fill="{b}" stroke="none"/></g>',
    "eye": '<g transform="translate(600 350)" fill="none" stroke-width="3"><path d="M-190 0 C-100 -110 100 -110 190 0 C100 110 -100 110 -190 0 Z" stroke="{a}"/><circle cx="0" cy="0" r="62" stroke="{b}"/><circle cx="0" cy="0" r="22" fill="{b}" stroke="none"/><path d="M-150 -110 V-70 M-150 -110 H-110 M150 -110 V-70 M150 -110 H110 M-150 110 V70 M-150 110 H-110 M150 110 V70 M150 110 H110" stroke="{a}" opacity=".6" stroke-width="2"/></g>',
}

TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#080a12"/><stop offset="1" stop-color="#05060b"/></linearGradient>
<radialGradient id="gl" cx="72%" cy="45%" r="55%"><stop offset="0" stop-color="{a}" stop-opacity=".30"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
<radialGradient id="gl2" cx="10%" cy="95%" r="55%"><stop offset="0" stop-color="{b}" stop-opacity=".18"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient>
<pattern id="gr" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0v48" fill="none" stroke="#ffffff" stroke-opacity=".05" stroke-width="1"/></pattern>
<linearGradient id="ln" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
</defs>
<rect width="1200" height="675" fill="url(#bg)"/>
<rect width="1200" height="675" fill="url(#gr)"/>
<rect width="1200" height="675" fill="url(#gl)"/>
<rect width="1200" height="675" fill="url(#gl2)"/>
<rect x="64" y="62" width="5" height="22" rx="2.5" fill="url(#ln)"/>
<text x="82" y="79" font-family="ui-monospace, 'Cascadia Mono', Consolas, monospace" font-size="15" letter-spacing="3" fill="#93a0b8">{kicker}</text>
<text x="64" y="566" font-family="'Segoe UI', 'Inter', system-ui, sans-serif" font-size="72" font-weight="700" letter-spacing="-2" fill="#f3f6fc">{title}</text>
<rect x="64" y="596" width="120" height="4" rx="2" fill="url(#ln)"/>
{motif}
</svg>
"""


def main():
    with open(MAN, encoding="utf-8") as f:
        man = json.load(f)
    os.makedirs(OUT, exist_ok=True)
    for key, fn, title, kicker, a, b, motif in COVERS:
        svg = TPL.format(kicker=kicker, title=title, a=a, b=b,
                         motif=MOTIF[motif].format(a=a, b=b))
        with open(os.path.join(OUT, fn + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)
        man[key] = {"src": "media/covers/%s.svg" % fn, "svg": True, "aspect": 1.7778}
    with open(MAN, "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
    print("covers:", len(COVERS), "manifest entries:", len(man))


if __name__ == "__main__":
    main()
