import os

from PyQt6.QtWidgets import (QDialog, QHBoxLayout, QHeaderView, QTableWidgetItem, QTableWidgetItem, QVBoxLayout, 
                             QLabel, QToolButton, QFileDialog, QMessageBox)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon
from main.config import BACKGROUND_COLOR, load_font
from main.components.Table import TableComponent
from resource import resource_path
from main.utils.PrintFunction import preview_table
import pandas as pd

class Details(QDialog):
    def __init__(self, details:str, data:list):
        super().__init__()
        self.details = details
        self.data = data

        self.setWindowTitle("Détails de l'article")
        self.resize(1000, 800)
        icon = QIcon(resource_path("main/icons/logo.png"))
        self.setWindowIcon(icon)
        self.main_layout = QVBoxLayout()
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.main_layout.setSpacing(15)
        self.setLayout(self.main_layout)

        btn_layout = QHBoxLayout()
        btn_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.print_btn = QToolButton()
        self.print_btn.setToolTip("Imprimer le rapport")
        self.print_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.print_btn.setIcon(QIcon(resource_path("main/icons/print.svg")))
        self.print_btn.setIconSize(QSize(22, 22))
        self.print_btn.setStyleSheet("background: transparent; border: none;")
        self.print_btn.clicked.connect(self.print_report)
        btn_layout.addWidget(self.print_btn)

        self.excel_btn = QToolButton()
        self.excel_btn.setToolTip("Exporter vers Excel")
        self.excel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.excel_btn.setIcon(QIcon(resource_path("main/icons/excel.svg")))
        self.excel_btn.setIconSize(QSize(22, 22))
        self.excel_btn.setStyleSheet("background: transparent; border: none;")
        self.excel_btn.clicked.connect(self.export_to_excel)
        btn_layout.addWidget(self.excel_btn)

        self.main_layout.addLayout(btn_layout)

        self.details_label = QLabel(self.details)
        self.details_label.setWordWrap(True)
        self.details_label.setFont(load_font("poppins",16))
        self.main_layout.addWidget(self.details_label)

        self.setStyleSheet(f"""
            QDialog {{
                background-color: {BACKGROUND_COLOR};
            }}
        """)
        labels = ["#","NOM","QUANTITE","Categorie","Arrivage","Remarque","Date"]
        self.table = TableComponent(labels, 7)
        self.table.setColumnHidden(0, True)
        self.table.header.setSectionResizeMode(5, QHeaderView.ResizeMode.Stretch)

        self.main_layout.addWidget(self.table, 1)

    def refresh_table(self):
        self.table.setRowCount(0)

        if self.data and len(self.data) > 0:
            self.table.setRowCount(len(self.data))

            for row, item in enumerate(self.data):
                self.table.setItem(row, 0, QTableWidgetItem(str(row + 1)))
                self.table.setItem(row, 1, QTableWidgetItem(str(item[1])))
                self.table.setItem(row, 2, QTableWidgetItem(str(item[4])))
                self.table.setItem(row, 3, QTableWidgetItem(str(item[2])))
                self.table.setItem(row, 4, QTableWidgetItem(str(item[3])))
                self.table.setItem(row, 5, QTableWidgetItem(str(item[5])))
                self.table.setItem(row, 6, QTableWidgetItem(str(item[6])))
            return
        self.table.setRowCount(0)

    def print_report(self):
        preview_table(self.table, self.details)
    
    def export_to_excel(self):

        df = pd.DataFrame(
            self.data,
            columns=[
                "ID", "Nom", "Catégorie",
                "Arrivage", "Quantité",
                "Remarque", "Date"
            ]
        )

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Enregistrer le rapport",
            "",
            "Excel Files (*.xlsx);;All Files (*)"
        )

        if file_path:
            if not file_path.lower().endswith(".xlsx"):
                file_path += ".xlsx"

            df.to_excel(file_path, index=False)
            QMessageBox.information(self, "Succès", "Le rapport a été exporté avec succès.")