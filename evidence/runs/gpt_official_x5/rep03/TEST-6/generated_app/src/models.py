from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Expense:
    id: Optional[int]
    date: date
    category: str
    amount: float
    description: Optional[str] = None


def validate_expense_data(date_value: date, category: str, amount: float, description: Optional[str] = None) -> None:
    if not isinstance(date_value, date):
        raise ValueError("date must be a datetime.date instance")
    if not category or not isinstance(category, str):
        raise ValueError("category must be a non-empty string")
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError("amount must be a positive number")
    if description is not None and not isinstance(description, str):
        raise ValueError("description must be a string if provided")
