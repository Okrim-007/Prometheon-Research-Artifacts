from datetime import datetime
from decimal import Decimal
from typing import List, Optional
from src.models import Expense, Category, Summary, validate_expense, validate_category
from src.repository import ExpenseRepository, CategoryRepository, SummaryRepository
from src.database import get_connection

class CategoryService:
    def __init__(self):
        self.conn = get_connection()
        self.repo = CategoryRepository(self.conn)
    
    def create_category(self, name: str, description: Optional[str] = None) -> int:
        """Create a new category."""
        category = Category(name=name, description=description)
        validate_category(category)
        return self.repo.create(category)
    
    def get_category(self, category_id: int) -> Optional[Category]:
        """Get category by ID."""
        return self.repo.get_by_id(category_id)
    
    def list_categories(self) -> List[Category]:
        """List all categories."""
        return self.repo.get_all()
    
    def delete_category(self, category_id: int) -> bool:
        """Delete a category."""
        return self.repo.delete(category_id)

class ExpenseService:
    def __init__(self):
        self.conn = get_connection()
        self.expense_repo = ExpenseRepository(self.conn)
        self.category_repo = CategoryRepository(self.conn)
    
    def record_expense(self, category_id: int, amount: Decimal, date: str, description: Optional[str] = None) -> int:
        """Record a new expense."""
        expense = Expense(category_id=category_id, amount=amount, date=date, description=description)
        validate_expense(expense)
        if not self.category_repo.get_by_id(category_id):
            raise ValueError(f"Category {category_id} does not exist")
        return self.expense_repo.create(expense)
    
    def get_expense(self, expense_id: int) -> Optional[Expense]:
        """Get expense by ID."""
        return self.expense_repo.get_by_id(expense_id)
    
    def list_expenses(self, start_date: Optional[str] = None, end_date: Optional[str] = None, category_id: Optional[int] = None) -> List[Expense]:
        """List expenses with optional filtering."""
        return self.expense_repo.get_all(start_date=start_date, end_date=end_date, category_id=category_id)
    
    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense."""
        return self.expense_repo.delete(expense_id)

class SummaryService:
    def __init__(self):
        self.conn = get_connection()
        self.repo = SummaryRepository(self.conn)
        self.category_repo = CategoryRepository(self.conn)
    
    def get_summary(self, start_date: Optional[str] = None, end_date: Optional[str] = None, category_id: Optional[int] = None) -> Summary:
        """Get expense summary."""
        return self.repo.get_summary(start_date=start_date, end_date=end_date, category_id=category_id)
