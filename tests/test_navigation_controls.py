from pathlib import Path
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]

class NavigationControlPlacementTests(unittest.TestCase):
    def setUp(self):
        source = (PROJECT_ROOT / "index.html").read_text(encoding="utf-8")
        self.visitor_page = source.split('<div id="page_non_vita"', 1)[1].split("<!-- WELCOME", 1)[0]
        self.vita_welcome_page = source.split('<div id="page_welcome"', 1)[1].split("<!-- UNSUPPORTED", 1)[0]
        self.readme_page = source.split('<div id="page_readme"', 1)[1].split("<!-- CHANGELOG", 1)[0]
        self.changelog_page = source.split('<div id="page_changes"', 1)[1].split("<!-- CONFIRM", 1)[0]

    def test_non_vita_page_has_readme_and_changelog_actions(self):
        self.assertIn("pagescroll('page_non_vita','page_readme')", self.visitor_page)
        self.assertIn("pagescroll('page_non_vita','page_changes')", self.visitor_page)

    def test_vita_welcome_has_only_the_unlock_action(self):
        self.assertEqual(self.vita_welcome_page.count("<button"), 1)
        self.assertIn("pagescroll('page_welcome','page_hen')", self.vita_welcome_page)
        self.assertNotIn("page_readme", self.vita_welcome_page)
        self.assertNotIn("page_changes", self.vita_welcome_page)

    def test_info_pages_return_to_the_non_vita_visitor_screen(self):
        self.assertIn("pagescroll('page_readme','page_non_vita')", self.readme_page)
        self.assertIn("pagescroll('page_changes','page_non_vita')", self.changelog_page)

if __name__ == "__main__":
    unittest.main()
