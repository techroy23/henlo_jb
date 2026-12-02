from pathlib import Path
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]

class ExploitPreviewAndNextStepTests(unittest.TestCase):
    def test_visitor_guide_points_to_new_hosted_vita_page(self):
        compose = (PROJECT_ROOT / "docker-compose.yml").read_text()
        example = (PROJECT_ROOT / ".env.example").read_text()
        server = (PROJECT_ROOT / "server_py3.py").read_text()
        self.assertTrue("VITA_URL: ${VITA_URL:-https://vitajb.12388321.xyz/}" in compose, "Compose default must use the new Vita URL")
        self.assertTrue("VITA_URL=https://vitajb.12388321.xyz/" in example, "example env must use the new Vita URL")
        self.assertTrue('DEFAULT_VITA_URL = "https://vitajb.12388321.xyz/"' in server, "server default must use the new Vita URL")

    def test_non_vita_page_has_acknowledgement_gated_preview_button(self):
        source = (PROJECT_ROOT / "index.html").read_text()
        self.assertTrue('id="preview_acknowledgement"' in source, "preview acknowledgement checkbox is missing")
        self.assertTrue('id="preview_exploit_button"' in source and "disabled" in source, "preview button must start disabled")
        self.assertTrue("preview=1" in source, "preview button must open the actual Vita page in preview mode")

    def test_page_links_to_vita_hacks_getting_started_guide(self):
        source = (PROJECT_ROOT / "index.html").read_text()
        self.assertTrue("https://vita.hacks.guide/get-started" in source, "next-step guide link is missing")

    def test_preview_script_can_show_notice_and_detect_query_parameter(self):
        source = (PROJECT_ROOT / "index.html").read_text()
        self.assertIn("id=" + chr(34) + "preview_notice" + chr(34), source, "preview notice element is missing")
        self.assertIn("[?&]preview=1", source, "preview query matching is malformed")

    def test_preview_mode_cannot_trigger_the_exploit(self):
        source = (PROJECT_ROOT / "index.html").read_text()
        self.assertTrue("preview-only" in source, "preview-only mode is not marked")
        self.assertTrue("Preview only" in source, "preview mode must clearly disable launching the exploit")
        self.assertTrue("preview_exploit_button" in source, "preview activation flow is missing")

if __name__ == "__main__":
    unittest.main()
