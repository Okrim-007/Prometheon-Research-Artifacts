from src.database import get_connection
from datetime import datetime

def add_expense(date, amount, category, description):
    """Add a new expense to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (date, amount, category, description) VALUES (?, ?, ?, ?)",
        (date, amount, category, description)
    )
    conn.commit()
    expense_id = cursor.lastrowid
    conn.close()
    return expense_id

def get_all_expenses():
    """Retrieve all expenses from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, date, amount, category, description FROM expenses ORDER BY date DESC")
    expenses = cursor.fetchall()
    conn.close()
    return expenses

def get_expense_summary():
    """Get summary statistics grouped by category."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT category, COUNT(*) as count, SUM(amount) as total, AVG(amount) as average
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
    """)
    summary = cursor.fetchall()
    cursor.execute("SELECT COUNT(*) as total_count, SUM(amount) as grand_total FROM expenses")
    grand_total = cursor.fetchone()
    conn.close()
    return summary, grand_total
