"""Builds the Shwari Agents logo files (SVG) with the wordmark drawn as outlines.

Usage: python build_logo.py <path to space-grotesk-latin-600-normal.woff> <path to ...-500-normal.woff>
The mark is hand-constructed: a speech bubble (the conversation) holding an S built
from two stacked arcs (an ask, then the answer), ending in a lime dot (the reply).
"""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

INDIGO, INK, PAPER, LIME, MUTED = "#4B3BDB", "#14151F", "#F6F5F1", "#C8F169", "#6B6F85"


def outline(font_path, text, size, x, y, tracking=0.0):
    f = TTFont(font_path)
    upm = f["head"].unitsPerEm
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    k = size / upm
    cx, d = x, []
    for ch in text:
        name = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[name].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        d.append(pen.getCommands())
        cx += hmtx[name][0] * k + tracking * size
    return " ".join(d)


def mark(tile, s_col, dot):
    # Bubble: rounded tile plus a small tail, optically centred on the S.
    return f"""<g>
  <rect x="8" y="6" width="84" height="76" rx="26" fill="{tile}"/>
  <path d="M26 74 L19 95 L47 79 Z" fill="{tile}" stroke="{tile}" stroke-width="4" stroke-linejoin="round"/>
  <path d="M63 31 A13 13 0 1 0 50 44 A13 13 0 1 1 42.5 67.65" fill="none" stroke="{s_col}" stroke-width="8.5" stroke-linecap="round"/>
  <circle cx="36.5" cy="57" r="4.9" fill="{dot}"/>
</g>"""


def lockup(bg, tile, s_col, dot, word, sub, font600, font500):
    w1 = outline(font600, "Shwari", 60, 120, 62)
    w2 = outline(font500, "AGENTS", 14, 123, 90, tracking=0.34)
    rect = f'<rect width="440" height="112" fill="{bg}"/>' if bg else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 112" role="img" aria-label="Shwari Agents">
{rect}
<g transform="translate(0 5)">{mark(tile, s_col, dot)}</g>
<path d="{w1}" fill="{word}"/>
<path d="{w2}" fill="{sub}"/>
</svg>
"""


def mark_only(bg, tile, s_col, dot, pad=0):
    rect = f'<rect width="100" height="100" fill="{bg}"/>' if bg else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Shwari Agents">
{rect}
{mark(tile, s_col, dot)}
</svg>
"""


if __name__ == "__main__":
    f600, f500 = sys.argv[1], sys.argv[2]
    out = {
        "shwari-agents-logo.svg": lockup(None, INDIGO, PAPER, LIME, INK, MUTED, f600, f500),
        "shwari-agents-logo-dark.svg": lockup(INK, INDIGO, PAPER, LIME, PAPER, "#A9ACC4", f600, f500),
        "shwari-agents-logo-mono.svg": lockup(None, INK, PAPER, PAPER, INK, INK, f600, f500),
        "shwari-mark.svg": mark_only(None, INDIGO, PAPER, LIME),
        "shwari-mark-dark.svg": mark_only(INK, INDIGO, PAPER, LIME),
    }
    for name, svg in out.items():
        open(name, "w", encoding="utf-8").write(svg)
        print("wrote", name)
