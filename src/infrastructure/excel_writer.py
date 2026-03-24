from openpyxl import Workbook
from io import BytesIO


def build_excel(stats):
    wb = Workbook()
    ws = wb.active

    ws.append(["Слово", "Всего", "По строкам"])

    for word, data in stats.items():
        ws.append([
            word,
            data["total"],
            ",".join(map(str, data["per_line"]))
        ])

    stream = BytesIO()
    wb.save(stream)
    stream.seek(0)

    return stream