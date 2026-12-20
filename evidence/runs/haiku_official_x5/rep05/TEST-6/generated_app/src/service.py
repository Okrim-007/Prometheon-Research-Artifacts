from datetime import datetime
from decimal import Decimal
from src.repository import ExpenseRepository, CategoryRepository
from src.models import Expense, Category, Summary

class ExpenseService:
    def __init__(self):
        self.expense_repo = ExpenseRepository()
        self.category_repo = CategoryRepository()
    
    def record_expense(self, category_name: str, amount: Decimal, description: str, date: str) -> Expense:
        cat = self.category_repo.get_by_name(category_name)
        if not cat:
            cat = self.category_repo.create(category_name)
        return self.expense_repo.create(cat.id, amount, description, date)
    
    def list_expenses(self, category_name: str | None = None) -> list[tuple[Expense, str]]:
        if category_name:
            cat = self.category_repo.get_by_name(category_name)
            if not cat:
                return []
            expenses = self.expense_repo.get_by_category(cat.id)
        else:
            expenses = self.expense_repo.get_all()
        
        result = []
        for exp in expenses:
            cat = self.category_repo.get_by_id(exp.category_id)
            result.append((exp, cat.name if cat else "Unknown"))
        return result

class SummaryService:
    def __init__(self):
        self.expense_repo = ExpenseRepository()
    
    def get_summary(self) -> list[Summary]:
        return self.expense_repo.get_summary_by_category()
    
    def get_total(self) -> Decimal:
        summaries = self.get_summary()
        return sum(s.total for s in summaries)
