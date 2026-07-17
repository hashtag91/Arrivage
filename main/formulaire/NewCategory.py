from PyQt6.QtWidgets import QMainWindow, QDialog, QVBoxLayout, QLineEdit, QToolButton, QMessageBox, QComboBox, QFrame, QHBoxLayout
from PyQt6.QtGui import QAction, QIcon
from PyQt6.QtCore import Qt, QSize
from resource import resource_path
from main.utils.DbOperation import DBOperation
from logger_config import logger
from main.config import (load_font, GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, BACKGROUND_COLOR, 
                         SAVE_BTN_BG, SAVE_BTN_BG_HOVER)

class NewCategory(QDialog):
    def __init__(self, db_file, combo:QComboBox):
        super().__init__()
        self.db_file = db_file
        self.combo = combo
        self.setWindowTitle("Nouvelle Categorie")
        self.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))
        self.setFixedSize(350, 150)

        self.setStyleSheet(f"""
            QDialog{{
                background-color: {BACKGROUND_COLOR};
            }}
        """)

        frame_line = QFrame()
        frame_line.setStyleSheet(f"""
                                 background-color: {GLASSMORPHISM_BACKGROUND_COLOR}; 
                                 border: {GLASSMORPHISM_BORDER}; 
                                border-radius: 6px;""")
        frame_line.setContentsMargins(2,2,2,2)
        frame_line.setFixedHeight(50)
        self.category_input = QLineEdit()
        self.category_input.setStyleSheet("background: transparent; border: none; color: #ffffff")
        self.category_input.setPlaceholderText("Nom de la categorie")
        self.category_input.setFont(load_font("poppins",12))

        frame_layout = QVBoxLayout()
        frame_layout.addWidget(self.category_input)
        frame_line.setLayout(frame_layout)        

        save_button = QToolButton()
        save_button.setText("Enregistrer")
        save_button.setFont(load_font("poppins",12))
        save_button.setStyleSheet(f"""
            QToolButton{{
                background-color: {SAVE_BTN_BG};
                border-radius: 6px;
                color: #ffffff;
                padding: 10px;
            }}
            QToolButton:hover{{
                background-color: {SAVE_BTN_BG_HOVER};
                font-weight: bold;
            }}
        """)
        save_button.setCursor(Qt.CursorShape.PointingHandCursor)
        save_button.clicked.connect(self.save_category)
        btn_layout = QHBoxLayout()
        btn_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        btn_layout.addWidget(save_button)

        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(frame_line)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

    def save_category(self):
        category_name = self.category_input.text().strip()
        if not category_name:
            QMessageBox.warning(self, "Erreur", "Le nom de la categorie ne peut pas être vide.")
            return
        categories = DBOperation(self.db_file).retrieve_categories()
        if any(category_name.lower() == cat[0].lower() for cat in categories):
            QMessageBox.warning(
                self,
                "Erreur",
                "Cette catégorie existe déjà."
            )
            return
        insert = DBOperation(self.db_file).insert_category(category_name)
        if insert:
            QMessageBox.information(self, "Succès", "Categorie ajoutée avec succès.")
            self.combo.addItem(category_name)
            self.close()
            logger.info(f"Nouvelle categorie ajoutée: {category_name}")
        else:
            QMessageBox.critical(self, "Erreur", "Une erreur est survenue lors de l'ajout de la categorie.")
            logger.error(f"Erreur lors de l'ajout de la categorie: {category_name}")
