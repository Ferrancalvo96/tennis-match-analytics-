import unittest
from analytics import load, summarize, rate
class AnalyticsTests(unittest.TestCase):
    def test_dataset(self):
        rows=load()
        self.assertEqual(len(rows),36)
        self.assertEqual(len({r["player_id"] for r in rows}),9)
    def test_weighted_rate(self):
        rows=[r for r in load() if r["player_id"]=="DEMO-1"]
        self.assertEqual(summarize(rows)["first_serve_in_pct"],55.8)
    def test_empty(self):
        self.assertIsNone(rate(0,0))
        with self.assertRaises(ValueError):
            summarize([])
