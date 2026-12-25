import os
import unittest
from unittest.mock import patch

from scripts.autopilot.runner import build_audit

class AuditTests(unittest.TestCase):
    def test_never_enables_external_actions(self):
        with patch.dict(os.environ, {}, clear=True):
            report = build_audit()
        self.assertFalse(report["safety"]["external_actions_enabled"])
        self.assertFalse(report["safety"]["kaggle_submission_enabled"])
        self.assertFalse(report["safety"]["storefront_publishing_enabled"])
        self.assertFalse(report["safety"]["financial_transfers_enabled"])

    def test_detects_presence_without_exposing_secret(self):
        secret = "do-not-print-this"
        with patch.dict(os.environ, {"GROQ_API_KEY": secret}, clear=True):
            report = build_audit()
        self.assertTrue(report["providers"]["groq"]["configured"])
        self.assertNotIn(secret, str(report))

    def test_kaggle_requires_both_values(self):
        with patch.dict(os.environ, {"KAGGLE_USERNAME": "user"}, clear=True):
            report = build_audit()
        self.assertFalse(report["providers"]["kaggle"]["configured"])

if __name__ == "__main__":
    unittest.main()
