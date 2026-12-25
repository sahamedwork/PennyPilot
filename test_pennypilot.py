import unittest
from decimal import Decimal
from pennypilot.__main__ import categorize, summarize

class PennyPilotTests(unittest.TestCase):
    def test_categorize_known_description(self):
        self.assertEqual(categorize("Metro recharge"), "Transport")

    def test_categorize_unknown_description(self):
        self.assertEqual(categorize("Unlisted merchant xyz"), "Other")

    def test_summary(self):
        transactions = [
            {"amount": Decimal("100"), "category": "Other"},
            {"amount": Decimal("-25"), "category": "Dining"},
            {"amount": Decimal("-10"), "category": "Dining"},
        ]
        income, expenses, net, categories = summarize(transactions)
        self.assertEqual(income, Decimal("100"))
        self.assertEqual(expenses, Decimal("35"))
        self.assertEqual(net, Decimal("65"))
        self.assertEqual(categories["Dining"], Decimal("35"))

if __name__ == "__main__":
    unittest.main()
