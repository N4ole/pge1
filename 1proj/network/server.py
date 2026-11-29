# Serveur de jeu en reseau (TCP)
# Gere les connexions des joueurs et synchronise l'etat du jeu

import socket
import threading
import json
from network.protocol import *
from core.game_state import GameState
from core.constants import *


class GameServer:
    def __init__(self, n_players, on_lobby_update=None, on_game_start=None):
        self.n_players = n_players
        self.on_lobby_update = on_lobby_update
        self.on_game_start = on_game_start
        self.clients = []       # liste de (socket, nom, index)
        self.player_names = []
        self.gs = None
        self.running = False
        self.started = False
        self.lock = threading.Lock()
        self.server_sock = None

    def get_local_ip(self):
        """Recupere l'IP locale."""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return "127.0.0.1"

    def start(self):
        """Lance le serveur."""
        self.running = True
        self.server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_sock.settimeout(1.0)
        self.server_sock.bind(("0.0.0.0", NET_PORT))
        self.server_sock.listen(4)
        threading.Thread(target=self._accept_loop, daemon=True).start()

    def _accept_loop(self):
        while self.running:
            try:
                conn, addr = self.server_sock.accept()
                conn.settimeout(0.5)
                threading.Thread(target=self._handle_client,
                                 args=(conn,), daemon=True).start()
            except socket.timeout:
                continue
            except Exception:
                break

    def _handle_client(self, conn):
        """Gere un client connecte."""
        buf = b""
        player_idx = None
        try:
            while self.running:
                msgs, buf = net_recv_lines(conn, buf)
                if msgs is None:
                    break
                for msg in msgs:
                    if msg.get("type") == "join" and not self.started:
                        with self.lock:
                            if len(self.player_names) < self.n_players:
                                name = msg.get("name", "Joueur")
                                player_idx = len(self.player_names)
                                self.player_names.append(name)
                                self.clients.append((conn, name, player_idx))
                                PLAYER_NAMES[player_idx] = name
                                net_send(conn, {"type": "assign",
                                                "player_idx": player_idx})
                                self._broadcast_lobby()
                                if self.on_lobby_update:
                                    self.on_lobby_update(self.player_names[:])

                    elif msg.get("type") == "action" and self.started:
                        with self.lock:
                            self._handle_action(msg, player_idx)
        except Exception:
            pass
        finally:
            with self.lock:
                self.clients = [(s, n, i) for s, n, i in self.clients
                                if s != conn]
            try:
                conn.close()
            except Exception:
                pass

    def _broadcast_lobby(self):
        msg = {"type": "lobby",
               "players": self.player_names[:],
               "n_needed": self.n_players}
        for sock, _, _ in self.clients:
            net_send(sock, msg)

    def _broadcast_state(self):
        if self.gs is None:
            return
        msg = {"type": "state", "data": self.gs.to_dict()}
        for sock, _, _ in self.clients:
            net_send(sock, msg)

    def start_game(self, rotations):
        """Lance la partie."""
        with self.lock:
            self.started = True
            self.gs = GameState(self.n_players, rotations)
            for i, name in enumerate(self.player_names):
                PLAYER_NAMES[i] = name
            self._broadcast_state()
            msg = {"type": "game_start", "rotations": rotations,
                   "players": self.player_names[:]}
            for sock, _, _ in self.clients:
                net_send(sock, msg)

    def _handle_action(self, msg, player_idx):
        """Traite une action d'un joueur."""
        gs = self.gs
        if gs is None or gs.winner is not None:
            return
        action = msg.get("action")

        if player_idx != gs.current:
            return

        if action == "place":
            q, r = msg["q"], msg["r"]
            gs.place_pion(q, r)
        elif action == "draw_disc":
            if gs.phase == "MOVE" and gs.move_dist == 0:
                gs.draw_disc()
                if not gs.can_move_any():
                    my_pions = [k for k, v in gs.pions.items()
                                if v == gs.current]
                    all_in_holes = all(p in gs.holes for p in my_pions)
                    if all_in_holes and my_pions:
                        gs.add_log("Toutes les taupes dans des trous — passage.")
                    else:
                        gs.add_log("Aucun mouvement possible — passage.")
                    gs.move_dist = 0
                    gs.bonus_pending = False
                    gs.current = (gs.current + 1) % gs.n_players
                    gs._skip_eliminated()
        elif action == "select":
            q, r = msg["q"], msg["r"]
            gs.select_pion(q, r)
        elif action == "move":
            q, r = msg["q"], msg["r"]
            if not gs.move_pion(q, r):
                gs.select_pion(q, r)

        self._broadcast_state()

    def stop(self):
        self.running = False
        try:
            self.server_sock.close()
        except Exception:
            pass
        for sock, _, _ in self.clients:
            try:
                sock.close()
            except Exception:
                pass
        self.clients.clear()
