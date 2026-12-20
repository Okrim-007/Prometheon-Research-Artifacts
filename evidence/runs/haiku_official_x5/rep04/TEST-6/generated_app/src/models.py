from datetime import datetime
from decimal import Decimal
from typing import NamedTuple

class Category(NamedTuple):
    id: int
    name: str
    created_at: str

class Expense(NamedTuple):
    id: int
    category_id: int
    amount: Decimal
    description: str
    date: str
    created_at: str

class Summary(NamedTuple):
    category: str
    total: Decimal
    count: int

def validate_expense(amount: str, description: str, date: str) -> tuple[bool, str]:
    try:
        amt = Decimal(amount)
        if amt <= 0:
            return False, "Amount must be positive"
    except:
        return False, "Invalid amount format"
    
    if not description or len(description.strip()) == 0:
        return False, "Description cannot be empty"
    
    try:
        datetime.fromisoformat(date)
    except:
        return False, "Invalid date format (use YYYY-MM-DD)"
    
    return True, ""

def validate_category(name: str) -> tuple[bool, str]:
    if not name or len(name.strip()) == 0:
        return False, "Category name cannot be empty"
    if len(name) > 50:
        return False, "Category name too long"
    return True, ""
