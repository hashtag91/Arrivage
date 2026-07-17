from resource import resource_path
import json
from PyQt6.QtGui import QFontDatabase, QFont

config_path = resource_path("config.json")

with open(config_path, "r") as f:
    config = json.load(f)

colors = config.get("colors", {})

PRIMARY_COLOR = colors.get("primary")
SECONDARY_COLOR = colors.get("secondary")
BACKGROUND_COLOR = colors.get("background")
TEXT_COLOR = colors.get("text")
BTN_COLOR = colors.get("button")
BTN_HOVER_COLOR = colors.get("button_hover")
SAVE_BTN_BG = colors.get("save_btn_bg")
SAVE_BTN_BG_HOVER = colors.get("save_btn_bg_hover")
DANGER_BTN_BG = colors.get("danger_btn")
DANGER_BTN_BG_HOVER = colors.get("danger_btn_hover")

glassmorphism = config.get("glassmorphism", {})
GLASSMORPHISM_BACKGROUND_COLOR = glassmorphism.get("background_color")
GLASSMORPHISM_BORDER = glassmorphism.get("border")
GLASSMORPHISM_BORDER_RADIUS = glassmorphism.get("border_radius")

font_config = config.get("fonts", {})

def load_font(font:str="poppins", size=10, weight=QFont.Weight.Normal):
    # 1. Récupérer le nom du fichier depuis la config
    font_name = font_config.get(font)
    if not font_name:
        return QFont()

    # 2. Obtenir le chemin absolu correct (une seule fois)
    font_path = resource_path(font_name)
    
    # 3. Charger la police dans PyQt6
    font_id = QFontDatabase.addApplicationFont(font_path)
    
    if font_id != -1:
        # 4. Récupérer les familles disponibles pour cet ID
        families = QFontDatabase.applicationFontFamilies(font_id)
        if families:
            return QFont(families[0], size, weight)
        
    return QFont()  # Retourne la police par défaut du système en cas d'échec