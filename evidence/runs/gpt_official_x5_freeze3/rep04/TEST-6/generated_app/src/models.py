from dataclasses import dataclass, field
from datetime import date
from typing import ClassVar

@dataclass
class Expense:
    description: str
    amount: float
    date: date

    def __post_init__(self):
        if not self.description or not self.description.strip():
            raise ValueError("Description must be a non-empty string.")
        if self.amount <= 0:
            raise ValueError("Amount must be positive.")
        if not isinstance(self.date, date):
            raise TypeError("Date must be a datetime.date instance.")
