from PyQt6.QtWidgets import (
    QFrame, QLineEdit,
    QHBoxLayout, QCalendarWidget, QToolButton
)
from PyQt6.QtCore import Qt, QDate, QSize
from PyQt6.QtGui import QFont, QIcon, QCursor
import os
from resource import resource_path
from main.config import GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, GLASSMORPHISM_BORDER_RADIUS


class DatePickerFrame(QFrame):
    def __init__(self):
        super().__init__()

        self.setStyleSheet(f"""
            QFrame {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: 4px;
            }}
            """)

        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setFixedHeight(50)

        # Layout principal
        layout = QHBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Champ texte
        self.line_edit = QLineEdit()
        self.line_edit.setReadOnly(True)
        self.line_edit.setPlaceholderText("Sélectionner une date")
        self.line_edit.setStyleSheet("background: transparent; border: none;")
        self.line_edit.setFont(QFont("Roboto",12))

        # Bouton calendrier
        self.btn_calendar = QToolButton()
        self.btn_calendar.setIcon(QIcon(resource_path("main/icons/calendar.svg")))
        self.btn_calendar.setStyleSheet("""
            QToolButton{
                background: transparent;
                border: none;
                border-radius: 3px;
            }
            QToolButton:hover{
                background-color: #cccccc;
            }
        """)
        self.btn_calendar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_calendar.setFixedSize(QSize(35,35))

        layout.addWidget(self.line_edit)
        layout.addWidget(self.btn_calendar)

        # Calendrier (popup)
        self.calendar = QCalendarWidget()
        self.calendar.setWindowFlags(Qt.WindowType.Popup)

        # Connexions
        self.btn_calendar.clicked.connect(self.show_calendar)
        self.calendar.clicked.connect(self.select_date)

    def show_calendar(self):
        # Position du calendrier sous le bouton
        pos = self.btn_calendar.mapToGlobal(self.btn_calendar.rect().bottomLeft())
        self.calendar.move(pos)
        self.calendar.show()

    def select_date(self, date: QDate):
        # Insérer la date dans le QLineEdit
        self.line_edit.setText(date.toString("yyyy-MM-dd"))
        self.calendar.hide()