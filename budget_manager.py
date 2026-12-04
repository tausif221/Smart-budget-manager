import requests
import math
import json
from datetime import datetime
from urllib.request import urlopen
from urllib.error import URLError

# Fixed categories stored in a tuple
CATEGORIES = (
	"Food",
	"Rent",
	"Freelance",
	"Utilities",
	"Entertainment",
	"Salary",
	"Transportation",
	"Shopping",
	"Other"
)

API_URL = "https://open.er-api.com/v6/latest/USD"


# Part 1: Object-Oriented Programming
class Transaction:
	def __init__(self, amount, category, transaction_type, date):
		self.amount = amount
		self.category = category
		self.transaction_type = transaction_type
		self.date = date

	def display(self):
		print(
			f"{self.date} | {self.transaction_type.title()} | "
			f"{self.category} | ${self.amount:.2f}"
		)


class BudgetManager:
	def __init__(self):
		# List to store transaction objects
		self.transactions = []

		# Sets to track unique categories and dates
		self.unique_categories = set()
		self.unique_dates = set()

	def add_transaction(self):
		print("\n--- Add Transaction ---")

		transaction_type = input(
			"Enter type (income/expense): "
		).strip().lower()

		if transaction_type not in ("income", "expense"):
			print("Invalid transaction type.")
			return

		# Validate the amount
		try:
			amount = float(input("Enter amount in USD: $"))

			if not math.isfinite(amount) or amount <= 0:
				print("Amount must be a positive number.")
				return

		except ValueError:
			print("Invalid amount. Please enter a number.")
			return

		# Display available categories
		print("\nAvailable Categories:")

		for index, category in enumerate(CATEGORIES, start=1):
			print(f"{index}. {category}")

		try:
			choice = int(input("Select category number: "))

			if not 1 <= choice <= len(CATEGORIES):
				print("Invalid category.")
				return

			category = CATEGORIES[choice - 1]

		except ValueError:
			print("Please enter a valid number.")
			return

		date = input(
			"Enter date (YYYY-MM-DD) or press Enter for today: "
		).strip()

		if not date:
			date = datetime.now().strftime("%Y-%m-%d")
		else:
			try:
				date = datetime.strptime(
					date, "%Y-%m-%d"
				).strftime("%Y-%m-%d")
			except ValueError:
				print("Invalid date format.")
				return

		transaction = Transaction(
			amount, category, transaction_type, date
		)

		self.transactions.append(transaction)
		self.unique_categories.add(category)
		self.unique_dates.add(date)

		print("Transaction added successfully!")

	# Part 2: Collections and Data Management
	def view_transactions(self):
		print("\n--- Transaction History ---")

		if not self.transactions:
			print("No transactions available.")
			return

		filter_type = input(
			"Filter by all/income/expense: "
		).strip().lower()

		if filter_type not in ("all", "income", "expense"):
			print("Invalid filter.")
			return

		filtered_transactions = [
			transaction
			for transaction in self.transactions
			if filter_type == "all"
			or transaction.transaction_type == filter_type
		]

		if not filtered_transactions:
			print("No matching transactions.")
			return

		for index, transaction in enumerate(
			filtered_transactions, start=1
		):
			print(f"{index}. ", end="")
			transaction.display()

		print("\nUnique Categories:")
		print(", ".join(sorted(self.unique_categories)))

		print("Unique Transaction Dates:")
		print(", ".join(sorted(self.unique_dates)))

	def calculate_totals(self):
		# Dictionary to store financial totals
		totals = {
			"income": 0.0,
			"expense": 0.0
		}

		for transaction in self.transactions:
			totals[transaction.transaction_type] += (
				transaction.amount
			)

		totals["balance"] = (
			totals["income"] - totals["expense"]
		)

		return totals

	def display_balance(self):
		totals = self.calculate_totals()

		print("\n--- Financial Summary ---")
		print(f"Total Income:   ${totals['income']:.2f}")
		print(f"Total Expenses: ${totals['expense']:.2f}")
		print(f"Net Balance:    ${totals['balance']:.2f}")

		if totals["balance"] < 0:
			print("Warning: Expenses exceed income.")
		elif totals["balance"] == 0:
			print("Your current balance is zero.")
		else:
			print("You have a positive balance.")

	# Part 4: API Integration and JSON Parsing
	def convert_currency(self):
		print("\n--- Currency Converter ---")

		if not self.transactions:
			print("Please add a transaction first.")
			return

		currency = input(
			"Enter currency code (EUR, GBP, BDT, CAD, etc.): "
		).strip().upper()

		if len(currency) != 3 or not currency.isalpha():
			print("Please enter a valid currency code.")
			return

		try:
			# Fetch live exchange rate data
			response = requests.get(API_URL, timeout=10)
			response.raise_for_status()
			data = response.json()

			if data.get("result") != "success":
				print("Unable to retrieve exchange rates.")
				return

			rates = data["rates"]

			if currency not in rates:
				print("Currency not supported.")
				return

			balance = self.calculate_totals()["balance"]
			exchange_rate = rates[currency]
			converted_balance = balance * exchange_rate

			print(f"\nCurrent Balance: ${balance:.2f} USD")
			print(f"Exchange Rate: 1 USD = {exchange_rate} {currency}")
			print(f"Converted Balance: {converted_balance:.2f} {currency}")

			print(
				"Rates by Exchange Rate API: "
				"https://www.exchangerate-api.com"
			)

		except (URLError, TimeoutError):
			print("Connection error. Please check your internet.")

		except (ValueError, KeyError, TypeError):
			print("Error processing exchange rate data.")


# Part 3: Control Flow and Interactive Menu
def main():
	manager = BudgetManager()

	print("Welcome to Smart Budget Manager!")

	while True:
		print("\n===== SMART BUDGET MANAGER =====")
		print("1. Add Transaction")
		print("2. View Transactions")
		print("3. Calculate Net Balance")
		print("4. Convert Currency")
		print("5. Exit")

		choice = input("Enter your choice (1-5): ").strip()

		if choice == "1":
			manager.add_transaction()

		elif choice == "2":
			manager.view_transactions()

		elif choice == "3":
			manager.display_balance()

		elif choice == "4":
			manager.convert_currency()

		elif choice == "5":
			print("Thank you for using Smart Budget Manager!")
			break

		else:
			print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
	main()
