from main import main
from PyQt6.QtWidgets import QApplication, QMessageBox, QSplashScreen
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt, QLockFile, QDir
from time import sleep
import sys
from dotenv import load_dotenv
import os
from logger_config import logger
from main.utils.db import DatabaseManager
from resource import resource_path
from main.utils.constants import APP_DIR, DB_PATH


app_dirs = APP_DIR
app_dirs.mkdir(exist_ok=True)

load_dotenv()

db_file = DB_PATH
DatabaseManager(db_file).initialize()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    lock = QLockFile(QDir.temp().absoluteFilePath("Mon Arrivage.lock"))

    if not lock.tryLock():
        QMessageBox.information(
            None,
            "Application déjà ouverte",
            "Une instance de cette application est déjà en cours."
        )
        sys.exit(0)

    pixmap = QPixmap(resource_path("main/icons/logo.png"))
    pixmap = pixmap.scaled(300, 300, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
    splash = QSplashScreen(
        pixmap,
        Qt.WindowType.WindowStaysOnTopHint
    )
    splash.show()
    splash.showMessage(
        "Chargement...",
        Qt.AlignmentFlag.AlignBottom |
        Qt.AlignmentFlag.AlignCenter,
        Qt.GlobalColor.white
    )
    app.processEvents()
    sleep(3)
    win = main.mainWin(db_file)
    win.show()
    splash.finish(win)
    sys.exit(app.exec())