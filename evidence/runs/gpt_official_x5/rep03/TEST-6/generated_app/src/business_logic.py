from typing import Dict
from collections import defaultdict
from src.models import Expense, validate_expense_data
from src.data_access import ExpenseRepository

repo = ExpenseRepository()

def add_expense(date_value, category, amount, description=None) -> int:
    validate_expense_data(date_value, category, amount, description)
    expense = Expense(id=None, date=date_value, category=category, amount=amount, description=description)
    return repo.add_expense(expense)


def get_expense_summary() -> Dict[str, float]:
    expenses = repo.get_all_expenses()
    summary = defaultdict(float)
    for expense in expenses:
        summary[expense.category] += expense.amount
    return dict(summary)
