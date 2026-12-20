import sqlite3
from typing import List, Optional
from src.models import Expense

class ExpenseRepository:
    def __init__(self, db_path: str = "expenses.db") -> None:
        self.db_path = db_path
        self._initialize_db()

    def _initialize_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    category TEXT NOT NULL,
                    amount REAL NOT NULL,
                    description TEXT
                )
                """
            )
            conn.commit()

    def add_expense(self, expense: Expense) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)"
                , (expense.date.isoformat(), expense.category, expense.amount, expense.description)
            )
            conn.commit()
            return cursor.lastrowid

    def get_all_expenses(self) -> List[Expense]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, date, category, amount, description FROM expenses ORDER BY date")
            rows = cursor.fetchall()
            expenses = []
            for row in rows:
                id_, date_str, category, amount, description = row
                expense = Expense(
                    id=id_,
                    date=date.fromisoformat(date_str),
                    category=category,
                    amount=amount,
                    description=description
                )
                expenses.append(expense)
            return expenses
