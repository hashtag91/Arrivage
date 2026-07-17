from PyQt6.QtWidgets import QToolButton
from PyQt6.QtGui import QIcon, QCursor
from PyQt6.QtCore import QSize, Qt
from main.config import load_font

class Button1(QToolButton):
    def __init__(self, icone:str):
        super().__init__()
        self.icone = icone
        self.setIcon(QIcon(self.icone))
        self.setIconSize(QSize(24,24))
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.setStyleSheet("""
            QToolButton{
                background: transparent;
                border-radius: 5px;
                padding: 3px;                            
            }
            QToolButton:hover{
                background-color: rgba(255,255,255,0.1)
            }
            QToolButton:disabled{
                background-color: gray;
            }
        """)
        self.setFont(load_font("poppins", 12))