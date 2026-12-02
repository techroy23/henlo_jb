from pathlib import Path
import re
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]

class VitaTypographyHierarchyTests(unittest.TestCase):
    def setUp(self):
        self.source = (PROJECT_ROOT / "index.html").read_text(encoding="utf-8")
        self.welcome_page = self.source.split('<div id="page_welcome"', 1)[1].split("<!-- UNSUPPORTED", 1)[0]
        self.style_block = self.source.split('<style type="text/css">', 1)[1].split("</style>", 1)[0]

    def test_vita_intro_uses_regular_body_text_below_the_page_heading(self):
        self.assertIn('class="vita-introduction"', self.welcome_page)
        introduction_rule = re.search(r"#page_welcome\s+\.vita-introduction\s*\{([^}]*)\}", self.style_block)
        self.assertIsNotNone(introduction_rule)
        self.assertRegex(introduction_rule.group(1), r"font-size:\s*18px")
        self.assertRegex(introduction_rule.group(1), r"font-weight:\s*400")

if __name__ == "__main__":
    unittest.main()
