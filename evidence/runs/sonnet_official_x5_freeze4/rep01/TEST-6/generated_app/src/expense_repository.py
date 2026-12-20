import sqlite3
from datetime import datetime
from decimal import Decimal
from database import get_connection

def add_expense(date, category, amount, description):
    """Add a new expense to the database.
    
    Args:
        date: ISO 8601 date string
        category: Expense category
        amount: Amount as string (Decimal compatible)
        description: Optional description
    
    Returns:
        int: ID of the inserted expense
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
        (date, category, amount, description)
    )
    expense_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return expense_id

def get_all_expenses():
    """Retrieve all expenses from the database.
    
    Returns:
        list: List of expense tuples (id, date, category, amount, description)
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, date, category, amount, description FROM expenses ORDER BY date DESC")
    expenses = cursor.fetchall()
    conn.close()
    return expenses

def get_expense_summary():
    """Get summary statistics of expenses.
    
    Returns:
        dict: Summary containing total, count, and category breakdown
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Total and count
    cursor.execute("SELECT COUNT(*), SUM(CAST(amount AS REAL)) FROM expenses")
    count, total = cursor.fetchone()
    
    # Category breakdown
    cursor.execute("""
        SELECT category, SUM(CAST(amount AS REAL)), COUNT(*)
        FROM expenses
        GROUP BY category
        ORDER BY SUM(CAST(amount AS REAL)) DESC
    """)
    categories = cursor.fetchall()
    
    conn.close()
    
    return {
        'total': Decimal(str(total)) if total else Decimal('0'),
        'count': count or 0,
        'categories': [(cat, Decimal(str(amt)), cnt) for cat, amt, cnt in categories]
    }
