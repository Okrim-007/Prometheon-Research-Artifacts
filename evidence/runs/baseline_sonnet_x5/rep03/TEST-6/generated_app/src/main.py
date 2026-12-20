import sqlite3
import os
from datetime import datetime
from pathlib import Path

DB_PATH = Path.home() / 'expense_tracker.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_expense(category, amount, description=''):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    cursor.execute(
        'INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)',
        (date, category, amount, description)
    )
    conn.commit()
    conn.close()
    print(f"Added expense: ${amount:.2f} in {category}")

def view_expenses():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, date, category, amount, description FROM expenses ORDER BY date DESC LIMIT 20')
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("No expenses recorded yet.")
        return
    
    print("\nRecent Expenses:")
    print("-" * 80)
    for row in rows:
        print(f"ID: {row[0]} | Date: {row[1]} | Category: {row[2]} | Amount: ${row[3]:.2f}")
        if row[4]:
            print(f"  Description: {row[4]}")
    print("-" * 80)

def show_summary():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('SELECT SUM(amount) FROM expenses')
    total = cursor.fetchone()[0] or 0
    
    cursor.execute('SELECT category, SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC')
    by_category = cursor.fetchall()
    
    cursor.execute('SELECT COUNT(*) FROM expenses')
    count = cursor.fetchone()[0]
    
    conn.close()
    
    print("\n=== Expense Summary ===")
    print(f"Total Expenses: ${total:.2f}")
    print(f"Number of Transactions: {count}")
    
    if by_category:
        print("\nBy Category:")
        for cat, amt in by_category:
            percentage = (amt / total * 100) if total > 0 else 0
            print(f"  {cat}: ${amt:.2f} ({percentage:.1f}%)")
    print("=" * 30)

def delete_expense(expense_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    conn.commit()
    affected = cursor.rowcount
    conn.close()
    if affected > 0:
        print(f"Deleted expense ID {expense_id}")
    else:
        print(f"No expense found with ID {expense_id}")

def main():
    init_db()
    
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Recent Expenses")
        print("3. Show Summary")
        print("4. Delete Expense")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == '1':
            category = input("Category (e.g., Food, Transport, Entertainment): ").strip()
            try:
                amount = float(input("Amount: $").strip())
                description = input("Description (optional): ").strip()
                add_expense(category, amount, description)
            except ValueError:
                print("Invalid amount. Please enter a number.")
        
        elif choice == '2':
            view_expenses()
        
        elif choice == '3':
            show_summary()
        
        elif choice == '4':
            try:
                expense_id = int(input("Enter expense ID to delete: ").strip())
                delete_expense(expense_id)
            except ValueError:
                print("Invalid ID. Please enter a number.")
        
        elif choice == '5':
            print("Goodbye!")
            break
        
        else:
            print("Invalid option. Please select 1-5.")

if __name__ == '__main__':
    main()
