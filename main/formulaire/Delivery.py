from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLineEdit, QToolButton, QMessageBox, QLabel
from PyQt6.QtGui import QFont, QCursor, QIcon
from PyQt6.QtCore import Qt, QSize
from main.components.Date import DatePickerFrame
from main.components.SpinWithLabel import SpinWithLabel
from main.components.Button import Button
from main.utils.DbOperation import DBOperation
import os
from logger_config import logger
from resource import resource_path

class Delivery(QDialog):
    def __init__(self, db_file, name:str, categorie:str, arrivage:str, remain:int, remain_label:QLabel, 
                 refresh_deliveries, refresh_articles, new_delivery_btn:QToolButton):
        super().__init__()
        self.db_file = db_file
        self.name = name
        self.categorie = categorie
        self.arrivage = arrivage
        self.remain = remain
        self.remain_label = remain_label
        self.refresh_deliveries = refresh_deliveries
        self.refresh_articles = refresh_articles
        self.new_delivery_btn = new_delivery_btn

        self.setWindowIcon(QIcon(resource_path("main/icons/logo.jpeg")))

        self.db = DBOperation(self.db_file)

        self.setStyleSheet("""QDialog{background-color: #37598B;}""")
        self.setWindowTitle("Nouvelle livraison")
        self.setFixedSize(400,350)
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        self.setupUi()
    def setupUi(self):

        self.date_picker = DatePickerFrame()

        self.qty = SpinWithLabel("Quantité", 1)

        self.container_number = QLineEdit()
        self.container_number.setPlaceholderText("Remarque")
        self.container_number.setStyleSheet("""
            QLineEdit{
                border-radius: 6px; 
                padding: 8px;            
            }
        """)
        self.container_number.setFont(QFont("Roboto", 12))
        self.container_number.setMaximumHeight(45)

        self.fields_layout = QVBoxLayout()
        self.fields_layout.setSpacing(12)
        self.fields_layout.addWidget(self.date_picker)
        self.fields_layout.addWidget(self.qty)
        self.fields_layout.addWidget(self.container_number)
        self.main_layout.addLayout(self.fields_layout)

        self.save_btn = QToolButton()
        self.save_btn.setText("Enregistrer")
        self.save_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.save_btn.setFixedSize(QSize(100, 45))
        self.save_btn.clicked.connect(self.save_slot)
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.save_btn)

        self.main_layout.addLayout(btn_layout)

    def save_slot(self):
        date = self.date_picker.line_edit.text()
        qty = self.qty.qty.value()
        container = self.container_number.text()

        if date:
            if qty > self.remain:
                QMessageBox.critical(None, "Erreur", "La quantité de la livraison ne peut pas être supérieure à la quantité restante")
                return
            try:
                inserted = self.db.insert_delivery(self.name, self.categorie, self.arrivage, qty, container, date)
                if inserted:
                    self.refresh_deliveries()
                    self.refresh_articles(self.categorie, self.arrivage)
                    self.close()
                    self.remain_label.setText(f"Restant: {self.remain - qty}")
                    QMessageBox.information(None, "Succès","Livraison enregistrée avec succès !")
                    if (self.remain - qty) <= 0:
                        self.new_delivery_btn.setDisabled(True)
                    return
                raise ValueError("Erreur","Impossible d'insérer dans la base de données")
            except Exception as e:
                logger.error(f"Erreur survenue lors de l'insertion de la livraison")
                QMessageBox.critical(None, "Erreur", str(e))
            return
        QMessageBox.critical(None, "Erreur", "Veuillez selectionnez une date")