# Phone Tag: full-page player codes for printing on T-shirts (code v3, players 1-18).
# Landscape: one A4 landscape page per player, code 281 x 184 mm. Portrait (26 Dec, for T-shirt sites that can't resize
# or rotate): one A4 portrait page per player, filled top to bottom with two copies of the code, stripes still running
# across, each 200 x 133 mm (unit 8.3 mm, 1.5x as wide as tall: a code can't be taller than its width allows), with a white
# gap of 3 units between them (wider than any stripe, so the two can't be read as one) holding the player number.
# On each page: the code on a white background, and the player number small in the
# bottom-right corner so people can tell the shirts apart. Fonts are embedded (print shops ask for that).
# Makes one PDF per player in print/shirts/ and one PDF with all 18 pages.
import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HNE, NW, HGUARD = 7, 3, 3            # 7 stripes, 3 of them wide; black guards 3 units, top and bottom


def rev(m):
    return sum(1 << (HNE - 1 - i) for i in range(HNE) if m >> i & 1)


def codes():                          # the same table as the game: one entry per player, the smaller of a pattern and its mirror
    seen, a = set(), []
    for m in range(128):
        if bin(m).count('1') != NW or m == 42:
            continue
        k = min(m, rev(m))
        if k not in seen:
            seen.add(k); a.append(k)
    adj = lambda m: sum(1 for i in range(HNE - 1) if m >> i & 1 and m >> (i + 1) & 1)
    return sorted(a, key=lambda m: (adj(m), m))


CODES = codes()
assert CODES == [21, 37, 41, 69, 73, 11, 13, 19, 22, 25, 26, 35, 38, 49, 67, 7, 14, 28], CODES


def widths(pid):                      # top to bottom: black guard, white, black, ... white, black guard (in units)
    m = CODES[pid - 1]
    return [HGUARD] + [2 if m >> i & 1 else 1 for i in range(HNE)] + [HGUARD]


LAYOUTS = {   # page size, stripe unit, code width, gap above the code
    'landscape': (landscape(A4), 11.5 * mm, 281 * mm, 7 * mm),
    'portrait': (A4, 8.3 * mm, 200 * mm, 3.2 * mm),
}

pdfmetrics.registerFont(TTFont('DejaVuBold', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))


def page(c, pid, layout):
    (PW, PH), UNIT, CODE_W, TOP = LAYOUTS[layout]
    c.setFillColorRGB(1, 1, 1); c.rect(0, 0, PW, PH, stroke=0, fill=1)     # white background (prints white on a coloured shirt)
    x0 = (PW - CODE_W) / 2
    y = PH - TOP
    copies = 1 if layout == 'landscape' else 2
    GAP = 3 * UNIT
    for k in range(copies):
        if k: y -= GAP
        for i, w in enumerate(widths(pid)):
            h = w * UNIT
            y -= h
            if i % 2 == 0:                                                 # guards and every other stripe are black
                c.setFillColorRGB(0, 0, 0); c.rect(x0, y, CODE_W, h, stroke=0, fill=1)
        if k == 0: gap_mid = y - GAP / 2
    # the player number, small, at the right: under the code (landscape) or in the gap between the two (portrait)
    c.setFillColorRGB(0, 0, 0); c.setFont('DejaVuBold', 26)
    c.drawRightString(x0 + CODE_W, (6.5 * mm) if layout == 'landscape' else (gap_mid - 3.3 * mm), str(pid))
    c.setTitle(f'Phone Tag player {pid}')


def build(out_dir, layout):
    size = LAYOUTS[layout][0]
    tag, sub = ('', 'shirts') if layout == 'landscape' else (' portrait', 'shirts-portrait')
    os.makedirs(os.path.join(out_dir, sub), exist_ok=True)
    allc = canvas.Canvas(os.path.join(out_dir, f'T-shirt codes v3 A4{tag} players 1-18.pdf'), pagesize=size, initialFontName='DejaVuBold', initialFontSize=26)
    allc.setTitle(f'Phone Tag T-shirt codes{tag}, players 1-18')
    for pid in range(1, len(CODES) + 1):
        one = canvas.Canvas(os.path.join(out_dir, sub, f'T-shirt code{tag} player {pid:02d}.pdf'), pagesize=size, initialFontName='DejaVuBold', initialFontSize=26)
        page(one, pid, layout); one.showPage(); one.save()
        page(allc, pid, layout); allc.showPage()
    allc.save()


if __name__ == '__main__':
    import sys
    for layout in (sys.argv[1:] or ['landscape', 'portrait']):
        build(os.path.dirname(os.path.abspath(__file__)), layout)
