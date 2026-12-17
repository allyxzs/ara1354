
"""Local HTTP server (127.0.0.1 only, stdlib)."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import DEMO, plan, summary
from .web import PAGE

PORT = 13540

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _json(self, code, obj):
        self._send(code, "application/json", json.dumps(obj, ensure_ascii=False))

    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html; charset=utf-8", PAGE)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1354", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, summary(plan(DEMO)))
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/plan":
            self._json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            self._json(200, summary(plan(data)))
        except Exception as exc:  # invalid JSON or invalid plan input
            self._json(400, {"error": str(exc)})

    def log_message(self, *args):
        pass

def serve():
    print(f"ARA 1354 Dance Atelier at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
