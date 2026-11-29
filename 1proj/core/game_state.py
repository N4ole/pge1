# game_state.py - Gestion de l'etat du jeu (logique, tours, regles)

import random
from core.constants import *
from core.hex_grid import *


class GameState:
    """Etat complet d'une partie. Contient le plateau, les pions,
    les trous, et gere les regles du jeu."""

    def __init__(self, n_players, rotations, custom_config=None):
        self.n_players = n_players
        self.rotations = rotations
        self.custom_config = custom_config
        self.cells = all_cells()
        self.cell_set = set(self.cells)
        self.phase = "POSE"
        self.current = 0
        self.pions = {}             # {(q,r): numero_joueur}
        self.holes = set()
        self.specials = set()
        self.solid_dirs = []
        self.move_dist = 0
        self.selected = None
        self.bonus_pending = False   # vrai si on est en tour bonus (case champignon)
        self.log = []
        self.eliminated = set()
        self.winner = None

        if custom_config is not None:
            # Mode perso
            self.n_layers = custom_config["n_layers"]
            self.layer = self.n_layers - 1
            self.discs = [custom_config["discs"][:] for _ in range(n_players)]
            self.pions_per_player = custom_config["pions_per_player"]
            self._all_holes = custom_config["holes"]
            self._all_specials = custom_config["specials"]
        else:
            # Mode classique
            self.n_layers = 4
            self.layer = 3
            self.discs = [DISCS_BASE[:] for _ in range(n_players)]
            self.pions_per_player = {2: 10, 3: 7, 4: 6}[n_players]
            self._all_holes = None
            self._all_specials = None

        self.disc_visible = [[] for _ in range(n_players)]
        self._init_layer()

    def _init_layer(self):
        """Charge les trous et cases speciales de la couche courante."""
        if self.custom_config is not None:
            layer_holes = self._all_holes.get(self.layer,
                                              self._all_holes.get(str(self.layer), []))
            layer_specials = self._all_specials.get(self.layer,
                                                    self._all_specials.get(str(self.layer), []))
            self.holes = {tuple(h) for h in layer_holes}
            self.specials = {tuple(s) for s in layer_specials}
            self.solid_dirs = []
            if self.layer == 0:
                self.solid_dirs = [(1, 0), (-1, 1), (0, -1)]
        else:
            rot = self.rotations[self.layer]
            base_holes = CLASSIC_HOLES[self.layer]
            base_specials = CLASSIC_SPECIALS[self.layer]
            self.holes = set(rotate_positions(base_holes, rot))
            self.specials = set(rotate_positions(base_specials, rot))
            if self.layer == 0:
                self.solid_dirs = [rotate_hex(dq, dr, rot)
                                   for (dq, dr) in BLUE_SOLID_DIRS_BASE]

    def add_log(self, msg):
        self.log.insert(0, msg)
        if len(self.log) > 40:
            self.log.pop()

    # --- Gestion des disques ---

    def draw_disc(self):
        """Tire un disque au hasard pour le joueur courant."""
        p = self.current
        hidden = [i for i in range(len(self.discs[p]))
                  if i not in self.disc_visible[p]]
        if not hidden:
            self.disc_visible[p] = []
            hidden = list(range(len(self.discs[p])))
        idx = random.choice(hidden)
        self.disc_visible[p].append(idx)
        self.move_dist = self.discs[p][idx]
        self.add_log(f"⛏ {PLAYER_NAMES[p]} creuse : {self.move_dist}")
        return self.move_dist

    # --- Placement des pions ---

    def place_pion(self, q, r):
        """Place un pion sur (q,r). Retourne True si ok, False sinon."""
        key = (q, r)
        if key not in self.cell_set or key in self.pions or key in self.holes:
            return False
        mine = sum(1 for v in self.pions.values() if v == self.current)
        if mine >= self.pions_per_player:
            return False
        self.pions[key] = self.current
        self.add_log(f"{PLAYER_NAMES[self.current]} place une taupe")
        total_needed = self.n_players * self.pions_per_player
        if len(self.pions) >= total_needed:
            self.phase = "MOVE"
            self.add_log("══ Les taupes commencent à creuser ! ══")
        else:
            self.current = (self.current + 1) % self.n_players
            self._skip_eliminated()
        return True

    def _skip_eliminated(self):
        """Passe les joueurs elimines."""
        for _ in range(self.n_players):
            if self.current not in self.eliminated:
                break
            self.current = (self.current + 1) % self.n_players

    # --- Selection et deplacement ---

    def select_pion(self, q, r):
        """Selectionne un de nos pions."""
        if (q, r) in self.pions and self.pions[(q, r)] == self.current:
            self.selected = (q, r)
            return True
        return False

    def move_pion(self, q2, r2):
        """Deplace le pion selectionne vers (q2,r2).
        Verifie toutes les regles : ligne droite, distance, chemin libre, etc."""
        if self.selected is None or self.move_dist == 0:
            return False
        q1, r1 = self.selected
        res = get_direction(q1, r1, q2, r2)
        if res is None:
            return False
        dq, dr, dist = res
        if dist != self.move_dist:
            return False
        if (q2, r2) not in self.cell_set:
            return False

        # On verifie que personne bloque le chemin
        path = line_cells(q1, r1, dq, dr, dist - 1)
        for cell in path:
            if cell in self.pions:
                return False
        if (q2, r2) in self.pions:
            return False

        # Regle speciale plateau bleu avec 2 joueurs
        if (self.layer == 0 and (q2, r2) == (0, 0)
                and self.n_players == 2):
            if (dq, dr) not in self.solid_dirs:
                self.add_log("⚠ Chemin en pointillés ! (2 joueurs)")
                return False

        # En bonus, on peut pas finir sur une autre case speciale
        if self.bonus_pending and (q2, r2) in self.specials:
            self.add_log("⚠ Pas de spéciale en bonus !")
            return False

        # OK, on bouge
        del self.pions[(q1, r1)]
        self.pions[(q2, r2)] = self.current
        self.add_log(f"{PLAYER_NAMES[self.current]} avance sa taupe")
        self.selected = None
        self.move_dist = 0

        # Case speciale = tour bonus
        bonus = False
        if (q2, r2) in self.specials and not self.bonus_pending:
            self.add_log("🍄 Case spéciale — tour bonus !")
            self.bonus_pending = True
            bonus = True
        if (q2, r2) in self.holes:
            self.add_log("🕳 Dans un trou de creusage !")

        # Verifier si on doit soulever le plateau
        if self._check_lift():
            self.bonus_pending = False
            return True
        if bonus:
            return True
        self.bonus_pending = False
        self.current = (self.current + 1) % self.n_players
        self._skip_eliminated()
        return True

    def _check_lift(self):
        """Soulevement quand tous les trous sont remplis."""
        if not all(h in self.pions for h in self.holes):
            return False
        self.add_log("═══ SOULÈVEMENT DE COUCHE ! ═══")

        # Seuls les pions dans les trous survivent
        survivors = {k: v for k, v in self.pions.items() if k in self.holes}
        self.pions = survivors

        # Si on est au fond, c'est la victoire
        if self.layer == 0:
            for player in survivors.values():
                self.winner = player
                self.add_log(f"🏆 {PLAYER_NAMES[player]} remporte la Pelle d'Or !")
                return True

        # Sinon on descend
        self.layer -= 1
        self._init_layer()

        # Eliminer les joueurs qui n'ont plus de pions
        for p in range(self.n_players):
            if p not in self.eliminated:
                if not any(v == p for v in self.pions.values()):
                    self.eliminated.add(p)
                    self.add_log(f"💀 {PLAYER_NAMES[p]} est éliminé !")

        theme = LAYER_THEMES.get(self.layer, LAYER_THEMES[0])
        self.add_log(f"▼ Descente : {theme['name']} — {theme['desc']}")
        self._skip_eliminated()
        self.phase = "MOVE"
        return True

    def can_move_any(self):
        """Verifie si le joueur courant a au moins 1 coup possible."""
        my_pions = [k for k, v in self.pions.items() if v == self.current]
        all_in_holes = all(p in self.holes for p in my_pions)
        if all_in_holes and my_pions:
            return False
        for (q, r) in my_pions:
            for dq, dr in HEX_DIRS:
                q2 = q + dq * self.move_dist
                r2 = r + dr * self.move_dist
                if (q2, r2) not in self.cell_set:
                    continue
                if (q2, r2) in self.pions:
                    continue
                path = line_cells(q, r, dq, dr, self.move_dist - 1)
                if all(c not in self.pions for c in path):
                    return True
        return False

    def get_valid_moves(self, q, r):
        """Liste les destinations possibles pour un pion en (q,r)."""
        moves = []
        if self.move_dist == 0:
            return moves
        for dq, dr in HEX_DIRS:
            q2 = q + dq * self.move_dist
            r2 = r + dr * self.move_dist
            if (q2, r2) not in self.cell_set:
                continue
            if (q2, r2) in self.pions:
                continue
            path = line_cells(q, r, dq, dr, self.move_dist - 1)
            if any(c in self.pions for c in path):
                continue
            if (self.layer == 0 and (q2, r2) == (0, 0)
                    and self.n_players == 2
                    and (dq, dr) not in self.solid_dirs):
                continue
            if self.bonus_pending and (q2, r2) in self.specials:
                continue
            moves.append((q2, r2))
        return moves

    # --- Serialisation pour le reseau ---

    def to_dict(self):
        """Convertit l'etat en dict pour l'envoyer en JSON."""
        custom = None
        if self.custom_config is not None:
            holes_ser = {}
            for k, v in self._all_holes.items():
                holes_ser[str(k)] = [list(h) for h in v]
            specials_ser = {}
            for k, v in self._all_specials.items():
                specials_ser[str(k)] = [list(s) for s in v]
            custom = {
                "n_layers": self.n_layers,
                "holes": holes_ser,
                "specials": specials_ser,
                "discs": self.discs[0][:],
                "pions_per_player": self.pions_per_player,
            }
        return {
            "n_players": self.n_players,
            "rotations": self.rotations,
            "layer": self.layer,
            "n_layers": self.n_layers,
            "phase": self.phase,
            "current": self.current,
            "pions": {f"{q},{r}": v for (q, r), v in self.pions.items()},
            "holes": [[q, r] for q, r in self.holes],
            "specials": [[q, r] for q, r in self.specials],
            "solid_dirs": [[q, r] for q, r in self.solid_dirs],
            "discs": self.discs,
            "disc_visible": self.disc_visible,
            "move_dist": self.move_dist,
            "selected": list(self.selected) if self.selected else None,
            "bonus_pending": self.bonus_pending,
            "log": self.log[:20],
            "eliminated": list(self.eliminated),
            "winner": self.winner,
            "pions_per_player": self.pions_per_player,
            "custom_config": custom,
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruit un GameState a partir d'un dict recu du reseau."""
        gs = cls.__new__(cls)
        gs.n_players = data["n_players"]
        gs.rotations = data["rotations"]
        gs.cells = all_cells()
        gs.cell_set = set(gs.cells)
        gs.layer = data["layer"]
        gs.n_layers = data.get("n_layers", 4)
        gs.phase = data["phase"]
        gs.current = data["current"]
        gs.pions = {}
        for k, v in data["pions"].items():
            q, r = k.split(",")
            gs.pions[(int(q), int(r))] = v
        gs.holes = {tuple(h) for h in data["holes"]}
        gs.specials = {tuple(s) for s in data["specials"]}
        gs.solid_dirs = [tuple(d) for d in data["solid_dirs"]]
        gs.discs = data["discs"]
        gs.disc_visible = data["disc_visible"]
        gs.move_dist = data["move_dist"]
        gs.selected = tuple(data["selected"]) if data["selected"] else None
        gs.bonus_pending = data["bonus_pending"]
        gs.log = data["log"]
        gs.eliminated = set(data["eliminated"])
        gs.winner = data["winner"]
        gs.pions_per_player = data["pions_per_player"]
        gs.custom_config = data.get("custom_config")
        if gs.custom_config is not None:
            gs._all_holes = {int(k): v for k, v in gs.custom_config["holes"].items()}
            gs._all_specials = {int(k): v for k, v in gs.custom_config["specials"].items()}
        else:
            gs._all_holes = None
            gs._all_specials = None
        return gs