#!/usr/bin/env python3
"""Serve only the public HENlo assets, with a bounded HTTP server."""

import html
import http.server
import os
from pathlib import Path
import socketserver
import threading
from urllib.parse import urlsplit

DIRECTORY = Path(__file__).resolve().parent
PORT = int(os.environ.get("PORT", 3000))
DEFAULT_VITA_URL = "https://vitajb.12388321.xyz/"
MAX_CONNECTIONS = 32
SOCKET_TIMEOUT = 10
PUBLIC_FILES = {
    "/favicon.ico": "favicon.ico",
    "/watermark.png": "watermark.png",
    "/go/": "go/index.html",
    "/go/index.html": "go/index.html",
    "/go/exploit.js": "go/exploit.js",
    "/go/kernel.js": "go/kernel.js",
    "/go/jsos.js": "go/jsos.js",
    "/go/offsets.js": "go/offsets.js",
    "/go/payload.bin": "go/payload.bin",
}


def configured_vita_url():
    value = os.environ.get("VITA_URL", DEFAULT_VITA_URL).strip()
    parsed = urlsplit(value)
    if (parsed.scheme not in {"http", "https"} or not parsed.hostname
            or parsed.username is not None or parsed.password is not None
            or any(ord(char) < 32 or ord(char) == 127 for char in value)):
        raise ValueError("VITA_URL must be an absolute HTTP or HTTPS URL without credentials")
    _ = parsed.port  # Reject malformed port numbers.
    return value


class HenloRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Explicit public allowlist; no directory listings or arbitrary file serving."""

    server_version = "HENlo"
    sys_version = ""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)

    def setup(self):
        self.request.settimeout(SOCKET_TIMEOUT)
        super().setup()

    def do_GET(self):
        self.serve_route(head_only=False)

    def do_HEAD(self):
        self.serve_route(head_only=True)

    def send_body(self, body, content_type, head_only=False):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if not head_only:
            self.wfile.write(body)

    def serve_route(self, head_only):
        # Match literal public routes; never pass untrusted paths to filesystem APIs.
        path = self.path.split("?", 1)[0]
        if path == "/health":
            return self.send_body(b'{"status":"ok"}', "application/json", head_only)
        if path in {"/", "/index.html"}:
            return self.serve_home_page(head_only)
        # A user agent is only an accidental-navigation safeguard, not authentication.
        if path in {"/go", "/go/", "/go/index.html"}:
            if "PlayStation Vita" not in self.headers.get("User-Agent", ""):
                self.send_error(403, "Open the home page for visitor instructions")
                return
            if path == "/go":
                self.send_response(302)
                self.send_header("Location", "/go/")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
        relative_path = PUBLIC_FILES.get(path)
        if relative_path is None:
            self.send_error(404)
            return
        file_path = DIRECTORY / relative_path
        # Reject symlinks (including parent-directory symlinks).
        if file_path.resolve() != file_path or not file_path.is_file():
            self.send_error(404)
            return
        content_type = {
            ".html": "text/html; charset=utf-8",
            ".js": "text/javascript",
            ".bin": "application/octet-stream",
            ".png": "image/png",
            ".ico": "image/x-icon",
        }[file_path.suffix]
        try:
            body = file_path.read_bytes()
        except OSError:
            self.send_error(404)
            return
        self.send_body(body, content_type, head_only)

    def serve_home_page(self, head_only=False):
        try:
            vita_url = configured_vita_url()
            home_page = (DIRECTORY / "index.html").read_text(encoding="utf-8")
        except (ValueError, OSError):
            self.send_error(500, "Invalid server configuration")
            return
        home_page = home_page.replace("__VITA_URL__", html.escape(vita_url, quote=True))
        self.send_body(home_page.encode("utf-8"), "text/html; charset=utf-8", head_only)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        # Do not impose strict script/style CSP on legacy Vita WebKit.
        super().end_headers()


class BoundedHTTPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True
    request_queue_size = 64

    def __init__(self, *args, **kwargs):
        self.slots = threading.BoundedSemaphore(MAX_CONNECTIONS)
        super().__init__(*args, **kwargs)

    def process_request(self, request, client_address):
        if not self.slots.acquire(blocking=False):
            self.shutdown_request(request)
            return
        try:
            super().process_request(request, client_address)
        except BaseException:
            self.slots.release()
            raise

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            self.slots.release()


def main():
    configured_vita_url()
    print(f"Serving HENlo on port {PORT}", flush=True)
    with BoundedHTTPServer(("", PORT), HenloRequestHandler) as http_server:
        http_server.serve_forever()


if __name__ == "__main__":
    main()
