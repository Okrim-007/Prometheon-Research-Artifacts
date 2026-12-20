from datetime import date
from typing import Dict
from src.models import Expense
from src.database import init_db, add_expense, query_expenses


def add_expense_service(expense: Expense) -> None:
    # Initialize DB if needed
    init_db()
    add_expense(expense)


def get_expense_summary(start_date: date = None, end_date: date = None) -> Dict[str, float]:
    expenses = query_expenses(start_date, end_date)
    summary = {}
    for exp in expenses:
        summary[exp.category] = summary.get(exp.category, 0.0) + exp.amount
    return summary
