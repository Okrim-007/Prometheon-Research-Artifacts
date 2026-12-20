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
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT
            )
        ''')
        conn.commit()


def add_expense(expense: Expense) -> int:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            'INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)',
            (expense.date.isoformat(), expense.category, expense.amount, expense.description)
        )
        conn.commit()
        return c.lastrowid


def query_expenses() -> List[Expense]:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT id, date, category, amount, description FROM expenses ORDER BY date')
        rows = c.fetchall()
        expenses = []
        for row in rows:
            id_, date_str, category, amount, description = row
            expenses.append(
                Expense(
                    id=id_,
                    date=date.fromisoformat(date_str),
                    category=category,
                    amount=amount,
                    description=description
                )
            )
        return expenses
