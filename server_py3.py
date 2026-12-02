#!/usr/bin/env python3
"""Serve HENlo static files and inject the Vita landing-page URL."""

import html
import http.server
import os
import socketserver
from urllib.parse import urlsplit

DIRECTORY = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", 8888))
DEFAULT_VITA_URL = "https://vitajb.12388321.xyz/"


class HenloRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Serve repository files, with server-configured Vita URL on the home page."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        if self.path.split("?", 1)[0] in {"/", "/index.html"}:
            self.serve_home_page()
            return
        super().do_GET()

    def serve_home_page(self):
        vita_url = os.environ.get("VITA_URL", DEFAULT_VITA_URL).strip()
        parsed_url = urlsplit(vita_url)
        if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
            self.send_error(500, "VITA_URL must be an absolute HTTP or HTTPS URL")
            return

        with open(os.path.join(DIRECTORY, "index.html"), encoding="utf-8") as home_page_file:
            home_page = home_page_file.read()
        home_page = home_page.replace("__VITA_URL__", html.escape(vita_url, quote=True))
        response_body = home_page.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Content-Length", str(len(response_body)))
        self.end_headers()
        self.wfile.write(response_body)

    def end_headers(self):
        if self.path.split("?", 1)[0].endswith((".bin", ".x")):
            self.send_header("Content-Type", "application/octet-stream")
        super().end_headers()


def main():
    print(f"Serving HENlo from {DIRECTORY} on port {PORT}")
    with socketserver.ThreadingTCPServer(("", PORT), HenloRequestHandler) as http_server:
        http_server.serve_forever()


if __name__ == "__main__":
    main()
