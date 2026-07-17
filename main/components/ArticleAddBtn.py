from PyQt6.QtWidgets import QToolButton
from PyQt6.QtCore import QSize, Qt
from main.config import load_font

class Button(QToolButton):
    def __init__(self):
        super().__init__()
        self.setFixedSize(QSize(200,35))
        self.setStyleSheet("""
            QToolButton{
                           background-color: #4b9e10;
                           border-radius: 8px;
                           color: #ffffff;                       
            }
            QToolButton:hover{
                           background-color: #5abd13;
                           border-radius: 8px;
            }
            QToolButton:disabled{
                            background-color: gray;               
            }
        """)
        self.setText("Nouvel Article")
        self.setFont(load_font("poppins",12))
        self.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setDisabled(True)