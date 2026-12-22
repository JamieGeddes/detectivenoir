"""Draw the few symbols the text fonts lack. Browsers have no system font to borrow them from.

    uv run --with fonttools tools/make_symbols.py
"""
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

MID = 350  # centre height, in line with capital letters


def polygon(points):
    pen = TTGlyphPen(None)
    pen.moveTo(points[0])
    for p in points[1:]:
        pen.lineTo(p)
    pen.closePath()
    return pen.glyph()


def disc(x, r):
    pen = TTGlyphPen(None)
    pen.moveTo((x - r, MID))
    for dx, dy in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
        end = {(-1, 1): (x, MID + r), (1, 1): (x + r, MID), (1, -1): (x, MID - r), (-1, -1): (x - r, MID)}[dx, dy]
        k = 0.4142 * r
        if dx == dy:  # leaving the top or bottom
            pen.qCurveTo((x + dx * k, MID + dy * r), (x + dx * r, MID + dy * k), end)
        else:  # leaving a side
            pen.qCurveTo((x + dx * r, MID + dy * k), (x + dx * k, MID + dy * r), end)
    pen.closePath()
    return pen.glyph()


glyphs = {
    ".notdef": (polygon([(80, 0), (80, 700), (520, 700), (520, 0)]), 600, None),
    "diamond": (polygon([(40, MID), (300, MID + 260), (560, MID), (300, MID - 260)]), 600, "◆"),
    "disc": (disc(300, 210), 600, "●"),
    "up": (polygon([(60, 90), (400, 640), (740, 90)]), 800, "▲"),
    "down": (polygon([(60, 610), (740, 610), (400, 60)]), 800, "▼"),
    "left": (polygon([(100, MID), (680, 700), (680, 0)]), 780, "◀"),
    "right": (polygon([(100, 700), (680, MID), (100, 0)]), 780, "▶"),
}
f = FontBuilder(1000, isTTF=True)
f.setupGlyphOrder(list(glyphs))
f.setupCharacterMap({ord(c): n for n, (_, _, c) in glyphs.items() if c})
f.setupGlyf({n: g[0] for n, g in glyphs.items()})
f.setupHorizontalMetrics({n: (g[1], f.font["glyf"][n].xMin) for n, g in glyphs.items()})
f.setupHorizontalHeader(ascent=750, descent=-250)
f.setupNameTable({"familyName": "Midnight Symbols", "styleName": "Regular"})
f.setupOS2(sTypoAscender=750, sTypoDescender=-250, usWinAscent=750, usWinDescent=250)
f.setupPost()
f.save("assets/fonts/Symbols.ttf")
