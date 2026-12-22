"""Exports the lettering as plain data, so the daily chart needs no font tools."""
import json
import os

from fontTools.pens.svgPathPen import SVGPathPen

from . import sources
from .lettering import _font

CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,'%–-"


def export():
    out = {}
    for weight in (400, 700):
        _, glyphs, _, upem = _font(weight)
        from fontTools.ttLib import TTFont
        cmap = TTFont(sources.FONT).getBestCmap()
        table = {}
        for ch in CHARS:
            g = glyphs[cmap[ord(ch)]]
            pen = SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
            g.draw(pen)
            table[ch] = [round(g.width), pen.getCommands()]
        out[str(weight)] = table
    out["upem"] = upem
    with open(os.path.join(sources.ROOT, "data", "alphabet.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
