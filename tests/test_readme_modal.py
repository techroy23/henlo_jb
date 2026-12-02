from pathlib import Path
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]

class ReadmeModalTests(unittest.TestCase):
    def setUp(self):
        source = (PROJECT_ROOT / "index.html").read_text(encoding="utf-8")
        readme_start = source.index('<div id="page_readme"')
        readme_end = source.index('<!-- CHANGELOG', readme_start)
        self.readme_modal = source[readme_start:readme_end]

    def test_readme_uses_professional_henlo_overview_and_setup_guidance(self):
        self.assertIn("HENlo for PlayStation Vita", self.readme_modal)
        self.assertIn("Supported firmware", self.readme_modal)
        self.assertIn("https://vita.hacks.guide/get-started", self.readme_modal)

    def test_readme_links_upstream_developers_without_old_frontend_credit(self):
        self.assertIn('href="https://github.com/TheOfficialFloW"', self.readme_modal)
        self.assertIn('href="https://github.com/skgleba"', self.readme_modal)
        self.assertNotIn("This frontend by Freakler", self.readme_modal)
        self.assertNotIn("Credits</b>", self.readme_modal)

if __name__ == "__main__":
    unittest.main()
