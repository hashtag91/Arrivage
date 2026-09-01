from zipfile import Path
from PyQt6.QtWidgets import QComboBox
from resource import resource_path
from pathlib import Path
from main.config import load_font, GLASSMORPHISM_BACKGROUND_COLOR, GLASSMORPHISM_BORDER

class CategoryCombo(QComboBox):
    def __init__(self, items:list):
        super().__init__()
        self.items = items

        self.addItems(self.items)
        self.setFont(load_font("poppins_bold",12))
        self.setMinimumWidth(300)

        arrow_icon = resource_path("main/icons/arrow-down.png")
        arrow_icon = Path(arrow_icon).as_posix()

        self.setStyleSheet(f"""
            QComboBox {{
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
                border: {GLASSMORPHISM_BORDER};
                border-radius: 5px;
                padding: 6px 30px 6px 10px;
                color: rgb(255,255,255);
            }}

            /* Focus */
            QComboBox:focus {{
                border: {GLASSMORPHISM_BORDER};
                background-color: {GLASSMORPHISM_BACKGROUND_COLOR};
            }}

            /* Flèche */
            QComboBox::drop-down {{
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border: none;
            }}

            /* Icône flèche */
            QComboBox::down-arrow {{
                image: url({arrow_icon});  /* remplace par ton icône */
                width: 18px;
                height: 18px;
            }}

            /* Liste déroulante */
            QComboBox QAbstractItemView {{
                background-color: #ffffff;
                border: 1px solid #ced4da;
                border-radius: 6px;
                padding: 5px;
                selection-background-color: #0d6efd;
                selection-color: white;
            }}

            QComboBox:disabled {{
                color: gray;
            }}
            """)
