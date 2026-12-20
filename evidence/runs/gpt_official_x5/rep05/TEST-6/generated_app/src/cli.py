import sys
from business_logic import validate_expense_data, aggregate_expenses_by_category, aggregate_expenses_by_date
from data_access import init_db, add_expense, get_expenses, get_expense_summary


def print_help() -> None:
    print("""
Expense Tracker CLI

Commands:
  add       Add a new expense
  list      List all expenses
  summary   Show expense summary by category
  help      Show this help message
  exit      Exit the application
""")


def cmd_add() -> None:
    date = input('Enter date (YYYY-MM-DD): ').strip()
    category = input('Enter category: ').strip()
    amount_str = input('Enter amount: ').strip()
    description = input('Enter description (optional): ').strip()

    try:
        amount = float(amount_str)
    except ValueError:
        print('Invalid amount. Must be a number.')
        return

    if not validate_expense_data(date, category, amount):
        print('Invalid expense data. Please check your inputs.')
        return

    add_expense(date, category, amount, description if description else None)
    print('Expense added successfully.')


def cmd_list() -> None:
    expenses = get_expenses()
    if not expenses:
        print('No expenses found.')
        return
    print(f"{'ID':<4} {'Date':<10} {'Category':<15} {'Amount':>10} Description")
    print('-' * 60)
    for e in expenses:
        desc = e['description'] if e['description'] else ''
        print(f"{e['id']:<4} {e['date']:<10} {e['category']:<15} {e['amount']:>10.2f} {desc}")


def cmd_summary() -> None:
    summary = get_expense_summary()
    if not summary:
        print('No expenses to summarize.')
        return
    print(f"{'Category':<20} {'Total Amount':>15}")
    print('-' * 35)
    for item in summary:
        print(f"{item['category']:<20} {item['total_amount']:>15.2f}")


def main() -> None:
    init_db()
    print('Welcome to Expense Tracker CLI. Type "help" for commands.')
    while True:
        try:
            cmd = input('> ').strip().lower()
        except EOFError:
            print()
            break

        if cmd == 'add':
            cmd_add()
        elif cmd == 'list':
            cmd_list()
        elif cmd == 'summary':
            cmd_summary()
        elif cmd == 'help':
            print_help()
        elif cmd == 'exit':
            print('Goodbye!')
            break
        elif cmd == '':
            continue
        else:
            print(f'Unknown command: {cmd}. Type "help" for a list of commands.')


if __name__ == '__main__':
    main()
