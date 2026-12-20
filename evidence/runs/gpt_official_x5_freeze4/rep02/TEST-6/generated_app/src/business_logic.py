from datetime import datetime
from typing import Optional


def validate_expense_data(date_str: str, category: str, amount: float) -> tuple[bool, str]:
    # Validate date format YYYY-MM-DD
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        return False, 'Invalid date format. Use YYYY-MM-DD.'

    if not category or not category.strip():
        return False, 'Category must not be empty.'

    if amount <= 0:
        return False, 'Amount must be positive.'

    return True, ''


def calculate_summary(expenses: list[dict], start_date: Optional[str] = None, end_date: Optional[str] = None) -> dict:
    # Summarize total amount by category within optional date range
    summary = {}
    for expense in expenses:
        date = expense['date']
        if start_date and date < start_date:
            continue
        if end_date and date > end_date:
            continue
        category = expense['category']
        amount = expense['amount']
        summary[category] = summary.get(category, 0) + amount
    return summary
