import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = Path.home() / '.expense_tracker' / 'expenses.db'

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def add_expense(category, amount, description='', date=None):
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)',
        (date, category, amount, description)
    )
    conn.commit()
    conn.close()
    print(f'Added expense: {category} - ${amount:.2f} on {date}')

def get_all_expenses():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, date, category, amount, description FROM expenses ORDER BY date DESC')
    expenses = cursor.fetchall()
    conn.close()
    return expenses

def summary_by_category():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT category, SUM(amount) as total FROM expenses GROUP BY category ORDER BY total DESC')
    results = cursor.fetchall()
    conn.close()
    return results

def summary_by_month():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        'SELECT strftime("%Y-%m", date) as month, SUM(amount) as total FROM expenses GROUP BY month ORDER BY month DESC'
    )
    results = cursor.fetchall()
    conn.close()
    return results

def delete_expense(expense_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    conn.commit()
    conn.close()
    print(f'Deleted expense with id {expense_id}')

def display_menu():
    print('\n=== Expense Tracker ===')
    print('1. Add expense')
    print('2. View all expenses')
    print('3. Summary by category')
    print('4. Summary by month')
    print('5. Delete expense')
    print('6. Exit')
    return input('Choose an option (1-6): ').strip()

def main():
    init_db()
    
    while True:
        choice = display_menu()
        
        if choice == '1':
            category = input('Category: ').strip()
            try:
                amount = float(input('Amount: ').strip())
            except ValueError:
                print('Invalid amount')
                continue
            description = input('Description (optional): ').strip()
            date = input('Date (YYYY-MM-DD, optional): ').strip()
            add_expense(category, amount, description, date if date else None)
        
        elif choice == '2':
            expenses = get_all_expenses()
            if not expenses:
                print('No expenses found')
            else:
                print('\n=== All Expenses ===')
                for exp_id, date, category, amount, description in expenses:
                    desc_str = f' - {description}' if description else ''
                    print(f'{exp_id}. {date} | {category} | ${amount:.2f}{desc_str}')
        
        elif choice == '3':
            summaries = summary_by_category()
            if not summaries:
                print('No expenses found')
            else:
                print('\n=== Summary by Category ===')
                total = 0
                for category, amount in summaries:
                    print(f'{category}: ${amount:.2f}')
                    total += amount
                print(f'Total: ${total:.2f}')
        
        elif choice == '4':
            summaries = summary_by_month()
            if not summaries:
                print('No expenses found')
            else:
                print('\n=== Summary by Month ===')
                total = 0
                for month, amount in summaries:
                    print(f'{month}: ${amount:.2f}')
                    total += amount
                print(f'Total: ${total:.2f}')
        
        elif choice == '5':
            try:
                expense_id = int(input('Expense ID to delete: ').strip())
                delete_expense(expense_id)
            except ValueError:
                print('Invalid ID')
        
        elif choice == '6':
            print('Goodbye!')
            break
        
        else:
            print('Invalid option')

if __name__ == '__main__':
    main()
