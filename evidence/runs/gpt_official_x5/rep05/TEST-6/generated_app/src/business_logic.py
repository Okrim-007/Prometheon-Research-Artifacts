from datetime import datetime


def validate_expense_data(date_str: str, category: str, amount: float) -> bool:
    # Validate date format YYYY-MM-DD
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        return False
    if not category or not isinstance(category, str):
        return False
    if not isinstance(amount, (int, float)) or amount <= 0:
        return False
    return True


def aggregate_expenses_by_category(expenses: list[dict]) -> dict[str, float]:
    result = {}
    for expense in expenses:
        cat = expense['category']
        amt = expense['amount']
        result[cat] = result.get(cat, 0) + amt
    return result


def aggregate_expenses_by_date(expenses: list[dict]) -> dict[str, float]:
    result = {}
    for expense in expenses:
        date = expense['date']
        amt = expense['amount']
        result[date] = result.get(date, 0) + amt
    return result
