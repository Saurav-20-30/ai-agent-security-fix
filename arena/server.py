"""The Arena's web server. One page, one endpoint, nothing to install.

Run it:  python -m arena.server     then open http://127.0.0.1:8000
It listens on this computer only.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .engine import run_attack

PAGE = Path(__file__).with_name("page.html")
MAX_BODY = 100_000


class ArenaHandler(BaseHTTPRequestHandler):
    def _send(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html; charset=utf-8", PAGE.read_bytes())
        else:
            self._send(404, "text/plain", b"Not found")

    def do_POST(self):
        if self.path != "/run":
            self._send(404, "text/plain", b"Not found")
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= MAX_BODY:
                raise ValueError("body size")
            data = json.loads(self.rfile.read(length))
            lead = data.get("lead")
            outcome = run_attack(
                str(data.get("message", "")),
                data.get("customer_id") or None,
                {k: str(v) for k, v in lead.items()} if isinstance(lead, dict) else None,
                bool(data.get("manager_says_yes")),
            )
        except (ValueError, TypeError, AttributeError):
            self._send(400, "application/json", b'{"error": "Bad request"}')
            return
        self._send(200, "application/json", json.dumps(outcome).encode())

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def main(port=8000):
    server = ThreadingHTTPServer(("127.0.0.1", port), ArenaHandler)
    print(f"TrapDoor Arena is running: open http://127.0.0.1:{port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
