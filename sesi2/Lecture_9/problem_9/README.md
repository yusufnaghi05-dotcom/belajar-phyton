# Transaction Recorder

## URL Video Demo

(To be added after uploading the demonstration video.)

## Description

Transaction Recorder is a command-line application developed using Python to help users record and manage their personal financial transactions. The program allows users to keep track of their income and expenses, view their transaction history, and calculate their ending balance.

This project was developed as the final project for Harvard's CS50P course. Its main purpose is to provide a simple way to manage personal financial records without requiring a complex application or database.

All transaction records are stored in a CSV file, allowing the data to remain available even after the program is closed. Each transaction contains a name, amount, type, category, and date.

## Features

The main features of this program are:

- **Add Transactions:** Users can record new income or expense transactions by entering the transaction name, amount, type, and category.
- **View Transactions:** Users can display their transaction history, including the name, amount, type, category, and date of each transaction.
- **Calculate Balance:** Users can enter their beginning balance to calculate their ending balance based on the total income and expenses recorded in the CSV file.
- **Input Validation:** The program checks user inputs to prevent invalid transaction types, empty names or categories, and invalid transaction amounts.

## Project Files

This project consists of the following files:

- `project.py`: The main Python program containing the menu, transaction management functions, input validation, CSV operations, and balance calculations.
- `test_project.py`: Contains unit tests for important functions, including transaction type validation, number formatting, and ending balance calculations.
- `transactions.csv`: Stores transaction records in CSV format, including the transaction name, amount, type, category, and date.
- `requirements.txt`: Lists the external Python library required to run the project's tests, which is `pytest`.

## Design Decisions

I chose CSV as the data storage format because it is simple, lightweight, and supported by Python's built-in `csv` module. It is sufficient for this project because the application only needs to store and retrieve transaction records.

I used `csv.DictWriter` to save transactions and `csv.DictReader` to read them. This makes the code easier to understand because each transaction is organized using named fields rather than relying on numerical column positions.

I also used Python's built-in `datetime` module to obtain the current date for each transaction. The date is stored using the ISO format, making it consistent and easy to read.

To keep the program organized, I separated its main operations into different functions. For example, `add_transaction()` handles new transactions, `view_transactions()` displays transaction history, and `calculate_balance()` calculates the user's ending balance. I also created helper functions such as `validate_transaction_type()`, `format_number()`, and `calculate_ending_balance()` to make the code easier to maintain and test.

For testing, I used `pytest` to check important functions independently. This helps ensure that transaction validation, number formatting, and balance calculations produce the expected results.

## Requirements

- Python 3
- Built-in Python modules: `csv` and `datetime`
- `pytest` for running the tests

## How to Run

1. Make sure Python 3 is installed on your computer.
2. Open the project folder in your terminal.
3. Install the required testing library:

   `pip install -r requirements.txt`

4. Run the application:

   `python project.py`

5. Follow the instructions displayed in the terminal to manage your transactions.

## How to Run Tests

To run the unit tests, execute the following command in your terminal:

`pytest test_project.py`

The tests check whether the selected functions work as expected.