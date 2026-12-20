import sqlite3
from datetime import datetime
from decimal import Decimal
from src.database import get_connection
from src.models import Expense, Category, Summary

class CategoryRepository:
    @staticmethod
    def create(name: str) -> Category:
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute('INSERT INTO categories (name, created_at) VALUES (?, ?)', (name, now))
        conn.commit()
        cat_id = cursor.lastrowid
        conn.close()
        return Category(cat_id, name, now)
    
    @staticmethod
    def get_all() -> list[Category]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories ORDER BY name')
        rows = cursor.fetchall()
        conn.close()
        return [Category(row[0], row[1], row[2]) for row in rows]
    
    @staticmethod
    def get_by_id(cat_id: int) -> Category | None:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories WHERE id = ?', (cat_id,))
        row = cursor.fetchone()
        conn.close()
        return Category(row[0], row[1], row[2]) if row else None
    
    @staticmethod
    def get_by_name(name: str) -> Category | None:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM categories WHERE name = ?', (name,))
        row = cursor.fetchone()
        conn.close()
        return Category(row[0], row[1], row[2]) if row else None

class ExpenseRepository:
    @staticmethod
    def create(category_id: int, amount: Decimal, description: str, date: str) -> Expense:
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
    
    @staticmethod
    def get_all() -> list[Expense]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, category_id, amount, description, date, created_at FROM expenses ORDER BY date DESC')
        rows = cursor.fetchall()
        conn.close()
        return [Expense(row[0], row[1], Decimal(row[2]), row[3], row[4], row[5]) for row in rows]
    
    @staticmethod
    def get_by_category(category_id: int) -> list[Expense]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, category_id, amount, description, date, created_at FROM expenses WHERE category_id = ? ORDER BY date DESC',
            (category_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [Expense(row[0], row[1], Decimal(row[2]), row[3], row[4], row[5]) for row in rows]
    
    @staticmethod
    def get_summary() -> list[Summary]:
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
        return [Summary(row[0], Decimal(str(row[1])), row[2]) for row in rows]
