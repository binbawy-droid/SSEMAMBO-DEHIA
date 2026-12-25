"""Regression tests for generated dataset and storefront draft outputs."""
import csv
import json
import tempfile
import unittest
from pathlib import Path

from scripts.autopilot.pipeline import build

class PipelineTests(unittest.TestCase):
    def test_builds_synthetic_data_and_draft_catalogues(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "generated"
            manifest = build(out, order_count=100, seed=7)
            self.assertEqual(manifest["record_counts"]["orders"], 100)
            self.assertFalse(manifest["contains_real_customer_data"])
            self.assertFalse(manifest["commerce_safety"]["published"])
            with (out / "synthetic_orders.csv").open(encoding="utf-8") as f:
                self.assertEqual(sum(1 for _ in csv.DictReader(f)), 100)
            with (out / "digital_product_drafts.csv").open(encoding="utf-8") as f:
                drafts = list(csv.DictReader(f))
            self.assertEqual(len(drafts), 12)
            self.assertTrue(all(x["listing_status"] == "DRAFT_NOT_PUBLISHED" for x in drafts))
            saved = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["dataset_type"], "synthetic_demo_data")

    def test_rejects_unbounded_order_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                build(Path(tmp) / "out", order_count=1)

if __name__ == "__main__":
    unittest.main()
