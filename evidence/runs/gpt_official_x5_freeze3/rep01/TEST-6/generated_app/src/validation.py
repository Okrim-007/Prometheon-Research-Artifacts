from datetime import date

def validate_expense_data(date_value: date, category: str, amount: float) -> None:
    if not isinstance(date_value, date):
        raise ValueError('date must be a datetime.date instance')
    if not category or not isinstance(category, str):
        raise ValueError('category must be a non-empty string')
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError('amount must be a positive number')
