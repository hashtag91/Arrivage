from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QToolButton, QLineEdit, QPushButton)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont, QIcon, QCursor
from main.components.Date import DatePickerFrame
from resource import resource_path
from main.config import BACKGROUND_COLOR, TEXT_COLOR, BTN_COLOR, BTN_HOVER_COLOR
from main.utils.DbOperation import DBOperation
from main.components.ReportTable import Details

class FromToDialog(QDialog):
    def __init__(self, db_file):
        super().__init__()
        self.db_file = db_file

        self.setWindowTitle("Sélectionner les dates")
        self.setFixedSize(450, 150)
        icon = QIcon(resource_path("main/icons/logo.png"))
        self.setWindowIcon(icon)
        self.main_layout = QVBoxLayout()
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setLayout(self.main_layout)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {BACKGROUND_COLOR};
                color: {TEXT_COLOR};
            }}
            QLabel {{
                color: {TEXT_COLOR};
                font-size: 14px;
            }}
        """)
        self.setupUi()

    def setupUi(self):
        self.date_frame = DatePickerFrame()
        self.date_frame.line_edit.setPlaceholderText("Date de début")

        self.date_frame2 = DatePickerFrame()
        self.date_frame2.line_edit.setPlaceholderText("Date de fin")

        date_layout = QHBoxLayout()
        date_layout.addWidget(self.date_frame)
        date_layout.addWidget(self.date_frame2)
        self.main_layout.addLayout(date_layout)

        btn_layout = QHBoxLayout()
        self.ok_btn = QPushButton("OK")
        self.ok_btn.setStyleSheet(f"""
            QPushButton{{
                background-color: {BTN_COLOR};
                border-radius: 5px;
                color: #ffffff;
                font-size: 15px;
                padding: 6px;
            }}
            QPushButton:hover{{
                background-color: {BTN_HOVER_COLOR};
            }}
        """)
        self.ok_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.ok_btn.clicked.connect(self.retrieve_data)
        btn_layout.addWidget(self.ok_btn)
        self.main_layout.addLayout(btn_layout)
        self.main_layout.setSpacing(15)

    def retrieve_data(self):
        date1 = self.date_frame.line_edit.text()
        date2 = self.date_frame2.line_edit.text()
        
        data = DBOperation(self.db_file).retrieve_from_to(date1, date2)

        details_dialog = Details(f"Rapport des articles livrés du {date1} au {date2}", data)
        details_dialog.refresh_table()
        self.accept()
        details_dialog.exec()