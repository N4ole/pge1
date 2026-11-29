# Client reseau - se connecte au serveur de jeu

import socket
import threading
from network.protocol import *


class GameClient:
    def __init__(self, on_state=None, on_lobby=None, on_assign=None,
                 on_game_start=None, on_disconnect=None):
        self.on_state = on_state
        self.on_lobby = on_lobby
        self.on_assign = on_assign
        self.on_game_start = on_game_start
        self.on_disconnect = on_disconnect
        self.sock = None
        self.running = False
        self.player_idx = None

    def connect(self, host, name):
        """Se connecte au serveur et envoie son nom."""
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.settimeout(5.0)
        self.sock.connect((host, NET_PORT))
        self.sock.settimeout(0.5)
        self.running = True
        net_send(self.sock, {"type": "join", "name": name})
        threading.Thread(target=self._recv_loop, daemon=True).start()

    def _recv_loop(self):
        """Boucle de reception des messages."""
        buf = b""
        while self.running:
            msgs, buf = net_recv_lines(self.sock, buf)
            if msgs is None:
                if self.on_disconnect:
                    self.on_disconnect()
                break
            for msg in msgs:
                t = msg.get("type")
                if t == "assign":
                    self.player_idx = msg["player_idx"]
                    if self.on_assign:
                        self.on_assign(self.player_idx)
                elif t == "lobby":
                    if self.on_lobby:
                        self.on_lobby(msg["players"], msg["n_needed"])
                elif t == "state":
                    if self.on_state:
                        self.on_state(msg["data"])
                elif t == "game_start":
                    if self.on_game_start:
                        self.on_game_start(msg["players"], msg["rotations"])

    def send_action(self, action, **kwargs):
        msg = {"type": "action", "action": action}
        msg.update(kwargs)
        net_send(self.sock, msg)

    def disconnect(self):
        self.running = False
        try:
            self.sock.close()
        except Exception:
            pass
