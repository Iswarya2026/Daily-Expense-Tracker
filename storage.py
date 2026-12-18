# Handles reading from and writing to the CSV storage file

import csv
import os

# Folder and file path for saving expenses
DATA_FOLDER = "data"
FILE_PATH = os.path.join(DATA_FOLDER, "expenses.csv")
HEADERS = ["date", "category", "amount", "description"]


def initialize_file():
    """Create the data folder and CSV file with headers if they do not exist."""
    # Create the data folder if it is missing
    os.makedirs(DATA_FOLDER, exist_ok=True)

    # Write column headers if the file is missing or currently empty
    if not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0:
        with open(FILE_PATH, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)


def save_expense(date, category, amount, description):
    """Append one expense record to the CSV file."""
    initialize_file()

    with open(FILE_PATH, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, f"{amount:.2f}", description])


def load_expenses():
    """Read all saved expenses from the CSV file and return them as a list."""
    initialize_file()

    expenses = []
    with open(FILE_PATH, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row:
                expenses.append(row)

    return expenses


def save_all_expenses(expenses):
    """Overwrite the CSV file with an updated list of expense dictionaries."""
    os.makedirs(DATA_FOLDER, exist_ok=True)

    with open(FILE_PATH, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(expenses)
