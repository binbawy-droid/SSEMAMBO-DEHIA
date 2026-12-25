import unittest
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
import tempfile
from scripts.autopilot.executive_brief import build_brief, collect

class ExecutiveBriefTests(unittest.TestCase):
    def test_counts_only_verified_paid_sales(self):
        now=datetime.now(timezone.utc)
        b=build_brief([
            {"vertical":"gumroad","event_type":"sale","verified":True,"net_usd":7.5},
            {"vertical":"gumroad","event_type":"sale","verified":False,"net_usd":99},
            {"vertical":"ops","status":"failed"}
        ],now-timedelta(hours=2),now)
        self.assertEqual(b["verified_net_usd"],7.5)
        self.assertEqual(b["verified_paid_sales"],1)
        self.assertEqual(b["errors"],1)
    def test_collect_filters_old_events(self):
        now=datetime.now(timezone.utc)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"events.jsonl"
            rows=[{"timestamp":"2020-01-01T00:00:00+00:00"},{"timestamp":now.isoformat()}]
            p.write_text("\n".join(json.dumps(x) for x in rows)+"\n",encoding="utf-8")
            self.assertEqual(len(collect(p,now-timedelta(hours=2))),1)
if __name__=="__main__": unittest.main()
