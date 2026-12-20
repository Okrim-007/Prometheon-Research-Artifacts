from src.models import Expense, Category

def show_main_menu():
    print('\n=== Expense Tracker ===')
    print('1. Add Expense')
    print('2. List Expenses')
    print('3. View Summary')
    print('4. Exit')
    print('=====================')

def get_date_input() -> str:
    while True:
        date = input('Enter date (YYYY-MM-DD): ').strip()
        if date:
            return date
        print('Date cannot be empty.')

def get_category_input(categories: list) -> str:
    print('\nAvailable categories:')
    for cat in categories:
        print(f'  - {cat.name}')
    while True:
        category = input('Enter category: ').strip()
        if category:
            return category
        print('Category cannot be empty.')

def get_description_input() -> str:
    while True:
        desc = input('Enter description: ').strip()
        if desc:
            return desc
        print('Description cannot be empty.')

def get_amount_input() -> str:
    while True:
        amount = input('Enter amount: ').strip()
        if amount:
            return amount
        print('Amount cannot be empty.')

def display_expenses(expenses: list):
    if not expenses:
        print('\nNo expenses found.')
        return
    print('\n=== Expenses ===')
    print(f'{"Date":<12} {"Category":<15} {"Description":<25} {"Amount":>10}')
    print('-' * 65)
    for exp in expenses:
        print(f'{exp.date:<12} {exp.category:<15} {exp.description:<25} ${exp.amount:>9.2f}')

def display_summary(summary: dict):
    if not summary or len(summary) == 1:
        print('\nNo expenses to summarize.')
        return
    print('\n=== Summary by Category ===')
    for category, amount in sorted(summary.items()):
        if category != 'Total':
            print(f'{category:<20} ${amount:>10.2f}')
    print('-' * 35)
    print(f'{"Total":<20} ${summary.get("Total", 0):>10.2f}')

def show_message(message: str):
    print(f'\n{message}')
