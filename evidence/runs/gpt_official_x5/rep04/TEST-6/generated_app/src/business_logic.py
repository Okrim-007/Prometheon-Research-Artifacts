from datetime import datetime


def validate_expense_data(date_str: str, category: str, amount: float) -> bool:
    # Validate date format
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        return False

    # Validate category
    if not category or not category.strip():
        return False

    # Validate amount
    if not isinstance(amount, (int, float)) or amount <= 0:
        return False

    return True


def compute_summary(expenses: list[dict]) -> dict[str, float]:
    summary = {}
    for expense in expenses:
        category = expense.get('category', 'Unknown')
        amount = expense.get('amount', 0.0)
        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount
    return summary
