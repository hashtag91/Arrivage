import logging
import os
from pathlib import Path

APP_NAME = "Mon Arrivage"
APP_DIR = Path(os.getenv("APPDATA")) / APP_NAME

APP_DIR.mkdir(exist_ok=True)

# Dossier logs
LOG_DIR = APP_DIR / "logs"

os.makedirs(LOG_DIR, exist_ok=True)

# Fichier log
LOG_FILE = os.path.join(LOG_DIR, "app.log")

logging.basicConfig(
    level=logging.INFO,

    format=(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(message)s"
    ),

    filename=LOG_FILE,

    encoding="utf-8"
)

logger = logging.getLogger(__name__)