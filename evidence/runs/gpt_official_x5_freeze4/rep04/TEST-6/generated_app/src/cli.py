import sys
from datetime import datetime
from src.models import Expense
from src.business_logic import add_expense_record, get_expense_summary
from src.persistence import init_db


def main() -> None:
    init_db()
    print("Expense Tracker CLI")
    while True:
        print("\nOptions:")
        print("1. Add expense")
        print("2. Show summary")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()
        if choice == "1":
            try:
                date_str = input("Enter date (YYYY-MM-DD): ").strip()
                date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
                category = input("Enter category: ").strip()
                amount_str = input("Enter amount: ").strip()
                amount = float(amount_str)
                description = input("Enter description (optional): ").strip()
                expense = Expense(date=date_obj, category=category, amount=amount, description=description)
                add_expense_record(expense)
                print("Expense added successfully.")
            except Exception as e:
                print(f"Error adding expense: {e}")
        elif choice == "2":
            summary = get_expense_summary()
            if not summary:
                print("No expenses recorded.")
            else:
                print("Expense Summary by Category:")
                for cat, total in summary.items():
                    print(f"  {cat}: {total:.2f}")
        elif choice == "3":
            print("Exiting.")
            break
        else:
            print("Invalid option. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
