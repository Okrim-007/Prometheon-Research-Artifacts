from datetime import datetime
from decimal import Decimal
from dataclasses import dataclass

@dataclass
class Category:
    id: int
    name: str
    created_at: str

@dataclass
class Expense:
    id: int
    category_id: int
    amount: Decimal
    description: str
    date: str
    created_at: str

@dataclass
class Summary:
    category: str
    total: Decimal
    count: int

def validate_expense(amount, description, date):
    try:
        amt = Decimal(str(amount))
        if amt <= 0:
            return False, 'Amount must be positive'
        if len(description) == 0:
            return False, 'Description cannot be empty'
        datetime.fromisoformat(date)
        return True, ''
    except Exception as e:
        return False, str(e)

def validate_category(name):
    if len(name.strip()) == 0:
        return False, 'Category name cannot be empty'
    return True, ''
