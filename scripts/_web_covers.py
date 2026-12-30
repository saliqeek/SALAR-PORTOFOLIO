# -*- coding: utf-8 -*-
"""
Cover artwork for the Web & Digital Product domain.

Same rule as the rest of the set: each cover is a diagram of *that* project.
The configurator shows a render pipeline with its fallback ladder; the
accessibility rebuild shows a real focus order walking the DOM; the AI-content
layer shows a JSON-LD tree feeding answer engines. A generic "laptop mockup"
would have told the reader nothing.

Imported by gen_covers.py — needs `xe` (the XML escaper) passed in, because a
raw '<' in an SVG text node makes the whole document unparseable.
"""
import math

from fa_svg_text import fa_text

PINK, VIOLET, BLUE = '#f472b6', '#8b5cf6', '#4c8dff'
GREEN, CYAN, DIM, INK = '#34d399', '#22d3ee', '#7d879e', '#eef1f8'
MONO = 'font-family="monospace"'


def build(xe):
    """Return {project_id: motif_fn}. Closured over the escaper."""

    def t(x, y, s, fill=DIM, size=14, anchor='start', cls=None):
        c = f' class="{cls}"' if cls else ''
        a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
        return f'<text{c} x="{x}" y="{y}" fill="{fill}" {MONO} font-size="{size}"{a}>{xe(s)}</text>'

    def box(x, y, w, h, stroke, op='.35', fill='#0a0c13', rx=12, sw=1.5):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
                f'stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"/>')

    # ───────────────────────────────────────────── atelier: render fallback ladder
    def m_atelier(r):
        """A capability ladder: WebGPU → WebGL2 → static, with the chair mesh."""
        o = []
        # wireframe product on the left — a chair reduced to its silhouette
        pts = [(250, 430), (250, 250), (300, 210), (390, 210), (390, 430)]
        o.append('<path class="drift" d="M' + ' L'.join(f'{x} {y}' for x, y in pts) +
                 f'" fill="none" stroke="{PINK}" stroke-opacity=".85" stroke-width="2.5"/>')
        for i in range(7):                      # mesh cross-section lines
            y = 225 + i * 30
            o.append(f'<line class="pulse d{(i % 6) + 1}" x1="252" y1="{y}" x2="388" y2="{y}" '
                     f'stroke="{VIOLET}" stroke-opacity=".33"/>')
        for x in (285, 320, 355):
            o.append(f'<line x1="{x}" y1="215" x2="{x}" y2="428" stroke="{VIOLET}" stroke-opacity=".22"/>')
        o.append(f'<path d="M250 430 L200 470 M390 430 L440 470" stroke="{PINK}" stroke-opacity=".6" stroke-width="2.5" fill="none"/>')
        o.append(f'<ellipse cx="320" cy="486" rx="120" ry="16" fill="{PINK}" fill-opacity=".10"/>')
        o.append(t(200, 540, 'oak / walnut / matte', DIM, 14))

        # the ladder — this is the actual engineering decision
        rungs = [('WebGPU', 'compute-shader BRDF', GREEN, True),
                 ('WebGL2', 'baked lighting', CYAN, False),
                 ('Static render', 'no GPU required', DIM, False)]
        for i, (name, sub, c, live) in enumerate(rungs):
            y = 190 + i * 116
            o.append(box(600, y, 480, 92, c, '.4' if live else '.22'))
            o.append(t(632, y + 40, name, c if live else INK, 25))
            o.append(t(632, y + 68, sub, DIM, 14))
            dot = f'<circle class="{"blink" if live else ""}" cx="1044" cy="{y + 30}" r="7" fill="{c}" fill-opacity="{".95" if live else ".28"}"/>'
            o.append(dot)
            if live:
                o.append(t(1044, y + 74, 'ACTIVE', c, 11, 'middle'))
            if i < 2:
                o.append(f'<path d="M840 {y + 92} l0 24" stroke="{DIM}" stroke-opacity=".4" stroke-dasharray="4 4"/>')
                o.append(t(852, y + 110, 'fallback', DIM, 11))
        o.append(t(600, 566, 'ONE SCENE GRAPH · THREE RENDER PATHS', PINK, 15))
        return o

    # ───────────────────────────────────────── kinetik: scroll timeline, zero JS
    def m_kinetik(r):
        """A scroll track with animation-range windows — the CSS itself, drawn."""
        o = [f'<rect x="120" y="140" width="34" height="400" rx="17" fill="#0a0c13" stroke="{DIM}" stroke-opacity=".25"/>']
        o.append(f'<rect x="120" y="140" width="34" height="400" rx="17" fill="url(#ac)" fill-opacity=".10"/>')
        # the thumb travels the track — this is scroll progress, literally
        o.append(f'<rect x="122" y="150" width="30" height="92" rx="15" fill="{PINK}" fill-opacity=".8">'
                 f'<animate attributeName="y" values="150;448;150" dur="6s" repeatCount="indefinite"/></rect>')
        o.append(t(137, 578, '0 → 100%', DIM, 13, 'middle'))

        scenes = [('cover', 0, 22), ('type in', 14, 46), ('parallax', 38, 70),
                  ('pin + hold', 60, 84), ('exit wipe', 78, 100)]
        for i, (name, a, b) in enumerate(scenes):
            y = 165 + i * 78
            x1, x2 = 250 + a * 7.6, 250 + b * 7.6
            o.append(f'<line x1="250" y1="{y + 20}" x2="1010" y2="{y + 20}" stroke="#1e2330" stroke-width="2"/>')
            o.append(f'<rect class="pulse d{i + 1}" x="{x1:.0f}" y="{y + 6}" width="{x2 - x1:.0f}" height="28" rx="14" '
                     f'fill="{[PINK, VIOLET, BLUE, CYAN, GREEN][i]}" fill-opacity=".30" '
                     f'stroke="{[PINK, VIOLET, BLUE, CYAN, GREEN][i]}" stroke-opacity=".6"/>')
            o.append(t(x1 + 14, y + 26, name, INK, 14))
            o.append(t(1030, y + 26, f'{a}–{b}%', DIM, 12))
        o.append(t(250, 596, 'animation-timeline: view()   ·   animation-range: entry 20% cover 60%', PINK, 15))
        o.append(box(760, 92, 250, 44, GREEN, '.5', rx=10))
        o.append(t(885, 121, '0 KB ANIMATION JS', GREEN, 17, 'middle'))
        return o

    # ─────────────────────────────────────────── harbor: request waterfall
    def m_harbor(r):
        """Where each part of the page is served from — the whole architecture."""
        o = []
        lanes = [('static shell', 'EDGE', 0, 120, GREEN),
                 ('catalogue (ISR)', 'EDGE', 90, 300, CYAN),
                 ('pricing', 'REGION', 260, 470, BLUE),
                 ('cart stream', 'REGION', 300, 700, VIOLET),
                 ('checkout intent', 'ORIGIN', 420, 640, PINK)]
        for i, (name, where, a, b, c) in enumerate(lanes):
            y = 170 + i * 74
            o.append(t(140, y + 24, name, INK, 15))
            o.append(t(140, y + 44, where, DIM, 11))
            x1 = 400 + a * 0.86
            w = max(28, (b - a) * 0.86)
            o.append(f'<rect x="{x1:.0f}" y="{y + 8}" width="{w:.0f}" height="30" rx="8" fill="{c}" fill-opacity=".55">'
                     f'<animate attributeName="width" values="0;{w:.0f}" dur="1.2s" begin="{i * .13:.2f}s" fill="freeze"/></rect>')
            o.append(t(x1 + w + 12, y + 30, f'{b - a} ms', c, 13))
        o.append(f'<line class="blink" x1="477" y1="150" x2="477" y2="546" stroke="{GREEN}" stroke-width="1.5" stroke-dasharray="5 5" stroke-opacity=".8"/>')
        o.append(t(487, 144, 'TTFB 89ms (p75)', GREEN, 14))
        o.append(f'<line x1="400" y1="546" x2="1080" y2="546" stroke="#1e2330" stroke-width="2"/>')
        o.append(t(400, 586, 'CATALOGUE STATIC · CART STREAMED · CHECKOUT NEVER BLOCKS ON DB', DIM, 14))
        return o

    # ─────────────────────────────────────── inclusive: focus order through DOM
    def m_inclusive(r):
        """The tab path a keyboard user actually walks, with contrast readings."""
        o = [box(120, 130, 640, 430, GREEN, '.28', rx=16)]
        o.append(t(150, 168, 'FOCUS ORDER · KEYBOARD ONLY', DIM, 14))
        stops = [('Skip to content', 160, 200), ('Nav · Accounts', 160, 262),
                 ('Nav · Transfers', 340, 262), ('Balance card', 160, 330),
                 ('Amount field', 160, 400), ('Confirm transfer', 160, 470)]
        prev = None
        for i, (label, x, y) in enumerate(stops):
            w = 26 + len(label) * 8.6
            focused = (i == 4)
            o.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="42" rx="9" fill="#10131c" '
                     f'stroke="{GREEN if focused else DIM}" stroke-opacity="{".9" if focused else ".3"}" stroke-width="{2.5 if focused else 1.2}"/>')
            if focused:                       # a visible focus ring, drawn to spec
                o.append(f'<rect class="pulse" x="{x - 5}" y="{y - 5}" width="{w + 10:.0f}" height="52" rx="12" '
                         f'fill="none" stroke="{GREEN}" stroke-width="2.5"/>')
            o.append(t(x + 14, y + 27, label, INK if focused else '#b7bfd2', 14))
            o.append(f'<circle cx="{x - 18}" cy="{y + 21}" r="11" fill="{GREEN}" fill-opacity=".16" stroke="{GREEN}" stroke-opacity=".55"/>')
            o.append(t(x - 18, y + 26, str(i + 1), GREEN, 12, 'middle'))
            if prev:
                px, py, pw = prev
                o.append(f'<path class="draw d{i}" d="M{px + pw / 2:.0f} {py + 42} C {px:.0f} {py + 60}, {x:.0f} {y - 18}, {x + w / 2:.0f} {y}" '
                         f'fill="none" stroke="{GREEN}" stroke-opacity=".4" stroke-dasharray="600"/>')
            prev = (x, y, w)

        o.append(box(800, 130, 280, 430, CYAN, '.3', rx=16))
        o.append(t(830, 168, 'CONTRAST AUDIT', DIM, 14))
        rows = [('Body / bg', '8.4:1', GREEN), ('Label / bg', '6.1:1', GREEN),
                ('Link / bg', '5.2:1', GREEN), ('Focus ring', '4.9:1', GREEN),
                ('Disabled', '3.1:1', DIM)]
        for i, (k, v, c) in enumerate(rows):
            y = 216 + i * 56
            o.append(t(830, y, k, '#b7bfd2', 14))
            o.append(t(1052, y, v, c, 16, 'end'))
            o.append(f'<line x1="830" y1="{y + 16}" x2="1052" y2="{y + 16}" stroke="#1e2330"/>')
        o.append(t(830, 524, 'WCAG 2.2 AA', GREEN, 22))
        o.append(t(120, 600, 'EN 301 549 · 0 CRITICAL AXE ISSUES · SCREEN-READER PASS', PINK, 15))
        return o

    # ─────────────────────────────────── designsys: one token, four brands
    def m_designsys(r):
        """A token flowing out to four themed renderings of the same button."""
        o = [box(90, 250, 260, 170, PINK, '.45', rx=14)]
        o.append(t(118, 292, 'tokens/color.json', DIM, 13))
        o.append(t(118, 336, 'accent.500', INK, 22))
        o.append(f'<rect x="118" y="356" width="200" height="12" rx="6" fill="url(#ac)"/>')
        o.append(t(118, 398, '1,240 tokens · 1 source', DIM, 13))

        brands = [('ARC', PINK), ('NORTH', VIOLET), ('LUMEN', BLUE), ('DELTA', CYAN)]
        for i, (name, c) in enumerate(brands):
            y = 128 + i * 118
            o.append(f'<path class="draw d{i + 1}" d="M350 335 C 470 335, 470 {y + 46}, 590 {y + 46}" '
                     f'fill="none" stroke="{c}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="500"/>')
            o.append(box(590, y, 500, 92, c, '.32'))
            o.append(t(618, y + 36, name, DIM, 13))
            # the same component, themed
            o.append(f'<rect x="618" y="{y + 46}" width="132" height="34" rx="9" fill="{c}" fill-opacity=".85"/>')
            o.append(t(684, y + 68, 'Continue', '#0a0c13', 14, 'middle'))
            o.append(f'<rect x="766" y="{y + 46}" width="132" height="34" rx="9" fill="none" stroke="{c}" stroke-opacity=".7"/>')
            o.append(t(832, y + 68, 'Cancel', c, 14, 'middle'))
            o.append(f'<circle class="pulse d{i + 1}" cx="1040" cy="{y + 46}" r="9" fill="{c}" fill-opacity=".8"/>')
            o.append(t(1040, y + 24, 'diff ✓', GREEN, 11, 'middle'))
        o.append(t(90, 600, '96 COMPONENTS · WEB + FIGMA + FLUTTER · VISUAL DIFF GATE', DIM, 14))
        return o

    # ───────────────────────────────── aiseo: JSON-LD tree feeding answer engines
    def m_aiseo(r):
        """Structured markup on the left, the engines that consume it on the right."""
        o = [box(110, 140, 470, 420, VIOLET, '.35', rx=14)]
        lines = [('{', 0, INK), ('"@context": "schema.org",', 1, DIM),
                 ('"@type": "Product",', 1, PINK), ('"name": "…",', 1, DIM),
                 ('"offers": {', 1, INK), ('"@type": "Offer",', 2, PINK),
                 ('"price": "…"', 2, DIM), ('},', 1, INK),
                 ('"aggregateRating": {', 1, INK), ('"ratingValue": "4.7"', 2, GREEN),
                 ('}', 1, INK), ('}', 0, INK)]
        for i, (ln, ind, c) in enumerate(lines):
            o.append(t(140 + ind * 26, 190 + i * 30, ln, c, 15))
        o.append(t(110, 592, 'JSON-LD · llms.txt · agent-card.json', DIM, 14))

        engines = [('Google AI Overviews', GREEN), ('ChatGPT', CYAN),
                   ('Perplexity', VIOLET), ('Bing Copilot', BLUE), ('Claude', PINK)]
        for i, (name, c) in enumerate(engines):
            y = 158 + i * 84
            o.append(f'<path class="draw d{i + 1}" d="M580 350 C 680 350, 680 {y + 30}, 780 {y + 30}" '
                     f'fill="none" stroke="{c}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="400"/>')
            o.append(box(780, y, 300, 60, c, '.3', rx=11))
            o.append(t(806, y + 37, name, INK, 15))
            o.append(f'<circle class="blink d{i + 1}" cx="1052" cy="{y + 30}" r="6" fill="{c}"/>')
        o.append(t(780, 592, '3.4× CITATIONS · 900 PAGES', PINK, 15))
        return o

    # ──────────────────────────────── bilingual: two real pages, mirrored
    def m_bilingual(r):
        """The fa page and the en page side by side, mirrored, with hreflang."""
        o = []
        for side, (x, label, rtl, c) in enumerate([(120, '/  ·  lang="fa" dir="rtl"', True, PINK),
                                                   (640, '/en  ·  lang="en" dir="ltr"', False, BLUE)]):
            o.append(box(x, 140, 440, 380, c, '.35', rx=16))
            o.append(t(x + 24, 176, label, DIM, 13))
            # a mirrored page skeleton: nav on the opposite side, text ragged the other way
            nav_x = x + 300 if rtl else x + 24
            o.append(f'<rect x="{nav_x}" y="196" width="116" height="22" rx="6" fill="{c}" fill-opacity=".55"/>')
            for i in range(5):
                w = [300, 250, 340, 190, 280][i]
                lx = x + 416 - w if rtl else x + 24
                o.append(f'<rect class="pulse d{i + 1}" x="{lx}" y="{246 + i * 38}" width="{w}" height="15" rx="7" '
                         f'fill="#b7bfd2" fill-opacity=".22"/>')
            bx = x + 276 if rtl else x + 24
            o.append(f'<rect x="{bx}" y="452" width="140" height="40" rx="10" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-opacity=".55"/>')
            if rtl:
                # Persian as outlines, not <text>: the cover's mono font stack has
                # no Arabic glyphs, so a text node lost the cursive joins and
                # rendered "ادامه" as four separate letters. See fa_svg_text.py.
                o.append(fa_text('ادامه', bx + 70, 479, 17, c, 'middle'))
            else:
                o.append(t(bx + 70, 478, 'Continue', c, 15, 'middle'))
        # the reciprocal hreflang link — the thing that makes them one site
        o.append(f'<path class="draw" d="M560 330 L640 330" stroke="{VIOLET}" stroke-width="2" stroke-dasharray="200" fill="none"/>')
        o.append(f'<path d="M566 322 L556 330 L566 338 M634 322 L644 330 L634 338" stroke="{VIOLET}" stroke-width="2" fill="none"/>')
        o.append(t(600, 306, 'hreflang', VIOLET, 13, 'middle'))
        o.append(t(120, 566, 'x-default → fa   ·   TWO CRAWLABLE PAGES, NOT A CLIENT-SIDE TOGGLE', DIM, 14))
        o.append(t(120, 596, 'Latin runs isolated · motion mirrored · logical properties throughout', DIM, 13))
        return o

    # ───────────────────────────────── realtime: frame budget under 4k signals
    def m_realtime(r):
        """Frame times against the 16.7 ms budget, plus the worker split."""
        o = [f'<line x1="130" y1="430" x2="1080" y2="430" stroke="#1e2330" stroke-width="2"/>']
        o.append(f'<line class="blink" x1="130" y1="300" x2="1080" y2="300" stroke="{PINK}" stroke-width="1.5" stroke-dasharray="6 5" stroke-opacity=".8"/>')
        o.append(t(1080, 292, '16.7 ms BUDGET', PINK, 13, 'end'))
        for i in range(46):
            ms = 9.4 + math.sin(i * 0.7) * 1.9 + math.sin(i * 0.23) * 1.4
            h = ms * 7.8
            x = 132 + i * 20.6
            o.append(f'<rect x="{x:.0f}" y="{430 - h:.0f}" width="13" height="{h:.0f}" rx="3" fill="{CYAN}" fill-opacity=".6">'
                     f'<animate attributeName="height" values="0;{h:.0f}" dur=".9s" begin="{i * .025:.2f}s" fill="freeze"/>'
                     f'<animate attributeName="y" values="430;{430 - h:.0f}" dur=".9s" begin="{i * .025:.2f}s" fill="freeze"/></rect>')
        o.append(t(130, 470, 'FRAME TIME · 60 fps SUSTAINED', DIM, 14))

        split = [('Main thread', 'input + layout only', 22, GREEN),
                 ('Canvas worker', '4,000 signals drawn', 71, CYAN),
                 ('WS decoder', 'binary → typed array', 7, VIOLET)]
        x = 130
        for i, (name, sub, pct, c) in enumerate(split):
            w = pct * 9.5
            o.append(f'<rect x="{x:.0f}" y="510" width="{w:.0f}" height="34" rx="8" fill="{c}" fill-opacity=".45" stroke="{c}" stroke-opacity=".6"/>')
            o.append(t(x + 12, 532, f'{pct}%', INK, 14))
            o.append(t(x, 572, name, c, 13))
            o.append(t(x, 592, sub, DIM, 11))
            x += w + 10
        o.append(t(130, 190, '4,000 LIVE SIGNALS', CYAN, 30))
        o.append(t(130, 216, 'OffscreenCanvas · Web Worker · WebSocket', DIM, 14))
        return o

    # ──────────────────────────────── studiofolio: shader reveal driven by scroll
    def m_studiofolio(r):
        """A displacement reveal at three scroll positions.

        The first version drew noise settling into flat lines, which resolved
        into nothing — it read as an empty state rather than a reveal. Now the
        line brightness is modulated by an image mask (an arch), so as the
        displacement dies down a recognisable form emerges from the field.
        That is what the shader actually does.
        """
        def mask(u, v):
            """Arch silhouette in normalised panel coords — the 'image'."""
            cx, base, rad = 0.5, 0.86, 0.30
            if v > base:
                return 0.0
            # rectangular legs
            if abs(u - cx) < rad and v > 0.46:
                return 1.0
            # semicircular head
            dx, dy = (u - cx), (v - 0.46)
            return 1.0 if (dx * dx + (dy * 0.86) ** 2) < rad * rad else 0.0

        o = []
        for i, (x, prog) in enumerate([(110, 0.12), (450, 0.5), (790, 0.92)]):
            o.append(box(x, 150, 300, 300, PINK, '.3', rx=14, fill='#080a12'))
            for row in range(14):
                v = (row + .5) / 14
                seg, pen = [], None
                for col in range(31):
                    u = col / 30
                    px = x + 8 + u * 284
                    amp = 20 * (1 - prog) ** 1.4
                    py = 158 + v * 284 + math.sin(col * .55 + row * .85 + prog * 5.5) * amp
                    lit = mask(u, v) > .5
                    # brightness is the image; displacement is the noise
                    on = lit and prog > .25
                    if pen != on and seg:
                        c = INK if pen else [PINK, VIOLET, BLUE][row % 3]
                        op = (.20 + prog * .75) if pen else (.30 - prog * .16)
                        w = 2.6 if pen else 1.5
                        o.append(f'<polyline points="{" ".join(seg)}" fill="none" stroke="{c}" '
                                 f'stroke-opacity="{op:.2f}" stroke-width="{w}" stroke-linecap="round"/>')
                        seg = seg[-1:]
                    pen = on
                    seg.append(f'{px:.0f} {py:.0f}')
                if seg:
                    c = INK if pen else [PINK, VIOLET, BLUE][row % 3]
                    op = (.20 + prog * .75) if pen else (.30 - prog * .16)
                    w = 2.6 if pen else 1.5
                    o.append(f'<polyline points="{" ".join(seg)}" fill="none" stroke="{c}" '
                             f'stroke-opacity="{op:.2f}" stroke-width="{w}" stroke-linecap="round"/>')
            o.append(t(x, 480, f'scroll {int(prog * 100)}%', DIM, 13))
            o.append(t(x, 504, ['noise', 'displace', 'resolve'][i], [BLUE, VIOLET, PINK][i], 15))
        o.append(f'<line x1="110" y1="540" x2="1090" y2="540" stroke="#1e2330" stroke-width="2"/>')
        o.append(f'<circle class="pulse" cx="1050" cy="540" r="8" fill="{PINK}"/>')
        o.append(t(110, 580, 'uniform float uProgress;  //  fragment shader, GLSL', DIM, 14))
        o.append(t(1090, 580, '< 200 KB JS', GREEN, 20, 'end'))
        return o

    # ─────────────────────────────────── cmsflow: edit → preview → live, no deploy
    def m_cmsflow(r):
        """The publish pipeline as an editor experiences it, with a rollback arc."""
        o = []
        steps = [('Edit', 'rich text + blocks', PINK), ('Preview', 'live, shareable URL', VIOLET),
                 ('Schedule', 'timezone aware', BLUE), ('Publish', 'ISR revalidate', CYAN),
                 ('Live', '11 s end to end', GREEN)]
        for i, (name, sub, c) in enumerate(steps):
            x = 100 + i * 202
            o.append(box(x, 210, 172, 130, c, '.35', rx=14))
            o.append(f'<circle class="pulse d{i + 1}" cx="{x + 32}" cy="248" r="13" fill="{c}" fill-opacity=".25" stroke="{c}" stroke-opacity=".7"/>')
            o.append(t(x + 32, 253, str(i + 1), c, 13, 'middle'))
            o.append(t(x + 20, 298, name, INK, 19))
            o.append(t(x + 20, 322, sub, DIM, 12))
            if i < 4:
                o.append(f'<path class="draw d{i + 1}" d="M{x + 172} 275 L{x + 202} 275" stroke="{c}" '
                         f'stroke-opacity=".6" stroke-width="2" stroke-dasharray="40" fill="none"/>')
        # rollback: the arc back, and the part everyone forgets
        o.append(f'<path d="M1000 350 C 1000 440, 180 440, 180 350" fill="none" stroke="{PINK}" '
                 f'stroke-opacity=".45" stroke-width="2" stroke-dasharray="7 6"/>')
        o.append(f'<path d="M188 358 L180 344 L172 358" fill="none" stroke="{PINK}" stroke-opacity=".7" stroke-width="2"/>')
        o.append(t(590, 462, 'ROLLBACK — restores media, not just text', PINK, 15, 'middle'))
        o.append(box(380, 500, 440, 62, GREEN, '.4', rx=12))
        o.append(t(600, 540, '0 DEVELOPER DEPLOYS PER EDIT', GREEN, 20, 'middle'))
        o.append(t(100, 150, 'EDITOR-OWNED PUBLISHING', DIM, 14))
        return o

    return {
        'atelier': m_atelier, 'kinetik': m_kinetik, 'harbor': m_harbor,
        'inclusive': m_inclusive, 'designsys': m_designsys, 'aiseo': m_aiseo,
        'bilingual': m_bilingual, 'realtime': m_realtime,
        'studiofolio': m_studiofolio, 'cmsflow': m_cmsflow,
    }
