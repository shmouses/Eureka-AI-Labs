"""Verify the embedded vector assets work without a Mermaid renderer."""
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class DiagramTests(unittest.TestCase):
    def test_all_markdown_svg_images_exist_and_parse(self):
        count = 0
        for doc in ROOT.rglob("*.md"):
            if ".git" in doc.parts:
                continue
            for ref in re.findall(r"!\[[^\]]+\]\(([^)]+\.svg)\)", doc.read_text()):
                with self.subTest(doc=doc.name, ref=ref):
                    path = doc.parent / ref
                    self.assertTrue(path.is_file())
                    root = ET.parse(path).getroot()
                    self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
                    self.assertIn("viewBox", root.attrib)
                    count += 1
        self.assertGreaterEqual(count, 10)

    def test_no_mermaid_rendering_dependency(self):
        for doc in ROOT.rglob("*.md"):
            if ".git" not in doc.parts:
                self.assertNotIn("```mermaid", doc.read_text(), str(doc))


if __name__ == "__main__":
    unittest.main()
