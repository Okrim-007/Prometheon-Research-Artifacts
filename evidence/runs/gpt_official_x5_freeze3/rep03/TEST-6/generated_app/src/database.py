import sqlite3
from typing import List
from datetime import date
from src.models import Expense

DB_PATH = "expenses.db"


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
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


def add_expense(expense: Expense) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)"
            , (expense.date.isoformat(), expense.category, expense.amount, expense.description)
        )
        conn.commit()


def query_expenses(start_date: date = None, end_date: date = None) -> List[Expense]:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        query = "SELECT date, category, amount, description FROM expenses"
        params = []
        if start_date and end_date:
            query += " WHERE date BETWEEN ? AND ?"
            params.extend([start_date.isoformat(), end_date.isoformat()])
        elif start_date:
            query += " WHERE date >= ?"
            params.append(start_date.isoformat())
        elif end_date:
            query += " WHERE date <= ?"
            params.append(end_date.isoformat())
        query += " ORDER BY date ASC"
        c.execute(query, params)
        rows = c.fetchall()
        expenses = []
        for row in rows:
            d, cat, amt, desc = row
            expenses.append(Expense(date=date.fromisoformat(d), category=cat, amount=amt, description=desc))
        return expenses
