from PyQt6.QtCore import QThread, pyqtSignal
from main.utils.constants import APP_DIR
import zipfile
import os

class BackupThread(QThread):

    progress = pyqtSignal(int)
    finished = pyqtSignal()
    error = pyqtSignal(str)

    def __init__(
        self,
        source_folder,
        excluded_file=None,
        destination_zip=None
    ):
        super().__init__()

        self.source_folder = source_folder
        self.excluded_file = excluded_file or []
        self.destination_zip = destination_zip

    def run(self):

        try:

            if not self.destination_zip:
                return

            # --------------------------------
            # Préparer les fichiers à exclure
            # --------------------------------

            excluded_files = {
                os.path.abspath(path)
                for path in self.excluded_file
            }

            # --------------------------------
            # Rechercher les fichiers
            # --------------------------------

            file_paths = []

            for root, _, files in os.walk(self.source_folder):

                for file in files:

                    file_path = os.path.abspath(
                        os.path.join(root, file)
                    )

                    if file_path in excluded_files:
                        continue

                    file_paths.append(file_path)

            # --------------------------------
            # Nombre total de fichiers
            # --------------------------------

            total_files = len(file_paths)

            if total_files == 0:
                self.progress.emit(100)
                self.finished.emit()
                return

            # --------------------------------
            # Création du ZIP
            # --------------------------------

            with zipfile.ZipFile(
                self.destination_zip,
                "w",
                zipfile.ZIP_DEFLATED
            ) as zipf:

                for processed_files, file_path in enumerate(
                    file_paths,
                    start=1
                ):

                    arcname = os.path.relpath(
                        file_path,
                        self.source_folder
                    )

                    zipf.write(
                        file_path,
                        arcname
                    )

                    # Progression
                    progress_percentage = int(
                        processed_files * 100 / total_files
                    )

                    self.progress.emit(
                        progress_percentage
                    )

            # --------------------------------
            # Terminé
            # --------------------------------

            self.finished.emit()

        except Exception as exc:

            self.error.emit(str(exc))

class RestoreThread(QThread):

    progress = pyqtSignal(int)
    error = pyqtSignal(str)
    message = pyqtSignal(str)

    def __init__(self, zip_file, destination):
        super().__init__()

        self.zip_file = zip_file
        self.destination = destination

    def run(self):

        try:

            with zipfile.ZipFile(self.zip_file, "r") as zip_ref:

                files = zip_ref.infolist()
                total_files = len(files)

                if total_files == 0:
                    self.progress.emit(100)
                    return

                for index, file_info in enumerate(files, start=1):

                    self.message.emit("Construction du chemin...")
                    # Sécurité contre les chemins dangereux
                    file_path = os.path.abspath(
                        os.path.join(
                            self.destination,
                            file_info.filename
                        )
                    )

                    destination = os.path.abspath(
                        self.destination
                    )
                    self.message.emit(f"Extraction de {file_info.filename}...")
                    if not file_path.startswith(
                        destination + os.sep
                    ) and file_path != destination:

                        raise Exception(
                            f"Chemin d'extraction invalide : "
                            f"{file_info.filename}"
                        )

                    # Créer le dossier si nécessaire
                    if file_info.is_dir():

                        os.makedirs(
                            file_path,
                            exist_ok=True
                        )



                    else:

                        os.makedirs(
                            os.path.dirname(file_path),
                            exist_ok=True
                        )

                        with zip_ref.open(file_info) as source:
                            with open(file_path, "wb") as target:
                                target.write(source.read())

                    # Progression
                    percentage = int(
                        index * 100 / total_files
                    )

                    self.progress.emit(percentage)

        except Exception as exc:

            self.error.emit(str(exc))