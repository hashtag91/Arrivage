from PyQt6.QtPrintSupport import QPrintPreviewDialog, QPrinter
from PyQt6.QtGui import QTextDocument, QIcon
from resource import resource_path

def preview_table(table, texte):
    printer = QPrinter()

    preview = QPrintPreviewDialog(printer)
    preview.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))
    preview.setWindowTitle("Aperçu avant impression")
    preview.setWindowIcon(table.windowIcon())
    preview.paintRequested.connect(
        lambda p: render_table_to_document(table, texte).print(p)
    )

    preview.exec()

def render_table_to_document(table, texte=""):
    doc = QTextDocument()

    html = f"""
    <h2>{texte}</h2>
    <table border="1" cellspacing="0" cellpadding="5" width="100%">
    """

    # Entêtes
    html += "<tr>"
    for col in range(table.columnCount()):
        html += f"<th>{table.horizontalHeaderItem(col).text()}</th>"
    html += "</tr>"

    # Données
    for row in range(table.rowCount()):
        html += "<tr>"
        for col in range(table.columnCount()):
            item = table.item(row, col)
            value = item.text() if item else ""
            html += f"<td>{value}</td>"
        html += "</tr>"

    html += "</table>"

    doc.setHtml(html)
    return doc