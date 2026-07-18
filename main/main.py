from PyQt6.QtWidgets import QHeaderView, QMessageBox, QStackedWidget,QMainWindow, QDialog
from PyQt6.QtGui import QAction, QIcon

from main.components.FromTo import FromToDialog
from .pages import page1
from main.formulaire.Arrivage import ArrivageForm
from main.formulaire.ArrivageDelete import ArrivageDelete
from main.formulaire.NewCategory import NewCategory
from main.components.DeliveriesReportsTable import Details
from main.utils.DbOperation import DBOperation
from main.formulaire.ParCategory import ByCategory
import os
from logger_config import logger
from resource import resource_path
import pandas as pd

class Main(QStackedWidget):
    def __init__(self, db_file):
        super().__init__()
        self.db_file = db_file

        self.page1 = page1.Page1(self.db_file)
        self.addWidget(self.page1)
        self.setContentsMargins(0,0,0,0)

class mainWin(QMainWindow):
    def __init__(self, db_file):
        super().__init__()
        self.db_file = db_file

        self.setWindowTitle("SO.D.F ARRIVAGES")
        self.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))
        self.stack = Main(self.db_file)
        self.setCentralWidget(self.stack)

        menuBar = self.menuBar()
        #Menu
        menu_categorie = menuBar.addMenu("Categories") # type: ignore
        menu_arrivage = menuBar.addMenu("Arrivage") # type: ignore
        menu_reports = menuBar.addMenu("Rapports") 
        menu_aide = menuBar.addMenu("Aide")

        guide_action = QAction("Guide d'utilisateur", self)
        guide_action.triggered.connect(self.help_slot)

        menu_aide.addAction(guide_action)

        #Menu actions
        new_action = QAction("Nouveau", self)
        new_action.triggered.connect(self.new_arrivage_slot)
        delete_action = QAction("Supprimer", self)
        delete_action.triggered.connect(self.delete_arrivage_slot)
        edit_action = QAction("Modifier", self)
        arrivage_actions = [new_action, delete_action, edit_action]
        menu_arrivage.addActions(arrivage_actions) # type: ignore

        cat_new_action = QAction("Nouvelle Categorie", self)
        cat_new_action.triggered.connect(self.new_categorie_slot)
        cat_delete_action = QAction("Supprimer une categorie", self)
        cat_delete_action.setDisabled(True)
        cat_edit_action = QAction("Modifier une categorie", self)
        cat_edit_action.setDisabled(True)
        cat_actions = [cat_new_action, cat_delete_action, cat_edit_action]
        menu_categorie.addActions(cat_actions) # pyright: ignore[reportOptionalMemberAccess]

        report_action1 = menu_reports.addAction("Livrés du...au...")
        report_action1.triggered.connect(self.livres_from_to_slot)
        report_action2 = menu_reports.addMenu("En cours de livraison")
        report_action4 = menu_reports.addMenu("Livrés")
        report_action5 = menu_reports.addAction("Tous les arrivages")
        report_action5.triggered.connect(self.all_deliveries)
        
        delivery_by_cat = report_action2.addAction("Par Categorie")
        delivery_by_cat.triggered.connect(self.delivered_by_category_slot)
        delivery_by_arrivage = report_action2.addAction("Par Arrivage")
        delivery_by_arrivage.triggered.connect(self.delivered_by_arrivage_slot)
        delivery_by_article = report_action2.addAction("Par Article")
        delivery_by_article.triggered.connect(self.delivered_by_article_slot)
        deliveries_all = report_action2.addAction("Tous les articles")
        deliveries_all.triggered.connect(self.all_delivering)

        delivered_by_cat = report_action4.addAction("Par Categorie")
        delivered_by_cat.triggered.connect(self.delivered_by_categorie_slot)
        delivered_by_arr = report_action4.addAction("Par Arrivage")
        delivered_by_arr.triggered.connect(self.delivered_by_arrivage_slot)
        all_delivered = report_action4.addAction("Tous les articles")
        all_delivered.triggered.connect(self.all_delivered)


    def new_arrivage_slot(self):
        d = ArrivageForm(self.db_file, self.stack.page1.arrivage_list.refreshList_function)
        d.exec()
    def delete_arrivage_slot(self):
        d = ArrivageDelete(self.db_file, self.stack.page1.arrivage_list.refreshList_function)
        d.exec()
    def new_categorie_slot(self):
        d = NewCategory(self.db_file, self.stack.page1.categories)
        d.setWindowIcon(QIcon(resource_path("main/icons/logo.png")))
        d.exec()
    ##############################################################################
    #                         REPORTS BUTTONS FUNCTIONS                          #
    ##############################################################################

    # DELIVERING
    def livres_from_to_slot(self):
        d = FromToDialog(self.db_file)
        d.exec()

    def delivered_by_category_slot(self):
        d = ByCategory("Livraison en cours par catégorie",
                       "Veuillez entrer le nom de la catégorie pour générer le rapport",
                       self.db_file,
                       True, True)
        d.submit_btn.clicked.connect(
            lambda: self.delivering_by_cat_generate(
                d.category_combo.currentText(), d
            )
        )
        d.exec()
        
    def delivered_by_arrivage_slot(self):
        d = ByCategory("Livraison en cours par Arrivage",
                       "Veuillez entrer le nom de la catégorie et de arrivage pour générer le rapport",
                       self.db_file,
                       False, True)
        d.submit_btn.clicked.connect(
            lambda: self.delivering_by_arrivage_generate(
                d.category_combo.currentText(),
                d.arrivage_combo.currentText(),
                d
            )
        )
        d.exec()
    def delivered_by_article_slot(self):
        d = ByCategory("Livraison en cours par Arrivage",
                       "Veuillez entrer le nom de l'article pour générer le rapport",
                       self.db_file,
                       False, False)
        d.submit_btn.clicked.connect(
            lambda: self.delivering_by_article_generate(
                d.category_combo.currentText(),
                d.arrivage_combo.currentText(),
                d.articles_combo.currentText(),
                d
            )
        )
        d.exec()

    def all_delivering(self):
        data = DBOperation(self.db_file).retrieve_all_delivering()
        df = pd.DataFrame(data=data, columns=["NOM","QUANTITE","CATEGORIE","ARRIVAGE","NON LIVRE"])
        d = Details("Les livraisons", "Toutes les livraisons", df)
        d.exec()

    # DELIVERED
    def delivered_by_categorie_slot(self):
        d = ByCategory("Livrés par catégorie",
                       "Selectionnez la catégorie",
                       self.db_file,
                       True, True)
        d.submit_btn.clicked.connect(
            lambda: self.delivered_by_category_generate(
                d.category_combo.currentText(),
                d
            )
        )
        d.exec()

    def delivered_by_arrivage_slot(self):
        d = ByCategory("Livrés par arrivage",
                       "Selectionnez l'arrivage",
                       self.db_file,
                       False, True)
        d.submit_btn.clicked.connect(
            lambda: self.delivered_by_arrivage_generate(
                d.category_combo.currentText(),
                d.arrivage_combo.currentText(),
                d
            )
        )
        d.exec()

    def all_delivered(self):
        data = DBOperation(self.db_file).retrieve_all_delivered()
        df = pd.DataFrame(data=data, columns=["NOM","ARRIVAGE","QUANTITE","DATE"])
        d = Details("Livrés", "Tous les articles livrés", df.sort_values(by="ARRIVAGE", ascending=True))
        d.exec()

    def all_deliveries(self):
        data = DBOperation(self.db_file).all_deliveries()
        df = pd.DataFrame(data=data, columns=["NOM","QUANTITE","CATEGORIE","ARRIVAGE","RESTE"])
        d = Details("Toutes les livraisons","Toutes les livraisons en cours et déjà livrées",df.sort_values(by="CATEGORIE", ascending=True))
        d.exec()
    
    ########################################################################
    #                       REPORTS GENERATE FUNCTIONS                     #
    ########################################################################

    def delivering_by_cat_generate(self, categorie, parent:QDialog):
        data = DBOperation(self.db_file).retrieve_delivering_by_cat(categorie)
        df = pd.DataFrame(data=data, columns=["NOM","QUANTITE","CATEGORIE","ARRIVAGE","NON LIVRE"])
        parent.accept()
        d = Details("Livraison en cours par Catégorie", f"Les articles non livrés de la catégorie {categorie}", 
                    df.sort_values(by="ARRIVAGE", ascending=True))
        d.exec()
        
    def delivering_by_arrivage_generate(self, categorie:str, arrivage:str, parent:QDialog):
        data = DBOperation(self.db_file).retrieve_delivering_by_arrivage(categorie, arrivage)
        df = pd.DataFrame(data=data, columns=["NOM","QUANTITE","CATEGORIE","ARRIVAGE","NON LIVRE"])
        parent.accept()
        d = Details("Livraison en cours par Arrivage", f"Les articles non livrés de l'arrivage {arrivage}", df.sort_values(by="NOM", ascending=True))
        d.table.header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        d.exec()

    def delivering_by_article_generate(self, categorie:str, arrivage:str, article:str, parent:QDialog):
        data = DBOperation(self.db_file).retrieve_delivering_by_article(categorie, arrivage, article)
        df = pd.DataFrame(data=data, columns=["NOM","QUANTITE","CATEGORIE","ARRIVAGE","NON LIVRE"])
        parent.accept()
        d = Details("Livraison en cours par article", f"Les livraisons du produit {article}", df.sort_values(by="NOM", ascending=True))
        d.exec()

    # DELIVERED
    def delivered_by_category_generate(self, categorie:str, parent:QDialog):
        data = DBOperation(self.db_file).retrieve_delivered_by_cat(categorie)
        df = pd.DataFrame(data=data, columns=["NOM","ARRIVAGE","QUANTITE","DATE"])
        parent.accept()
        d = Details("Livrés par catégorie", f"Les livraisons de la catégorie {categorie}", df.sort_values(by="ARRIVAGE", ascending=True))
        d.exec()
    def delivered_by_arrivage_generate(self, categorie:str, arrivage:str, parent:QDialog):
        data = DBOperation(self.db_file).retrieve_delivered_by_arr(categorie, arrivage)
        df = pd.DataFrame(data=data, columns=["NOM","ARRIVAGE","QUANTITE","DATE"])
        parent.accept()
        d = Details("Articles livrés par arrivage", f"Les livraisons de l'arrivage <b>{arrivage}</b>", df.sort_values(by="NOM", ascending=True))
        d.exec()
    def help_slot(self):
        help_file = resource_path("USER_GUIDE_EXE.html")
        if os.path.exists(help_file):
            os.startfile(help_file)
        else:
            QMessageBox.warning(
                self,
                "Fichier d'aide introuvable",
                "Le fichier d'aide n'a pas été trouvé. Veuillez vérifier l'installation de l'application."
            )
            logger.error(f"Le fichier d'aide n'a pas été trouvé : {help_file}")
