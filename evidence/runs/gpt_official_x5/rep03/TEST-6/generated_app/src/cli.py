import sys
from datetime import datetime
from src.business_logic import add_expense, get_expense_summary

def main() -> None:
    print("Expense Tracker CLI")
    print("Commands:")
    print("  add - Add a new expense")
    print("  summary - Show expense summary by category")
    print("  exit - Exit the program")

    while True:
        command = input("Enter command: ").strip().lower()
        if command == "add":
            try:
                date_str = input("Date (YYYY-MM-DD): ").strip()
                date_value = datetime.strptime(date_str, "%Y-%m-%d").date()
                category = input("Category: ").strip()
                amount_str = input("Amount: ").strip()
                amount = float(amount_str)
                description = input("Description (optional): ").strip()
                description = description if description else None
                expense_id = add_expense(date_value, category, amount, description)
                print(f"Expense added with ID {expense_id}")
            except Exception as e:
                print(f"Error adding expense: {e}")
        elif command == "summary":
            summary = get_expense_summary()
            if not summary:
                print("No expenses recorded.")
            else:
                print("Expense Summary by Category:")
                for category, total in summary.items():
                    print(f"  {category}: {total:.2f}")
        elif command == "exit":
            print("Exiting.")
            sys.exit(0)
        else:
            print("Unknown command. Please enter 'add', 'summary', or 'exit'.")
