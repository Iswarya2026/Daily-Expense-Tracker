# Main entry point for the Daily Expense Tracker application

from tracker import (
    add_expense,
    delete_expense,
    search_expenses,
    view_expenses,
    view_summary,
)


def show_menu():
    """Display the application title and menu options."""
    print("\n==============================")
    print("    DAILY EXPENSE TRACKER")
    print("==============================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Expense Summary")
    print("4. Search Expenses")
    print("5. Delete Expense")
    print("6. Exit")
    print("==============================")


def main():
    """Run the main menu loop until the user chooses to exit."""
    # Keep showing the menu until the user selects Exit (option 6)
    while True:
        show_menu()

        # Ask the user to enter a choice and remove extra spaces
        choice = input("Enter your choice (1-6): ").strip()

        # Check which option the user picked
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_summary()
        elif choice == "4":
            search_expenses()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Thank you for using Daily Expense Tracker. Goodbye!")
            break  # Stop the while loop and end the program
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# Run main() only when this file is executed directly
if __name__ == "__main__":
    main()
