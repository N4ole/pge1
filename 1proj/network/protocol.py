# Protocole reseau - envoi/reception de messages JSON via TCP

import socket
import json

NET_PORT = 5555
NET_DELIM = b"\n"

def net_send(sock, obj):
    """Envoie un dict en JSON via le socket."""
    try:
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8") + NET_DELIM
        sock.sendall(data)
    except Exception:
        pass

def net_recv_lines(sock, buffer):
    """Recoit des donnees et decoupe les messages JSON."""
    msgs = []
    try:
        chunk = sock.recv(8192)
        if not chunk:
            return None, buffer
        buffer += chunk
        while NET_DELIM in buffer:
            line, buffer = buffer.split(NET_DELIM, 1)
            try:
                msgs.append(json.loads(line.decode("utf-8")))
            except json.JSONDecodeError:
                pass
    except socket.timeout:
        pass
    except Exception:
        return None, buffer
    return msgs, buffer
