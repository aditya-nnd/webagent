import os
import time
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

last_ok = 0


def beat():
    global last_ok
    last_ok = time.monotonic()


class Handler(BaseHTTPRequestHandler):

    def respond(self, include_body=True):
        path = self.path.split("?")[0]

        if path not in ("/", "/health", "/live"):
            status = 404
            body = b"Not found"
        else:
            ok = path == "/live" or (
                last_ok > 0 and time.monotonic() - last_ok < 180
            )
            status = 200 if ok else 503
            body = b"OK" if ok else b"Not ready or stale"

        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        if include_body:
            self.wfile.write(body)

    def do_GET(self):
        self.respond(True)

    def do_HEAD(self):
        self.respond(False)

    def log_message(self, *args):
        pass


def start():
    server = ThreadingHTTPServer(
        ("0.0.0.0", int(os.getenv("PORT", "10000"))),
        Handler
    )
    threading.Thread(
        target=server.serve_forever,
        daemon=True
    ).start()