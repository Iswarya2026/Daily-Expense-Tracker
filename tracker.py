# Contains the core expense tracking features

from datetime import datetime
from storage import load_expenses, save_all_expenses, save_expense

# Allowed expense categories
CATEGORIES = ["Food", "Travel", "Bills", "Shopping", "Other"]


def get_valid_date():
    """Ask for a date (YYYY-MM-DD) or return today's date if left blank."""
    while True:
        date_input = input("Enter date (YYYY-MM-DD) [Press Enter for today]: ").strip()

        # If the user presses Enter without typing, use today's date
        if date_input == "":
            return datetime.now().strftime("%Y-%m-%d")

        # Check if the entered date follows YYYY-MM-DD format
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            return date_input
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (example: 2026-12-18).")


def get_valid_category():
    """Ask the user to enter one of the allowed categories."""
    print("Categories:", ", ".join(CATEGORIES))

    while True:
        category = input("Enter category: ").strip().title()
        if category in CATEGORIES:
            return category
        print("Invalid category. Please choose from:", ", ".join(CATEGORIES))


def get_valid_amount():
    """Ask for an expense amount and validate that it is a positive number."""
    while True:
        amount_input = input("Enter amount: ").strip()
        try:
            amount = float(amount_input)
            if amount > 0:
                return amount
            print("Amount must be greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid number (example: 150 or 45.50).")


def get_description():
    """Ask the user for a short expense description."""
    while True:
        description = input("Enter short description: ").strip()
        if description:
            return description
        print("Description cannot be empty. Please enter a short note.")


def add_expense():
    """Collect expense details from the user and save the expense."""
    print("\n--- Add New Expense ---")
    date = get_valid_date()
    category = get_valid_category()
    amount = get_valid_amount()
    description = get_description()

    save_expense(date, category, amount, description)
    print(f"Expense added successfully: {date} | {category} | {amount:.2f} | {description}")


def display_expenses_table(rows):
    """Print (expense_id, expense) pairs in an aligned table."""
    print(f"{'ID':<4} {'Date':<12} {'Category':<12} {'Amount':>10}  {'Description'}")
    print("-" * 60)

    for expense_id, expense in rows:
        print(
            f"{expense_id:<4} "
            f"{expense['date']:<12} "
            f"{expense['category']:<12} "
            f"{expense['amount']:>10}  "
            f"{expense['description']}"
        )

    print("-" * 60)


def view_expenses():
    """Display all saved expenses in a readable table."""
    print("\n--- All Expenses ---")
    expenses = load_expenses()

    # Show a friendly message if no expenses have been saved yet
    if not expenses:
        print("No expenses found.")
        return

    display_expenses_table(enumerate(expenses, start=1))


def view_summary():
    """Calculate and display total spending and category-wise totals."""
    print("\n--- Expense Summary ---")
    expenses = load_expenses()

    # Show a friendly message if no expenses have been saved yet
    if not expenses:
        print("No expenses found yet. Add some expenses first to see a summary!")
        return

    total_count = len(expenses)
    total_amount = 0.0
    category_totals = {}

    # Add up the overall total and each category's total
    for expense in expenses:
        amount = float(expense["amount"])
        category = expense["category"]

        total_amount += amount
        category_totals[category] = category_totals.get(category, 0.0) + amount

    print(f"Total Expenses : {total_count}")
    print(f"Total Spent    : {total_amount:.2f}")
    print("\nCategory-wise Spending:")
    print("-" * 30)

    for category, amount in category_totals.items():
        print(f"{category:<15} : {amount:>10.2f}")

    print("-" * 30)


def search_expenses():
    """Search and display saved expenses for a chosen category."""
    print("\n--- Search Expenses by Category ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses found yet. Add some expenses first!")
        return

    print("Categories:", ", ".join(CATEGORIES))
    search_category = input("Enter category to search: ").strip().lower()

    if not search_category:
        print("Please enter a category name to search.")
        return

    # Collect matching expenses while keeping their original ID (starting from 1)
    matches = []
    for expense_id, expense in enumerate(expenses, start=1):
        if expense["category"].lower() == search_category:
            matches.append((expense_id, expense))

    if not matches:
        print(f"No expenses found in category '{search_category.title()}'.")
        return

    display_expenses_table(matches)


def delete_expense():
    """Delete a saved expense using its Expense ID after confirmation."""
    print("\n--- Delete Expense ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses found to delete.")
        return

    # Show all expenses first so the user can see the Expense IDs
    display_expenses_table(enumerate(expenses, start=1))

    id_input = input("Enter the Expense ID to delete: ").strip()
    try:
        expense_id = int(id_input)
    except ValueError:
        print("Invalid input. Please enter a valid numeric Expense ID.")
        return

    if expense_id < 1 or expense_id > len(expenses):
        print(f"Expense ID {expense_id} does not exist.")
        return

    # Convert 1-based Expense ID to 0-based list index
    selected = expenses[expense_id - 1]
    print(
        f"Selected: {selected['date']} | {selected['category']} | "
        f"{selected['amount']} | {selected['description']}"
    )

    confirm = input("Are you sure you want to delete this expense? (y/n): ").strip().lower()
    if confirm not in ("y", "yes"):
        print("Deletion cancelled.")
        return

    expenses.pop(expense_id - 1)
    save_all_expenses(expenses)
    print(f"Expense ID {expense_id} deleted successfully.")
