from openpyxl import Workbook


def export_excel(filename, data):

    wb = Workbook()

    ws = wb.active
    ws.title = "Hasil Erlang B"

    for row in data:
        ws.append(row)

    wb.save(filename)