"""Run regression tests with python -m unittest."""

import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

import main


class TrackerTests(unittest.TestCase):
    """Exercise the menu with simulated keyboard input."""

    def setUp(self):
        """Start each test with empty storage."""
        main.expenses.clear()

    def run_menu(self, *answers):
        """Return the text printed by one menu session."""
        output = StringIO()
        with patch("builtins.input", side_effect=answers):
            with redirect_stdout(output):
                main.main()
        return output.getvalue()

    def test_empty(self):
        """Empty lists should be safe to view, edit and summarize."""
        output = self.run_menu("2", "4", "5", "6", "7", "8", "0")
        self.assertIn("Highest expense: 0.000 OMR", output)
        self.assertEqual(main.expense_summary(), (0, 0))

    def test_validation_and_filters(self):
        """Reject bad amounts and ignore case when filtering."""
        self.run_menu("1", " ", " lunch ", "bad", "-1", "NaN", "0",
                      "1.1234", "2.5", " Food ", "1", "Bus", "1",
                      "Travel", "0")
        for key, term in [("3", "UNC"), ("4", "FOOD")]:
            output = self.run_menu(key, term, "0")
            self.assertIn("lunch | food | 2.500 OMR", output)
            self.assertNotIn("Bus |", output)
        self.assertEqual(main.expense_summary(),
                         (Decimal("3.5"), Decimal("2.5")))

    def test_changes(self):
        """Check indexing, editing, cancellation and removal."""
        self.run_menu("1", "Lunch", "2.5", "food", "5", "9", "1", "2",
                      "3", "6", "1", "n", "0")
        self.assertEqual(main.expense_summary(), (3, 3))
        self.run_menu("6", "1", "y", "0")
        self.assertEqual(main.expenses, [])

    def test_slice(self):
        """Display only the last three records without removing any."""
        for name in ["Tea", "Rice", "Bread", "Milk"]:
            self.run_menu("1", name, "0.1", "food", "0")
        output = self.run_menu("8", "0")
        self.assertNotIn("Tea |", output)
        self.assertEqual(output.count(" | food | "), 3)
        self.assertEqual(len(main.expenses), 4)
