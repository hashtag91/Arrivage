# database/db.py

import sqlite3
from pathlib import Path
from main.utils.Schema import TABLES


class DatabaseManager:

    def __init__(self, db_name="categories.db"):
        self.db_path = Path(db_name)

    def connect(self):
        return sqlite3.connect(self.db_path)

    def initialize(self):
        """
        Initialise la base de données
        et crée les tables si elles n'existent pas.
        """

        # Création automatique du dossier database/
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        conn = self.connect()
        cursor = conn.cursor()

        for table in TABLES:
            cursor.execute(table)

        conn.commit()
        conn.close()