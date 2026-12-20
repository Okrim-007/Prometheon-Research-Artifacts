from datetime import datetime
from decimal import Decimal
from src.repository import ExpenseRepository, CategoryRepository
from src.models import validate_expense, validate_category

class ExpenseService:
    def __init__(self):
        self.expense_repo = ExpenseRepository()
        self.category_repo = CategoryRepository()
    
    def record_expense(self, category_name, amount, description, date):
        valid, msg = validate_category(category_name)
        if not valid:
            return False, msg
        
        valid, msg = validate_expense(amount, description, date)
        if not valid:
            return False, msg
        
        category = self.category_repo.get_by_name(category_name)
        if not category:
            category_id = self.category_repo.create(category_name, datetime.now().isoformat())
            if not category_id:
                return False, 'Failed to create category'
        else:
            category_id = category.id
        
        expense_id = self.expense_repo.create(
            category_id,
            Decimal(str(amount)),
            description,
            date,
            datetime.now().isoformat()
        )
        return True, f'Expense recorded with ID {expense_id}'
    
    def list_expenses(self):
        return self.expense_repo.get_all()
    
    def list_categories(self):
        return self.category_repo.get_all()

class SummaryService:
    def __init__(self):
        self.expense_repo = ExpenseRepository()
    
    def get_summary(self):
        return self.expense_repo.get_summary()
