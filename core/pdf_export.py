from reportlab.pdfgen import canvas


def export_pdf(filename, title, content):

    pdf = canvas.Canvas(filename)

    pdf.setTitle(title)

    pdf.drawString(100, 800, title)

    y = 760

    for line in content:

        pdf.drawString(100, y, str(line))
        y -= 20

    pdf.save()