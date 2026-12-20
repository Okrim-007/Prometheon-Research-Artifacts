import sqlite3
from datetime import datetime

DB_PATH = 'expenses.db'


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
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
    finally:
        conn.close()


def add_expense(date: str, category: str, amount: float, description: str | None = None) -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        c.execute(
            'INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)',
            (date, category, amount, description)
        )
        conn.commit()
    finally:
        conn.close()


def get_expenses() -> list[dict]:
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        c.execute('SELECT id, date, category, amount, description FROM expenses ORDER BY date ASC')
        rows = c.fetchall()
        expenses = []
        for row in rows:
            expenses.append({
                'id': row[0],
                'date': row[1],
                'category': row[2],
                'amount': row[3],
                'description': row[4]
            })
        return expenses
    finally:
        conn.close()
