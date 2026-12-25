import unittest
from scripts.autopilot.executive_brief import sheet_row_to_event

class SheetLedgerTests(unittest.TestCase):
    def test_maps_verified_sales_row(self):
        row=["2026-12-25T12:00:00Z","gumroad","sale","Gumroad","paid","sale-1","TRUE","","","7.25","USD","https://example.com","verified sale",False]
        event=sheet_row_to_event(row)
        self.assertTrue(event["verified"])
        self.assertEqual(event["net_usd"],7.25)
        self.assertEqual(event["vertical"],"gumroad")
    def test_skips_header(self):
        self.assertIsNone(sheet_row_to_event(["timestamp_utc","vertical"]))
if __name__=="__main__": unittest.main()
