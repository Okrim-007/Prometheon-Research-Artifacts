import sqlite3
from sqlite3 import Connection
from typing import List
from datetime import date
from src.models import Expense

DB_PATH = "expenses.db"


def init_db(db_path: str = DB_PATH) -> None:
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT
            )
        """)
        conn.commit()


def add_expense(expense: Expense, db_path: str = DB_PATH) -> None:
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        c.execute(
            "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)"
            , (expense.date.isoformat(), expense.category, expense.amount, expense.description)
        )
        conn.commit()


def get_expenses(db_path: str = DB_PATH) -> List[Expense]:
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        c.execute("SELECT date, category, amount, description FROM expenses ORDER BY date")
        rows = c.fetchall()
    expenses = []
    for row in rows:
        d, cat, amt, desc = row
        expenses.append(Expense(date=date.fromisoformat(d), category=cat, amount=amt, description=desc or ""))
    return expenses
