from PyQt6.QtWidgets import QDialog, QLabel, QVBoxLayout, QHBoxLayout, QComboBox, QToolButton, QMessageBox
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QFont, QIcon, QCursor
from main.config import (GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, BACKGROUND_COLOR, DANGER_BTN_BG, 
                         DANGER_BTN_BG_HOVER, load_font)
from resource import resource_path
from main.utils.DbOperation import DBOperation
from main.components.CategoryCombo import CategoryCombo
from logger_config import logger

class ArrivageDelete(QDialog):
    def __init__(self, db_file, refresh_func):
        super().__init__()
        self.db_file = db_file
        self.refresh_func = refresh_func

        self.setStyleSheet(f"background-color: {BACKGROUND_COLOR};")
        self.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))
        self.setWindowTitle("Supprimer un arrivage")

        self.setFixedSize(QSize(400,200))
        self.main_layout = QVBoxLayout()
        self.setupUi()
        self.setLayout(self.main_layout)
    def setupUi(self):
        categories = DBOperation(self.db_file).retrieve_categories()
        categories = [cat[0] for cat in categories]
        arrivages = DBOperation(self.db_file).retrieve_arrivage(categories[0])
        arrivages = [arr[0] if len(arr) > 0 else "<Pas d'arrivage>" for arr in reversed(arrivages)]
        label = QLabel("Selectionnez l'arrivage à supprimer :")
        label.setFont(load_font("poppins", 12))
        label.setStyleSheet("color: #ffffff;")
        label.setFixedHeight(30)
        self.categories_combo = CategoryCombo(categories)
        self.categories_combo.currentTextChanged.connect(self.category_change)
        self.arrivages_combo = CategoryCombo(arrivages)
        self.main_layout.addWidget(label)
        self.main_layout.addWidget(self.categories_combo)
        self.main_layout.addWidget(self.arrivages_combo)
        btn_layout = QHBoxLayout()
        self.delete_btn = QToolButton()
        self.delete_btn.setText("Supprimer")
        self.delete_btn.setFont(load_font("poppins",11))
        self.delete_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.delete_btn.setDisabled(self.arrivages_combo.currentText() == "<Pas d'arrivage>")
        self.delete_btn.setStyleSheet(f"""
            QToolButton {{
                background-color: {DANGER_BTN_BG};
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-size: 14px;
            }}
            QToolButton:hover {{
                background-color: {DANGER_BTN_BG_HOVER}
            }}
        """)
        btn_layout.addWidget(self.delete_btn)
        self.main_layout.addLayout(btn_layout)
        self.delete_btn.clicked.connect(self.delete_arrivage)
    def delete_arrivage(self):
        dialog = QMessageBox(self)
        dialog.setWindowTitle("Confirmation")
        dialog.setText(
            f"Êtes-vous sûr de vouloir supprimer cet arrivage ?"
        )
        dialog.setIcon(QMessageBox.Icon.Question)
        dialog.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        dialog.setStyleSheet(f"""
            QMessageBox {{
                background-color: {BACKGROUND_COLOR};
                color: white;
            }}
            QMessageBox QLabel {{
                color: white;
                font-size: 14px;
            }}
            QPushButton {{
                background-color: rgba(255, 255, 255, 30);
                color: white;
                border: 1px solid rgba(255, 255, 255, 80);
                border-radius: 8px;
                padding: 8px 20px;
                min-width: 80px;
            }}
            QPushButton:hover {{
                background-color: rgba(255, 255, 255, 50);
            }}
        """)
        reply = dialog.exec()
        if reply == QMessageBox.StandardButton.Yes:
            if DBOperation(self.db_file).delete_arrivage(self.arrivages_combo.currentText(), self.categories_combo.currentText()):
                QMessageBox.information(
                    self,
                    "Succès",
                    "Arrivage supprimé avec succès."
                )
                self.refresh_func()
                self.close()
    def category_change(self):
        cat = self.categories_combo.currentText()
        self.arrivages_combo.clear()
        arrivages = DBOperation(self.db_file).retrieve_arrivage(cat)
        try:
            arrivages = [arr[0] if len(arr) > 0 else "<Pas d'arrivage>" for arr in arrivages]
            self.arrivages_combo.addItems(arrivages)
            self.delete_btn.setDisabled(self.arrivages_combo.currentText() == "<Pas d'arrivage>")
        except Exception as e:
            logger.error(f"Error retrieving arrivages for category {cat}: {e}")
