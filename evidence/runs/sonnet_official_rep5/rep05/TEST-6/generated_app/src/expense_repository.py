import sqlite3
from datetime import datetime
from decimal import Decimal
from database import get_connection


def add_expense(date, amount, category, description=""):
    """Add a new expense to the database.
    
    Args:
        date: Date string in YYYY-MM-DD format
        amount: Decimal amount
        category: Category string
        description: Optional description
        
    Returns:
        int: The ID of the newly created expense
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO expenses (date, amount, category, description) VALUES (?, ?, ?, ?)",
        (date, float(amount), category, description)
    )
    
    expense_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return expense_id


def get_all_expenses():
    """Retrieve all expenses from the database.
    
    Returns:
        list: List of expense tuples (id, date, amount, category, description)
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, date, amount, category, description FROM expenses ORDER BY date DESC, id DESC"
    )
    
    expenses = cursor.fetchall()
    conn.close()
    
    return expenses


def get_expense_summary():
    """Get summary statistics of expenses.
    
    Returns:
        dict: Summary with total, count, and category breakdown
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Get total and count
    cursor.execute("SELECT COUNT(*), COALESCE(SUM(amount), 0) FROM expenses")
    count, total = cursor.fetchone()
    
    # Get category breakdown
    cursor.execute(
        "SELECT category, COUNT(*), SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC"
    )
    categories = cursor.fetchall()
    
    conn.close()
    
    return {
        "total": Decimal(str(total)),
        "count": count,
        "categories": [(cat, cnt, Decimal(str(amt))) for cat, cnt, amt in categories]
    }
