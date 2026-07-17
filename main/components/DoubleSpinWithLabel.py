from PyQt6.QtWidgets import QFrame, QDoubleSpinBox, QLabel, QHBoxLayout
from PyQt6.QtGui import QFont
from main.config import load_font

class DoubleSpinWithLabel(QFrame):
    def __init__(self, label_text:str, min:float):
        super().__init__()
        self.label_text = label_text
        self.min = min
        self.main_layout = QHBoxLayout()
        self.setContentsMargins(0,0,0,0)
        self.setMaximumHeight(40)
        self.setStyleSheet("background-color: #ffffff; border-radius: 5px; padding: 5px;")
        self.setupUi()
    def setupUi(self):
        qty_label = QLabel()
        qty_label.setText(self.label_text)
        qty_label.setFont(load_font("poppins",11))
        qty_label.setStyleSheet("color: #2b2b2b; background: transparent;")
        self.qty = QDoubleSpinBox()
        self.qty.setDecimals(2)
        self.qty.setMinimum(self.min)
        self.qty.setMaximum(2147483646)
        self.qty.setFont(load_font("poppins",12, QFont.Weight.Bold))
        self.qty.setStyleSheet("background: transparent;")            
        self.main_layout.setContentsMargins(0,0,0,0)
        self.main_layout.addWidget(qty_label)
        self.main_layout.addWidget(self.qty, 1)
        self.setLayout(self.main_layout)