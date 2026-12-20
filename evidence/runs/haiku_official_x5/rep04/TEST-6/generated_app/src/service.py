from datetime import datetime
from decimal import Decimal
from src.repository import ExpenseRepository, CategoryRepository
from src.models import Expense, Category, Summary

class ExpenseService:
    @staticmethod
    def record_expense(category_id: int, amount: Decimal, description: str, date: str) -> Expense:
        return ExpenseRepository.create(category_id, amount, description, date)
    
    @staticmethod
    def list_expenses() -> list[Expense]:
        return ExpenseRepository.get_all()
    
    @staticmethod
    def list_expenses_by_category(category_id: int) -> list[Expense]:
        return ExpenseRepository.get_by_category(category_id)

class CategoryService:
    @staticmethod
    def create_category(name: str) -> Category:
        return CategoryRepository.create(name)
    
    @staticmethod
    def list_categories() -> list[Category]:
        return CategoryRepository.get_all()
    
    @staticmethod
    def get_category(cat_id: int) -> Category | None:
        return CategoryRepository.get_by_id(cat_id)
    
    @staticmethod
    def get_category_by_name(name: str) -> Category | None:
        return CategoryRepository.get_by_name(name)

class SummaryService:
    @staticmethod
    def get_summary() -> list[Summary]:
        return ExpenseRepository.get_summary()
