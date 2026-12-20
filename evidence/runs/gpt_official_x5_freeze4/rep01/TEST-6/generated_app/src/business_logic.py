from typing import List, Dict, Any, Tuple
from src.data_access import get_all_expenses


def validate_expense_data(date: str, category: str, amount: float, description: str | None = None) -> Tuple[bool, str]:
    # Validate date format YYYY-MM-DD
    import datetime
    try:
        datetime.datetime.strptime(date, '%Y-%m-%d')
    except ValueError:
        return False, 'Date must be in YYYY-MM-DD format.'

    if not category or not category.strip():
        return False, 'Category must not be empty.'

    if not isinstance(amount, (int, float)) or amount <= 0:
        return False, 'Amount must be a positive number.'

    if description is not None and not isinstance(description, str):
        return False, 'Description must be a string if provided.'

    return True, ''


def calculate_summary(expenses: List[Dict[str, Any]]) -> Dict[str, float]:
    summary: Dict[str, float] = {}
    for expense in expenses:
        category = expense['category']
        amount = expense['amount']
        summary[category] = summary.get(category, 0.0) + amount
    return summary
