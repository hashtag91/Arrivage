import sqlite3
from logger_config import logger

class DBOperation():
    def __init__(self, db_file:str):
        self.db_file = db_file
    def retrieve_categories(self):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT name FROM categorie"
            cur.execute(req)
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récuperation des catégories: {e}")
        finally:
            conn.close()
    def insert_category(self, name:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "INSERT INTO categorie (name, status) VALUES(?, ?)"
            cur.execute(req, (name, 1,))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de l'insertion de la catégorie: {e}")
        finally:
            conn.close()
    def retrieve_arrivage(self, categorie:str):
        conn = sqlite3.connect(self.db_file)
        cur = conn.cursor()
        try:
            req = """SELECT name FROM arrivages WHERE categorie_name=?"""
            cur.execute(req, (categorie,))
            data = cur.fetchall()
            if data:
                return data
            return [(),]
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récuperation des arrivages: {e}")
        finally:
            conn.close()
    def update_arrivage(self, categorie:str, arrivage:str, new_name:str):
        conn = sqlite3.connect(self.db_file)
        cur = conn.cursor()
        try:
            req = """UPDATE arrivages SET name=? WHERE categorie_name=? AND name=?"""
            req1 = """UPDATE articles SET arrivage=? WHERE categorie_name=? AND arrivage=?"""
            req2 = """UPDATE delivery SET arrivage_name=? WHERE categorie_name=? AND arrivage_name=?"""
            req3 = """UPDATE note SET arrivage_name=? WHERE categorie_name=? AND arrivage_name=?"""
            cur.execute(req, (new_name, categorie, arrivage,))
            cur.execute(req1, (new_name, categorie, arrivage,))
            cur.execute(req2, (new_name, categorie, arrivage,))
            cur.execute(req3, (new_name, categorie, arrivage,))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la modification de l'arrivage: {e}")
        finally:
            conn.close()
    def retrieve_arrivage_origin(self, categorie:str, arrivage_name:str):
        conn = sqlite3.connect(self.db_file)
        cur = conn.cursor()
        try:
            req = """SELECT origin FROM arrivages WHERE categorie_name=? AND name=?"""
            cur.execute(req, (categorie, arrivage_name,))
            data = cur.fetchone()
            if data:
                return data[0]
            return ""
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récuperation de l'origine de l'arrivage: {e}")
        finally:
            conn.close()
    def retrieve_doc(self, categorie:str, arrivage:str):
        conn = sqlite3.connect(self.db_file)
        cur = conn.cursor()
        try:
            req = """SELECT image_url FROM arrivages WHERE categorie_name=? AND name=?"""
            cur.execute(req, (categorie,arrivage))
            data = cur.fetchone()
            if data:
                return data
            return [(),]
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récuperation du document: {e}")
        finally:
            conn.close()

    def insert_arrivage(self, name:str, categorie:str, devise:int, image_url:str, origin:str):
        conn = sqlite3.connect(self.db_file)
        cur = conn.cursor()
        req = "INSERT INTO arrivages (name, categorie_name, devise, origin, image_url) VALUES(?,?,?,?,?)"
        try:
            cur.execute(req, (name, categorie, devise, origin, image_url))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de l'insertion de l'arrivage: {e}")
        finally:
            conn.close()
    def delete_arrivage(self, name:str, categorie:str):
        conn = sqlite3.connect(self.db_file)
        cur = conn.cursor()
        req = "DELETE FROM arrivages WHERE name=? AND categorie_name=?"
        req1 = "DELETE FROM articles WHERE arrivage=? AND categorie_name=?"
        try:
            cur.execute(req, (name, categorie,))
            cur.execute(req1, (name, categorie,))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la suppression de l'arrivage: {e}")
            return False
        finally:
            conn.close()
    def retrieve_article(self, categorie:str, arrivage:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT * FROM articles WHERE categorie_name=? AND arrivage=?"
            cur.execute(req, (categorie,arrivage,))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des articles: {e}")
        finally:
            conn.close()
    def insert_article(self, name:str, qty:int, cost:float, weight:float, transport_cost:float, tva:int, delivered:int, remain:int, origine:str, total_cost:float, cat_name:str, arrivage:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = """INSERT INTO articles (name, quantity, cost, weight, transport_cost, 
                tva, delivered, remain, origine, total_cost, categorie_name, arrivage) 
                VALUES(?,?,?,?,?,?,?,?,?,?,?,?)"""
            cur.execute(req, (name, qty, cost, weight, transport_cost, tva, delivered, remain, origine, total_cost, cat_name, arrivage,))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de l'insertion de l'article: {e}")
        finally:
            conn.close()
    
    def update_article(self, id:int, name:str, qty:int, remain:int, cost:float, weight:float, tva:int, origine:str, total_cost:float):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = """
                UPDATE articles SET name=?, quantity=?, remain=?, cost=?, weight=?, tva=?, origine=?, total_cost=?
                WHERE id=?
            """
            cur.execute(req, (name, qty, remain, cost, weight, tva, origine, total_cost, id))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la mise à jour de l'article: {e}")
        finally:
            conn.close()
    
    def delete_article(self, id:int):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "DELETE FROM articles WHERE id=?"
            cur.execute(req, (id,))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la suppression de l'article: {e}")
        finally:
            conn.close()

    def retrieve_deliveries(self, categorie, arrivage, name):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT * FROM delivery WHERE categorie_name=? AND arrivage_name=? AND name=?"
            cur.execute(req, (categorie, arrivage, name,))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des arrivages: {e}")
            return False
        finally:
            conn.close()
            
    def insert_delivery(self, name:str, categorie:str, arrivage:str, quantite:int, container:str, date:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "INSERT INTO delivery (name, categorie_name, arrivage_name, quantity, container, date) VALUES(?,?,?,?,?,?)"
            cur.execute(req, (name, categorie, arrivage, quantite, container, date,))
            req1 = """UPDATE articles 
                SET delivered = COALESCE(delivered, 0) + ?, remain = COALESCE(remain, 0) - ? 
                WHERE name=? AND categorie_name=? AND arrivage=?"""
            cur.execute(req1, (int(quantite), int(quantite), name, categorie, arrivage))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de l'insertion de l'arrivage: {e}")
            return False
        finally:
            conn.close()
    ####################################################
    #                       REPORTS                    #
    ####################################################
    def retrieve_from_to(self, from_date:str, to_date:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT * FROM delivery WHERE date BETWEEN ? AND ?"
            cur.execute(req, (from_date, to_date,))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des arrivages: {e}")
            return False
        finally:
            conn.close()

    # DELIVERING

    def retrieve_delivering_by_cat(self, cat:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = """SELECT name, quantity, categorie_name, arrivage, remain FROM articles 
                WHERE categorie_name=? AND remain > 0"""
            cur.execute(req, (cat,))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des arrivages: {e}")
            return False
        finally:
            conn.close()
            
    def retrieve_delivering_by_arrivage(self, cat:str, arrivage:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = """SELECT name, quantity, categorie_name, arrivage, remain FROM articles 
                WHERE categorie_name=? AND arrivage=? AND remain > 0"""
            cur.execute(req, (cat, arrivage))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des arrivages: {e}")
            return False
        finally:
            conn.close()

    def retrieve_delivering_by_article(self, cat:str, arrivage:str, article:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = """SELECT name, quantity, categorie_name, arrivage, remain FROM articles 
                WHERE categorie_name=? AND arrivage=? AND name=? AND remain > 0"""
            cur.execute(req, (cat, arrivage, article,))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des arrivages: {e}")
            return False
        finally:
            conn.close()

    def retrieve_all_delivering(self):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = """SELECT name, quantity, categorie_name, arrivage, remain FROM articles 
                WHERE remain > 0"""
            cur.execute(req)
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des arrivages: {e}")
            return False
        finally:
            conn.close()

    # DELIVERED
    def retrieve_delivered_by_cat(self, cat:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT name, arrivage_name, quantity, date FROM delivery WHERE categorie_name=?"
            cur.execute(req, (cat,))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des livraisons: {e}")
            return False
        finally:
            conn.close()
    def retrieve_delivered_by_arr(self, categorie, arrivage):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = """SELECT name, arrivage_name, quantity, date FROM delivery
                WHERE categorie_name=? AND arrivage_name=?"""
            cur.execute(req, (categorie, arrivage,))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des livraisons: {e}")
            return False
        finally:
            conn.close()
    def retrieve_all_delivered(self):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT name, arrivage_name, quantity, date FROM delivery"
            cur.execute(req)
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération des livraisons: {e}")
            return False
        finally:
            conn.close()
    def all_deliveries(self):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT name, quantity, categorie_name, arrivage, remain FROM articles"
            cur.execute(req)
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération toutes les livraisons: {e}")
            return False
        finally:
            conn.close()
    
    def search_query(self, keyword):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT * FROM articles WHERE name LIKE ?"
            cur.execute(req, (f"%{keyword}%",))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération toutes les livraisons: {e}")
            return False
        finally:
            conn.close()
    
    def status_query(self, arrivage, categorie):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT remain FROM articles WHERE arrivage=? AND categorie_name=?"
            cur.execute(req, (arrivage, categorie,))
            data = cur.fetchall()
            return data
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération toutes les livraisons: {e}")
            return False
        finally:
            conn.close()

    def update_note(self, note:str, categorie:str, arrivage:str, article:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "UPDATE note SET content=? WHERE categorie_name=? AND arrivage_name=? AND article_name=?"
            req1 = "INSERT INTO note (content, categorie_name, arrivage_name, article_name) VALUES(?,?,?,?)"
            cur.execute(req, (note, categorie, arrivage, article,))
            if cur.rowcount == 0:
                cur.execute(req1, (note, categorie, arrivage, article,))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la mise à jour de la note: {e}")
            return False
        finally:
            conn.close()
    def retrieve_note(self, categorie:str, arrivage:str, article:str):
        conn = sqlite3.connect(self.db_file)
        try:
            cur = conn.cursor()
            req = "SELECT content FROM note WHERE categorie_name=? AND arrivage_name=? AND article_name=?"
            cur.execute(req, (categorie, arrivage, article,))
            data = cur.fetchone()
            if data:
                return data[0]
            return ""
        except Exception as e:
            logger.error(f"Une erreur est survenue lors de la récupération de la note: {e}")
            return ""
        finally:
            conn.close()