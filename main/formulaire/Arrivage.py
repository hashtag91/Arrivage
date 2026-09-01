from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QComboBox, QLineEdit, QToolButton, QMessageBox, QFrame
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QIcon, QCursor
from main.config import BTN_COLOR, load_font, BACKGROUND_COLOR, GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, load_font
from main.utils.DbOperation import DBOperation
from main.components.ImagePicker import ImagePicker
from main.components.CategoryCombo import CategoryCombo
import os
import shutil
from logger_config import logger
from resource import resource_path # type: ignore
from pathlib import Path
import json

config_path = resource_path("config.json")
with open(config_path, 'r') as file:
    config = json.load(file)

devise_mapping = config.get("change", {})

class ArrivageForm(QDialog):
    def __init__(self, db_file, refresh_func):
        """
            Params:
            - refresh_func: La fonction qui permet de rafraîchir la liste des arrivage après insertion d'un nouvel.
            - logger: Le logger pour enregistrer les messages d'erreur.
        """
        super().__init__()
        self.db_file = db_file
        self.refresh_func = refresh_func

        self.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))

        self.db = DBOperation(self.db_file)

        self.setFixedSize(QSize(500,350))
        self.setWindowTitle("Ajouter un nouvel arrivage")
        self.setStyleSheet(f"""
                        QDialog{{
                           background-color: {BACKGROUND_COLOR};
                        }}
                    """)
        self.main_layout = QVBoxLayout()
        self.setupUi()
        self.setLayout(self.main_layout)
    def setupUi(self):
        self.categories = DBOperation(self.db_file).retrieve_categories()
        self.categories.insert(0,("Selectionnez une catégorie *",))
        self.categories_combo = QComboBox()
        self.categories_combo.setFixedHeight(40)
        self.categories_combo.setFont(load_font("poppins",11))
        for categorie in self.categories:
            self.categories_combo.addItem(categorie[0])
        self.categories_combo.setStyleSheet(f"""
            QComboBox {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: 4px;
                padding: 6px 30px 6px 10px;
                font-size: 14px;
                color: #ffffff;
            }}

            /* Hover */
            QComboBox:hover {{
                border: {GLASSMORPHISM_BORDER};
            }}

            /* Focus */
            QComboBox:focus {{
                border: {GLASSMORPHISM_BORDER};
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
            }}

            /* Flèche */
            QComboBox::drop-down {{
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border: none;
            }}

            /* Icône flèche */
            QComboBox::down-arrow {{
                image: url(main/icons/arrow-down.png);  /* remplace par ton icône */
                width: 18px;
                height: 18px;
            }}

            /* Liste déroulante */
            QComboBox QAbstractItemView {{
                background-color: #ffffff;
                border: 1px solid #ced4da;
                border-radius: 6px;
                padding: 5px;
                selection-background-color: #0d6efd;
                selection-color: white;
            }}
            """)
        
        name_frame = QFrame()
        name_frame.setFixedHeight(40)
        name_frame.setStyleSheet(f"""
            QFrame{{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: 5px;
            }}
            """)
        name_frame_layout = QVBoxLayout()
        name_frame.setLayout(name_frame_layout)
        self.arrivage_name = QLineEdit()
        self.arrivage_name.setPlaceholderText("Ecrivez le nom de l'Arrivage ici *")
        self.arrivage_name.setStyleSheet(f"""
            QLineEdit{{
                background-color: transparent;
                color: rgb(255,255,255);
                border: none;
            }}
        """)
        self.arrivage_name.setFont(load_font("poppins", 11))
        name_frame_layout.addWidget(self.arrivage_name)

        self.money = CategoryCombo(["Selectionnez la devise de la facture *","N/A","Dirham","Yuan"])
        self.origin = CategoryCombo(["Selectionnez le pays d'origine *","Chine","Dubaï","Autre"])

        self.image_picker = ImagePicker()

        fields_layout = QVBoxLayout()
        fields_layout.setSpacing(12)
        fields_layout.addWidget(self.categories_combo)
        fields_layout.addWidget(name_frame)
        fields_layout.addWidget(self.money)
        fields_layout.addWidget(self.origin)
        fields_layout.addWidget(self.image_picker)

        self.main_layout.addLayout(fields_layout)

        self.save_btn = QToolButton()
        self.save_btn.setText("Enregistrer")
        self.save_btn.setFixedSize(QSize(200,50))
        self.save_btn.setIcon(QIcon(resource_path("main/icons/save.svg")))
        self.save_btn.setIconSize(QSize(30,30))
        self.save_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.save_btn.setToolTip("Enregistrer")
        self.save_btn.setStyleSheet(f"""
            QToolButton{{
                background-color: {BTN_COLOR};
                border-radius: 5px;
                color: #ffffff;
                font-size: 15px;
            }}
            QToolButton:hover{{
                background-color: #0299f0;
            }}
        """)
        self.save_btn.clicked.connect(self.btn_slot)
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.save_btn)
        
        self.main_layout.addLayout(btn_layout)
    
    def btn_slot(self):
        categorie = self.categories_combo.currentText()
        arrivage = self.arrivage_name.text()
        image = self.image_picker.file() or ""

        if not categorie == "Selectionnez une catégorie *":
            arrivages = self.db.retrieve_arrivage(categorie)
            _arrivages = []
            if len(arrivages) > 1:
                _arrivages = [item[0] for item in arrivages]

            if not arrivage == "" and not arrivage in _arrivages:
                if self.money.currentText() == "Selectionnez la devise de la facture *":
                    QMessageBox.critical(None, "Erreur","Veuillez selectionner la devise de la facture")
                    return
                if self.origin.currentText() == "Selectionnez le pays d'origine *":
                    QMessageBox.critical(None, "Erreur","Veuillez selectionner le pays d'origine")
                    return
                if image:
                    APP_NAME = "Mon Arrivage"
                    APP_DIR = Path(os.getenv("APPDATA")) / APP_NAME
                    IMG_PATH = APP_DIR / "images"
                    os.makedirs(IMG_PATH, exist_ok=True)
                    image_url = f"{IMG_PATH}/{categorie}-{arrivage}-{image}"
                    shutil.copy(self.image_picker.line.text(), image_url)
                insertion = self.db.insert_arrivage(arrivage, categorie, int(devise_mapping.get(self.money.currentText().lower(), 1)), image, self.origin.currentText())

                if insertion:
                    self.refresh_func()
                    QMessageBox.information(None, "Succès","Nouvel arrivage inséré avec succès !")
                    self.close()
                    return
                QMessageBox.critical(None, "Erreur","Une erreur est survenue lors de l'enregistrement")
                return
            QMessageBox.critical(None, "Error","Soit aucun arrivage n'est saisi ou il existe déjà dans la base de données")
            return
        QMessageBox.critical(None, "Erreur","Veuillez selectionner une catégorie")
        
