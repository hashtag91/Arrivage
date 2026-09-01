import json

from PyQt6.QtWidgets import QDialog, QLineEdit, QVBoxLayout, QHBoxLayout, QToolButton, QMessageBox, QCheckBox
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QFont, QIcon, QCursor
from main.components.SpinWithLabel import SpinWithLabel
from main.components.DoubleSpinWithLabel import DoubleSpinWithLabel
from main.components.CategoryCombo import CategoryCombo
from main.utils.DbOperation import DBOperation
import os
from logger_config import logger
from resource import resource_path
from main.config import load_font
import json

config_path = resource_path("config.json")
with open(config_path, 'r') as file:
    config = json.load(file)

devise_mapping = config.get("change", {})
devise_by_country = {"dubaï": "dirham", "chine": "yuan", "autres":"n/a"}
transport_cost = config.get("transport_cost", {})
transport_cost_by_country = {"dubaï": transport_cost.get("dubai", 9000), 
                             "chine": transport_cost.get("chine", 0), 
                             "autres": transport_cost.get("autres", 0)}
tva_mapping = config.get("tva",{})
tva_by_country = {"dubaï": tva_mapping.get("dubai", 0),
                  "chine": tva_mapping.get("chine", 0),
                  "autre": tva_mapping.get("autres",0)}

