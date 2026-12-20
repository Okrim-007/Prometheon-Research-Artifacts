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


def get_expenses(start_date: str | None = None, end_date: str | None = None) -> list[dict]:
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        query = 'SELECT id, date, category, amount, description FROM expenses'
        params = []
        if start_date and end_date:
            query += ' WHERE date BETWEEN ? AND ?'
            params.extend([start_date, end_date])
        elif start_date:
            query += ' WHERE date >= ?'
            params.append(start_date)
        elif end_date:
            query += ' WHERE date <= ?'
            params.append(end_date)
        query += ' ORDER BY date ASC'
        c.execute(query, params)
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


def get_expense_summary(start_date: str | None = None, end_date: str | None = None) -> dict[str, float]:
    conn = sqlite3.connect(DB_PATH)
    try:
        c = conn.cursor()
        query = 'SELECT category, SUM(amount) FROM expenses'
        params = []
        if start_date and end_date:
            query += ' WHERE date BETWEEN ? AND ?'
            params.extend([start_date, end_date])
        elif start_date:
            query += ' WHERE date >= ?'
            params.append(start_date)
        elif end_date:
            query += ' WHERE date <= ?'
            params.append(end_date)
        query += ' GROUP BY category'
        c.execute(query, params)
        rows = c.fetchall()
        summary = {category: total for category, total in rows}
        return summary
    finally:
        conn.close()
