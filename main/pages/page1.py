from PyQt6.QtWidgets import QWidget, QFrame, QVBoxLayout, QHBoxLayout, QLabel, QMessageBox
from main.utils.DbOperation import DBOperation
from main.components.SearchBar import Search
from main.components.CategoryCombo import CategoryCombo
from main.components.ArrivageList import ArrivageList
from main.components.ArticlesTable import Table
from main.components.ArticleAddBtn import Button
from main.formulaire.Article import Article
from main.components.Button1 import Button1
from logger_config import logger
from resource import resource_path
from main.config import BACKGROUND_COLOR, TEXT_COLOR, load_font
from main.utils.DbOperation import DBOperation

class Page1(QWidget):
    def __init__(self, db_file):
        super().__init__()
        self.db_file = db_file

        self.db = DBOperation(self.db_file)

        self.setContentsMargins(0,0,0,0)
        self.widgetLayout = QVBoxLayout()
        self.widgetLayout.setContentsMargins(0,0,0,0)
        self.setLayout(self.widgetLayout)
        self.setupUi()
        self.widgetLayout.addWidget(self.mainFrame)

    def setupUi(self):
        self.mainFrame = QFrame()
        self.mainFrame.setContentsMargins(0,0,0,0)
        self.mainFrame.setStyleSheet(f"""
            QFrame{{
                background-color: {BACKGROUND_COLOR}; 
            }}        
        """)
        self.search = Search()
        self.search.searchLine.textChanged.connect(lambda: self.search_slot(self.search.searchLine.text()))

        searchLayout = QHBoxLayout()
        searchLayout.addWidget(self.search)

        self.mainLayout = QVBoxLayout()
        self.mainLayout.addLayout(searchLayout)

        label = QLabel()
        label.setText("Categories :")
        label.setStyleSheet(f"color: {TEXT_COLOR};")
        label.setFont(load_font("poppins",14))

        cats = DBOperation(self.db_file).retrieve_categories()
        cats = [cat[0] for cat in cats]
        self.categories = CategoryCombo(cats)
        self.article_add_btn = Button()
        self.article_add_btn.clicked.connect(self.article_add_slot)

        self.article_edit = Button1(resource_path("main/icons/edit.svg"))
        self.article_edit.setDisabled(True)
        self.article_edit.clicked.connect(self.edit_btn_slot)
        
        self.article_delete = Button1(resource_path("main/icons/delete.svg"))
        self.article_delete.setDisabled(True)
        self.article_delete.clicked.connect(self.delete_article)

        self.doc_view_btn = Button1(resource_path("main/icons/eye.svg"))
        self.doc_view_btn.setDisabled(True)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.doc_view_btn)
        btn_layout.addWidget(self.article_edit)
        btn_layout.addWidget(self.article_delete)
        btn_layout.addWidget(self.article_add_btn)

        mid_layout = QHBoxLayout()
        mid_layout.addWidget(label)
        mid_layout.addWidget(self.categories)
        mid_layout.addStretch()
        mid_layout.addLayout(btn_layout)
        
        self.mainLayout.addLayout(mid_layout)

        self.arrivage_list = ArrivageList(self.db_file, self.categories)

        self.articles_table = Table(self.db_file, self.doc_view_btn)
        arr_item = self.arrivage_list.list.currentItem()
        arr_widget = self.arrivage_list.list.itemWidget(arr_item) if arr_item else None
        arr_text = arr_widget.name_label.text() if arr_widget else ""
        self.articles_table.refresh_table(self.categories.currentText(), arr_text)
        self.articles_table.table.itemSelectionChanged.connect(self.table_selection_change)

        self.arrivage_list.list.currentTextChanged.connect(self.arrivage_change)


        listsLayout = QHBoxLayout()
        listsLayout.addWidget(self.arrivage_list)
        listsLayout.addWidget(self.articles_table, 1)
        
        self.mainLayout.addLayout(listsLayout)
        self.mainFrame.setLayout(self.mainLayout)

    def search_slot(self, keyword):
        data = DBOperation(self.db_file).search_query(keyword=keyword)
        self.articles_table.refresh_script(data)

    def arrivage_change(self):
        cat = self.categories.currentText()
        item = self.arrivage_list.list.currentItem()
        if item is not None:
            widget = self.arrivage_list.list.itemWidget(item)

            texte = widget.name_label.text()
            self.articles_table.refresh_table(cat, texte)
            if not self.article_add_btn.isEnabled():
                self.article_add_btn.setEnabled(True)
    
    def article_add_slot(self):
        item = self.arrivage_list.list.currentItem()
        w = self.arrivage_list.list.itemWidget(item)
        arrivage_text = w.name_label.text()

        origin = self.db.retrieve_arrivage_origin(self.categories.currentText(), arrivage_text)

        d = Article(self.db_file, self.categories.currentText(), self.articles_table.refresh_table, arrivage=arrivage_text, origin=origin)
        d.exec()

    def table_selection_change(self):
        has_selection = bool(
            self.articles_table.table.selectedItems()
        )
        self.article_edit.setEnabled(has_selection)
        self.article_delete.setEnabled(has_selection)        

    def edit_btn_slot(self):
        try:
            item = self.arrivage_list.list.currentItem()
            w = self.arrivage_list.list.itemWidget(item)
            arrivage = w.name_label.text()
            d = Article(self.db_file, self.categories.currentText(), self.articles_table.refresh_table, self.articles_table.table, arrivage=arrivage)
            d.exec()
        except Exception as e:
            logger.error(f"Error opening edit dialog: {e}")
            QMessageBox.critical(self, "Erreur", "Veuillez sélectionner la catégorie et l'arrivage de l'article à modifier, puis réessayez.")
    
    def delete_article(self):

        row = self.articles_table.table.currentRow()

        # Vérifie qu'une ligne est sélectionnée
        if row < 0:
            QMessageBox.warning(
                self,
                "Aucune sélection",
                "Veuillez sélectionner un article."
            )
            return

        reply = QMessageBox.question(
            self,
            "Supprimer l'article",
            "Voulez-vous supprimer l'article sélectionné ?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:

            item = self.articles_table.table.item(row, 0)

            if item is None:
                QMessageBox.critical(
                    self,
                    "Erreur",
                    "Impossible de récupérer l'identifiant."
                )
                return

            article_id = int(item.text())

            db_ops = DBOperation(self.db_file)

            success = db_ops.delete_article(article_id)

            if success:

                self.articles_table.table.removeRow(row)

                QMessageBox.information(
                    self,
                    "Succès",
                    "Article supprimé avec succès !"
                )

            else:

                QMessageBox.critical(
                    self,
                    "Erreur",
                    "Une erreur est survenue lors de la suppression."
                )
