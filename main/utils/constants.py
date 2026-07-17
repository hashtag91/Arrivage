from pathlib import Path
import os

APP_NAME = "Mon Arrivage"

APP_DIR = Path(os.getenv("APPDATA")) / APP_NAME

BASE_DIR = Path(__file__).resolve().parent

DB_NAME = os.getenv("DB_NAME", "categories.db")
DB_PATH = APP_DIR / DB_NAME