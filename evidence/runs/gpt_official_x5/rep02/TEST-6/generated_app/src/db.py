import sqlite3
from datetime import datetime

DB_PATH = 'expenses.db'

CREATE_TABLE_SQL = '''
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    category TEXT NOT NULL,
    amount REAL NOT NULL,
    description TEXT
);
'''


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(CREATE_TABLE_SQL)
        conn.commit()


def add_expense(date: datetime, category: str, amount: float, description: str | None) -> int:
    with get_connection() as conn:
        cursor = conn.execute(
            'INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)',
            (date.isoformat(), category, amount, description)
        )
        conn.commit()
        return cursor.lastrowid


def query_expenses(start_date: datetime | None = None, end_date: datetime | None = None) -> list[sqlite3.Row]:
    query = 'SELECT * FROM expenses'
    params = []
    if start_date and end_date:
        query += ' WHERE date BETWEEN ? AND ?'
        params.extend([start_date.isoformat(), end_date.isoformat()])
    elif start_date:
        query += ' WHERE date >= ?'
        params.append(start_date.isoformat())
    elif end_date:
        query += ' WHERE date <= ?'
        params.append(end_date.isoformat())
    query += ' ORDER BY date ASC'

    with get_connection() as conn:
        cursor = conn.execute(query, params)
        return cursor.fetchall()


def get_expense_summaries(start_date: datetime | None = None, end_date: datetime | None = None) -> list[tuple[str, float]]:
    query = 'SELECT category, SUM(amount) as total FROM expenses'
    params = []
    if start_date and end_date:
        query += ' WHERE date BETWEEN ? AND ?'
        params.extend([start_date.isoformat(), end_date.isoformat()])
    elif start_date:
        query += ' WHERE date >= ?'
        params.append(start_date.isoformat())
    elif end_date:
        query += ' WHERE date <= ?'
        params.append(end_date.isoformat())
    query += ' GROUP BY category ORDER BY total DESC'

    with get_connection() as conn:
        cursor = conn.execute(query, params)
        return cursor.fetchall()
