import sqlite3
from typing import List
from datetime import date
from src.models import Expense

DB_PATH = 'expenses.db'


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                amount REAL NOT NULL,
                date TEXT NOT NULL
            )
        ''')
        conn.commit()


def add_expense(expense: Expense) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            'INSERT INTO expenses (description, amount, date) VALUES (?, ?, ?)',
            (expense.description, expense.amount, expense.date.isoformat())
        )
        conn.commit()


def get_expenses() -> List[Expense]:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT description, amount, date FROM expenses ORDER BY date')
        rows = c.fetchall()
    expenses = []
    for description, amount, date_str in rows:
        expense_date = date.fromisoformat(date_str)
        expenses.append(Expense(description=description, amount=amount, date=expense_date))
    return expenses
