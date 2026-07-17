from PyQt6.QtWidgets import QFrame, QLineEdit, QToolButton, QHBoxLayout, QFileDialog
from PyQt6.QtGui import QIcon, QCursor
from PyQt6.QtCore import Qt
from main.config import GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, BTN_COLOR, BTN_HOVER_COLOR, load_font
import os
from resource import resource_path

class ImagePicker(QFrame):
    def __init__(self):
        super().__init__()

        self.setFixedHeight(40)
        self.setStyleSheet(f"""QFrame{{
                           background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                           border-radius: 4px;
                        }}""")
        self.main_layout = QHBoxLayout()

        self.file_name = None

        self.setupUi()
        self.setLayout(self.main_layout)
    def setupUi(self):
        self.line = QLineEdit()
        self.line.setPlaceholderText("Selectionnez fichier de l'arrivage")
        self.line.setStyleSheet("""QLineEdit{
                                background: transparent;
                                border: none;
                                color: rgba(255,255,255, 1);
                           }""")
        self.line.setDisabled(True)
        self.line.setFont(load_font("poppins",12))

        self.btn = QToolButton()
        self.btn.setIcon(QIcon(resource_path("main/icons/folder.svg")))
        self.btn.setStyleSheet(f"""
            QToolButton{{
                    background: transparent;
                    border: none;
            }}
            QToolButton:hover{{
                background-color: rgba(0,0,0,0.05);
            }}
        """)
        self.btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn.clicked.connect(self.select_image)

        self.main_layout.addWidget(self.line)
        self.main_layout.addWidget(self.btn)

    def select_image(self):

        # Ouvrir FileDialog
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Sélectionner une image",
            "",
            "Fichier (*.png *.jpg *.jpeg *.bmp *.pdf *.xlsx *.xlsm *.doc *.docx,)"
        )

        # Si aucune image
        if not file_path:
            return

        # Nom du fichier
        self.file_name = os.path.basename(file_path)
        self.line.setText(file_path)

    def file(self):
        return self.file_name