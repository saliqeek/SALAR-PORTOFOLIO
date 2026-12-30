# -*- coding: utf-8 -*-
"""
Shape Persian text into SVG path outlines.

Why this exists: an SVG <text> node containing Persian relies on whatever font
the *viewer* resolves. In the covers the font stack was monospace, which has no
Arabic glyphs — the browser fell back, lost the cursive joins, and rendered
"ادامه" as four disconnected letters in visually reversed order. On a cover
whose whole subject is Persian typography, that is the worst possible bug.

Converting to outlines removes the dependency entirely: HarfBuzz applies the
shaping (init/medi/fina forms, RTL order, kerning) here, once, at build time,
and the SVG ships the resulting curves. No webfont, no fallback, no reflow.

Usage:
    from fa_svg_text import fa_path
    d, width = fa_path('ادامه', size=22)
"""
import functools
import os

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, 'assets-src', 'fonts', 'Vazirmatn-SemiBold.ttf')


@functools.lru_cache(maxsize=4)
def _load(path):
    with open(path, 'rb') as f:
        data = f.read()
    face = hb.Face(data)
    font = hb.Font(face)
    tt = TTFont(path)
    return font, tt, face.upem


def fa_path(text, size=16, font_path=FONT):
    """Return (svg_path_data, advance_width_px) for `text` at `size` px.

    The path is emitted in a y-down coordinate system (SVG's own), with the
    origin on the text baseline at the start of the run.
    """
    font, tt, upem = _load(font_path)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()          # detects RTL + Arabic script
    hb.shape(font, buf)

    glyph_set = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / upem

    parts, x, y = [], 0.0, 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        pen = SVGPathPen(glyph_set)
        glyph_set[name].draw(pen)
        d = pen.getCommands()
        if d:
            gx = (x + pos.x_offset) * scale
            gy = (y + pos.y_offset) * scale
            # flip Y: font space is y-up, SVG is y-down
            parts.append(f'<path transform="translate({gx:.2f} {gy:.2f}) '
                         f'scale({scale:.5f} {-scale:.5f})" d="{d}"/>')
        x += pos.x_advance
        y += pos.y_advance

    return ''.join(parts), x * scale


def fa_text(text, x, y, size=16, fill='#eef1f8', anchor='start', opacity=None):
    """A drop-in replacement for an SVG <text> element, as outlines."""
    d, w = fa_path(text, size)
    dx = {'start': 0, 'middle': -w / 2, 'end': -w}[anchor]
    op = f' fill-opacity="{opacity}"' if opacity is not None else ''
    return f'<g transform="translate({x + dx:.2f} {y:.2f})" fill="{fill}"{op}>{d}</g>'


if __name__ == '__main__':
    d, w = fa_path('ادامه', 22)
    print(f'ادامه → {len(d)} chars of path data, advance {w:.1f}px')
