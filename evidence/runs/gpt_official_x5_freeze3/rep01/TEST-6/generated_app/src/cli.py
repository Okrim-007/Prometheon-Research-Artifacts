import sys
from datetime import datetime
from src.models import Expense
from src.validation import validate_expense_data
from src.database import init_db, add_expense, query_expenses
from src.summary import generate_summary


def main() -> None:
    init_db()
    print('Expense Tracker CLI')
    while True:
        print('\nOptions:')
        print('1. Add expense')
        print('2. View summary')
        print('3. List all expenses')
        print('4. Exit')
        choice = input('Select an option (1-4): ').strip()

        if choice == '1':
            try:
                date_str = input('Enter date (YYYY-MM-DD): ').strip()
                date_value = datetime.strptime(date_str, '%Y-%m-%d').date()
                category = input('Enter category: ').strip()
                amount_str = input('Enter amount: ').strip()
                amount = float(amount_str)
                description = input('Enter description (optional): ').strip() or None

                validate_expense_data(date_value, category, amount)

                expense = Expense(id=None, date=date_value, category=category, amount=amount, description=description)
                expense_id = add_expense(expense)
                print(f'Expense added with ID {expense_id}')
            except Exception as e:
                print(f'Error adding expense: {e}')

        elif choice == '2':
            expenses = query_expenses()
            summary = generate_summary(expenses)
            if not summary:
                print('No expenses recorded.')
            else:
                print('\nExpense Summary by Category:')
                for category, total in summary.items():
                    print(f'{category}: {total:.2f}')

        elif choice == '3':
            expenses = query_expenses()
            if not expenses:
                print('No expenses recorded.')
            else:
                print('\nAll Expenses:')
                for e in expenses:
                    desc = f' - {e.description}' if e.description else ''
                    print(f'ID {e.id}: {e.date} | {e.category} | {e.amount:.2f}{desc}')

        elif choice == '4':
            print('Exiting.')
            break

        else:
            print('Invalid option. Please select 1, 2, 3, or 4.')


if __name__ == '__main__':
    main()
