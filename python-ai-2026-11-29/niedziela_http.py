"""Local HTTP fixture for the Python teaching notebooks."""

from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from threading import Thread

import requests


@contextmanager
def lokalny_json(dane):
    """Provide a loopback URL and HTTP client without external proxy settings."""
    payload = json.dumps(dane, ensure_ascii=False).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def log_message(self, format, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    thread = Thread(target=server.serve_forever, daemon=True)
    try:
        thread.start()
        with requests.Session() as klient:
            klient.trust_env = False
            yield f"http://127.0.0.1:{server.server_port}/zdarzenia", klient
    finally:
        if thread.ident is not None:
            server.shutdown()
        server.server_close()
        if thread.ident is not None:
            thread.join(timeout=3)
            if thread.is_alive():
                raise RuntimeError("The local demonstration server did not stop.")


def pobierz_zadanie_awaryjnie():
    """Serve the teaching record locally when the public endpoint is unavailable."""
    rekord = {
        "userId": 1,
        "id": 1,
        "title": "delectus aut autem",
        "completed": False,
    }
    with lokalny_json(rekord) as (url, klient):
        return klient.get(url, timeout=2)
