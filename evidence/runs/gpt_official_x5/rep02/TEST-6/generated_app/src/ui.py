from datetime import datetime
from services import add_expense_service, get_summary_service
import db


def parse_date(date_str: str) -> datetime:
    try:
        return datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        raise ValueError('Date must be in YYYY-MM-DD format')


def input_expense() -> None:
    print('Add a new expense')
    while True:
        try:
            date_str = input('Date (YYYY-MM-DD): ').strip()
            date = parse_date(date_str)
            category = input('Category: ').strip()
            amount_str = input('Amount: ').strip()
            amount = float(amount_str)
            description = input('Description (optional): ').strip() or None
            add_expense_service(date, category, amount, description)
            print('Expense added successfully.')
            break
        except Exception as e:
            print(f'Error: {e}')
            print('Please try again.')


def view_summaries() -> None:
    print('View expense summaries')
    start_date = None
    end_date = None
    try:
        start_str = input('Start date (YYYY-MM-DD) or leave blank: ').strip()
        if start_str:
            start_date = parse_date(start_str)
        end_str = input('End date (YYYY-MM-DD) or leave blank: ').strip()
        if end_str:
            end_date = parse_date(end_str)
    except Exception as e:
        print(f'Invalid date input: {e}')
        return

    summaries = get_summary_service(start_date, end_date)
    if not summaries:
        print('No expenses found for the given period.')
        return

    print(f'Expense summaries from {start_date.date() if start_date else "start"} to {end_date.date() if end_date else "end"}:')
    for category, total in summaries:
        print(f'  {category}: {total:.2f}')


def main() -> None:
    db.init_db()
    print('Expense Tracker CLI')
    while True:
        print('\nOptions:')
        print('1. Add Expense')
        print('2. View Summaries')
        print('3. Exit')
        choice = input('Select an option (1-3): ').strip()
        if choice == '1':
            input_expense()
        elif choice == '2':
            view_summaries()
        elif choice == '3':
            print('Goodbye!')
            break
        else:
            print('Invalid option. Please enter 1, 2, or 3.')
