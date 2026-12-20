from typing import Dict
from collections import defaultdict
from src.models import Expense
from src.persistence import add_expense, get_expenses


def add_expense_record(description: str, amount: float, date) -> None:
    expense = Expense(description=description, amount=amount, date=date)
    add_expense(expense)


def get_expense_summary() -> Dict[str, float]:
    expenses = get_expenses()
    summary = defaultdict(float)
    for expense in expenses:
        summary[expense.description] += expense.amount
    return dict(summary)
