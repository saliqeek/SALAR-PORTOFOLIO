#!/usr/bin/env python3
"""Local preview server. Usage: python3 scripts/serve.py [port]"""
import http.server, os, socketserver, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000

class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        if self.path.startswith("/media/"):
            self.send_header("Cache-Control", "public, max-age=31536000, immutable")
        super().end_headers()
    def log_message(self, *a): pass

with socketserver.TCPServer(("", port), H) as httpd:
    print(f"→ http://localhost:{port}")
    httpd.serve_forever()
