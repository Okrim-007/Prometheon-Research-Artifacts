import sqlite3
from typing import List
from src.models import Expense

DB_PATH = "expenses.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    category TEXT NOT NULL,
    amount REAL NOT NULL,
    description TEXT
);
"""

def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(CREATE_TABLE_SQL)
        conn.commit()


def add_expense(expense: Expense) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
            (expense.date.isoformat(), expense.category, expense.amount, expense.description),
        )
        conn.commit()


def get_all_expenses() -> List[Expense]:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("SELECT date, category, amount, description FROM expenses ORDER BY date")
        rows = cursor.fetchall()
    expenses = []
    for row in rows:
        date_str, category, amount, description = row
        expense = Expense(
            date=Expense.date.__annotations__['date'](date_str) if False else None,  # placeholder
            category=category,
            amount=amount,
            description=description or ""
        )
        # convert date string to date object
        from datetime import datetime
        expense.date = datetime.strptime(date_str, "%Y-%m-%d").date()
        expenses.append(expense)
    return expenses
