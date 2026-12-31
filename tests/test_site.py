"""Check that the generated public-facing data matches the registry."""
import importlib.util
import unittest
from pathlib import Path
from eureka_registry.cli import load_registry

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_site_data", ROOT / "scripts/build_site_data.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class SiteTests(unittest.TestCase):
    def test_generated_data_is_current(self):
        self.assertEqual(module.render(load_registry(ROOT)), (ROOT / "docs/research-data.js").read_text())

    def test_pending_records_and_repo_urls_excluded(self):
        data = module.public_data(load_registry(ROOT))
        records = data["projects"] + data["laboratories"]
        self.assertTrue(records)
        self.assertTrue(all(p["status"] != "pending-review" and "repository" not in p for p in records))
        ids = {p["id"] for p in records}
        self.assertTrue(all(r["source"] in ids and r["target"] in ids for r in data["relationships"]))


if __name__ == "__main__":
    unittest.main()
