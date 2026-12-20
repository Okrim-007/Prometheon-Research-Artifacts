import sqlite3
from datetime import datetime
from decimal import Decimal
from database import get_connection


def add_expense(date, category, amount, description=''):
    """Add a new expense to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO expenses (date, category, amount, description)
        VALUES (?, ?, ?, ?)
    ''', (date, category, amount, description))
    
    conn.commit()
    expense_id = cursor.lastrowid
    conn.close()
    
    return expense_id


def get_all_expenses():
    """Retrieve all expenses from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, date, category, amount, description, created_at
        FROM expenses
        ORDER BY date DESC, created_at DESC
    ''')
    
    expenses = cursor.fetchall()
    conn.close()
    
    return expenses


def get_expense_summary():
    """Get summary statistics of expenses by category."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT category, COUNT(*) as count, SUM(CAST(amount AS REAL)) as total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
    ''')
    
    summary = cursor.fetchall()
    
    cursor.execute('SELECT SUM(CAST(amount AS REAL)) as grand_total FROM expenses')
    grand_total_row = cursor.fetchone()
    grand_total = grand_total_row['grand_total'] if grand_total_row['grand_total'] else 0
    
    conn.close()
    
    return summary, grand_total
