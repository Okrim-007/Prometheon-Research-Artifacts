from dataclasses import dataclass
from datetime import datetime

@dataclass
class Category:
    id: int
    name: str

@dataclass
class Expense:
    id: int
    date: str
    category: str
    description: str
    amount: float
