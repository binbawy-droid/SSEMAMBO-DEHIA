import json, os, unittest
from unittest.mock import patch
from scripts.autopilot.event_runner import minimize
class EventRunnerTests(unittest.TestCase):
    def test_redacts_direct_identifiers_before_model_calls(self):
        data=minimize({"email":"person@example.com","phone":"12345","budget":50000,"nested":{"customer_email":"a@b.com"}})
        self.assertEqual(data["email"],"[REDACTED]")
        self.assertEqual(data["nested"]["customer_email"],"[REDACTED]")
        self.assertEqual(data["budget"],50000)
if __name__=="__main__": unittest.main()
