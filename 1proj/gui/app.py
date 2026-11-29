from network.protocol import NET_PORT
import tkinter as tk
from tkinter import messagebox
import random
from core.constants import *
from core.hex_grid import *
from core.game_state import GameState
from core.ai import RandomAI
from core.board_generator import generer_plateaux, disques_custom, pions_custom
from network.server import GameServer
from network.client import GameClient
from gui.drawing import *

# --- Application principale ---
class TaupesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Taupes et Compagnie — Monde Souterrain")
        self.root.configure(bg=BG_DARK)
        self.root.resizable(False, False)
        self.gs = None
        # Réseau
        self.network_mode = False
        self.local_player_idx = None
        self.server = None
        self.client = None
        # IA
        self.ai_players = {}  # {player_idx: RandomAI}
        self.ai_mode = False
        # Mode de jeu
        self.game_mode = "classic"  # "classic" ou "custom"
        self.custom_config = None
        self._show_menu()

    def _clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def _cleanup_network(self):
        """Nettoie les ressources réseau."""
        if self.server:
            self.server.stop()
            self.server = None
        if self.client:
            self.client.disconnect()
            self.client = None
        self.network_mode = False
        self.local_player_idx = None

    # --- Menu principal ---
    def _show_menu(self):
        self._cleanup_network()
        self._clear()
        self.root.geometry("700x620")
        c = tk.Canvas(self.root, width=700, height=620,
                      bg=BG_DARK, highlightthickness=0)
        c.pack()
        # Fond terreux
        for i in range(62):
            y = i * 10
            shade = max(0, min(255, 26 + i))
            col = f"#{shade:02x}{int(shade*0.7):02x}{int(shade*0.4):02x}"
            c.create_rectangle(0, y, 700, y + 10, fill=col, outline="")
        # Galeries décoratives
        for _ in range(12):
            rx = random.randint(50, 650)
            ry = random.randint(200, 600)
            rw = random.randint(20, 60)
            c.create_oval(rx - rw, ry - rw // 2, rx + rw, ry + rw // 2,
                          fill="#1a1008", outline="#2a1a10", stipple="gray50")
        # Titre
        c.create_text(350, 82, text="TAUPES", fill="#1a1008",
                      font=("Georgia", 52, "bold"))
        c.create_text(350, 80, text="TAUPES", fill=GOLD,
                      font=("Georgia", 52, "bold"))
        c.create_text(350, 140, text="et  C O M P A G N I E",
                      fill=GOLD_LIGHT, font=("Georgia", 18))
        c.create_text(350, 180, text="— Monde Souterrain —",
                      fill=TEXT_DIM, font=("Georgia", 13, "italic"))
        c.create_text(350, 215,
                      text="Creusez autant que la pelle peut porter !",
                      fill="#8a7a58", font=("Georgia", 11, "italic"))
        # Pelle d'Or
        c.create_text(350, 260, text="⛏", fill=GOLD, font=("Segoe UI Emoji", 28))
        # Boutons
        self._menu_buttons = []
        for i, (txt, cmd) in enumerate([
            ("⛏  Partie Locale", self._show_mode_select),
            ("🤖  Contre l'Ordinateur", self._show_ai_setup),
            ("🌐  Partie en Réseau", self._show_network_menu),
            ("📜  Règles du Jeu", self._show_rules),
            ("✖  Quitter", self.root.quit),
        ]):
            y = 300 + i * 50
            bid = self._draw_wood_button(c, 350, y, 260, 40, txt)
            c.tag_bind(bid, "<Button-1>", lambda e, fn=cmd: fn())

    def _draw_wood_button(self, canvas, cx, cy, w, h, text):
        """Dessine un bouton style planche de bois."""
        tag = f"btn_{id(text)}"
        # Ombre
        canvas.create_rectangle(cx - w//2 + 3, cy - h//2 + 3,
                                cx + w//2 + 3, cy + h//2 + 3,
                                fill="#0a0804", outline="", tags=tag)
        # Planche
        canvas.create_rectangle(cx - w//2, cy - h//2,
                                cx + w//2, cy + h//2,
                                fill=WOOD_BG, outline=WOOD_BORDER, width=2, tags=tag)
        # Texture
        canvas.create_line(cx - w//2 + 8, cy - 2, cx + w//2 - 8, cy - 2,
                           fill="#4a3a28", tags=tag)
        canvas.create_line(cx - w//2 + 8, cy + 5, cx + w//2 - 8, cy + 5,
                           fill="#302218", tags=tag)
        # Texte
        canvas.create_text(cx, cy, text=text, fill=GOLD_LIGHT,
                           font=("Georgia", 13, "bold"), tags=tag)
        return tag

    # --- Choix du mode de jeu ---
    def _show_mode_select(self):
        """Menu de sélection du mode de jeu (classique ou personnalisable)."""
        self.ai_mode = False
        self.ai_players = {}
        self._clear()
        self.root.geometry("700x450")
        c = tk.Canvas(self.root, width=700, height=450,
                      bg=BG_DARK, highlightthickness=0)
        c.pack()
        c.create_rectangle(0, 0, 700, 450, fill=BG_DARK, outline="")
        c.create_text(350, 50, text="Choisissez votre mode de jeu",
                      fill=GOLD, font=("Georgia", 20, "bold"))
        # Classique
        tag = self._draw_wood_button(c, 350, 160, 320, 55,
                                     "⛏  Mode Classique")
        c.tag_bind(tag, "<Button-1>",
                   lambda e: self._set_mode_and_go("classic"))
        c.create_text(350, 205, text="4 plateaux fixes · Règles originales",
                      fill=TEXT_DIM, font=("Georgia", 10, "italic"))
        # Personnalisable
        tag = self._draw_wood_button(c, 350, 280, 320, 55,
                                     "🎲  Mode Personnalisable")
        c.tag_bind(tag, "<Button-1>",
                   lambda e: self._set_mode_and_go("custom"))
        c.create_text(350, 325, text="3 à 6 plateaux · Trous aléatoires",
                      fill=TEXT_DIM, font=("Georgia", 10, "italic"))
        # Retour
        tag = self._draw_wood_button(c, 350, 400, 180, 36, "← Retour")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_menu())

    def _set_mode_and_go(self, mode):
        self.game_mode = mode
        if mode == "custom":
            self._show_custom_layer_select()
        else:
            self.custom_config = None
            self._show_player_select()

    # --- Mode personnalisable (choix nb plateaux) ---
    def _show_custom_layer_select(self):
        """Sélection du nombre de plateaux pour le mode personnalisable."""
        self._clear()
        self.root.geometry("700x450")
        c = tk.Canvas(self.root, width=700, height=450,
                      bg=BG_DARK, highlightthickness=0)
        c.pack()
        c.create_rectangle(0, 0, 700, 450, fill=BG_DARK, outline="")
        c.create_text(350, 45, text="Nombre de plateaux",
                      fill=GOLD, font=("Georgia", 20, "bold"))
        c.create_text(350, 75, text="Plus de plateaux = partie plus longue",
                      fill=TEXT_DIM, font=("Georgia", 11))
        holes_counts = [1, 4, 8, 13, 19, 26]
        for i, n in enumerate([3, 4, 5, 6]):
            x = 100 + i * 150
            y = 210
            tag = f"lay{n}"
            c.create_oval(x - 50, y - 50, x + 50, y + 50,
                          fill="#2a1e12", outline=GOLD_DARK, width=3, tags=tag)
            c.create_text(x, y - 8, text=str(n), fill=GOLD_LIGHT,
                          font=("Georgia", 32, "bold"), tags=tag)
            c.create_text(x, y + 25, text="plateaux", fill=TEXT_DIM,
                          font=("Georgia", 10), tags=tag)
            trous_txt = f"Trous : {', '.join(str(h) for h in holes_counts[:n])}"
            c.create_text(x, y + 70, text=trous_txt,
                          fill=TEXT_DIM, font=("Georgia", 8, "italic"))
            c.tag_bind(tag, "<Button-1>",
                       lambda e, nn=n: self._prepare_custom(nn))
        tag = self._draw_wood_button(c, 350, 400, 180, 36, "← Retour")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_mode_select())

    def _prepare_custom(self, n_layers):
        """Prépare la config personnalisable et passe au choix des joueurs."""
        holes, specials = generer_plateaux(n_layers)
        self.custom_n_layers = n_layers
        self.custom_holes = holes
        self.custom_specials = specials
        self._show_player_select()

    # --- Contre l'ordinateur ---
    def _show_ai_setup(self):
        """Configuration de la partie contre l'IA."""
        self.ai_mode = True
        self.game_mode = "classic"
        self.custom_config = None
        self._clear()
        self.root.geometry("700x450")
        c = tk.Canvas(self.root, width=700, height=450,
                      bg=BG_DARK, highlightthickness=0)
        c.pack()
        c.create_rectangle(0, 0, 700, 450, fill=BG_DARK, outline="")
        c.create_text(350, 50, text="🤖 Partie contre l'Ordinateur",
                      fill=GOLD, font=("Georgia", 20, "bold"))
        c.create_text(350, 85, text="Vous jouez contre des taupes robots",
                      fill=TEXT_DIM, font=("Georgia", 11))
        for i, n in enumerate([2, 3, 4]):
            x = 175 + i * 175
            y = 220
            ai_count = n - 1
            tag = f"ai{n}"
            c.create_oval(x - 60, y - 60, x + 60, y + 60,
                          fill="#2a1e12", outline=GOLD_DARK, width=3, tags=tag)
            c.create_text(x, y - 10, text=str(n), fill=GOLD_LIGHT,
                          font=("Georgia", 36, "bold"), tags=tag)
            c.create_text(x, y + 25, text="joueurs", fill=TEXT_DIM,
                          font=("Georgia", 11), tags=tag)
            c.create_text(x, y + 80,
                          text=f"Vous + {ai_count} 🤖",
                          fill=TEXT_DIM, font=("Georgia", 10, "italic"))
            c.tag_bind(tag, "<Button-1>",
                       lambda e, nn=n: self._start_ai_setup(nn))
        tag = self._draw_wood_button(c, 350, 400, 180, 36, "← Retour")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_menu())

    def _start_ai_setup(self, n_players):
        """Configure les IA et lance l'écran d'orientation."""
        self.ai_players = {}
        for i in range(1, n_players):
            self.ai_players[i] = RandomAI(i)
            PLAYER_NAMES[i] = f"🤖 Robot {i}"
        PLAYER_NAMES[0] = "Joueur 1"
        self._show_setup(n_players)

    # --- Choix du nombre de joueurs ---
    def _show_player_select(self):
        self._clear()
        self.root.geometry("700x450")
        c = tk.Canvas(self.root, width=700, height=450,
                      bg=BG_DARK, highlightthickness=0)
        c.pack()
        c.create_rectangle(0, 0, 700, 450, fill=BG_DARK, outline="")
        mode_label = "Classique" if self.game_mode == "classic" else "Personnalisable"
        c.create_text(350, 30, text=f"Mode : {mode_label}",
                      fill=TEXT_DIM, font=("Georgia", 11, "italic"))
        c.create_text(350, 60, text="Combien de taupes s'affrontent ?",
                      fill=GOLD, font=("Georgia", 20, "bold"))
        c.create_text(350, 90, text="Choisissez le nombre d'équipes",
                      fill=TEXT_DIM, font=("Georgia", 12))
        for i, n in enumerate([2, 3, 4]):
            x = 175 + i * 175
            y = 230
            if self.game_mode == "custom" and hasattr(self, 'custom_n_layers'):
                pions = pions_custom(n, self.custom_n_layers)
            else:
                pions = {2: 10, 3: 7, 4: 6}[n]
            tag = f"p{n}"
            c.create_oval(x - 60, y - 60, x + 60, y + 60,
                          fill="#2a1e12", outline=GOLD_DARK, width=3, tags=tag)
            c.create_text(x, y - 10, text=str(n), fill=GOLD_LIGHT,
                          font=("Georgia", 36, "bold"), tags=tag)
            c.create_text(x, y + 30, text="joueurs", fill=TEXT_DIM,
                          font=("Georgia", 11), tags=tag)
            c.create_text(x, y + 80, text=f"{pions} taupes chacun",
                          fill=TEXT_DIM, font=("Georgia", 10, "italic"))
            c.tag_bind(tag, "<Button-1>",
                       lambda e, nn=n: self._show_setup(nn))
        # Retour
        tag = self._draw_wood_button(c, 350, 410, 180, 36, "← Retour")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_mode_select())

    # --- Ecran d'orientation des plateaux ---
    def _show_setup(self, n_players):
        self._clear()
        self.n_players = n_players
        self.setup_rotations = [0, 0, 0, 0]
        self.root.geometry("800x600")
        self.setup_canvas = tk.Canvas(self.root, width=800, height=600,
                                      bg=BG_DARK, highlightthickness=0)
        self.setup_canvas.pack()
        self._draw_setup()

    def _draw_setup(self):
        c = self.setup_canvas
        c.delete("all")
        c.create_text(400, 35, text="Orientation des plateaux",
                      fill=GOLD, font=("Georgia", 20, "bold"))
        c.create_text(400, 60,
                      text="Cliquez sur un plateau pour le tourner de 60°",
                      fill=TEXT_DIM, font=("Georgia", 11))
        names = ["Roche (fond)", "Grès", "Argile", "Surface (haut)"]
        mini_size = 8
        mini_radius = 4
        positions = [(130, 250), (310, 250), (490, 250), (670, 250)]
        for idx in range(4):
            px, py = positions[idx]
            theme = LAYER_THEMES[idx]
            rot = self.setup_rotations[idx]
            tag = f"board_{idx}"
            # Fond du mini plateau
            outline = board_outline_pts(px, py, mini_size, mini_radius)
            c.create_polygon(outline, fill=theme["bg"],
                             outline=theme["accent"], width=2, tags=tag)
            # Grille triangulaire mini
            cells = all_cells(mini_radius)
            cell_set = set(cells)
            holes = set(rotate_positions(CLASSIC_HOLES[idx], rot))
            specials = set(rotate_positions(CLASSIC_SPECIALS[idx], rot))
            # Lignes
            edge_dirs = [(1, 0), (0, 1), (1, -1)]
            for (q, r) in cells:
                x1, y1 = hex_to_pixel(q, r, px, py, mini_size)
                for dq, dr in edge_dirs:
                    nq, nr = q + dq, r + dr
                    if (nq, nr) in cell_set:
                        x2, y2 = hex_to_pixel(nq, nr, px, py, mini_size)
                        c.create_line(x1, y1, x2, y2,
                                      fill=theme["border"], width=1, tags=tag)
            # Nœuds
            for (q, r) in cells:
                x, y = hex_to_pixel(q, r, px, py, mini_size)
                if (q, r) in holes:
                    c.create_oval(x - 3, y - 3, x + 3, y + 3,
                                  fill="#e8e0d0", outline=theme["hole_b"],
                                  width=1, tags=tag)
                elif (q, r) in specials:
                    c.create_oval(x - 3, y - 3, x + 3, y + 3,
                                  fill=theme["spec"], outline=theme["spec_b"],
                                  width=1, tags=tag)
                else:
                    c.create_oval(x - 1, y - 1, x + 1, y + 1,
                                  fill=theme["accent"], outline="", tags=tag)
            # Label
            c.create_text(px, py + 75, text=names[idx],
                          fill=theme["accent"], font=("Georgia", 10, "bold"))
            c.create_text(px, py + 95, text=f"Rotation : {rot} × 60°",
                          fill=TEXT_DIM, font=("Georgia", 9))
            c.tag_bind(tag, "<Button-1>",
                       lambda e, i=idx: self._rotate_board(i))
        # Info 1296 configurations
        c.create_text(400, 420,
                      text=f"Configuration actuelle : "
                           f"{self.setup_rotations[0]}-{self.setup_rotations[1]}-"
                           f"{self.setup_rotations[2]}-{self.setup_rotations[3]}  "
                           f"(1296 possibles)",
                      fill=TEXT_DIM, font=("Georgia", 10))
        # Bouton Aléatoire
        tag = self._draw_wood_button(c, 300, 480, 200, 38, "🎲 Aléatoire")
        c.tag_bind(tag, "<Button-1>", lambda e: self._random_setup())
        # Bouton Commencer
        tag = self._draw_wood_button(c, 530, 480, 200, 38, "⛏ Commencer !")
        c.tag_bind(tag, "<Button-1>",
                   lambda e: self._start_game(self.n_players,
                                              self.setup_rotations[:]))
        # Retour
        tag = self._draw_wood_button(c, 400, 550, 180, 34, "← Retour")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_player_select())

    def _rotate_board(self, idx):
        self.setup_rotations[idx] = (self.setup_rotations[idx] + 1) % 6
        self._draw_setup()

    def _random_setup(self):
        self.setup_rotations = [random.randint(0, 5) for _ in range(4)]
        self._draw_setup()
    # --- Regles du jeu ---
    def _show_rules(self):
        self._clear()
        self.root.geometry("700x550")
        f = tk.Frame(self.root, bg=BG_DARK)
        f.pack(fill="both", expand=True)
        tk.Label(f, text="📜 Règles du Jeu", font=("Georgia", 20, "bold"),
                 bg=BG_DARK, fg=GOLD).pack(pady=(20, 10))
        # Bouton retour packĂ© EN PREMIER (side=bottom) pour qu'il reste toujours visible
        btn = tk.Button(f, text="← Retour au menu", font=("Georgia", 11, "bold"),
                        bg=WOOD_BG, fg=GOLD_LIGHT, relief="flat", pady=6,
                        activebackground="#4a3a2a", activeforeground=GOLD,
                        cursor="hand2", command=self._show_menu)
        btn.pack(side="bottom", pady=(0, 15))
        txt = tk.Text(f, font=("Georgia", 11), bg="#1a1208", fg=TEXT_LIGHT,
                      relief="flat", wrap="word", padx=20, pady=15)
        txt.pack(fill="both", expand=True, padx=30, pady=(0, 10))
        rules = (
            "TAUPES ET COMPAGNIE\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "But : Amener une taupe jusqu'à la Pelle d'Or, "
            "cachée sous le plateau le plus profond.\n\n"
            "MISE EN PLACE :\n"
            "• 2 joueurs → 10 taupes | 3 → 7 | 4 → 6\n"
            "• Chaque joueur place ses taupes à tour de rôle "
            "sur la surface (pas dans les trous).\n\n"
            "PHASE DE MOUVEMENT :\n"
            "1. Tirez un disque (valeurs 1-4).\n"
            "2. Déplacez une taupe en ligne droite du nombre exact.\n"
            "3. Impossible de sauter par-dessus une autre taupe.\n"
            "4. La destination doit être libre.\n\n"
            "TROUS & SOULÈVEMENT :\n"
            "• Amenez vos taupes dans les trous pour les faire descendre.\n"
            "• Quand tous les trous sont remplis, la couche est soulevée.\n"
            "• Les taupes hors des trous sont éliminées !\n\n"
            "CASES SPÉCIALES (🍄) :\n"
            "• Arriver sur une case spéciale donne un tour bonus.\n"
            "• Le tour bonus ne peut pas finir sur une autre spéciale.\n\n"
            "PLATEAU BLEU (fond) :\n"
            "• 3 chemins pleins et 3 en pointillés mènent au centre.\n"
            "• À 2 joueurs : seuls les chemins pleins mènent au trou.\n"
            "• Le premier à atteindre le trou central gagne la Pelle d'Or !"
        )
        txt.insert("end", rules)
        txt.config(state="disabled")

    # --- Ecrans reseau ---
    def _show_network_menu(self):
        self._clear()
        self.root.geometry("700x450")
        c = tk.Canvas(self.root, width=700, height=450,
                      bg=BG_DARK, highlightthickness=0)
        c.pack()
        c.create_rectangle(0, 0, 700, 450, fill=BG_DARK, outline="")
        c.create_text(350, 50, text="🌐 Partie en Réseau",
                      fill=GOLD, font=("Georgia", 22, "bold"))
        c.create_text(350, 90, text="Jouez avec vos amis sur le réseau local",
                      fill=TEXT_DIM, font=("Georgia", 11))
        # Héberger
        tag = self._draw_wood_button(c, 350, 180, 280, 50,
                                     "🏠  Héberger une partie")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_host_setup())
        # Rejoindre
        tag = self._draw_wood_button(c, 350, 260, 280, 50,
                                     "🔗  Rejoindre une partie")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_join_screen())
        # Retour
        tag = self._draw_wood_button(c, 350, 380, 180, 36, "← Retour")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_menu())

    def _show_host_setup(self):
        """Choix du nombre de joueurs avant d'héberger."""
        self._clear()
        self.root.geometry("700x450")
        c = tk.Canvas(self.root, width=700, height=450,
                      bg=BG_DARK, highlightthickness=0)
        c.pack()
        c.create_rectangle(0, 0, 700, 450, fill=BG_DARK, outline="")
        c.create_text(350, 50, text="Combien de joueurs ?",
                      fill=GOLD, font=("Georgia", 20, "bold"))
        for i, n in enumerate([2, 3, 4]):
            x = 175 + i * 175
            tag = f"hn{n}"
            c.create_oval(x - 50, 140, x + 50, 240,
                          fill="#2a1e12", outline=GOLD_DARK, width=3, tags=tag)
            c.create_text(x, 175, text=str(n), fill=GOLD_LIGHT,
                          font=("Georgia", 32, "bold"), tags=tag)
            c.create_text(x, 210, text="joueurs", fill=TEXT_DIM,
                          font=("Georgia", 10), tags=tag)
            c.tag_bind(tag, "<Button-1>",
                       lambda e, nn=n: self._show_host_lobby(nn))
        tag = self._draw_wood_button(c, 350, 380, 180, 36, "← Retour")
        c.tag_bind(tag, "<Button-1>", lambda e: self._show_network_menu())

    def _show_host_lobby(self, n_players):
        """Lobby de l'hôte — attend les connexions."""
        self._clear()
        self.root.geometry("700x500")
        self.network_mode = True
        self.local_player_idx = 0

        # Créer le serveur
        def on_lobby_update(players):
            self.root.after(0, lambda: self._refresh_host_lobby(players))

        self.server = GameServer(n_players, on_lobby_update=on_lobby_update)
        self.server.start()
        local_ip = self.server.get_local_ip()

        # L'hôte se connecte aussi comme client (joueur 0)
        self.client = GameClient(
            on_state=lambda data: self.root.after(0, lambda: self._on_net_state(data)),
            on_lobby=lambda p, n: self.root.after(0, lambda: self._refresh_host_lobby(p)),
            on_assign=lambda idx: setattr(self, 'local_player_idx', idx),
            on_game_start=lambda p, r: self.root.after(0, lambda: self._on_net_game_start(p, r)),
            on_disconnect=lambda: self.root.after(0, self._on_disconnect),
        )
        try:
            self.client.connect("127.0.0.1", PLAYER_NAMES[0])
        except Exception:
            messagebox.showerror("Erreur", "Impossible de démarrer le serveur.")
            self._show_menu()
            return

        # Interface lobby
        f = tk.Frame(self.root, bg=BG_DARK)
        f.pack(fill="both", expand=True)
        tk.Label(f, text="🏠 Lobby — En attente", font=("Georgia", 20, "bold"),
                 bg=BG_DARK, fg=GOLD).pack(pady=(20, 5))
        tk.Label(f, text=f"Votre IP : {local_ip}   |   Port : {NET_PORT}",
                 font=("Georgia", 13), bg=BG_DARK, fg=GOLD_LIGHT).pack(pady=5)
        tk.Label(f, text="Les autres joueurs doivent entrer cette adresse",
                 font=("Georgia", 10, "italic"), bg=BG_DARK, fg=TEXT_DIM).pack()
        tk.Frame(f, bg=WOOD_BORDER, height=2).pack(fill="x", padx=60, pady=15)
        tk.Label(f, text=f"Joueurs attendus : {n_players}",
                 font=("Georgia", 11), bg=BG_DARK, fg=TEXT_DIM).pack()
        self._lobby_list_frame = tk.Frame(f, bg=BG_DARK)
        self._lobby_list_frame.pack(pady=10)
        self._lobby_n_players = n_players
        self._lobby_start_btn = tk.Button(
            f, text="⛏ Lancer la partie !", font=("Georgia", 13, "bold"),
            bg=WOOD_BG, fg=GOLD_LIGHT, relief="flat", pady=8,
            activebackground="#4a3a2a", state="disabled",
            command=self._host_start_game)
        self._lobby_start_btn.pack(pady=10)
        tk.Button(f, text="← Annuler", font=("Georgia", 10),
                  bg="#1a1408", fg=TEXT_DIM, relief="flat",
                  command=self._show_menu).pack(pady=5)

    def _refresh_host_lobby(self, players):
        """Rafraîchit la liste des joueurs dans le lobby."""
        if not hasattr(self, '_lobby_list_frame'):
            return
        for w in self._lobby_list_frame.winfo_children():
            w.destroy()
        for i, name in enumerate(players):
            color = TEAMS[i]["color"] if i < len(TEAMS) else TEXT_LIGHT
            tk.Label(self._lobby_list_frame,
                     text=f"  {TEAMS[i]['icon']}  {name}  — {TEAMS[i]['name']}",
                     font=("Georgia", 12), bg=BG_DARK, fg=color).pack(pady=2)
        if len(players) >= self._lobby_n_players:
            self._lobby_start_btn.config(state="normal")

    def _host_start_game(self):
        """L'hôte lance la partie."""
        rotations = [random.randint(0, 5) for _ in range(4)]
        self.server.start_game(rotations)

    def _show_join_screen(self):
        """Écran pour rejoindre une partie."""
        self._clear()
        self.root.geometry("700x400")
        f = tk.Frame(self.root, bg=BG_DARK)
        f.pack(fill="both", expand=True)
        tk.Label(f, text="🔗 Rejoindre une partie", font=("Georgia", 20, "bold"),
                 bg=BG_DARK, fg=GOLD).pack(pady=(30, 10))
        tk.Label(f, text="Entrez l'adresse IP de l'hôte :",
                 font=("Georgia", 12), bg=BG_DARK, fg=TEXT_DIM).pack(pady=5)
        ip_var = tk.StringVar(value="192.168.1.")
        ip_entry = tk.Entry(f, textvariable=ip_var, font=("Consolas", 16),
                            bg="#2a1e14", fg=GOLD_LIGHT, insertbackground=GOLD,
                            relief="flat", justify="center", width=20)
        ip_entry.pack(pady=10, ipady=6)
        ip_entry.focus_set()
        tk.Label(f, text="Votre pseudo :", font=("Georgia", 11),
                 bg=BG_DARK, fg=TEXT_DIM).pack(pady=(10, 2))
        name_var = tk.StringVar(value=f"Joueur")
        name_entry = tk.Entry(f, textvariable=name_var, font=("Georgia", 13),
                              bg="#2a1e14", fg=GOLD_LIGHT, insertbackground=GOLD,
                              relief="flat", justify="center", width=18)
        name_entry.pack(pady=5, ipady=4)
        self._join_status = tk.Label(f, text="", font=("Georgia", 10),
                                     bg=BG_DARK, fg="#dd4444")
        self._join_status.pack(pady=5)
        btn = tk.Button(f, text="🔗 Connexion", font=("Georgia", 12, "bold"),
                        bg=WOOD_BG, fg=GOLD_LIGHT, relief="flat", pady=6,
                        command=lambda: self._do_join(ip_var.get().strip(),
                                                      name_var.get().strip()))
        btn.pack(pady=8)
        tk.Button(f, text="← Retour", font=("Georgia", 10),
                  bg="#1a1408", fg=TEXT_DIM, relief="flat",
                  command=self._show_network_menu).pack(pady=5)

    def _do_join(self, host, name):
        """Tente la connexion au serveur."""
        if not host or not name:
            self._join_status.config(text="Remplissez tous les champs.")
            return
        self.network_mode = True
        self.client = GameClient(
            on_state=lambda data: self.root.after(0, lambda: self._on_net_state(data)),
            on_lobby=lambda p, n: self.root.after(0, lambda: self._show_wait_screen(p, n)),
            on_assign=lambda idx: setattr(self, 'local_player_idx', idx),
            on_game_start=lambda p, r: self.root.after(0, lambda: self._on_net_game_start(p, r)),
            on_disconnect=lambda: self.root.after(0, self._on_disconnect),
        )
        try:
            self.client.connect(host, name)
            self._join_status.config(text="Connecté ! En attente...", fg="#44bb66")
        except Exception as ex:
            self._join_status.config(text=f"Échec : {ex}", fg="#dd4444")
            self.client = None
            self.network_mode = False

    def _show_wait_screen(self, players, n_needed):
        """Écran d'attente pour un client qui a rejoint."""
        self._clear()
        self.root.geometry("700x450")
        f = tk.Frame(self.root, bg=BG_DARK)
        f.pack(fill="both", expand=True)
        tk.Label(f, text="⏳ En attente du lancement...",
                 font=("Georgia", 18, "bold"), bg=BG_DARK, fg=GOLD).pack(pady=(30, 10))
        tk.Label(f, text=f"Joueurs connectés : {len(players)} / {n_needed}",
                 font=("Georgia", 12), bg=BG_DARK, fg=TEXT_DIM).pack(pady=5)
        for i, name in enumerate(players):
            color = TEAMS[i]["color"] if i < len(TEAMS) else TEXT_LIGHT
            tk.Label(f, text=f"  {TEAMS[i]['icon']}  {name}  — {TEAMS[i]['name']}",
                     font=("Georgia", 12), bg=BG_DARK, fg=color).pack(pady=2)
        if self.local_player_idx is not None:
            tk.Label(f, text=f"\nVous êtes : {TEAMS[self.local_player_idx]['name']}",
                     font=("Georgia", 11, "italic"), bg=BG_DARK,
                     fg=TEAMS[self.local_player_idx]["color"]).pack(pady=10)
        tk.Button(f, text="← Quitter", font=("Georgia", 10),
                  bg="#1a1408", fg=TEXT_DIM, relief="flat",
                  command=self._show_menu).pack(pady=10)

    def _on_net_game_start(self, players, rotations):
        """Appelé quand le serveur lance la partie."""
        for i, name in enumerate(players):
            PLAYER_NAMES[i] = name
        self._start_game(len(players), rotations)

    def _on_net_state(self, data):
        """Appelé quand le client reçoit un nouvel état."""
        self.gs = GameState.from_dict(data)
        if hasattr(self, 'canvas'):
            self._draw()

    def _on_disconnect(self):
        """Appelé si la connexion est perdue."""
        messagebox.showwarning("Déconnexion", "Connexion au serveur perdue.")
        self._show_menu()

    # --- Ecran de jeu principal ---
    def _start_game(self, n_players, rotations):
        self._clear()
        self.root.geometry(f"{WIN_W}x{WIN_H}")
        # Préparer la config custom si nécessaire
        custom_cfg = None
        if self.game_mode == "custom" and hasattr(self, 'custom_n_layers'):
            custom_cfg = {
                "n_layers": self.custom_n_layers,
                "holes": self.custom_holes,
                "specials": self.custom_specials,
                "discs": disques_custom(self.custom_n_layers),
                "pions_per_player": pions_custom(n_players,
                                                         self.custom_n_layers),
            }
        if not self.network_mode:
            self.gs = GameState(n_players, rotations, custom_config=custom_cfg)
        elif self.gs is None:
            self.gs = GameState(n_players, rotations, custom_config=custom_cfg)
        # Canvas principal (plateau)
        self.canvas = tk.Canvas(self.root, width=CANVAS_W, height=CANVAS_H,
                                bg=BG_DARK, highlightthickness=0)
        self.canvas.pack(side="left")
        self.canvas.bind("<Button-1>", self._on_click)
        # Panneau latéral
        self.panel = tk.Frame(self.root, bg=BG_PANEL, width=PANEL_W)
        self.panel.pack(side="right", fill="y")
        self.panel.pack_propagate(False)
        self._build_panel()
        self._draw()
        # Lancer le tour de l'IA si c'est son tour
        self._schedule_ai()

    def _build_panel(self):
        p = self.panel
        gs = self.gs
        # Titre
        tk.Label(p, text="⛏ Taupes & Cie", font=("Georgia", 14, "bold"),
                 bg=BG_PANEL, fg=GOLD).pack(pady=(14, 2))
        tk.Label(p, text="Carnet de Terrain", font=("Georgia", 9, "italic"),
                 bg=BG_PANEL, fg=TEXT_DIM).pack()
        # Séparateur
        tk.Frame(p, bg=WOOD_BORDER, height=2).pack(fill="x", padx=15, pady=8)
        # Indicateur de profondeur
        self.depth_frame = tk.Frame(p, bg=BG_PANEL)
        self.depth_frame.pack(fill="x", padx=15)
        tk.Label(self.depth_frame, text="Profondeur", font=("Georgia", 9),
                 bg=BG_PANEL, fg=TEXT_DIM).pack(anchor="w")
        self.depth_canvas = tk.Canvas(self.depth_frame, width=250, height=36,
                                       bg=BG_PANEL, highlightthickness=0)
        self.depth_canvas.pack()
        # Couche active
        self.lbl_layer = tk.Label(p, text="", font=("Georgia", 12, "bold"),
                                  bg=BG_PANEL)
        self.lbl_layer.pack(pady=(4, 0))
        # Phase
        self.lbl_phase = tk.Label(p, text="", font=("Georgia", 10),
                                  bg=BG_PANEL, fg=TEXT_DIM)
        self.lbl_phase.pack()
        # Joueur actif
        self.lbl_player = tk.Label(p, text="", font=("Georgia", 13, "bold"),
                                   bg=BG_PANEL, fg="white")
        self.lbl_player.pack(pady=(8, 2))
        self.lbl_team = tk.Label(p, text="", font=("Georgia", 9, "italic"),
                                 bg=BG_PANEL, fg=TEXT_DIM)
        self.lbl_team.pack()
        # Disque
        self.disc_canvas = tk.Canvas(p, width=80, height=80,
                                     bg=BG_PANEL, highlightthickness=0)
        self.disc_canvas.pack(pady=6)
        self.lbl_disc_info = tk.Label(p, text="", font=("Georgia", 10),
                                      bg=BG_PANEL, fg=TEXT_DIM)
        self.lbl_disc_info.pack()
        # Bouton action
        self.btn_action = tk.Button(p, text="⛏ Creuser !",
                                    font=("Georgia", 11, "bold"),
                                    bg=WOOD_BG, fg=GOLD_LIGHT, relief="flat",
                                    activebackground="#4a3a2a",
                                    activeforeground=GOLD, pady=6,
                                    command=self._action_button)
        self.btn_action.pack(fill="x", padx=15, pady=6)
        # Scores
        tk.Frame(p, bg=WOOD_BORDER, height=1).pack(fill="x", padx=15, pady=4)
        sf = tk.Frame(p, bg=BG_PANEL)
        sf.pack(fill="x", padx=15)
        tk.Label(sf, text="Équipes", font=("Georgia", 9),
                 bg=BG_PANEL, fg=TEXT_DIM).pack(anchor="w")
        self.score_labels = {}
        for i in range(gs.n_players):
            lbl = tk.Label(sf, text="", font=("Georgia", 10),
                           bg=BG_PANEL, fg=TEAMS[i]["color"])
            lbl.pack(anchor="w", pady=1)
            self.score_labels[i] = lbl
        # Journal
        tk.Frame(p, bg=WOOD_BORDER, height=1).pack(fill="x", padx=15, pady=6)
        tk.Label(p, text="Journal de bord", font=("Georgia", 9),
                 bg=BG_PANEL, fg=TEXT_DIM).pack(anchor="w", padx=15)
        log_frame = tk.Frame(p, bg="#14100a")
        log_frame.pack(fill="both", expand=True, padx=15, pady=(4, 8))
        self.log_text = tk.Text(log_frame, font=("Consolas", 8),
                                bg="#14100a", fg="#9a8a70", relief="flat",
                                state="disabled", wrap="word")
        self.log_text.pack(fill="both", expand=True)
        # Menu
        tk.Button(p, text="Menu principal", font=("Georgia", 8),
                  bg="#1a1408", fg=TEXT_DIM, relief="flat",
                  command=self._show_menu).pack(pady=(0, 6))

    # --- Dessin du plateau ---
    def _draw(self):
        if not hasattr(self, 'canvas') or self.gs is None:
            return
        c = self.canvas
        c.delete("all")
        gs = self.gs
        theme = LAYER_THEMES.get(gs.layer, LAYER_THEMES[0])

        # Fond avec dégradé terreux
        for i in range(CANVAS_H // 4):
            y = i * 4
            depth = 1 - gs.layer / 4
            base_r = int(26 * (1 - depth * 0.3) + i * 0.08)
            base_g = int(18 * (1 - depth * 0.2) + i * 0.05)
            base_b = int(10 * (1 - depth * 0.1) + i * 0.02)
            col = f"#{max(0,min(255,base_r)):02x}" \
                  f"{max(0,min(255,base_g)):02x}" \
                  f"{max(0,min(255,base_b)):02x}"
            c.create_rectangle(0, y, CANVAS_W, y + 4, fill=col, outline="")

        # Contour hexagonal du plateau
        outline = board_outline_pts(CX, CY, HEX_SIZE, GRID_RADIUS)
        c.create_polygon(outline, fill=theme["bg"],
                         outline=theme["accent"], width=3)

        # Grille triangulaire (lignes entre les noeuds)
        # On dessine seulement 3 directions pour éviter les doublons
        edge_dirs = [(1, 0), (0, 1), (1, -1)]
        line_color = theme["border"]
        for (q, r) in gs.cells:
            x1, y1 = hex_to_pixel(q, r)
            for dq, dr in edge_dirs:
                nq, nr = q + dq, r + dr
                if (nq, nr) in gs.cell_set:
                    x2, y2 = hex_to_pixel(nq, nr)
                    # Plateau bleu : lignes pleines/pointillées
                    if gs.layer == 0:
                        # Vérifier si c'est un chemin vers le centre
                        is_solid_path = False
                        is_dash_path = False
                        if (dq, dr) in gs.solid_dirs or (-dq, -dr) in gs.solid_dirs:
                            is_solid_path = True
                        elif (dq, dr) in HEX_DIRS:
                            is_dash_path = True
                        if is_solid_path:
                            c.create_line(x1, y1, x2, y2,
                                          fill="#4a7ab0", width=2)
                        elif is_dash_path:
                            c.create_line(x1, y1, x2, y2,
                                          fill=line_color, width=1)
                        else:
                            c.create_line(x1, y1, x2, y2,
                                          fill=line_color, width=1)
                    else:
                        c.create_line(x1, y1, x2, y2,
                                      fill=line_color, width=1)

        # Petits points aux intersections
        NODE_R = 3
        HOLE_R = 10
        SPEC_R = 7

        # Destinations valides (surlignage)
        valid_moves = set()
        if gs.selected and gs.move_dist > 0:
            sq, sr = gs.selected
            valid_moves = set(gs.get_valid_moves(sq, sr))
            for (vq, vr) in valid_moves:
                x, y = hex_to_pixel(vq, vr)
                c.create_oval(x - HOLE_R, y - HOLE_R, x + HOLE_R, y + HOLE_R,
                              fill="#1a3a1a", outline="#50c050", width=2)
                c.create_oval(x - 4, y - 4, x + 4, y + 4,
                              fill="#50c050", outline="")

        # Trous, cases speciales et pions
        for (q, r) in gs.cells:
            x, y = hex_to_pixel(q, r)
            key = (q, r)
            is_hole = key in gs.holes
            is_special = key in gs.specials
            is_sel = key == gs.selected
            has_pion = key in gs.pions

            if key in valid_moves:
                pass  # déjà dessiné
            elif is_hole:
                # Trou : cercle blanc/clair (comme le vrai jeu)
                c.create_oval(x - HOLE_R - 2, y - HOLE_R - 2,
                              x + HOLE_R + 2, y + HOLE_R + 2,
                              fill=theme["hole"], outline=theme["hole_b"], width=2)
                c.create_oval(x - HOLE_R + 2, y - HOLE_R + 2,
                              x + HOLE_R - 2, y + HOLE_R - 2,
                              fill="#e8e0d0", outline="")
                if gs.layer == 0 and key == (0, 0):
                    c.create_text(x, y + 1, text="⛏",
                                  fill=GOLD, font=("Segoe UI Emoji", 9))
            elif is_special:
                # Case spéciale : point lumineux
                c.create_oval(x - SPEC_R, y - SPEC_R, x + SPEC_R, y + SPEC_R,
                              fill=theme["spec"], outline=theme["spec_b"], width=2)
                c.create_text(x, y, text="🍄",
                              fill=theme["spec_b"],
                              font=("Segoe UI Emoji", 8))
            elif is_sel:
                # Sélectionné
                c.create_oval(x - 8, y - 8, x + 8, y + 8,
                              fill="#2a3a1a", outline="#80d060", width=3)
            else:
                # Nœud normal : petit point
                c.create_oval(x - NODE_R, y - NODE_R, x + NODE_R, y + NODE_R,
                              fill=theme["accent"], outline="")

            # Pion (taupe)
            if has_pion:
                player = gs.pions[key]
                # Si la taupe est sur un trou → anneau blanc derrière
                if is_hole:
                    c.create_oval(x - 15, y - 15, x + 15, y + 15,
                                  fill=theme["hole"], outline="#e8e0d0", width=3)
                draw_mole(c, x, y, 12, player)

        # En-tête
        c.create_text(CX, 22, text=f"⛏ {theme['name']} — {theme['desc']}",
                      fill=theme["accent"], font=("Georgia", 12, "bold"))
        top_layer = gs.n_layers - 1
        if gs.layer < top_layer:
            depth_pct = (top_layer - gs.layer) / top_layer * 100
            c.create_text(CX, 42,
                          text=f"Profondeur : {depth_pct:.0f}%",
                          fill=TEXT_DIM, font=("Georgia", 9))

        # Mise à jour panneau latéral
        self._update_panel()

        # Victoire
        if gs.winner is not None:
            self._show_victory()

    def _update_panel(self):
        gs = self.gs
        theme = LAYER_THEMES.get(gs.layer, LAYER_THEMES[0])
        team = TEAMS[gs.current]
        # Profondeur
        dc = self.depth_canvas
        dc.delete("all")
        n_lay = gs.n_layers
        bar_w = max(30, 250 // n_lay)
        for i in range(n_lay):
            x = 5 + i * (bar_w + 2)
            t = LAYER_THEMES.get(i, LAYER_THEMES[0])
            is_active = i == gs.layer
            bw = 2 if is_active else 1
            dc.create_rectangle(x, 4, x + bar_w, 30,
                                fill=t["bg"] if not is_active else t["accent"],
                                outline=t["accent"], width=bw)
            dc.create_text(x + bar_w // 2, 17, text=t["name"],
                           fill="white" if is_active else TEXT_DIM,
                           font=("Georgia", 7, "bold" if is_active else ""))
        # Couche
        self.lbl_layer.config(text=f"Couche : {theme['name']}",
                              fg=theme["accent"])
        # Phase
        phase_txt = "Placement des taupes" if gs.phase == "POSE" else "Creusage"
        if gs.bonus_pending:
            phase_txt = "Tour Bonus ! 🍄"
        self.lbl_phase.config(text=phase_txt)
        # Joueur
        self.lbl_player.config(text=PLAYER_NAMES[gs.current],
                               fg=team["color"])
        self.lbl_team.config(text=f"Équipe : {team['name']}")
        # Disque
        dc2 = self.disc_canvas
        dc2.delete("all")
        if gs.move_dist > 0:
            draw_disc_visual(dc2, 40, 40, 30, gs.move_dist, team["color"])
            self.lbl_disc_info.config(
                text=f"Avancer de {gs.move_dist} case{'s' if gs.move_dist > 1 else ''}")
        else:
            dc2.create_oval(10, 10, 70, 70, fill="#2a1e14",
                            outline=WOOD_BORDER, width=2)
            dc2.create_text(40, 40, text="?", fill=TEXT_DIM,
                            font=("Georgia", 24, "bold"))
            self.lbl_disc_info.config(text="En attente...")
        # Bouton
        is_my_turn = (not self.network_mode or
                      self.local_player_idx == gs.current)
        if not is_my_turn:
            self.btn_action.config(
                text=f"⏳ Tour de {PLAYER_NAMES[gs.current]}...",
                state="disabled")
        elif gs.phase == "POSE":
            self.btn_action.config(text="Cliquez pour placer", state="normal")
        elif gs.move_dist == 0:
            self.btn_action.config(text="⛏ Tirer un disque", state="normal")
        else:
            self.btn_action.config(text="Sélectionnez une taupe",
                                   state="normal")
        # Scores
        for i in range(gs.n_players):
            n = sum(1 for v in gs.pions.values() if v == i)
            elim = " ✝" if i in gs.eliminated else ""
            holes = sum(1 for k, v in gs.pions.items()
                        if v == i and k in gs.holes)
            self.score_labels[i].config(
                text=f"  {PLAYER_NAMES[i]} : {n} taupes ({holes} en trou){elim}")
        # Journal
        self.log_text.config(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.insert("end", "\n".join(gs.log))
        self.log_text.config(state="disabled")

    # --- Gestion des clics ---
    def _on_click(self, event):
        gs = self.gs
        if gs is None or gs.winner is not None:
            return
        q, r = pixel_to_hex(event.x, event.y)
        if (q, r) not in gs.cell_set:
            return

        # Mode réseau : envoyer au serveur
        if self.network_mode and self.client:
            if gs.current != self.local_player_idx:
                return  # pas notre tour
            if gs.phase == "POSE":
                self.client.send_action("place", q=q, r=r)
            elif gs.phase == "MOVE":
                if gs.move_dist == 0:
                    return
                elif gs.selected is None:
                    self.client.send_action("select", q=q, r=r)
                else:
                    self.client.send_action("move", q=q, r=r)
            return

        # Bloquer les clics si c'est le tour de l'IA
        if gs.current in self.ai_players:
            return

        # Mode local
        if gs.phase == "POSE":
            gs.place_pion(q, r)
        elif gs.phase == "MOVE":
            if gs.move_dist == 0:
                gs.add_log("Tirez d'abord un disque !")
            elif gs.selected is None:
                if not gs.select_pion(q, r):
                    gs.add_log("Sélectionnez une de vos taupes.")
            else:
                if not gs.move_pion(q, r):
                    if not gs.select_pion(q, r):
                        gs.add_log("Déplacement invalide.")
        self._draw()
        self._schedule_ai()

    def _action_button(self):
        gs = self.gs
        if gs is None or gs.winner is not None:
            return

        # Mode réseau
        if self.network_mode and self.client:
            if gs.current != self.local_player_idx:
                return
            if gs.phase == "MOVE" and gs.move_dist == 0:
                self.client.send_action("draw_disc")
            return

        # Mode local
        if gs.phase == "MOVE" and gs.move_dist == 0:
            gs.draw_disc()
            if not gs.can_move_any():
                my_pions = [k for k, v in gs.pions.items() if v == gs.current]
                all_in_holes = all(p in gs.holes for p in my_pions)
                if all_in_holes and my_pions:
                    gs.add_log("Toutes les taupes dans des trous — passage.")
                else:
                    gs.add_log("Aucun mouvement possible — passage.")
                gs.move_dist = 0
                gs.bonus_pending = False
                gs.current = (gs.current + 1) % gs.n_players
                gs._skip_eliminated()
        self._draw()
        self._schedule_ai()

    # --- IA (tours automatiques, delai 600ms) ---
    def _schedule_ai(self):
        """Programme le tour de l'IA si c'est son tour."""
        gs = self.gs
        if gs is None or gs.winner is not None:
            return
        if gs.current in self.ai_players:
            self.root.after(600, self._ai_turn)

    def _ai_turn(self):
        """Exécute un tour complet de l'IA."""
        gs = self.gs
        if gs is None or gs.winner is not None:
            return
        if gs.current not in self.ai_players:
            return
        ai = self.ai_players[gs.current]

        if gs.phase == "POSE":
            pos = ai.choose_placement(gs)
            if pos:
                gs.place_pion(pos[0], pos[1])
            self._draw()
            self._schedule_ai()
            return

        if gs.phase == "MOVE":
            if gs.move_dist == 0:
                gs.draw_disc()
                if not gs.can_move_any():
                    my_pions = [k for k, v in gs.pions.items()
                                if v == gs.current]
                    all_in_holes = all(p in gs.holes for p in my_pions)
                    if all_in_holes and my_pions:
                        gs.add_log("Taupes dans des trous — passage.")
                    else:
                        gs.add_log("Aucun mouvement possible — passage.")
                    gs.move_dist = 0
                    gs.bonus_pending = False
                    gs.current = (gs.current + 1) % gs.n_players
                    gs._skip_eliminated()
                    self._draw()
                    self._schedule_ai()
                    return
                self._draw()
                self.root.after(500, self._ai_turn)
                return

            move = ai.choose_move(gs)
            if move:
                src, dst = move
                gs.select_pion(src[0], src[1])
                gs.move_pion(dst[0], dst[1])
            self._draw()
            self._schedule_ai()

    # --- Ecran de victoire / defaite (fin de partie) ---
    def _show_victory(self):
        gs = self.gs
        winner = gs.winner
        team = TEAMS[winner]

        is_win = True  # par défaut (partie locale multi)
        if self.network_mode and self.local_player_idx is not None:
            # En réseau 
            is_win = (winner == self.local_player_idx)
        elif self.ai_mode:
            # Contre l'IA : 
            is_win = (winner == 0)

        if is_win:
            title = "🏆 Victoire !"
            msg = (f"L'équipe {team['name']} ({PLAYER_NAMES[winner]}) "
                   f"remporte la Pelle d'Or !\n\n"
                   f"Félicitations !\n\n"
                   f"Voulez-vous rejouer ?")
        else:
            title = "💀 Défaite..."
            msg = (f"L'équipe {team['name']} ({PLAYER_NAMES[winner]}) "
                   f"remporte la Pelle d'Or...\n\n"
                   f"Vos taupes n'ont pas survécu.\n\n"
                   f"Voulez-vous rejouer ?")

        result = messagebox.askyesno(title, msg)
        if result:
            self._show_menu()
        else:
            self.root.quit()
