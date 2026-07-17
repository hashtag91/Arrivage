from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLineEdit
from main.config import load_font, GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, GLASSMORPHISM_BORDER_RADIUS

class Search(QFrame):
    def __init__(self, parent = ...):
        super().__init__()
        self.setObjectName("searchBarFrame")
        self.setMaximumWidth(500)
        self.setMaximumHeight(45)
        self.setStyleSheet(f"""
            QFrame{{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: 5;
            }}
            QLineEdit {{
                background: transparent;
                border: none;
                color: white;
            }}
        """)
        self.setupUi()
    def setupUi(self):
        self.searchLine = QLineEdit()
        self.searchLine.setFont(load_font("poppins",11))
        self.searchLine.setPlaceholderText("Recherche...")

        searchLayout = QHBoxLayout()
        searchLayout.addWidget(self.searchLine)
        self.setLayout(searchLayout)

