import copy
import unittest
from pathlib import Path

from eureka_registry.cli import load_registry, render_graph, validate

ROOT = Path(__file__).resolve().parents[1]


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.data = load_registry(ROOT)

    def test_valid_registry(self):
        self.assertEqual(validate(self.data), [])

    def test_duplicate_id(self):
        self.data["projects"].append(copy.deepcopy(self.data["projects"][0]))
        self.assertTrue(any("duplicate id" in e for e in validate(self.data)))

    def test_missing_program(self):
        self.data["projects"][0]["primary_program"] = "unknown"
        self.assertTrue(any("unknown primary_program" in e for e in validate(self.data)))

    def test_relationship_endpoint(self):
        self.data["relationships"][0]["target"] = "unknown"
        self.assertTrue(any("unresolved endpoint" in e for e in validate(self.data)))

    def test_verified_requires_evidence(self):
        self.data["relationships"][0]["status"] = "verified"
        self.assertTrue(any("requires evidence" in e for e in validate(self.data)))

    def test_proposed_is_marked(self):
        self.assertIn("observation processing (proposed)", render_graph(self.data))

    def test_reproducible_graph(self):
        self.assertEqual(render_graph(self.data), render_graph(copy.deepcopy(self.data)))
        self.assertEqual(render_graph(self.data), (ROOT / "docs/research-network.md").read_text())

    def test_invalid_repository(self):
        self.data["projects"][0]["repository"] = "https://other.example/repo"
        self.assertTrue(any("invalid GitHub repository URL" in e for e in validate(self.data)))


if __name__ == "__main__":
    unittest.main()
