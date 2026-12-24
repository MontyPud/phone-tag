# Numbered refill-lives QR cards for Phone Tag, one A4 page each.
import qrcode
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import sys
out = sys.argv[1]
W, H = A4
c = canvas.Canvas(out, pagesize=A4)
c.setTitle('Phone Tag QR pick-ups: numbered refill points'); c.setAuthor('Phone Tag')
for n in range(1, 10):
    code = f'PT:REFILL-LIVES-{n}'
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=1); q.add_data(code); q.make(fit=True)
    mtx = q.get_matrix(); k = len(mtx)
    size = 118 * mm; cell = size / k; x0 = (W - size) / 2; y0 = 52 * mm
    c.setFont('Helvetica-Bold', 40); c.drawCentredString(W / 2, H - 45 * mm, 'REFILL LIVES')
    c.setFont('Helvetica-Bold', 96); c.drawCentredString(W / 2, H - 82 * mm, str(n))
    c.setFont('Helvetica', 12)
    c.drawCentredString(W / 2, H - 94 * mm, 'Scan with your gun to get all 3 lives back, even if you are out.')
    c.drawCentredString(W / 2, H - 101 * mm, f'Where you scan it, it shows on everyone\u2019s map as refill point {n}.')
    c.setFillColorRGB(0, 0, 0)
    for r in range(k):
        for col in range(k):
            if mtx[r][col]: c.rect(x0 + col * cell, y0 + (k - 1 - r) * cell, cell + 0.2, cell + 0.2, stroke=0, fill=1)
    c.setFont('Helvetica', 8); c.setFillColorRGB(0.45, 0.45, 0.45)
    c.drawCentredString(W / 2, 25 * mm, f'Code: {code}  \u00b7  Phone Tag pick-up  \u00b7  print at any size, keep it flat and unshiny  \u00b7  each number once')
    c.showPage()
c.save()
