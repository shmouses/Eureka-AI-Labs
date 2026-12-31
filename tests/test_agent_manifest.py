"""Basic consistency checks for the pilot agent discovery metadata."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AgentManifestTests(unittest.TestCase):
    def test_entry_points_and_generated_paths_exist(self):
        manifest = json.loads((ROOT / "agent-manifest.json").read_text())
        self.assertEqual(manifest["schema_version"], "eureka-agent-manifest/0.1")
        for value in list(manifest["entry_points"].values()) + manifest["generated_paths"]:
            with self.subTest(path=value):
                resolved = (ROOT / value).resolve()
                self.assertTrue(resolved.is_relative_to(ROOT))
                self.assertTrue(resolved.exists())

    def test_commands_are_descriptive_and_runtime_not_claimed(self):
        manifest = json.loads((ROOT / "agent-manifest.json").read_text())
        self.assertIsNone(manifest["scientific_runtime"])
        self.assertIsNone(manifest["external_tool_server"])
        for name, command in manifest["commands"].items():
            with self.subTest(command=name):
                self.assertIsInstance(command["argv"], list)
                self.assertTrue(all(isinstance(arg, str) and arg for arg in command["argv"]))
                self.assertTrue(command["side_effect"])
        self.assertIn("publication", manifest["permissions"]["requires_explicit_authorization"])


if __name__ == "__main__":
    unittest.main()
