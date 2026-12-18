import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from generate import generate


class GenerateTests(unittest.TestCase):
    def test_generates_expected_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            result = generate(date(2026, 12, 17), root)
            folder = Path(result["folder"])

            self.assertEqual(result["prompts"], 5)
            self.assertTrue((folder / "prompt-pack.md").is_file())
            self.assertTrue((folder / "prompt-pack.txt").is_file())
            self.assertTrue((folder / "listing.json").is_file())
            self.assertTrue((root / "exports" / "gumroad.csv").is_file())
            self.assertTrue((root / "exports" / "notion.csv").is_file())
            self.assertIn("Daily Prompt Factory", (root / "docs" / "index.html").read_text())

            listing = json.loads((folder / "listing.json").read_text())
            self.assertEqual(listing["price_usd"], 5)

            generate(date(2026, 12, 17), root)
            gumroad = (root / "exports" / "gumroad.csv").read_text()
            notion = (root / "exports" / "notion.csv").read_text()
            self.assertEqual(gumroad.count("Freelancers AI Prompt Pack"), 1)
            self.assertEqual(notion.count("Freelancers AI Prompt Pack"), 1)


if __name__ == "__main__":
    unittest.main()
