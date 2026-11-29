# Fonctions de dessin pour le plateau (taupes, hexagones, disques)

import math
import tkinter as tk
from core.constants import *

def hex_points(cx, cy, size):
    """Calcule les 6 sommets d'un hexagone flat-top."""
    pts = []
    for i in range(6):
        angle = math.pi / 180 * (60 * i)
        pts.append(cx + size * math.cos(angle))
        pts.append(cy + size * math.sin(angle))
    return pts

def draw_hex(canvas, cx, cy, size, fill, outline, width=1):
    pts = hex_points(cx, cy, size)
    canvas.create_polygon(pts, fill=fill, outline=outline, width=width,
                          smooth=False)

def draw_hex_shadow(canvas, cx, cy, size, color="#000000"):
    """Ombre portee sous l'hexagone pour la profondeur."""
    pts = hex_points(cx, cy + 3, size)
    canvas.create_polygon(pts, fill=color, outline="", stipple="gray25")

def board_outline_pts(cx, cy, size, radius):
    """Points du contour hexagonal du plateau."""
    r = size * (radius + 0.8) * math.sqrt(3)
    pts = []
    for i in range(6):
        angle = math.pi / 180 * (60 * i + 30)
        pts.append(cx + r * math.cos(angle))
        pts.append(cy + r * math.sin(angle))
    return pts

def draw_mole(canvas, cx, cy, r, team_idx):
    """Dessine une taupe avec un casque de couleur."""
    t = TEAMS[team_idx]
    col, dark, light = t["color"], t["dark"], t["light"]
    # Corps
    canvas.create_oval(cx - r, cy - r, cx + r, cy + r,
                       fill=col, outline=dark, width=2)
    # Oreilles
    ear_r = r * 0.35
    for dx in [-r * 0.55, r * 0.55]:
        canvas.create_oval(cx + dx - ear_r, cy - r * 0.7 - ear_r,
                           cx + dx + ear_r, cy - r * 0.7 + ear_r,
                           fill=dark, outline="")
    # Yeux
    eye_r = r * 0.15
    for dx in [-r * 0.3, r * 0.3]:
        canvas.create_oval(cx + dx - eye_r, cy - r * 0.15 - eye_r,
                           cx + dx + eye_r, cy - r * 0.15 + eye_r,
                           fill="white", outline="")
        pr = eye_r * 0.6
        canvas.create_oval(cx + dx - pr, cy - r * 0.15 - pr,
                           cx + dx + pr, cy - r * 0.15 + pr,
                           fill="#1a1a1a", outline="")
    # Nez
    nr = r * 0.2
    canvas.create_oval(cx - nr, cy + r * 0.15 - nr,
                       cx + nr, cy + r * 0.15 + nr,
                       fill="#3a2a1a", outline="#2a1a0a")
    # Casque
    canvas.create_polygon(
        cx, cy - r - 3,
        cx - r * 0.5, cy - r * 0.45,
        cx + r * 0.5, cy - r * 0.45,
        fill=light, outline=dark, width=1)

def draw_disc_visual(canvas, cx, cy, r, number, color):
    """Dessine un disque (style pierre avec un chiffre dessus)."""
    canvas.create_oval(cx - r, cy - r, cx + r, cy + r,
                       fill="#5a4a3a", outline="#3a2a1a", width=2)
    canvas.create_oval(cx - r + 3, cy - r + 3, cx + r - 3, cy + r - 3,
                       fill="#6a5a4a", outline="")
    canvas.create_text(cx, cy, text=str(number),
                       fill=color, font=("Georgia", int(r * 0.9), "bold"))