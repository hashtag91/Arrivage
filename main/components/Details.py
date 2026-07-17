import os
from PyQt6.QtWidgets import QDialog, QTableWidget, QVBoxLayout, QToolButton, QHBoxLayout, QLabel
from PyQt6.QtWidgets import QAbstractItemView, QHeaderView, QTableWidgetItem
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QCursor, QFont, QIcon
from main.components.Note import NoteWin
from main.formulaire.Delivery import Delivery
from main.utils.DbOperation import DBOperation
from logger_config import logger
from resource import resource_path
from main.config import (BACKGROUND_COLOR, GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, load_font, )
from main.components.Table import TableComponent

class Details(QDialog):
    def __init__(self, db_file, title:str, categorie:str, arrivage:str, remain:int, refresh_articles):
        super().__init__()
        self.db_file = db_file
        self.title = title
        self.remain = remain
        self.categorie = categorie
        self.arrivage = arrivage
        self.refresh_articles = refresh_articles

        self.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))

        self.db = DBOperation(self.db_file)

        self.setWindowTitle(self.title)
        self.setMinimumSize(500,500)
        self.setStyleSheet(f"""
            QDialog{{
                background-color: {BACKGROUND_COLOR};
            }}
        """)
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        self.setupUi()
        self.refresh_table()
    def setupUi(self):
        self.new_delivery = QToolButton()
        self.new_delivery.setText("Nouvelle livraison")
        self.new_delivery.setFont(load_font("poppins",12))
        self.new_delivery.setStyleSheet("""
                                        QToolButton{
                                            background-color: #4b9e10;
                                            border-radius: 5px;
                                            padding: 8px;
                                            color: #ffffff;
                                        }
                                        QToolButton:hover{
                                            background-color: #5abd13;
                                        }
                                        QToolButton:disabled{
                                            background-color: gray;
                                        }
                                    """)
        self.new_delivery.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.new_delivery.setFixedSize(QSize(160,40))
        if self.remain <= 0:
            self.new_delivery.setDisabled(True)
        self.new_delivery.clicked.connect(self.new_delivery_slot)

        self.remain_label = QLabel()
        self.remain_label.setText(f"Restant: {self.remain}")
        self.remain_label.setFont(load_font("poppins_bold",13, QFont.Weight.DemiBold))
        self.remain_label.setStyleSheet("color: #ffffff")
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.remain_label)
        btn_layout.addStretch()
        btn_layout.addWidget(self.new_delivery)
        self.main_layout.addLayout(btn_layout)

        self.table = TableComponent(["DATE","QUANTITE","REMARQUE"],3)
        self.table.header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self.table.header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        self.main_layout.addWidget(self.table)

        self.note_btn = QToolButton()
        self.note_btn.setIcon(QIcon(resource_path("main/icons/document.svg")))
        self.note_btn.setFixedSize(QSize(20,20))
        self.note_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.note_btn.setToolTip("Note")
        self.note_btn.setStyleSheet(f"""
            QToolButton{{
                background: transparent;
                border: none;
            }}
            QToolButton:hover{{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border-radius: 5px;
            }}
        """)
        self.note_btn.clicked.connect(self.note_slot)

        note_btn_layout = QHBoxLayout()
        note_btn_layout.addStretch()
        note_btn_layout.addWidget(self.note_btn)
        self.main_layout.addLayout(note_btn_layout)

    def new_delivery_slot(self):
        d = Delivery(db_file=self.db_file, name=self.title, categorie=self.categorie, arrivage=self.arrivage, 
                     remain=self.remain, remain_label=self.remain_label, refresh_deliveries=self.refresh_table, 
                     refresh_articles=self.refresh_articles, new_delivery_btn=self.new_delivery)
        d.exec()

    def refresh_table(self):
        data = self.db.retrieve_deliveries(self.categorie,self.arrivage,self.title)

        self.table.setRowCount(0)

        if data:
            for row, item in enumerate(reversed(data)):

                self.table.insertRow(row)

                self.table.setItem(row, 0,QTableWidgetItem(str(item[6])))

                self.table.setItem(row, 1,QTableWidgetItem(str(item[4])))

                self.table.setItem(row, 2,QTableWidgetItem(str(item[5])))

    def note_slot(self):
        note = self.db.retrieve_note(self.categorie,self.arrivage,self.title)
        if note:
            note_win = NoteWin(note=note, categorie=self.categorie, arrivage=self.arrivage, article=self.title, db_file=self.db_file)
        else:
            note_win = NoteWin(categorie=self.categorie, arrivage=self.arrivage, article=self.title, db_file=self.db_file)
        note_win.exec()