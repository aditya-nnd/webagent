import os,time,threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
last_ok=0

def beat():
    global last_ok
    last_ok=time.monotonic()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ('/','/health','/live'):
            self.send_error(404); return
        ok=self.path=='/live' or (last_ok>0 and time.monotonic()-last_ok<180)
        self.send_response(200 if ok else 503); self.send_header('Content-Type','text/plain'); self.end_headers(); self.wfile.write(b'OK' if ok else b'Not ready or stale')
    def log_message(self,*args): pass

def start():
    server=ThreadingHTTPServer(('0.0.0.0',int(os.getenv('PORT','10000'))),Handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
