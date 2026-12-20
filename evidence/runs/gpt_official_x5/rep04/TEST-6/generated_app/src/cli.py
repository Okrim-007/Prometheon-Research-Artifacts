import sys
from datetime import datetime
import business_logic
import persistence


def print_help() -> None:
    print('Expense Tracker CLI')
    print('Commands:')
    print('  add       - Add a new expense')
    print('  list      - List expenses optionally filtered by date range')
    print('  summary   - Show expense summary optionally filtered by date range')
    print('  help      - Show this help message')
    print('  exit      - Exit the application')


def prompt_date(prompt: str) -> str | None:
    while True:
        date_str = input(prompt).strip()
        if date_str == '':
            return None
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return date_str
        except ValueError:
            print('Invalid date format. Please use YYYY-MM-DD or leave empty.')


def main() -> None:
    persistence.init_db()

    print('Welcome to Expense Tracker CLI! Type "help" for commands.')

    while True:
        command = input('> ').strip().lower()

        if command == 'exit':
            print('Goodbye!')
            break

        elif command == 'help':
            print_help()

        elif command == 'add':
            date_str = input('Date (YYYY-MM-DD): ').strip()
            category = input('Category: ').strip()
            amount_str = input('Amount: ').strip()
            description = input('Description (optional): ').strip()

            try:
                amount = float(amount_str)
            except ValueError:
                print('Invalid amount. Must be a number.')
                continue

            if not business_logic.validate_expense_data(date_str, category, amount):
                print('Invalid expense data. Please check your inputs.')
                continue

            persistence.add_expense(date_str, category, amount, description if description else None)
            print('Expense added successfully.')

        elif command == 'list':
            print('Enter date range to filter expenses (leave empty for no filter).')
            start_date = prompt_date('Start date (YYYY-MM-DD): ')
            end_date = prompt_date('End date (YYYY-MM-DD): ')

            expenses = persistence.get_expenses(start_date, end_date)
            if not expenses:
                print('No expenses found for the given criteria.')
            else:
                print(f'Listing {len(expenses)} expense(s):')
                for e in expenses:
                    desc = f" - {e['description']}" if e['description'] else ''
                    print(f"{e['date']} | {e['category']} | ${e['amount']:.2f}{desc}")

        elif command == 'summary':
            print('Enter date range to filter summary (leave empty for no filter).')
            start_date = prompt_date('Start date (YYYY-MM-DD): ')
            end_date = prompt_date('End date (YYYY-MM-DD): ')

            summary = persistence.get_expense_summary(start_date, end_date)
            if not summary:
                print('No expenses found for the given criteria.')
            else:
                print('Expense Summary:')
                for category, total in summary.items():
                    print(f'{category}: ${total:.2f}')

        else:
            print(f'Unknown command: {command}. Type "help" for available commands.')
