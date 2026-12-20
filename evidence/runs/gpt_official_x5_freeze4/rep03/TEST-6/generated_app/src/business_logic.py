from datetime import datetime
from src.data_access import get_expenses

VALID_CATEGORIES = {'food', 'transport', 'utilities', 'entertainment', 'health', 'other'}

def validate_expense_data(date: str, category: str, amount: float, description: str | None = None) -> tuple[bool, str]:
    """Validate expense data.

    Args:
        date: Date string in ISO format YYYY-MM-DD.
        category: Expense category.
        amount: Expense amount.
        description: Optional description.

    Returns:
        Tuple of (is_valid: bool, error_message: str).
    """
    try:
        datetime.strptime(date, '%Y-%m-%d')
    except ValueError:
        return False, 'Invalid date format. Use YYYY-MM-DD.'

    if category.lower() not in VALID_CATEGORIES:
        return False, f'Invalid category. Valid categories: {", ".join(sorted(VALID_CATEGORIES))}.'

    if not isinstance(amount, (int, float)) or amount <= 0:
        return False, 'Amount must be a positive number.'

    if description is not None and not isinstance(description, str):
        return False, 'Description must be a string if provided.'

    return True, ''

def aggregate_expenses_by_category() -> dict[str, float]:
    """Aggregate total expenses by category.

    Returns:
        Dict mapping category to total amount spent.
    """
    expenses = get_expenses()
    result: dict[str, float] = {}
    for exp in expenses:
        cat = exp['category'].lower()
        result[cat] = result.get(cat, 0.0) + exp['amount']
    return result

def aggregate_expenses_by_date() -> dict[str, float]:
    """Aggregate total expenses by date.

    Returns:
        Dict mapping date string (YYYY-MM-DD) to total amount spent.
    """
    expenses = get_expenses()
    result: dict[str, float] = {}
    for exp in expenses:
        dt = exp['date']
        result[dt] = result.get(dt, 0.0) + exp['amount']
    return result
