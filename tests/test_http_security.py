import http.client
import threading
import unittest

from server_py3 import BoundedHTTPServer, HenloRequestHandler


class HostingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = BoundedHTTPServer(("127.0.0.1", 0), HenloRequestHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def request(self, method, path, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_address[1], timeout=3)
        try:
            conn.request(method, path, headers=headers or {})
            response = conn.getresponse()
            return response.status, response.getheaders(), response.read()
        finally:
            conn.close()

    def test_public_allowlist(self):
        for path in ("/.env", "/server_py3.py", "/Dockerfile", "/tests/",
                     "/bootstrap_lite/", "/go/../server_py3.py", "/go/%2e%2e/server_py3.py"):
            with self.subTest(path=path):
                self.assertEqual(self.request("GET", path)[0], 404)

    def test_desktop_entry_is_blocked(self):
        for path in ("/go", "/go/", "/go/index.html"):
            self.assertEqual(self.request("GET", path)[0], 403)

    def test_head_matches_get(self):
        code, headers, data = self.request("GET", "/")
        head_code, head_headers, head_data = self.request("HEAD", "/")
        self.assertEqual((code, head_code), (200, 200))
        self.assertEqual(head_data, b"")
        self.assertEqual(dict(head_headers)["Content-Length"], str(len(data)))
        self.assertEqual(dict(headers)["Content-Length"], dict(head_headers)["Content-Length"])

    def test_binary_mime_and_headers(self):
        # Verify metadata only; never run or interpret payload contents.
        code, headers, data = self.request("HEAD", "/go/payload.bin")
        self.assertEqual(code, 200)
        self.assertEqual(data, b"")
        self.assertEqual([v for k, v in headers if k.lower() == "content-type"],
                         ["application/octet-stream"])
        self.assertEqual(dict(headers)["X-Content-Type-Options"], "nosniff")
        self.assertIn("no-store", dict(headers)["Cache-Control"])

    def test_health(self):
        code, headers, data = self.request("GET", "/health")
        self.assertEqual(code, 200)
        self.assertEqual(data, b'{"status":"ok"}')
