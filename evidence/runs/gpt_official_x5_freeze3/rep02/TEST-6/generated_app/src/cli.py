import sys
from datetime import datetime
from business_logic import validate_expense_data, aggregate_expenses_by_category, aggregate_expenses_by_date
from data_access import init_db, add_expense, get_expenses


def print_help() -> None:
    print("""
Expense Tracker CLI

Commands:
  add       Add a new expense
  list      List all expenses
  summary   Show summary report
  help      Show this help message
  exit      Exit the program
""")


def prompt_add_expense() -> None:
    print("Enter expense details:")
    date_str = input("Date (YYYY-MM-DD): ").strip()
    category = input("Category: ").strip()
    amount_str = input("Amount: ").strip()
    description = input("Description (optional): ").strip()

    try:
        amount = float(amount_str)
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return

    if not validate_expense_data(date_str, category, amount):
        print("Invalid expense data. Please check your inputs.")
        return

    add_expense(date_str, category, amount, description if description else None)
    print("Expense added successfully.")


def list_expenses() -> None:
    expenses = get_expenses()
    if not expenses:
        print("No expenses recorded.")
        return
    print(f"{'ID':<4} {'Date':<10} {'Category':<15} {'Amount':>10} Description")
    print('-' * 60)
    for e in expenses:
        print(f"{e['id']:<4} {e['date']:<10} {e['category']:<15} {e['amount']:>10.2f} {e['description'] or ''}")


def show_summary() -> None:
    expenses = get_expenses()
    if not expenses:
        print("No expenses recorded.")
        return

    print("Summary by Category:")
    by_cat = aggregate_expenses_by_category(expenses)
    for cat, amt in sorted(by_cat.items()):
        print(f"  {cat:<15} {amt:>10.2f}")

    print("\nSummary by Date:")
    by_date = aggregate_expenses_by_date(expenses)
    for date, amt in sorted(by_date.items()):
        print(f"  {date:<10} {amt:>10.2f}")


def main() -> None:
    init_db()
    print("Welcome to Expense Tracker CLI. Type 'help' for commands.")

    while True:
        try:
            cmd = input('> ').strip().lower()
        except EOFError:
            print()
            break

        if cmd == 'add':
            prompt_add_expense()
        elif cmd == 'list':
            list_expenses()
        elif cmd == 'summary':
            show_summary()
        elif cmd == 'help':
            print_help()
        elif cmd == 'exit':
            break
        elif cmd == '':
            continue
        else:
            print(f"Unknown command: {cmd}. Type 'help' for available commands.")

    print("Goodbye!")


if __name__ == '__main__':
    main()
