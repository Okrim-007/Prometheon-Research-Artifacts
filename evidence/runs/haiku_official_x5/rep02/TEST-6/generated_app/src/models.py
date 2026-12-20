from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Optional

@dataclass
class Category:
    name: str
    description: Optional[str] = None
    id: Optional[int] = None
    created_at: Optional[str] = None

@dataclass
class Expense:
    category_id: int
    amount: Decimal
    date: str
    description: Optional[str] = None
    id: Optional[int] = None
    created_at: Optional[str] = None

@dataclass
class Summary:
    total: Decimal
    count: int
    by_category: dict
    date_range: tuple

def validate_category(category: Category) -> bool:
    """Validate category data."""
    if not category.name or len(category.name.strip()) == 0:
        raise ValueError("Category name cannot be empty")
    if len(category.name) > 100:
        raise ValueError("Category name too long")
    return True

def validate_expense(expense: Expense) -> bool:
    """Validate expense data."""
    if expense.amount <= 0:
        raise ValueError("Amount must be positive")
    if expense.category_id <= 0:
        raise ValueError("Invalid category ID")
    try:
        datetime.fromisoformat(expense.date)
    except ValueError:
        raise ValueError("Date must be in ISO 8601 format (YYYY-MM-DD)")
    return True
