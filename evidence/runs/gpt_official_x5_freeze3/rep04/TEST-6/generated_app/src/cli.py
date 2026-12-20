import sys
from datetime import datetime, date
from src.business_logic import add_expense_record, get_expense_summary
from src.persistence import init_db


def main() -> None:
    init_db()
    print("Expense Tracker CLI")
    print("Commands:")
    print("  add <description> <amount> <date YYYY-MM-DD>")
    print("  summary")
    print("  exit")

    while True:
        try:
            command_line = input("> ").strip()
            if not command_line:
                continue
            parts = command_line.split(maxsplit=3)
            cmd = parts[0].lower()

            if cmd == 'exit':
                print("Exiting.")
                break

            elif cmd == 'add':
                if len(parts) < 4:
                    print("Usage: add <description> <amount> <date YYYY-MM-DD>")
                    continue
                description = parts[1]
                try:
                    amount = float(parts[2])
                except ValueError:
                    print("Amount must be a number.")
                    continue
                try:
                    expense_date = datetime.strptime(parts[3], "%Y-%m-%d").date()
                except ValueError:
                    print("Date must be in YYYY-MM-DD format.")
                    continue

                try:
                    add_expense_record(description, amount, expense_date)
                    print(f"Added expense: {description}, {amount}, {expense_date}")
                except Exception as e:
                    print(f"Error adding expense: {e}")

            elif cmd == 'summary':
                summary = get_expense_summary()
                if not summary:
                    print("No expenses recorded.")
                else:
                    print("Expense Summary:")
                    for desc, total in summary.items():
                        print(f"  {desc}: {total:.2f}")

            else:
                print(f"Unknown command: {cmd}")

        except EOFError:
            print("\nExiting.")
            break

if __name__ == '__main__':
    main()
