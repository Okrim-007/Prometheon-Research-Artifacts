from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Expense:
    date: datetime
    category: str
    amount: float
    description: str | None = None


def validate_expense_data(date: datetime, category: str, amount: float, description: str | None = None) -> None:
    if not isinstance(date, datetime):
        raise ValueError('date must be a datetime instance')
    if not category or not isinstance(category, str):
        raise ValueError('category must be a non-empty string')
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError('amount must be a positive number')
    if description is not None and not isinstance(description, str):
        raise ValueError('description must be a string or None')
