from pathlib import Path
import re
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]

class VitaScreenCenteringTests(unittest.TestCase):
    def setUp(self):
        source = (PROJECT_ROOT / "index.html").read_text(encoding="utf-8")
        self.style_block = source.split('<style type="text/css">', 1)[1].split("</style>", 1)[0]

    def test_compact_vita_view_centers_the_welcome_card_in_the_viewport(self):
        center_rules = re.findall(r"body\s*>\s*center\s*\{([^}]*)\}", self.style_block)
        self.assertTrue(center_rules)
        compact_center_rule = center_rules[-1]
        self.assertIn("min-height: calc(100vh - 16px);", compact_center_rule)
        self.assertIn("align-items: center;", compact_center_rule)
        self.assertIn("justify-content: center;", compact_center_rule)

    def test_vita_unlock_button_is_centered_inside_its_card(self):
        self.assertRegex(
            self.style_block,
            r"#page_welcome \.buttonarea\s*\{[^}]*justify-content:\s*center;",
        )

if __name__ == "__main__":
    unittest.main()
