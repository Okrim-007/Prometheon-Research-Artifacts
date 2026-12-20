import sys
from datetime import datetime, date
from src.models import Expense
from src.services import add_expense_service, get_expense_summary


def print_usage():
    print("Usage:")
    print("  Add expense:")
    print("    python cli.py add YYYY-MM-DD category amount [description]")
    print("  Show summary:")
    print("    python cli.py summary [start_date] [end_date]")
    print("Dates format: YYYY-MM-DD")


def main():
    args = sys.argv[1:]
    if not args:
        print_usage()
        return

    cmd = args[0].lower()

    if cmd == "add":
        if len(args) < 4:
            print("Error: Not enough arguments for add command.")
            print_usage()
            return
        try:
            exp_date = datetime.strptime(args[1], "%Y-%m-%d").date()
            category = args[2]
            amount = float(args[3])
            description = " ".join(args[4:]) if len(args) > 4 else ""
            expense = Expense(date=exp_date, category=category, amount=amount, description=description)
            add_expense_service(expense)
            print("Expense added successfully.")
        except Exception as e:
            print(f"Error adding expense: {e}")

    elif cmd == "summary":
        start_date = None
        end_date = None
        if len(args) >= 2:
            try:
                start_date = datetime.strptime(args[1], "%Y-%m-%d").date()
            except Exception as e:
                print(f"Invalid start_date: {e}")
                return
        if len(args) >= 3:
            try:
                end_date = datetime.strptime(args[2], "%Y-%m-%d").date()
            except Exception as e:
                print(f"Invalid end_date: {e}")
                return

        summary = get_expense_summary(start_date, end_date)
        if not summary:
            print("No expenses found for the given period.")
            return
        print("Expense Summary:")
        for category, total in summary.items():
            print(f"  {category}: {total:.2f}")

    else:
        print(f"Unknown command: {cmd}")
        print_usage()


if __name__ == "__main__":
    main()
