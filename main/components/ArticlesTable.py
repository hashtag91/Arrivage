from PyQt6.QtWidgets import QMessageBox, QFrame, QVBoxLayout, QToolButton
from PyQt6.QtWidgets import QHeaderView, QTableWidgetItem
from main.utils.DbOperation import DBOperation
from main.components.Details import Details
from main.components.Table import TableComponent
from main.config import load_font
import os
from logger_config import logger
from resource import resource_path
from main.utils.constants import APP_DIR
from main.config import (GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, GLASSMORPHISM_BORDER_RADIUS)

class Table(QFrame):
    def __init__(self, db_file, view_btn:QToolButton):
        super().__init__()
        self.db_file = db_file
        self.view_btn = view_btn

        self.setStyleSheet(f"""
            QFrame {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: {GLASSMORPHISM_BORDER_RADIUS};
            }}
        """)

        self.current_file_url = None
        self.view_btn.clicked.connect(self.open_current_file)

        self.mainLayout = QVBoxLayout()
        self.setupUi()
        self.setLayout(self.mainLayout)
    def setupUi(self):
        labels = ["ID","NOM","QUANTITE","LIVREE","RESTE","POIDS (KG)","P.U","TVA","Acquisition", "Categorie","Arrivage"]
        self.table = TableComponent(labels, 11)
        self.table.header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self.table.header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)

        # Masquer colonne ID (optionnel)
        self.table.setColumnHidden(0, True)
        self.table.setColumnHidden(9, True)
        self.table.setColumnHidden(10, True)
        self.table.itemDoubleClicked.connect(self.details_slot)

        self.mainLayout.addWidget(self.table)

    def refresh_table(self, categorie:str, arrivage:str):
        data = DBOperation(self.db_file).retrieve_article(categorie,arrivage)
        self.refresh_script(data)

        data1 = DBOperation(self.db_file).retrieve_doc(categorie, arrivage)
        if data1 and data1[0]:
            self.current_file_url = os.path.join(APP_DIR, f"images/{categorie}-{arrivage}-{data1[0]}")
            self.view_btn.setEnabled(True)
        else:
            self.current_file_url = None
            self.view_btn.setEnabled(False)
        
    def refresh_script(self, data):
        try:
            self.table.setRowCount(0)

            self.table.setRowCount(len(data))

            for row, item in enumerate(reversed(data)):
                self.table.setItem(row, 0, QTableWidgetItem(str(item[0])))
                self.table.setItem(row, 1, QTableWidgetItem(str(item[1])))
                self.table.setItem(row, 2, QTableWidgetItem(str(item[2])))
                self.table.setItem(row, 3, QTableWidgetItem(str(item[7])))
                self.table.setItem(row, 4, QTableWidgetItem(str(item[8])))
                self.table.setItem(row, 5, QTableWidgetItem(str(item[4])))
                self.table.setItem(row, 6, QTableWidgetItem(str(item[3])))
                self.table.setItem(row, 7, QTableWidgetItem(str(item[6])))
                self.table.setItem(row, 8, QTableWidgetItem(str(item[10])))
                self.table.setItem(row, 9, QTableWidgetItem(str(item[11])))
                self.table.setItem(row, 10, QTableWidgetItem(str(item[12])))
                """
                for col, value in enumerate(item):
                    self.table.setItem(row, col, QTableWidgetItem(str(value)))"""
        except Exception as e:
            logger.info(f"Erreur lors de la mise à jour du tableau {e}")

        
    
    def open_current_file(self):
        if self.current_file_url:
            try:
                os.startfile(self.current_file_url)
            except Exception as e:
                logger.error(f"Error opening file: {e}")
                QMessageBox.critical(self, "Erreur", "Impossible d'ouvrir le document associé à cet arrivage.")

    def details_slot(self, item):
        row = item.row()

        name = self.table.item(row, 1).text()
        categorie = self.table.item(row, 9).text()
        arrivage = self.table.item(row, 10).text()
        remain = int(self.table.item(row, 4).text())

        d = Details(db_file=self.db_file, title=name, categorie=categorie, 
                    arrivage=arrivage, remain=remain, refresh_articles=self.refresh_table)
        d.exec()


        