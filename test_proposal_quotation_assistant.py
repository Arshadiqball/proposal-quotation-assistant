import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import proposal_quotation_assistant as m
class QuoteTests(unittest.TestCase):
    def test_total_is_price_times_quantity(self):
        result = m.quote([{"package": "site", "qty": 2}, {"package": "care", "qty": 1}], {"site": {"name": "Website", "price": 2500}, "care": {"name": "Care", "price": 400}})
        self.assertEqual(result["total"], 5400)
        self.assertEqual(result["lines"][0]["amount"], 5000)

    def test_unknown_and_empty_quotes_are_rejected(self):
        with self.assertRaises(ValueError):
            m.quote([{"package": "logo", "qty": 1}], {})
        with self.assertRaises(ValueError):
            m.quote([{"package": "site", "qty": 0}], {"site": {"name": "Website", "price": 10}})
        with self.assertRaises(ValueError):
            m.quote([], {})
