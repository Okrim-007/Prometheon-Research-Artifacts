import sqlite3
from datetime import datetime

DB_PATH = 'expenses.db'

def _get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def _initialize_db():
    conn = _get_connection()
    try:
        conn.execute('''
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

_initialize_db()

def add_expense(date: str, category: str, amount: float, description: str | None = None) -> int:
    """Add an expense record to the database.

    Args:
        date: Date string in ISO format YYYY-MM-DD.
        category: Expense category.
        amount: Expense amount.
        description: Optional description.

    Returns:
        The ID of the inserted expense.
    """
    conn = _get_connection()
    try:
        cursor = conn.execute(
            'INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)',
            (date, category, amount, description)
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()

def get_expenses() -> list[dict]:
    """Retrieve all expenses from the database.

    Returns:
        List of expense dicts with keys: id, date, category, amount, description.
    """
    conn = _get_connection()
    try:
        cursor = conn.execute('SELECT id, date, category, amount, description FROM expenses ORDER BY date ASC, id ASC')
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()

def get_expense_summary() -> dict:
    """Retrieve summary data for expenses.

    Returns:
        Dict with keys 'total_amount' (float) and 'count' (int).
    """
    conn = _get_connection()
    try:
        cursor = conn.execute('SELECT COUNT(*) AS count, SUM(amount) AS total_amount FROM expenses')
        row = cursor.fetchone()
        return {
            'count': row['count'] if row['count'] is not None else 0,
            'total_amount': row['total_amount'] if row['total_amount'] is not None else 0.0
        }
    finally:
        conn.close()
