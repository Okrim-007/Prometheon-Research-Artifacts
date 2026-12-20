import sys
from datetime import datetime, date
from src.business_logic import add_expense_record, get_expense_summary
from src.persistence import init_db


def main():
    init_db()
    print("Expense Tracker CLI")
    print("Commands:")
    print("  add - Add a new expense")
    print("  summary - Show expense summary")
    print("  exit - Exit the program")

    while True:
        try:
            command = input("Enter command: ").strip().lower()
            if command == 'add':
                description = input("Description: ").strip()
                amount_str = input("Amount: ").strip()
                date_str = input("Date (YYYY-MM-DD) [default today]: ").strip()

                try:
                    amount = float(amount_str)
                except ValueError:
                    print("Invalid amount. Please enter a numeric value.")
                    continue

                if date_str:
                    try:
                        expense_date = datetime.strptime(date_str, "%Y-%m-%d").date()
                    except ValueError:
                        print("Invalid date format. Use YYYY-MM-DD.")
                        continue
                else:
                    expense_date = date.today()

                try:
                    add_expense_record(description, amount, expense_date)
                    print("Expense added successfully.")
                except Exception as e:
                    print(f"Error adding expense: {e}")

            elif command == 'summary':
                summary = get_expense_summary()
                if not summary:
                    print("No expenses recorded.")
                else:
                    print("Expense Summary:")
                    for desc, total in summary.items():
                        print(f"  {desc}: {total:.2f}")

            elif command == 'exit':
                print("Exiting.")
                break

            else:
                print("Unknown command. Available commands: add, summary, exit")

        except KeyboardInterrupt:
            print("\nExiting.")
            break

if __name__ == '__main__':
    main()
