from PyQt6.QtWidgets import (QTableWidgetItem, QVBoxLayout,  QDialog, QPushButton, QTableWidget)
from PyQt6.QtGui import QIcon
from main.utils.DbOperation import DBOperation
from main.components.CategoryCombo import CategoryCombo
from main.config import load_font
from logger_config import logger
from resource import resource_path # type: ignore


class ArrivageEdit(QDialog):
    def __init__(self, base_dir, db_file):
        super().__init__()
        self.base_dir = base_dir
        self.db_file = db_file

        icon = resource_path("main/icons/logo.png")
        icon = QIcon(icon)
        self.setWindowIcon(icon)
        
        self.setWindowTitle("Modifier un arrivage")
        self.setFixedSize(300,150)
        self.main_layout = QVBoxLayout()
        self.setupUi()
        self.setLayout(self.main_layout)
    def setupUi(self):
        cats = DBOperation(self.db_file).retrieve_categories()
        cats = [cat[0] for cat in cats] # type: ignore
        self.categories = CategoryCombo(cats)
        self.main_layout.addWidget(self.categories)

        self.table = QTableWidget()
        self.table.setFont(load_font("poppins",12))
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Arrivage", "Button"])
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.main_layout.addWidget(self.table)
    def refresh_table(self):
        try:
            categorie = self.categories.currentText()
            arrivages = list(DBOperation(self.db_file).retrieve_arrivage(categorie)) # type: ignore
            self.table.setRowCount(len(arrivages))
            for i, arrivage in enumerate(reversed(arrivages)):
                self.table.setItem(i, 0, QTableWidgetItem(arrivage[0])) # type: ignore
                edit_btn = QPushButton("Edit")
                edit_btn.clicked.connect(lambda _, a=arrivage[0]: self.edit_arrivage(a)) # type: ignore
                self.table.setCellWidget(i, 1, edit_btn)
        except Exception as e:
            logger.error(f"Error refreshing arrivage edit table: {e}")