import os
import threading
from pathlib import Path
import unittest
from http.server import HTTPServer
from urllib.request import urlopen
from unittest.mock import patch

import server_py3


class NonVitaLandingPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), server_py3.HenloRequestHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def fetch_home_page(self, vita_url):
        with patch.dict(os.environ, {"VITA_URL": vita_url}):
            self.server.RequestHandlerClass = server_py3.HenloRequestHandler
            with urlopen(self.base_url + "/") as response:
                return response.read().decode("utf-8")

    def test_home_page_contains_configured_vita_url(self):
        page = self.fetch_home_page("https://vita.example.test/start")
        self.assertIn('href="https://vita.example.test/start"', page)
        self.assertNotIn("__VITA_URL__", page)

    def test_home_page_disables_browser_caching(self):
        with urlopen(self.base_url + "/") as response:
            self.assertIn("no-store", response.headers.get("Cache-Control", ""))

    def test_vita_url_is_html_attribute_escaped(self):
        page = self.fetch_home_page('https://vita.example.test/?a=1&b="two"')
        self.assertIn("&amp;b=&quot;two&quot;", page)

    def test_non_vita_flow_shows_instructions_without_redirect(self):
        source = Path("index.html").read_text(encoding="utf-8")
        self.assertIn("page_non_vita", source)
        self.assertNotIn("window.location.replace(", source)
        self.assertNotIn("guide.psp2.dev", source)


if __name__ == "__main__":
    unittest.main()
