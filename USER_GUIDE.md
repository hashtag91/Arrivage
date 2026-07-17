# Guide utilisateur — Mon Arrivage

Version complète d'utilisation et guide pas-à-pas pour l'application "Mon Arrivage".

---

## 1 — Présentation

Mon Arrivage est une application desktop (PyQt6) permettant de gérer les arrivages de marchandises, les catégories, et de générer des rapports de livraison.

Point d'entrée : [Arrivage/app.py](Arrivage/app.py#L1)

## 2 — Prérequis

- Python 3.10+.
- Un environnement virtuel recommandé.
- Dépendances listées dans [Arrivage/requirements.txt](Arrivage/requirements.txt#L1).

## 3 — Installation rapide

```powershell
cd "%USERPROFILE%\Desktop\Python\Arrivage"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

## 4 — Lancer l'application

```powershell
python app.py
```

L'application ouvre une fenêtre principale. Si une autre instance est déjà ouverte, un message s'affiche.

## 5 — Première configuration

- Fichier d'environnement : [Arrivage/.env](Arrivage/.env#L1). Par défaut `DB_NAME=categories.db`.
- Fichier de configuration visuelle : [Arrivage/config.json](Arrivage/config.json#L1).
- La base SQLite est créée automatiquement dans `%APPDATA%/Mon Arrivage/`.

## 6 — Navigation et fonctionnalités

Barre de menu principale :

- `Categories` :
  - `Nouvelle Categorie` — créer une catégorie.
  - `Supprimer une categorie` / `Modifier une categorie` — (désactivé selon version).
- `Arrivage` :
  - `Nouveau` — créer un arrivage (article, quantité, catégorie, date, images éventuelles).
  - `Supprimer` — supprime un arrivage sélectionné.
  - `Modifier` — éditer un arrivage existant.
- `Rapports` :
  - `Livrés du...au...` — sélection par date.
  - `En cours de livraison` → sous-menus : par catégorie, par arrivage, par article.
  - `Livrés` → sous-menus : par catégorie, par arrivage, tous les articles.

Exemples :

- Générer toutes les livraisons en cours : menu `Rapports` → `En cours de livraison` → `Tous les articles`.
- Voir les livraisons d'une catégorie : `Rapports` → `En cours de livraison` → `Par Categorie` puis sélectionnez la catégorie.

## 7 — Base de données

- Fichier : `%APPDATA%/Mon Arrivage/categories.db` (nom configurable via `.env`).
- Le schéma est créé automatiquement par `main.utils.db.DatabaseManager.initialize()` ([Arrivage/main/utils/db.py](Arrivage/main/utils/db.py#L1)).

Conseil : pour repartir à zéro, fermez l'application et renommez/supprimez le fichier DB.

## 8 — Logs

- Emplacement : `%APPDATA%/Mon Arrivage/logs/app.log` (configuré dans [Arrivage/logger_config.py](Arrivage/logger_config.py#L1)).

## 9 — Packaging (exécutable)

Le projet contient un exemple de commande PyInstaller dans `PYINS SCRIPT.txt`.

Commande exemple :

```powershell
PyInstaller --name "Mon Arrivage" --windowed --onefile --icon=main/icons/logo.ico \
  --add-data "main/icons;main/icons" --add-data "fonts;fonts" --add-data "config.json;." \
  --add-data "requirements.txt;." app.py
```

Après exécution, récupérez l'exécutable dans le dossier `dist\Mon Arrivage`.

## 10 — Exporter la documentation en PDF

Pour générer un PDF de ce guide localement, installez `pandoc` et (optionnellement) `xelatex`, puis exécutez :

```powershell
pandoc USER_GUIDE.md -o USER_GUIDE.pdf --pdf-engine=xelatex
```

Je fournis un petit script PowerShell `scripts\generate_userguide_pdf.ps1` qui exécute cette commande (voir plus bas).

## 11 — Dépannage commun

- Erreur d'import PyQt6 : activez l'environnement virtuel et exécutez `pip install PyQt6`.
- Problèmes de police/ressources manquantes après packaging : utilisez l'option `--add-data` de PyInstaller (ex. icônes, fonts, config.json).
- L'application ne démarre pas : vérifier `%APPDATA%/Mon Arrivage/logs/app.log` pour stacktrace.

## 12 — Questions fréquentes (FAQ)

- Q : Où sont stockées les images ?
  - R : Par défaut dans le dossier `images` du projet et le chemin configuré par `ARRIVAGE_IMG` dans `.env`.
- Q : Puis-je exporter les rapports en CSV/Excel ?
  - R : Les rapports sont générés via pandas DataFrame et affichés ; vous pouvez modifier le code (`main/main.py`) pour ajouter une option d'export `df.to_csv()` ou `df.to_excel()`.

## 13 — Contribuer

- Forkez le dépôt, créez une branche, faites vos modifications puis ouvrez une PR.
- Respectez la structure du projet et testez en local.

## 14 — Script de génération PDF

Fichier : `scripts\generate_userguide_pdf.ps1`

Contenu :

```powershell
param(
  [string]$Input = "USER_GUIDE.md",
  [string]$Output = "USER_GUIDE.pdf"
)

if (-not (Get-Command pandoc -ErrorAction SilentlyContinue)) {
  Write-Error "Pandoc n'est pas installé. Installez pandoc pour utiliser ce script."
  exit 1
}

pandoc $Input -o $Output --pdf-engine=xelatex
Write-Host "PDF généré : $Output"
```

## 15 — Remarques finales

Si vous souhaitez que je génère et ajoute le PDF directement dans le dépôt, autorisez-moi à tenter une conversion maintenant (requiert `pandoc` installé sur cette machine). Sinon, exécutez le script ci-dessus localement.
