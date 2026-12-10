import unittest
import tempfile
import os

import unittest
import tempfile
import os

from buget_manager import Transaction, BudgetManager


class TestBudgetManager(unittest.TestCase):

	def setUp(self):
		self.temp_dir = tempfile.TemporaryDirectory()
		self.addCleanup(self.temp_dir.cleanup)

		filename = os.path.join(self.temp_dir.name, "test_transactions.json")
		self.manager = BudgetManager(filename)

	def test_empty_balance(self):
		self.assertEqual(self.manager.calculate_totals()["balance"], 0)

	def test_calculate_balance(self):
		self.manager.transactions.append(
			Transaction(1000, "Salary", "income", "2026-12-10")
		)
		self.manager.transactions.append(
			Transaction(200, "Food", "expense", "2026-12-10")
		)

		totals = self.manager.calculate_totals()
		self.assertEqual(totals["income"], 1000)
		self.assertEqual(totals["expense"], 200)
		self.assertEqual(totals["balance"], 800)

	def test_save_and_load(self):
		self.manager.transactions.append(
			Transaction(500, "Salary", "income", "2026-12-10")
		)

		self.assertTrue(self.manager.save_transactions())
		new_manager = BudgetManager(self.manager.filename)
		self.assertEqual(new_manager.calculate_totals()["balance"], 500)


if __name__ == "__main__":
	unittest.main()



class TestBudgetManager(unittest.TestCase):

	def setUp(self):
		self.temp_dir = tempfile.TemporaryDirectory()
		self.addCleanup(self.temp_dir.cleanup)

		filename = os.path.join(self.temp_dir.name, "test_transactions.json")
		self.manager = BudgetManager(filename)

	def test_empty_balance(self):
		self.assertEqual(self.manager.calculate_totals()["balance"], 0)

	def test_calculate_balance(self):
		self.manager.transactions.append(
			Transaction(1000, "Salary", "income", "2026-12-10")
		)
		self.manager.transactions.append(
			Transaction(200, "Food", "expense", "2026-12-10")
		)

		totals = self.manager.calculate_totals()
		self.assertEqual(totals["income"], 1000)
		self.assertEqual(totals["expense"], 200)
		self.assertEqual(totals["balance"], 800)

	def test_save_and_load(self):
		self.manager.transactions.append(
			Transaction(500, "Salary", "income", "2026-12-10")
		)

		self.assertTrue(self.manager.save_transactions())
		new_manager = BudgetManager(self.manager.filename)
		self.assertEqual(new_manager.calculate_totals()["balance"], 500)


if __name__ == "__main__":
	unittest.main()
