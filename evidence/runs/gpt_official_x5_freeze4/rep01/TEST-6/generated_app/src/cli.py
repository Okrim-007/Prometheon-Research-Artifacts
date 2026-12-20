import sys
from src.data_access import init_db, add_expense, get_all_expenses
from src.business_logic import validate_expense_data, calculate_summary


def main() -> None:
    init_db()

    def print_menu() -> None:
        print('\nExpense Tracker CLI')
        print('1. Add Expense')
        print('2. View All Expenses')
        print('3. View Summary')
        print('4. Exit')

    while True:
        print_menu()
        choice = input('Select an option (1-4): ').strip()

        if choice == '1':
            date = input('Enter date (YYYY-MM-DD): ').strip()
            category = input('Enter category: ').strip()
            amount_str = input('Enter amount: ').strip()
            description = input('Enter description (optional): ').strip()
            description = description if description else None

            try:
                amount = float(amount_str)
            except ValueError:
                print('Invalid amount. Please enter a numeric value.')
                continue

            valid, error_msg = validate_expense_data(date, category, amount, description)
            if not valid:
                print(f'Error: {error_msg}')
                continue

            add_expense(date, category, amount, description)
            print('Expense added successfully.')

        elif choice == '2':
            expenses = get_all_expenses()
            if not expenses:
                print('No expenses recorded.')
            else:
                print('\nAll Expenses:')
                print(f'{'ID':<4} {'Date':<12} {'Category':<15} {'Amount':<10} Description')
                print('-' * 60)
                for e in expenses:
                    desc = e['description'] if e['description'] else ''
                    print(f"{e['id']:<4} {e['date']:<12} {e['category']:<15} {e['amount']:<10.2f} {desc}")

        elif choice == '3':
            expenses = get_all_expenses()
            if not expenses:
                print('No expenses recorded.')
            else:
                summary = calculate_summary(expenses)
                print('\nExpense Summary by Category:')
                print(f'{'Category':<20} {'Total Amount':>15}')
                print('-' * 37)
                for category, total in sorted(summary.items()):
                    print(f'{category:<20} {total:>15.2f}')

        elif choice == '4':
            print('Exiting. Goodbye!')
            sys.exit(0)

        else:
            print('Invalid option. Please select a number between 1 and 4.')
