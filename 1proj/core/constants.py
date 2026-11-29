# Constantes globales du jeu

CANVAS_W, CANVAS_H = 860, 740
PANEL_W = 290
WIN_W, WIN_H = CANVAS_W + PANEL_W, CANVAS_H
CX, CY = CANVAS_W // 2, CANVAS_H // 2
HEX_SIZE = 32
GRID_RADIUS = 4

# --- Couleurs du theme (monde souterrain) ---
BG_DARK = "#1a120a"
BG_PANEL = "#2a1e14"
BG_PANEL_LIGHT = "#3a2e20"
GOLD = "#d4a030"
GOLD_LIGHT = "#f0c860"
GOLD_DARK = "#8a6010"
TEXT_LIGHT = "#e8dcc8"
TEXT_DIM = "#8a7a68"
WOOD_BG = "#3a2a1a"
WOOD_BORDER = "#5a4a30"

# Theme visuel de chaque couche (0=fond bleu, 3=surface verte)
LAYER_THEMES = {
    3: {"name": "Surface",  "desc": "Prairie herbeuse",
        "bg": "#1a3a0e", "cell": "#2d5a1e", "border": "#4a8030",
        "hole": "#0d1a08", "hole_b": "#2a4a1a",
        "spec": "#1a4a28", "spec_b": "#50c070", "accent": "#5a9a30"},
    2: {"name": "Argile",   "desc": "Terre argileuse",
        "bg": "#2a1208", "cell": "#6b3020", "border": "#984838",
        "hole": "#1a0a04", "hole_b": "#5a2818",
        "spec": "#4a2515", "spec_b": "#e08050", "accent": "#b05030"},
    1: {"name": "Grès",     "desc": "Sable et gravier",
        "bg": "#2a1a08", "cell": "#7a5525", "border": "#b08040",
        "hole": "#1a0f05", "hole_b": "#6a4820",
        "spec": "#5a4020", "spec_b": "#e0b060", "accent": "#c08a40"},
    0: {"name": "Roche",    "desc": "Roche profonde",
        "bg": "#0c1520", "cell": "#1e3050", "border": "#3a6090",
        "hole": "#060a10", "hole_b": "#2a4570",
        "spec": "#1a2848", "spec_b": "#60a0e0", "accent": "#4080c0"},
    # Couches supplementaires pour le mode perso (5-6 plateaux)
    4: {"name": "Magma",    "desc": "Galeries volcaniques",
        "bg": "#200808", "cell": "#4a1010", "border": "#802020",
        "hole": "#100404", "hole_b": "#601818",
        "spec": "#3a0c0c", "spec_b": "#ff6040", "accent": "#c03020"},
    5: {"name": "Cristal",  "desc": "Caverne cristalline",
        "bg": "#0a0820", "cell": "#1a1850", "border": "#3030a0",
        "hole": "#050410", "hole_b": "#2020a0",
        "spec": "#181848", "spec_b": "#8080ff", "accent": "#5050d0"},
}

# Les 4 equipes de taupes (couleurs et noms)
TEAMS = [
    {"name": "Vision Tunnel",        "color": "#f0c040", "dark": "#b08a20",
     "light": "#ffe870", "icon": "🦔"},
    {"name": "Manieurs de Pelles",   "color": "#4488dd", "dark": "#2260aa",
     "light": "#70b0ff", "icon": "🦔"},
    {"name": "Fouinard & Fils",      "color": "#44bb66", "dark": "#208840",
     "light": "#70ee90", "icon": "🦔"},
    {"name": "Brigade Pelleteuses",  "color": "#dd4455", "dark": "#aa2233",
     "light": "#ff7080", "icon": "🦔"},
]
PLAYER_NAMES = [f"Joueur {i+1}" for i in range(4)]

DISCS_BASE = [1, 2, 2, 3, 3, 4]

# Positions des trous pour le mode classique (avant rotation)
CLASSIC_HOLES = {
    3: [(2,-1),(-1,2),(-2,1),(1,-2),(3,-1),(0,3),(-3,2),
        (-1,-2),(2,-3),(4,-2),(-2,4),(-4,2),(2,-4)],          # 13 trous
    2: [(1,0),(-1,1),(0,-1),(2,-2),(-2,2),(3,-1),(-1,-1),(0,3)], # 8 trous
    1: [(1,-1),(-1,2),(2,-3),(-2,1)],                           # 4 trous
    0: [(0,0)],                                                  # Pelle d'Or
}
CLASSIC_SPECIALS = {
    3: [],
    2: [(-2,0),(3,-3),(0,2)],
    1: [(0,-2),(2,0),(-2,2)],
    0: [(2,-1),(-1,2),(-1,-1)],
}
# Chemins pleins du plateau bleu (regle 2 joueurs)
BLUE_SOLID_DIRS_BASE = [(1, 0), (-1, 1), (0, -1)]

# Les 6 directions hexagonales
HEX_DIRS = [(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]