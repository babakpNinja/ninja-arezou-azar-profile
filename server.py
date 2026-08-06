"""Static server for the Arezou Azar executive profile.

Stdlib only — no requirements.txt, so Railway's Nixpacks Python build has nothing
to install and the deploy is fast and can't break on a dependency resolve.
"""
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        # data.json is fetched at runtime; keep it fresh across redeploys.
        self.send_header("Cache-Control", "public, max-age=300")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def log_message(self, fmt, *args):  # quieter Railway logs
        if not self.path.startswith("/static"):
            super().log_message(fmt, *args)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    ThreadingHTTPServer(("0.0.0.0", port), partial(Handler, directory=ROOT)).serve_forever()
