import sys
from datetime import datetime, date
from src.models import Expense
from src.database import init_db, add_expense, get_expenses
from src.reports import generate_summary


def parse_date(date_str: str) -> date:
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format")


def prompt_add_expense() -> Expense:
    print("Add a new expense")
    while True:
        try:
            date_str = input("Date (YYYY-MM-DD): ").strip()
            exp_date = parse_date(date_str)
            break
        except ValueError as e:
            print(f"Invalid date: {e}")
    while True:
        category = input("Category: ").strip()
        if category:
            break
        print("Category cannot be empty.")
    while True:
        amount_str = input("Amount: ").strip()
        try:
            amount = float(amount_str)
            if amount < 0:
                print("Amount must be non-negative.")
                continue
            break
        except ValueError:
            print("Invalid amount. Enter a number.")
    description = input("Description (optional): ").strip()
    return Expense(date=exp_date, category=category, amount=amount, description=description)


def print_summary(summary: dict) -> None:
    if not summary:
        print("No expenses to summarize.")
        return
    print("Expense Summary by Category and Date:")
    for category, date_map in summary.items():
        print(f"Category: {category}")
        for d, total in sorted(date_map.items()):
            print(f"  {d}: {total:.2f}")
        print()


def main() -> None:
    init_db()
    print("Expense Tracker CLI")
    while True:
        print("\nOptions:")
        print("1. Add expense")
        print("2. View summary report")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            try:
                expense = prompt_add_expense()
                add_expense(expense)
                print("Expense added successfully.")
            except Exception as e:
                print(f"Failed to add expense: {e}")
        elif choice == "2":
            expenses = get_expenses()
            summary = generate_summary(expenses)
            print_summary(summary)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
