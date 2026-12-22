"""Sets type as SVG outlines, so the lettering is identical on every device.

The face is Overpass (SIL Open Font License), a descendant of the lettering on
highway signs.
"""
import functools
import io

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from . import sources


@functools.lru_cache(None)
def _font(weight):
    tt = TTFont(sources.FONT)
    buf = io.BytesIO()
    tt.flavor = None
    tt.save(buf)
    face = hb.Face(buf.getvalue())
    font = hb.Font(face)
    font.set_variations({"wght": weight})
    return font, tt.getGlyphSet(location={"wght": weight}), tt.getGlyphOrder(), face.upem


def _shape(text, weight):
    font, glyphs, order, upem = _font(weight)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    return glyphs, order, upem, list(zip(buf.glyph_infos, buf.glyph_positions))


def width(text, size, weight=400, track=0):
    _, _, upem, run = _shape(text, weight)
    return sum(p.x_advance for _, p in run) * size / upem + track * size * max(0, len(run) - 1)


def outline(text, x, y, size, weight=400, anchor="start", track=0):
    """Path data for one line of text with its baseline at (x, y)."""
    glyphs, order, upem, run = _shape(text, weight)
    if anchor != "start":
        x -= width(text, size, weight, track) * (1 if anchor == "end" else 0.5)
    k = size / upem
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for info, pos in run:
        glyphs[order[info.codepoint]].draw(TransformPen(pen, (k, 0, 0, -k, x + pos.x_offset * k, y)))
        x += pos.x_advance * k + track * size
    return pen.getCommands()


def text(s, x, y, size, fill, weight=400, anchor="start", track=0, halo=None, extra=""):
    h = (f' stroke="{halo}" stroke-opacity=".55" stroke-width="{size * .3:.1f}" stroke-linejoin="round" '
         f'paint-order="stroke"') if halo else ""
    return f'<path d="{outline(s, x, y, size, weight, anchor, track)}" fill="{fill}"{h}{extra}/>'
