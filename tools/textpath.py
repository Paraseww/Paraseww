"""Text as SVG path data from a font file, so README images need no web fonts."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT_DIR = os.environ.get("FONT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"))
REG, BOLD = "Sora-400.ttf", "Sora-600.ttf"
_cache = {}


def _load(font):
    if font not in _cache:
        f = TTFont(os.path.join(FONT_DIR, font))
        _cache[font] = (f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm)
    return _cache[font]


def width(text, size, font=REG, spacing=0.0):
    gs, cmap, hmtx, upm = _load(font)
    names = [cmap.get(ord(c), cmap[ord("?")]) for c in text]
    return sum(hmtx[n][0] for n in names) * size / upm + spacing * size * (len(names) - 1)


def glyphs(text, size, x, y, font=REG, anchor="l", spacing=0.0):
    """One path per visible glyph: [(char, d)], baseline at y. anchor: l, c or r."""
    gs, cmap, hmtx, upm = _load(font)
    s = size / upm
    w = width(text, size, font, spacing)
    cx = {"l": x, "c": x - w / 2, "r": x - w}[anchor]
    out = []
    for ch in text:
        n = cmap.get(ord(ch), cmap[ord("?")])
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        d = pen.getCommands()
        if d:
            out.append((ch, d))
        cx += hmtx[n][0] * s + spacing * size
    return out


def path(text, size, x, y, font=REG, anchor="l", spacing=0.0):
    return "".join(d for _, d in glyphs(text, size, x, y, font, anchor, spacing))
