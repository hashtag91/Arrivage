from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QToolButton, QComboBox
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QFont, QIcon
from resource import resource_path
from pathlib import Path
from main.utils.DbOperation import DBOperation
from main.config import (BACKGROUND_COLOR, TEXT_COLOR, BTN_COLOR, BTN_HOVER_COLOR, GLASSMORPHISM_BACKGROUND_COLOR, 
                         GLASSMORPHISM_BORDER, GLASSMORPHISM_BORDER_RADIUS, load_font)

class ByCategory(QDialog):
    def __init__(self, title:str, title_text:str, db_file:str, arrivageDisplay:bool=False, articleDisplay:bool=False):
        super().__init__()
        self.title = title
        self.title_text = title_text
        self.db_file = db_file
        self.arrivageDisplay = arrivageDisplay
        self.articleDisplay = articleDisplay

        self.setWindowTitle(self.title)
        self.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))
        self.setMinimumWidth(350)
        self.setMaximumWidth(400)

        self.main_layout = QVBoxLayout()
        self.setupui()
        self.setLayout(self.main_layout)
    def setupui(self):
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {BACKGROUND_COLOR};
            }}
            QLabel {{
                color: {TEXT_COLOR};
            }}
            QComboBox {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: {GLASSMORPHISM_BORDER_RADIUS};
                padding: 5px;
                color: {TEXT_COLOR};
            }}
            QToolButton {{
                background-color: {BTN_COLOR};
                color: {TEXT_COLOR};
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
            }}
            QToolButton:hover {{
                background-color: {BTN_HOVER_COLOR};
            }}
        """)
        label = QLabel(self.title_text)
        label.setStyleSheet(f"color: {TEXT_COLOR}; font-size: 14px;")
        label.setMaximumHeight(40)
        label.setFont(load_font("poppins_bold", 18))
        label.setWordWrap(True)

        self.db = DBOperation(self.db_file)
        self.cat = self.db.retrieve_categories()
        self.category_combo = Combo(self.cat, False)
        self.category_combo.currentTextChanged.connect(self.category_change)
        self.arr = self.db.retrieve_arrivage(self.category_combo.currentText())
        self.arrivage_combo = Combo(self.arr, self.arrivageDisplay)
        self.arrivage_combo.currentTextChanged.connect(self.arrivage_change)
        self.articles = self.db.retrieve_article(self.category_combo.currentText(),self.arrivage_combo.currentText())
        self.articles_combo = Combo(self.articles, self.articleDisplay)

        btn_layout = QHBoxLayout()
        self.submit_btn = QToolButton()
        self.submit_btn.setText("Soumettre")
        self.submit_btn.setFont(load_font("poppins",12))
        self.submit_btn.setFixedHeight(40)
        self.submit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_layout.addWidget(self.submit_btn)
        self.main_layout.addWidget(label)
        self.main_layout.addWidget(self.category_combo)
        self.main_layout.addWidget(self.arrivage_combo)
        self.main_layout.addWidget(self.articles_combo)
        self.main_layout.addLayout(btn_layout)
    def category_change(self):
        items = self.db.retrieve_arrivage(self.category_combo.currentText())
        self.arrivage_combo.clear()
        for item in items:
            self.arrivage_combo.addItem(item[0])
    def arrivage_change(self):
        items = self.db.retrieve_article(self.category_combo.currentText(),self.arrivage_combo.currentText())
        self.articles_combo.clear()
        for item in items:
            self.articles_combo.addItem(item[1])


class Combo(QComboBox):
    def __init__(self, items, display:bool):
        super().__init__()
        self.items = items
        self.display = display

        self.setHidden(self.display)

        self.setEditable(True)
        self.setMaximumHeight(30)
        self.setEditable(True)
        self.setFont(load_font("poppins", 12))

        arrow_icon = resource_path("main/icons/arrow-down.png")
        arrow_icon = Path(arrow_icon).as_posix()

        for item in self.items:
            self.addItem(item[0] if isinstance(item[0], str) else item[1])

        self.setStyleSheet(f"""
            QComboBox {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: 5px;
                padding: 5px;
                color: {TEXT_COLOR};
            }}

            QComboBox QLineEdit {{
                background-color: transparent;
                border: none;
                color: {TEXT_COLOR};
                padding-left: 3px;
            }}

            QComboBox QAbstractItemView {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                color: {TEXT_COLOR};
                selection-background-color: rgba(255,255,255,50);
                selection-color: {TEXT_COLOR};
            }}

            QComboBox::drop-down {{
                border: none;
                background-color: transparent;
                width: 25px;
            }}

            QComboBox::down-arrow {{
                image: url({arrow_icon});
                width: 18px;
                height: 18px;
            }}

            QComboBox::item {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                color: {TEXT_COLOR};
            }}
        """)