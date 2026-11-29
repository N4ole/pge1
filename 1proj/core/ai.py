# Gestion de l'IA (joueur ordinateur)
# L'IA joue au hasard parmi les coups possibles

import random
from core.hex_grid import HEX_DIRS, line_cells


class RandomAI:
    """IA basique qui choisit ses coups au hasard."""

    def __init__(self, player_idx):
        self.player_idx = player_idx

    def choose_placement(self, gs):
        """Renvoie une case libre au hasard pour placer un pion."""
        free = [c for c in gs.cells
                if c not in gs.pions and c not in gs.holes]
        if not free:
            return None
        return random.choice(free)

    def choose_move(self, gs):
        """Choisit un pion au hasard et une destination au hasard."""
        mes_pions = [pos for pos, own in gs.pions.items()
                     if own == self.player_idx]

        coups = []
        for pos in mes_pions:
            dests = gs.get_valid_moves(pos[0], pos[1])
            for d in dests:
                coups.append((pos, d))

        if not coups:
            return None
        return random.choice(coups)
