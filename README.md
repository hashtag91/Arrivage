# Mon Arrivage

Application desktop (PyQt6) pour gérer les arrivages et rapports de livraison.

**Résumé :** interface graphique pour créer/éditer/supprimer des arrivages, catégories et générer des rapports.

**Dépendances :** voir [Arrivage/requirements.txt](Arrivage/requirements.txt#L1).

## Installation

1. Ouvrez PowerShell et placez-vous dans le dossier du projet :

```powershell
cd "%USERPROFILE%\Desktop\Python\Arrivage"
```

2. Créez et activez un environnement virtuel (Windows PowerShell) :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Installez les dépendances :

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

## Configuration

- Fichier d'environnement : [Arrivage/.env](Arrivage/.env#L1).
- Fichier de configuration visuelle : [Arrivage/config.json](Arrivage/config.json#L1).
- La base de données est stockée dans le dossier `%APPDATA%/Mon Arrivage/` (nom par défaut `categories.db`).

Variables utiles (dans `.env`)

```
DB_NAME=categories.db
ARRIVAGE_IMG=images
```

## Exécuter l'application (depuis la source)

```powershell
python app.py
```

L'application s'ouvre en interface graphique (PyQt6). Si une autre instance est déjà ouverte, l'application affiche un message et se ferme.

## Organisation des fichiers

- Point d'entrée : [Arrivage/app.py](Arrivage/app.py#L1)
- Interface principale : [Arrivage/main/main.py](Arrivage/main/main.py#L1)
- Gestion base de données : [Arrivage/main/utils/db.py](Arrivage/main/utils/db.py#L1)
- Script PyInstaller : [PYINS%20SCRIPT.txt](PYINS%20SCRIPT.txt#L1)

## Packaging (générer un exécutable)

Le projet contient un script PyInstaller dans la racine (`PYINS SCRIPT.txt`). Exemple de commande utilisée :

```powershell
PyInstaller --name "Mon Arrivage" --windowed --onefile --icon=main/icons/logo.ico \
  --add-data "main/icons;main/icons" --add-data "fonts;fonts" --add-data "config.json;." \
  --add-data "requirements.txt;." app.py
```

Après exécution, l'exécutable se trouvera dans `dist\Mon Arrivage`.

## Comportement et données

- À la première exécution, le dossier `%APPDATA%/Mon Arrivage` est créé et la base SQLite est initialisée.
- Les logs sont écrits dans `%APPDATA%/Mon Arrivage/logs/app.log`.

## Usage (aperçu)

- Le menu propose :
  - `Categories` : ajouter/supprimer/modifier des catégories.
  - `Arrivage` : nouveau, supprimer, modifier un arrivage.
  - `Rapports` : générer rapports (par catégorie, par arrivage, tous les arrivages).

Exemples rapides : ouvrir l'application et utiliser le menu `Rapports` → `Livrés` pour exporter/visualiser les livraisons.

## Dépannage

- Erreur d'import PyQt6 : vérifiez que l'environnement virtuel est activé et que `PyQt6` est installé.
- Problèmes de base de données : supprimez ou renommez `%APPDATA%/Mon Arrivage/categories.db` pour recréer une DB vierge.
- Logs : consultez `%APPDATA%/Mon Arrivage/logs/app.log` pour les erreurs d'exécution.

## Contribuer

1. Créez une branche feature.
2. Ajoutez tests/changes.
3. Ouvrez une issue/PR.

## Licence et contact

Ajoutez ici votre licence et une adresse de contact ou URL pour le support.
