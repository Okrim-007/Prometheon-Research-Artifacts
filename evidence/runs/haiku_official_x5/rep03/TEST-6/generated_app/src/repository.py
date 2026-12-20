import sqlite3
from decimal import Decimal
from src.database import get_connection
from src.models import Expense, Category

class CategoryRepository:
    def create(self, name, created_at):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO categories (name, created_at) VALUES (?, ?)', (name, created_at))
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories ORDER BY name')
        rows = cursor.fetchall()
        conn.close()
        return [Category(row[0], row[1], row[2]) for row in rows]
    
    def get_by_id(self, category_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories WHERE id = ?', (category_id,))
        row = cursor.fetchone()
        conn.close()
        return Category(row[0], row[1], row[2]) if row else None
    
    def get_by_name(self, name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories WHERE name = ?', (name,))
        row = cursor.fetchone()
        conn.close()
        return Category(row[0], row[1], row[2]) if row else None

class ExpenseRepository:
    def create(self, category_id, amount, description, date, created_at):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO expenses (category_id, amount, description, date, created_at) VALUES (?, ?, ?, ?, ?)',
            (category_id, str(amount), description, date, created_at)
        )
        conn.commit()
        expense_id = cursor.lastrowid
        conn.close()
        return expense_id
    
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, category_id, amount, description, date, created_at FROM expenses ORDER BY date DESC')
        rows = cursor.fetchall()
        conn.close()
        return [Expense(row[0], row[1], Decimal(row[2]), row[3], row[4], row[5]) for row in rows]
    
    def get_by_category(self, category_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, category_id, amount, description, date, created_at FROM expenses WHERE category_id = ? ORDER BY date DESC',
            (category_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [Expense(row[0], row[1], Decimal(row[2]), row[3], row[4], row[5]) for row in rows]
    
    def get_summary(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT c.name, SUM(CAST(e.amount AS REAL)), COUNT(e.id)
            FROM expenses e
            JOIN categories c ON e.category_id = c.id
            GROUP BY c.id, c.name
            ORDER BY SUM(CAST(e.amount AS REAL)) DESC
        ''')
        rows = cursor.fetchall()
        conn.close()
        from src.models import Summary
        return [Summary(row[0], Decimal(str(row[1])), row[2]) for row in rows]
