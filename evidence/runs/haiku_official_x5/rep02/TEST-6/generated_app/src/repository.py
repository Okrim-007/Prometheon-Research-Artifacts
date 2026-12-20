import sqlite3
from decimal import Decimal
from datetime import datetime
from typing import List, Optional, Dict, Any
from src.models import Expense, Category, Summary
from src.database import get_connection

class CategoryRepository:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn
    
    def create(self, category: Category) -> int:
        """Create a new category."""
        cursor = self.conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            'INSERT INTO categories (name, description, created_at) VALUES (?, ?, ?)',
            (category.name, category.description, now)
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_by_id(self, category_id: int) -> Optional[Category]:
        """Get category by ID."""
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, name, description, created_at FROM categories WHERE id = ?', (category_id,))
        row = cursor.fetchone()
        if row:
            return Category(name=row[1], description=row[2], id=row[0], created_at=row[3])
        return None
    
    def get_all(self) -> List[Category]:
        """Get all categories."""
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, name, description, created_at FROM categories ORDER BY name')
        return [Category(name=row[1], description=row[2], id=row[0], created_at=row[3]) for row in cursor.fetchall()]
    
    def delete(self, category_id: int) -> bool:
        """Delete a category."""
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM categories WHERE id = ?', (category_id,))
        self.conn.commit()
        return cursor.rowcount > 0

class ExpenseRepository:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn
    
    def create(self, expense: Expense) -> int:
        """Create a new expense."""
        cursor = self.conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            'INSERT INTO expenses (category_id, amount, description, date, created_at) VALUES (?, ?, ?, ?, ?)',
            (expense.category_id, str(expense.amount), expense.description, expense.date, now)
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_by_id(self, expense_id: int) -> Optional[Expense]:
        """Get expense by ID."""
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, category_id, amount, description, date, created_at FROM expenses WHERE id = ?', (expense_id,))
        row = cursor.fetchone()
        if row:
            return Expense(category_id=row[1], amount=Decimal(row[2]), date=row[4], description=row[3], id=row[0], created_at=row[5])
        return None
    
    def get_all(self, start_date: Optional[str] = None, end_date: Optional[str] = None, category_id: Optional[int] = None) -> List[Expense]:
        """Get expenses with optional filtering."""
        cursor = self.conn.cursor()
        query = 'SELECT id, category_id, amount, description, date, created_at FROM expenses WHERE 1=1'
        params = []
        
        if start_date:
            query += ' AND date >= ?'
            params.append(start_date)
        if end_date:
            query += ' AND date <= ?'
            params.append(end_date)
        if category_id:
            query += ' AND category_id = ?'
            params.append(category_id)
        
        query += ' ORDER BY date DESC'
        cursor.execute(query, params)
        return [Expense(category_id=row[1], amount=Decimal(row[2]), date=row[4], description=row[3], id=row[0], created_at=row[5]) for row in cursor.fetchall()]
    
    def delete(self, expense_id: int) -> bool:
        """Delete an expense."""
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
        self.conn.commit()
        return cursor.rowcount > 0

class SummaryRepository:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn
    
    def get_summary(self, start_date: Optional[str] = None, end_date: Optional[str] = None, category_id: Optional[int] = None) -> Summary:
        """Get expense summary with optional filtering."""
        cursor = self.conn.cursor()
        query = 'SELECT SUM(CAST(amount AS REAL)), COUNT(*) FROM expenses WHERE 1=1'
        params = []
        
        if start_date:
            query += ' AND date >= ?'
            params.append(start_date)
        if end_date:
            query += ' AND date <= ?'
            params.append(end_date)
        if category_id:
            query += ' AND category_id = ?'
            params.append(category_id)
        
        cursor.execute(query, params)
        row = cursor.fetchone()
        total = Decimal(str(row[0])) if row[0] else Decimal('0')
        count = row[1] if row[1] else 0
        
        by_category = {}
        cat_query = 'SELECT category_id, SUM(CAST(amount AS REAL)), COUNT(*) FROM expenses WHERE 1=1'
        cat_params = []
        
        if start_date:
            cat_query += ' AND date >= ?'
            cat_params.append(start_date)
        if end_date:
            cat_query += ' AND date <= ?'
            cat_params.append(end_date)
        if category_id:
            cat_query += ' AND category_id = ?'
            cat_params.append(category_id)
        
        cat_query += ' GROUP BY category_id'
        cursor.execute(cat_query, cat_params)
        for cat_row in cursor.fetchall():
            by_category[cat_row[0]] = {'total': Decimal(str(cat_row[1])), 'count': cat_row[2]}
        
        return Summary(total=total, count=count, by_category=by_category, date_range=(start_date, end_date))
