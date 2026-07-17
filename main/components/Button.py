from PyQt6.QtWidgets import QToolButton
from PyQt6.QtGui import QIcon, QCursor, QFont
from PyQt6.QtCore import Qt, QSize
from main.config import load_font

class Button(QToolButton):
    def __init__(self, name:str="", texte:str="", icone=None, 
                 widthValue:int=40, heightValue:int=40, radius:int=0,
                 color:str="#ffffff", hoverColor:str="#000000"):
        super().__init__()
        self.name = name
        self.texte = texte
        self.icone = icone
        self.widthValue = widthValue
        self.heightValue = heightValue
        self.radius = radius
        self.color = color
        self.hoverColor = hoverColor

        self.setObjectName(self.name)
        if self.texte:
            self.setText(self.texte)
            self.setToolTip(self.texte)
        if self.icone:
            self.setIcon(QIcon(self.icone))
        self.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.setMaximumSize(QSize(self.widthValue, self.heightValue))
        self.setIconSize(QSize(80,50))
        self.setFont(QFont("Arial Black", 10, QFont.Weight.Bold))

        self.setStyleSheet(f"""
            QToolButton{{
                background-color: {self.color};
                border-radius: {self.radius}px;
                padding: 20px;
            }}
            QToolButton:hover{{
                background-color: {self.hoverColor};
                border-radius: {self.radius}px;
            }}
        """)

        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
