from PyQt6.QtWidgets import (QGraphicsDropShadowEffect, QListWidget, QFrame, QVBoxLayout, QHBoxLayout, QComboBox, 
                             QWidget, QLabel, QListWidgetItem)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QColor, QFont
from main.config import (GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER, 
                        GLASSMORPHISM_BORDER_RADIUS, load_font)
from main.utils.DbOperation import DBOperation
from logger_config import logger
import numpy as np

class ArrivageList(QFrame):
    def __init__(self, db_file:str, categorieCombo:QComboBox):
        super().__init__()
        self.db_file = db_file
        self.categorieCombo = categorieCombo

        self.setStyleSheet(f"""
            QFrame {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: {GLASSMORPHISM_BORDER_RADIUS};
            }}
            """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setOffset(0, 8)
        shadow.setColor(QColor(0, 0, 0, 120))
        self.setGraphicsEffect(shadow)
        
        self.setupUi()
        self.categorieCombo.currentTextChanged.connect(self.refreshList_function)
    def setupUi(self):
        self.list = QListWidget()
        self.list.setFont(load_font("poppins", 11, QFont.Weight.Bold))
        self.list.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.list.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.list.setStyleSheet("""
            QListWidget {
                background-color: transparent;
                border: none;
                color: white;
                outline: none;
            }

            QListWidget::item {
                padding: 2px;
                margin: 2px;
                border-radius: 4px;
                background: transparent;
            }

            QListWidget::item:hover {
                background-color: rgba(255, 255, 255, 30);
            }

            QListWidget::item:selected {
                background-color: rgba(255, 255, 255, 50);
                border: 1px solid rgba(255, 255, 255, 100);
                color: white;
            }
            """)

        frameLayout = QVBoxLayout()
        frameLayout.addWidget(self.list)
        self.setLayout(frameLayout)
        self.refreshList_function()
    def addItem_function(self,texte):
        if type(texte) == str:
            remains = DBOperation(self.db_file).status_query(texte, self.categorieCombo.currentText())
            arr = np.array(remains)
            self.list.addItem(texte)

        elif isinstance(texte, list):

            for name in texte:
                status = self.status_retrieve(name)
                w = ItemWidget(name, status)
                item = QListWidgetItem(self.list)

                item.setSizeHint(w.sizeHint())

                self.list.addItem(item)
                self.list.setItemWidget(item, w)
                
            #self.list.addItems(texte)

    def status_retrieve(self, texte):
        remains = DBOperation(self.db_file).status_query(texte, self.categorieCombo.currentText())

        if not remains:
            return False

        return any(row[0] > 0 for row in remains)
    
    def refreshList_function(self):
        try:
            categorie = self.categorieCombo.currentText()
            arrivages = list(DBOperation(self.db_file).retrieve_arrivage(categorie)) # type: ignore
            self.list.clear()
            self.addItem_function([i[0] for i in reversed(arrivages)]) # type: ignore
            self.list.setCurrentItem(self.list.item(0))
        except Exception as e:
            logger.error(f"Error refreshing arrivage list: {e}")
            return
        
class ItemWidget(QWidget):
    def __init__(self, name, status):
        super().__init__()
        self.name = name
        self.status = status
        self.setupUi()
    def setupUi(self):
        self.name_label = QLabel()
        self.name_label.setText(self.name)
        self.name_label.setStyleSheet(f"""
            background: transparent;
            color: #ffffff;
            border: none;
        """)
        self.name_label.setFont(load_font("poppins",12, QFont.Weight.Bold))

        status_label = QLabel()
        status_label.setFixedSize(QSize(20,20))
        status_color = "rgba(255, 223, 120, 120)" if self.status else "rgba(76, 175, 80, 120)"
        status_border = "1px solid rgba(255, 255, 255, 0.5)"
        status_label.setStyleSheet(f"""
            QLabel {{
                background-color: {status_color};
                border: {status_border};
                border-radius: 10px;
            }}
        """)
        status_label.setStyleSheet(f"""
            background-color: {status_color};
            border: none;
            border-radius: {10};
        """)

        layout = QHBoxLayout()
        layout.addWidget(self.name_label)
        layout.addStretch()
        layout.addWidget(status_label)
        self.setLayout(layout)
