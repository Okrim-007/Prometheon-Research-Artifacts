from typing import List
from collections import defaultdict
from src.models import Expense

def generate_summary(expenses: List[Expense]) -> dict[str, float]:
    summary = defaultdict(float)
    for expense in expenses:
        summary[expense.category] += expense.amount
    return dict(summary)
