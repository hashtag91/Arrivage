from PyQt6.QtWidgets import (QTextEdit, QToolButton, QVBoxLayout, QWidget, QHBoxLayout, QDialog)
from PyQt6.QtGui import QFont, QIcon
from PyQt6.QtCore import Qt
from resource import resource_path
from main.config import (load_font, GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, BACKGROUND_COLOR, SAVE_BTN_BG, 
                         SAVE_BTN_BG_HOVER, DANGER_BTN_BG, DANGER_BTN_BG_HOVER)
from main.utils.DbOperation import DBOperation

class NoteWidget(QTextEdit):
    def __init__(self, note:str=""):
        super().__init__()
        self.note = note
        self.setText(self.note)
        self.setPlaceholderText("Écrivez vos notes ici...")
        self.setStyleSheet(f"""
            QTextEdit {{
                background-color: rgba(255,255,255,25);
                border: 1px solid rgba(255,255,255,40);
                border-radius: 12px;
                color: white;
                padding: 10px;
                selection-background-color: rgba(100,180,255,120);
            }}
        """)
        self.setFont(load_font("poppins", 11))

class NoteWin(QDialog):
    def __init__(self, note:str="", categorie:str="", arrivage:str="", article:str="", db_file:str=""):
        super().__init__()
        self.note = note
        self.categorie = categorie
        self.arrivage = arrivage
        self.article = article
        self.db_file = db_file

        self.setWindowTitle("Notes")
        self.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))
        self.setStyleSheet(f"""
            QDialog{{
                background-color: {BACKGROUND_COLOR};
            }}
        """)
        self.resize(400, 300)

        self.note_widget = NoteWidget(note=self.note)
        self.note_widget.textChanged.connect(self.note_change)
        self.save_button = QToolButton()
        self.save_button.setEnabled(False)
        self.save_button.setText("Enregistrer")
        self.save_button.setFont(load_font("poppins", 12))
        self.save_button.setStyleSheet(f"""
            QToolButton {{
                background-color: {SAVE_BTN_BG};
                border: {SAVE_BTN_BG_HOVER};
                border-radius: 5px;
                padding: 8px;
                color: white;
            }}
            QToolButton:hover {{
                background-color: rgba(255,255,255,30);
            }}
            QToolButton:disabled {{
                background-color: gray;
            }}
        """)
        self.save_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.save_button.clicked.connect(self.save_note)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.save_button)

        layout = QVBoxLayout()
        layout.addWidget(self.note_widget)
        layout.addLayout(btn_layout)
        self.setLayout(layout)
    def note_change(self):
        self.save_button.setEnabled(True)
    def save_note(self):
        note_content = self.note_widget.toPlainText()
        # Here you can implement the logic to save the note content to a file or database
        db = DBOperation(self.db_file)
        db.update_note(note_content, self.categorie, self.arrivage, self.article)
        self.accept()