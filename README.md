# Smart Budget Manager

## Project Description
This Python program helps users manage their personal finances by tracking income, expenses, and available balance.

## Features
- Add income and expense transactions
- View and filter transaction history
- Calculate total income, expenses, and net balance
- Convert currency using live exchange rates
- Validate user input and handle errors
- Automatically save and load transactions using JSON
- Track unique categories and transaction dates
- Support portable file paths
- Automated unit testing

## Python Concepts Used
- Object-oriented programming
- Classes and objects
- Lists, tuples, sets, and dictionaries
- Loops and conditional statements
- Exception handling
- API integration
- JSON parsing and file handling
- Type hints
- Unit testing

## How to Run

1. Download the project files.
2. Open the project folder in VS Code.
3. Install the required library:

   `python3 -m pip install requests`

4. Run the program:

   `python3 budget_manager.py`

5. Select an option from the menu.

## Automated Testing

Run the following command:

`python3 test_buget_manager.py`

The three automated tests check:
- Empty balance
- Income and expense calculations
- Saving and loading transactions

## Data Storage
Transactions are automatically saved in transactions.json.

## API
Exchange Rate API:
https://www.exchangerate-api.com

An internet connection is required for currency conversion.

## Course
MAC 108 - Final Project
