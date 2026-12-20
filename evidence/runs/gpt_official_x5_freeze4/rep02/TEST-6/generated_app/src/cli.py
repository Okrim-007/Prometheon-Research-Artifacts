import sys
from datetime import datetime
from business_logic import validate_expense_data, calculate_summary
from data_access import init_db, add_expense, get_expenses


def print_menu() -> None:
    print('Expense Tracker CLI')
    print('1. Add Expense')
    print('2. View Summary')
    print('3. Exit')


def prompt_add_expense() -> None:
    print('\nAdd New Expense')
    date = input('Date (YYYY-MM-DD): ').strip()
    category = input('Category: ').strip()
    amount_str = input('Amount: ').strip()
    description = input('Description (optional): ').strip()

    try:
        amount = float(amount_str)
    except ValueError:
        print('Invalid amount. Must be a number.')
        return

    valid, msg = validate_expense_data(date, category, amount)
    if not valid:
        print(f'Error: {msg}')
        return

    add_expense(date, category, amount, description if description else None)
    print('Expense added successfully.')


def prompt_view_summary() -> None:
    print('\nView Expense Summary')
    start_date = input('Start date (YYYY-MM-DD) or leave blank: ').strip() or None
    end_date = input('End date (YYYY-MM-DD) or leave blank: ').strip() or None
    category = input('Category to filter or leave blank: ').strip() or None

    # Validate dates if provided
    for d in [start_date, end_date]:
        if d is not None:
            try:
                datetime.strptime(d, '%Y-%m-%d')
            except ValueError:
                print(f'Invalid date format: {d}. Use YYYY-MM-DD.')
                return

    expenses = get_expenses(start_date=start_date, end_date=end_date, category=category)
    if not expenses:
        print('No expenses found for the given criteria.')
        return

    summary = calculate_summary(expenses, start_date=start_date, end_date=end_date)
    print('\nSummary by Category:')
    for cat, total in summary.items():
        print(f'  {cat}: {total:.2f}')


def main() -> None:
    init_db()
    while True:
        print_menu()
        choice = input('Select an option: ').strip()
        if choice == '1':
            prompt_add_expense()
        elif choice == '2':
            prompt_view_summary()
        elif choice == '3':
            print('Goodbye!')
            sys.exit(0)
        else:
            print('Invalid option. Please try again.')


if __name__ == '__main__':
    main()
