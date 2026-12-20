from typing import Dict
from src.models import Expense
from src.persistence import add_expense, get_all_expenses


def add_expense_record(expense: Expense) -> None:
    add_expense(expense)


def get_expense_summary() -> Dict[str, float]:
    expenses = get_all_expenses()
    summary: Dict[str, float] = {}
    for exp in expenses:
        summary[exp.category] = summary.get(exp.category, 0.0) + exp.amount
    return summary
