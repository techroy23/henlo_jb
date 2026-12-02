from pathlib import Path
import re
import hashlib
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXPECTED_ORIGINAL_SCRIPT_HASH = "5af9c1594ba8b4b2c19879803b52b07efc6866dd03508caaf6e20812dba844a0"
ORIGINAL_SCRIPT_BLOCK_COUNT = 6

class PageRedesignContractTests(unittest.TestCase):
    def setUp(self):
        self.page_source = (PROJECT_ROOT / "index.html").read_text(encoding="utf-8")

    def test_both_visitor_and_vita_views_have_dark_visual_system(self):
        self.assertIn("/* HENlo dark redesign */", self.page_source, "dark redesign stylesheet is missing")
        self.assertIn("#page_non_vita", self.page_source, "non-Vita styling is missing")
        self.assertIn("#page_welcome", self.page_source, "Vita welcome styling is missing")
        self.assertIn("#090b10", self.page_source, "dark page background token is missing")

    def test_layout_adapts_to_phone_and_uses_readable_scrollable_pages(self):
        self.assertIn("@media (max-width: 640px)", self.page_source, "phone layout rules are missing")
        self.assertIn("overflow-y: auto", self.page_source, "mobile-friendly vertical scrolling is missing")
        self.assertIn("background-color: #090b10", self.page_source, "legacy Vita browser dark fallback is missing")

    def test_vita_exploit_scripts_are_unchanged(self):
        script_pattern = re.compile(r"<script(?:\s[^>]*)?>(.*?)</script>", re.DOTALL | re.IGNORECASE)
        current_scripts = script_pattern.findall(self.page_source)
        self.assertEqual(len(current_scripts), ORIGINAL_SCRIPT_BLOCK_COUNT + 1, "only the additive preview script should be new")
        original_scripts_hash = hashlib.sha256("\n".join(current_scripts[:ORIGINAL_SCRIPT_BLOCK_COUNT]).encode("utf-8")).hexdigest()
        self.assertEqual(original_scripts_hash, EXPECTED_ORIGINAL_SCRIPT_HASH, "pre-existing inline scripts changed")

    def test_non_vita_instructions_and_unlock_action_are_preserved(self):
        self.assertIn("Open the Browser app on your Vita", self.page_source)
        self.assertIn('href="__VITA_URL__"', self.page_source)
        self.assertIn("location.href = 'go'", self.page_source)
        self.assertIn('id="page_hen"', self.page_source)

if __name__ == "__main__":
    unittest.main()
