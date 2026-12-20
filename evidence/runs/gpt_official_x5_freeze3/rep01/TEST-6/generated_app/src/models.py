from dataclasses import dataclass
from datetime import date

@dataclass
class Expense:
    id: int | None
    date: date
    category: str
    amount: float
    description: str | None = None
