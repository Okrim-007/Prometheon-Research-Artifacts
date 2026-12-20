from src.database import get_connection
from src.models import Expense, Category
from src.validators import validate_date, validate_amount, validate_category_name, validate_description

def add_expense(date: str, category: str, description: str, amount: str) -> bool:
    if not validate_date(date):
        return False
    if not validate_amount(amount):
        return False
    if not validate_category_name(category):
        return False
    if not validate_description(description):
        return False
    
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            'INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)',
            (date, category, description, float(amount))
        )
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def list_expenses() -> list:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, date, category, description, amount FROM expenses ORDER BY date DESC')
    rows = cursor.fetchall()
    conn.close()
    
    expenses = []
    for row in rows:
        expenses.append(Expense(id=row[0], date=row[1], category=row[2], description=row[3], amount=row[4]))
    return expenses

def get_summary() -> dict:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT category, SUM(amount) FROM expenses GROUP BY category')
    rows = cursor.fetchall()
    conn.close()
    
    summary = {}
    total = 0
    for row in rows:
        summary[row[0]] = row[1]
        total += row[1]
    summary['Total'] = total
    return summary

def get_categories() -> list:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, name FROM categories')
    rows = cursor.fetchall()
    conn.close()
    
    categories = []
    for row in rows:
        categories.append(Category(id=row[0], name=row[1]))
    return categories