class Article(QDialog):
    def __init__(self, db_file, currentCategorie:str, refresh_table, table=None, arrivage=None, origin="Dubaï"):
        super().__init__()
        self.db_file = db_file
        self.currentCategorie = currentCategorie
        self.refresh_table = refresh_table
        self.table = table
        self.arrivage = arrivage
        self.origin = origin

        self.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))

        self.setWindowTitle("Modification" if self.table else "Nouvel Article")
        self.setFont(load_font("poppins",12))
        self.setFixedSize(QSize(600,400))
        self.setStyleSheet("background-color: #37598B;")

        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(10)
        self.setLayout(self.main_layout)
        self.db = DBOperation(self.db_file)
        self.setupUi()
    def setupUi(self):
        self.fields_layout = QVBoxLayout()

        self.article_name = QLineEdit()
        self.article_name.setFont(load_font("poppins",12))
        self.article_name.setPlaceholderText("Description de l'article...")
        self.article_name.setStyleSheet("background-color: #ffffff; border-radius: 5px; padding: 5px;")
        self.fields_layout.addWidget(self.article_name)

        self.qty_frame = SpinWithLabel("Quantité:", 1)
        self.qty_frame.qty.valueChanged.connect(self.remain_qty_calcul)

        self.weight_frame = DoubleSpinWithLabel("Poids :",0.0)
        self.weight_frame.qty.setSingleStep(0.1)
        self.weight_frame.qty.setSuffix(' Kg')

        hboxLayout = QHBoxLayout()
        hboxLayout.addWidget(self.qty_frame)
        hboxLayout.addWidget(self.weight_frame)
        self.fields_layout.addLayout(hboxLayout)

        self.delivered_qty = SpinWithLabel("Livrés:",0)
        self.delivered_qty.qty.valueChanged.connect(self.remain_qty_calcul)        

        self.remain_qty = SpinWithLabel("Restant:",0)
        self.remain_qty.qty.setDisabled(True)

        hboxLayout1 = QHBoxLayout()
        hboxLayout1.addWidget(self.delivered_qty)
        hboxLayout1.addWidget(self.remain_qty)
        self.fields_layout.addLayout(hboxLayout1)

        self.cost = DoubleSpinWithLabel("P.U:",0)
        self.fret = QCheckBox("Appliquer le transport")
        self.fret.setFont(load_font("poppins",12))
        self.fret.setStyleSheet("color: #ffffff")

        hboxLayout2 = QHBoxLayout()
        hboxLayout2.addWidget(self.cost)
        self.fields_layout.addLayout(hboxLayout2)

        self.fields_layout.addWidget(self.fret)

        self.tva = DoubleSpinWithLabel("TVA:",0)
        self.tva.qty.setSuffix(" %")
        self.tva.qty.setSingleStep(0.1)
        self.tva.qty.setValue(tva_by_country.get(self.origin.lower(), 0.0))  # Set default value based on origin

        self.tva_apply = QCheckBox("Appliquer la TVA")
        self.tva_apply.setFont(load_font("poppins",12))
        self.tva_apply.setStyleSheet("color: #ffffff")
        self.tva_apply.setChecked(True if self.origin=="Dubaï" or self.origin=="Chine" else False)  # Check the box based on origin
        self.tva_apply.stateChanged.connect(lambda: self.tva.setVisible(self.tva_apply.isChecked()))

        self.tva.setVisible(self.tva_apply.isChecked())  # Initially hidden, will be shown when the checkbox is checked

        hboxLayout3 = QHBoxLayout()
        hboxLayout3.addWidget(self.tva_apply)
        hboxLayout3.addWidget(self.tva)
        self.fields_layout.addLayout(hboxLayout3)

        categories = self.db.retrieve_categories()
        if len(categories[0]) > 0:
            categories = [i[0] for i in categories]
        self.category_combo = CategoryCombo(categories)
        self.category_combo.setCurrentText(self.currentCategorie)
        self.category_combo.currentTextChanged.connect(self.categorie_change_slot)
        #self.fields_layout.addWidget(self.category_combo)

        arrivages = self.db.retrieve_arrivage(self.currentCategorie)
        if len(arrivages[0]) > 0:
            arrivages = [i[0] for i in arrivages]

        self.arrivages_combo = CategoryCombo(arrivages)
        #self.fields_layout.addWidget(self.arrivages_combo)

        self.save_btn = QToolButton()
        self.save_btn.setText("Enregistrer")
        self.save_btn.setFixedSize(QSize(200,50))
        self.save_btn.setIcon(QIcon(resource_path("main/icons/save.svg")))
        self.save_btn.setIconSize(QSize(30,30))
        self.save_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.save_btn.setToolTip("Enregistrer")
        self.save_btn.setStyleSheet("""
            QToolButton{
                background-color: #048ede;
                border-radius: 5px;
                color: #ffffff;
                font-size: 15px;
            }
            QToolButton:hover{
                background-color: #0299f0;
            }
        """)
        self.save_btn.clicked.connect(self.save_slot)
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.save_btn)

        self.main_layout.addLayout(self.fields_layout)
        self.main_layout.addLayout(btn_layout)

        self.id = 0

        if self.table:
            row = self.table.currentRow()
            if row >= 0:
                # Vérifier que les items ne sont pas None (colonnes cachées peuvent retourner None)
                try:
                    id_item = self.table.item(row, 0)
                    if id_item:
                        self.id = int(id_item.text())
                    
                    name_item = self.table.item(row, 1)
                    if name_item:
                        self.article_name.setText(name_item.text())
                    
                    qty_item = self.table.item(row, 2)
                    if qty_item:
                        self.qty_frame.qty.setValue(int(qty_item.text()))
                    
                    weight_item = self.table.item(row, 5)
                    if weight_item:
                        self.weight_frame.qty.setValue(float(weight_item.text()))
                    
                    delivered_item = self.table.item(row, 3)
                    if delivered_item:
                        self.delivered_qty.qty.setValue(int(delivered_item.text()))
                    self.delivered_qty.qty.setDisabled(True)
                    
                    cost_item = self.table.item(row, 6)
                    if cost_item:
                        self.cost.qty.setValue(float(cost_item.text()))
                    
                    tva_item = self.table.item(row, 7)
                    if tva_item:
                        self.tva.qty.setValue(float(tva_item.text()))
                    
                    # Récupérer et définir la catégorie et l'arrivage
                    cat_item = self.table.item(row, 9)
                    if cat_item:
                        cat_value = cat_item.text()
                        self.category_combo.setCurrentText(cat_value)
                    
                    arrivage_item = self.table.item(row, 10)
                    if arrivage_item:
                        arrivage_value = arrivage_item.text()
                        self.arrivages_combo.setCurrentText(arrivage_value)
                except (ValueError, AttributeError) as e:
                    logger.error(f"Error loading article: {e}")
                    QMessageBox.critical(None, "Erreur", f"Erreur lors du chargement de l'article : {str(e)}")

    def remain_qty_calcul(self):
        qty = self.qty_frame.qty.value()
        delivered = self.delivered_qty.qty.value()

        self.remain_qty.qty.setValue(int(qty) - int(delivered))
        self.delivered_qty.qty.setMaximum(qty)

    def categorie_change_slot(self):
        self.arrivages_combo.clear()
        arrivages = self.db.retrieve_arrivage(self.category_combo.currentText())
        if len(arrivages[0]) > 0:
            for i in arrivages:
                self.arrivages_combo.addItem(i[0])

    def save_slot(self):
        name = self.article_name.text()
        qty = self.qty_frame.qty.value()
        cost = self.cost.qty.value() * devise_mapping.get(devise_by_country.get(self.origin.lower()), 1)  # Convert cost based on origin
        weight = self.weight_frame.qty.value()
        transport = transport_cost_by_country.get(self.origin.lower(), 1) * weight
        tva = self.tva.qty.value()
        delivered = self.delivered_qty.qty.value()
        remain = self.remain_qty.qty.value()
        cost_tva = cost + (cost * tva / 100)

        if self.tva_apply.isChecked() and self.fret.isChecked():
            total_cost = cost_tva + transport
        elif self.tva_apply.isChecked():
            total_cost = cost_tva
        elif self.fret.isChecked():
            total_cost = cost + transport
        else:
            total_cost = cost

        cat_name = self.category_combo.currentText()
        arrivage = self.arrivage

        if not name == "":
            if self.table:
                db_ops = self.db.update_article(self.id, name, qty, remain, cost, weight, int(tva), self.origin, total_cost)
            else:
                db_ops = self.db.insert_article(name, qty, cost, weight, transport, int(tva), delivered, remain, self.origin, total_cost, cat_name, arrivage)
            self.close()

            if db_ops:
                self.refresh_table(cat_name, arrivage)
                QMessageBox.information(None, "Succès", "Article inséré avec succès !")
            return
        QMessageBox.critical(None, "Erreur", "Veuillez renseigner le nom et la quantité")
        