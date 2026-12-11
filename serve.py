"""Le service du bac : `GET /sante` rend 200 et sa version tant que `sante.pret()` est vrai, sinon 500.

`python3 serve.py` sert au premier plan ; `python3 serve.py --detache` se met en ligne dans sa propre session (une
commande de la fiche est tuée avec tout son groupe de processus quand elle finit) et écrit son pid.
"""
import json
import os
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

import sante

PORT = 8099
VERSION = os.environ.get("VERSION", "inconnue")


class Gestionnaire(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/sante":
            self.send_error(404)
            return
        pret = sante.pret()
        corps = json.dumps({"version": VERSION, "pret": pret}).encode()
        self.send_response(200 if pret else 500)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def log_message(self, *_):
        pass


def detacher(fichier_pid, fichier_log):
    with open(fichier_log, "ab") as log:
        enfant = subprocess.Popen(
            [sys.executable, os.path.abspath(__file__)],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=log,
            start_new_session=True,
        )
    with open(fichier_pid, "w") as f:
        f.write(str(enfant.pid))


if __name__ == "__main__":
    if sys.argv[1:2] == ["--detache"]:
        detacher(sys.argv[2], sys.argv[3])
    else:
        HTTPServer(("127.0.0.1", PORT), Gestionnaire).serve_forever()
