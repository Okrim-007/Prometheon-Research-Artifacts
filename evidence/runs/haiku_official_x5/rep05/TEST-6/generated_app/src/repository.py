import sqlite3
from datetime import datetime
from decimal import Decimal
from src.database import get_connection
from src.models import Expense, Category, Summary

class CategoryRepository:
    def create(self, name: str) -> Category:
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute('INSERT INTO categories (name, created_at) VALUES (?, ?)', (name, now))
        conn.commit()
        cat_id = cursor.lastrowid
        conn.close()
        return Category(cat_id, name, now)
    
    def get_all(self) -> list[Category]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories ORDER BY name')
        rows = cursor.fetchall()
        conn.close()
        return [Category(row[0], row[1], row[2]) for row in rows]
    
    def get_by_id(self, cat_id: int) -> Category | None:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories WHERE id = ?', (cat_id,))
        row = cursor.fetchone()
        conn.close()
        return Category(row[0], row[1], row[2]) if row else None
    
    def get_by_name(self, name: str) -> Category | None:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories WHERE name = ?', (name,))
        row = cursor.fetchone()
        conn.close()
        return Category(row[0], row[1], row[2]) if row else None

class ExpenseRepository:
    def create(self, category_id: int, amount: Decimal, description: str, date: str) -> Expense:
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            'INSERT INTO expenses (category_id, amount, description, date, created_at) VALUES (?, ?, ?, ?, ?)',
            (category_id, str(amount), description, date, now)
        )
        conn.commit()
        exp_id = cursor.lastrowid
        conn.close()
        return Expense(exp_id, category_id, amount, description, date, now)
    
    def get_all(self) -> list[Expense]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, category_id, amount, description, date, created_at FROM expenses ORDER BY date DESC')
        rows = cursor.fetchall()
        conn.close()
        return [Expense(row[0], row[1], Decimal(row[2]), row[3], row[4], row[5]) for row in rows]
    
    def get_by_category(self, category_id: int) -> list[Expense]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, category_id, amount, description, date, created_at FROM expenses WHERE category_id = ? ORDER BY date DESC',
            (category_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [Expense(row[0], row[1], Decimal(row[2]), row[3], row[4], row[5]) for row in rows]
    
    def get_summary_by_category(self) -> list[Summary]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT c.name, SUM(e.amount), COUNT(e.id)
            FROM expenses e
            JOIN categories c ON e.category_id = c.id
            GROUP BY c.id, c.name
            ORDER BY SUM(e.amount) DESC
        ''')
        rows = cursor.fetchall()
        conn.close()
        return [Summary(row[0], Decimal(row[1]), row[2]) for row in rows]
