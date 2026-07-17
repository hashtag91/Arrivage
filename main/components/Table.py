from PyQt6.QtWidgets import QAbstractItemView, QHeaderView, QTableWidget
from PyQt6.QtGui import QFont
from main.config import load_font

class TableComponent(QTableWidget):
    def __init__(self, labels:list[str], column_count:int):
        super().__init__()
        self.setColumnCount(column_count)
        self.setHorizontalHeaderLabels(labels)
        self.setFont(load_font("poppins",13))
        self.setStyleSheet("""
            QTableWidget {
                background-color: rgba(255, 255, 255, 15);
                border: 1px solid rgba(255, 255, 255, 40);
                border-radius: 8px;
                gridline-color: rgba(255, 255, 255, 10);
                color: white;
                selection-background-color: rgba(255, 255, 255, 50);
                selection-color: white;
                outline: 0;
            }

            QHeaderView::section {
                background-color: rgba(255, 255, 255, 20);
                color: white;
                padding: 8px;
                border: none;
                border-bottom: 1px solid rgba(255, 255, 255, 30);
                font-weight: bold;
            }

            QTableWidget::item {
                padding: 6px;
                border: none;
                background: transparent;
            }

            QTableWidget::item:selected {
                background-color: rgba(255, 255, 255, 60);
                border: none;
                color: #171717;
            }

            QTableWidget::item:hover {
                background-color: rgba(255, 255, 255, 20);
            }
        """)

        # Sélection ligne entière
        self.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        # Désactiver édition
        self.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        # Lignes alternées
        self.setAlternatingRowColors(True)

        self.header = self.horizontalHeader()
        self.header.setFont(load_font("poppins_bold",10, QFont.Weight.Bold))

        self.header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)