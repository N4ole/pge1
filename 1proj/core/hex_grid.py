# Fonctions de grille hexagonale (coordonnees axiales)
# On fait tout a la main, sans librairie externe

import math
from core.constants import *

def hex_to_pixel(q, r, cx=CX, cy=CY, size=HEX_SIZE):
    """Convertit les coords axiales en pixels (flat-top)."""
    x = cx + size * (3/2 * q)
    y = cy + size * (math.sqrt(3)/2 * q + math.sqrt(3) * r)
    return x, y

def pixel_to_hex(px, py, cx=CX, cy=CY, size=HEX_SIZE):
    """Convertit un pixel en coords axiales (avec arrondi cube)."""
    q = (2/3 * (px - cx)) / size
    r = (-1/3 * (px - cx) + math.sqrt(3)/3 * (py - cy)) / size
    return cube_round(q, r)

def cube_round(q, r):
    """Arrondi des coords flottantes vers la case la plus proche."""
    s = -q - r
    rq, rr, rs = round(q), round(r), round(s)
    dq, dr, ds = abs(rq - q), abs(rr - r), abs(rs - s)
    if dq > dr and dq > ds:
        rq = -rr - rs
    elif dr > ds:
        rr = -rq - rs
    return rq, rr

def hex_distance(q1, r1, q2, r2):
    """Distance entre 2 cases en coordonnees axiales."""
    return (abs(q1 - q2) + abs(q1 + r1 - q2 - r2) + abs(r1 - r2)) // 2

def all_cells(radius=GRID_RADIUS):
    """Genere toutes les cases de la grille."""
    cells = []
    for q in range(-radius, radius + 1):
        for r in range(-radius, radius + 1):
            if abs(q + r) <= radius:
                cells.append((q, r))
    return cells

def line_cells(q0, r0, dq, dr, steps):
    """Cases sur une ligne droite (sans la case depart)."""
    return [(q0 + dq * i, r0 + dr * i) for i in range(1, steps + 1)]

def get_direction(q0, r0, q1, r1):
    """Retourne (dq, dr, dist) si c'est une ligne droite hex, sinon None."""
    dq, dr = q1 - q0, r1 - r0
    dist = hex_distance(q0, r0, q1, r1)
    if dist == 0:
        return None
    udq, udr = dq // dist, dr // dist
    if (udq, udr) in HEX_DIRS and udq * dist == dq and udr * dist == dr:
        return udq, udr, dist
    return None

def rotate_hex(q, r, times=1):
    """Rotation de 60 degres (sens horaire) autour du centre."""
    for _ in range(times % 6):
        q, r = -r, q + r
    return q, r

def rotate_positions(positions, times):
    """Applique la rotation a une liste de positions."""
    return [rotate_hex(q, r, times) for (q, r) in positions]