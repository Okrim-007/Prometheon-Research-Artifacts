import sqlite3
from datetime import datetime

DB_PATH = 'expenses.db'


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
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
    finally:
        conn.close()


def add_expense(date: str, category: str, amount: float, description: str | None = None) -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)',
            (date, category, amount, description)
        )
        conn.commit()
    finally:
        conn.close()


def get_expenses(start_date: str | None = None, end_date: str | None = None, category: str | None = None) -> list[dict]:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        query = 'SELECT id, date, category, amount, description FROM expenses WHERE 1=1'
        params = []
        if start_date is not None:
            query += ' AND date >= ?'
            params.append(start_date)
        if end_date is not None:
            query += ' AND date <= ?'
            params.append(end_date)
        if category is not None:
            query += ' AND category = ?'
            params.append(category)
        query += ' ORDER BY date ASC'
        cursor.execute(query, params)
        rows = cursor.fetchall()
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
