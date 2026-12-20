from dataclasses import dataclass
from datetime import date

@dataclass
class Expense:
    date: date
    category: str
    amount: float
    description: str = ""

    def __post_init__(self):
        if not isinstance(self.date, date):
            raise TypeError("date must be a datetime.date instance")
        if not isinstance(self.category, str) or not self.category:
            raise ValueError("category must be a non-empty string")
        if not isinstance(self.amount, (int, float)) or self.amount < 0:
            raise ValueError("amount must be a non-negative number")
        if not isinstance(self.description, str):
            raise TypeError("description must be a string")
