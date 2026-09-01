from datetime import datetime
import os

from PyQt6.QtWidgets import (
    QHBoxLayout,
    QProgressBar,
    QLabel,
    QVBoxLayout,
    QDialog,
    QMessageBox,
    QFileDialog
)

from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QMovie

from resource import resource_path # type: ignore
from main.config import BACKGROUND_COLOR
from main.utils.backup import BackupThread, RestoreThread
from main.utils.constants import APP_DIR


class AnimatedLoadingProgress(QDialog):

    def __init__(
        self,
        parentWidget=None,
        title="Chargement en cours...",
        message="Veuillez patienter..."
    ):
        super().__init__(parentWidget)

        self.parentW = parentWidget
        self.thread = None # type: ignore
        self.destination_zip = None

        self.setWindowTitle(title)
        self.setWindowModality(Qt.WindowModality.ApplicationModal)
        self.setFixedSize(300, 250)

        self.setStyleSheet(f"""
            QDialog {{
                background-color: {BACKGROUND_COLOR};
                border-radius: 10px;
            }}
        """)

        # =========================
        # Layout principal
        # =========================

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # =========================
        # GIF
        # =========================

        self.label = QLabel(self)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setFixedSize(150, 150)

        self.gif = QMovie(
            resource_path("main/icons/loading.gif")
        )

        self.gif.setScaledSize(self.label.size())
        self.label.setMovie(self.gif)
        self.gif.start()

        label_layout = QHBoxLayout()
        label_layout.addWidget(self.label)

        layout.addLayout(label_layout)

        # =========================
        # Progress Bar
        # =========================

        self.progress_bar = QProgressBar(self)

        self.progress_bar.setStyleSheet("""
            QProgressBar {
                background: rgba(255,255,255,25);
                border: 1px solid rgba(255,255,255,90);
                border-radius: 12px;
                color: black;
                text-align: center;
                padding: 1px;
            }

            QProgressBar::chunk {
                border-radius: 10px;
                margin: 1px;
                background: rgba(255,255,255,170);
            }
        """)

        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)

        layout.addWidget(self.progress_bar)

        # Lancer le dialogue après construction
        QTimer.singleShot(0, self.start_backup)

    # =========================================================
    # Démarrage de la sauvegarde
    # =========================================================

    def start_backup(self):

        date_heure = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        default_name = f"Sauvegarde_{date_heure}.zip"

        self.destination_zip, _ = QFileDialog.getSaveFileName(
            self,
            "Enregistrer la sauvegarde",
            default_name,
            "Fichiers Zip (*.zip)"
        )

        # =========================
        # Annulation
        # =========================

        if not self.destination_zip:
            self.gif.stop()
            self.reject()
            return

        # =========================
        # Création du thread
        # =========================

        self.thread = BackupThread(
            source_folder=APP_DIR,
            excluded_file=[
                os.path.join(APP_DIR, "Mon Arrivage.exe"),
                os.path.join(APP_DIR, "config.json"),
                os.path.join(APP_DIR, "logs/app.log"),
                os.path.join(APP_DIR, ".env")],
            destination_zip=self.destination_zip
        )  # type: ignore

        # =========================
        # Signaux
        # =========================

        self.thread.progress.connect( # type: ignore
            self.set_progress
        )

        self.thread.finished.connect( # type: ignore
            self.finish
        )

        self.thread.error.connect( # type: ignore
            self.backup_error
        )

        # =========================
        # Démarrage
        # =========================

        self.thread.start() # type: ignore

    # =========================================================
    # Progression
    # =========================================================

    def set_progress(self, value):

        self.progress_bar.setValue(value)

    # =========================================================
    # Message
    # =========================================================

    def set_message(self, message):

        self.label.setText(message)

    # =========================================================
    # Erreur
    # =========================================================

    def backup_error(self, message):

        self.gif.stop()

        if self.thread:
            self.thread.wait() # type: ignore

        self.reject()

        QMessageBox.critical(
            self.parentW,
            "Erreur de sauvegarde",
            message
        )

        self.thread = None # type: ignore

    # =========================================================
    # Fin
    # =========================================================

    def finish(self):

        self.gif.stop()
        self.progress_bar.setValue(100)

        QMessageBox.information(
            self.parentW,
            "Succès",
            "L'opération s'est terminée avec succès."
        )

        self.accept()

        self.thread = None # type: ignore