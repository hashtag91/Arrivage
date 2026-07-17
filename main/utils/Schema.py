TABLES = [

    # =========================
    # TABLE CATEGORIE
    # =========================
    """
    CREATE TABLE IF NOT EXISTS categorie (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        status INTEGER NOT NULL DEFAULT 1
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS note (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL,
        categorie_name TEXT NOT NULL,
        arrivage_name TEXT NOT NULL,
        article_name TEXT NOT NULL
    )
    """,

    # =========================
    # TABLE ARRIVAGES
    # =========================
    """
    CREATE TABLE IF NOT EXISTS arrivages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        categorie_name TEXT NOT NULL,
        devise INTEGER NOT NULL DEFAULT 1,
        origin TEXT,
        image_url TEXT,

        FOREIGN KEY(categorie_name)
        REFERENCES categorie(name)
        ON DELETE CASCADE
        ON UPDATE CASCADE
    )
    """,


    # =========================
    # TABLE ARTICLES
    # =========================
    """
    CREATE TABLE IF NOT EXISTS articles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        quantity INTEGER DEFAULT 0,

        cost REAL DEFAULT 0,
        weight REAL DEFAULT 0,
        transport_cost REAL DEFAULT 0,
        tva REAL DEFAULT 0,

        delivered INTEGER DEFAULT 0,
        remain INTEGER DEFAULT 0,

        origine TEXT,

        total_cost REAL DEFAULT 0,

        categorie_name TEXT NOT NULL,
        arrivage TEXT NOT NULL,

        FOREIGN KEY(categorie_name)
        REFERENCES categorie(name)
        ON DELETE CASCADE
        ON UPDATE CASCADE
    )
    """,


    # =========================
    # TABLE DELIVERY
    # =========================
    """
    CREATE TABLE IF NOT EXISTS delivery (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        categorie_name TEXT NOT NULL,

        arrivage_name TEXT NOT NULL,

        quantity INTEGER NOT NULL,

        container TEXT,

        date TEXT NOT NULL,

        FOREIGN KEY(categorie_name)
        REFERENCES categorie(name)
        ON DELETE CASCADE
        ON UPDATE CASCADE
    )
    """
]