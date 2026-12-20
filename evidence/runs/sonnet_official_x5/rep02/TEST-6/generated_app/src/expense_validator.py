from datetime import datetime
from decimal import Decimal, InvalidOperation


def validate_expense_data(date_str, category, amount_str, description):
    """Validate expense data fields and return tuple (is_valid, error_message, parsed_data)."""
    errors = []
    parsed_data = {}
    
    # Validate date
    try:
        parsed_date = datetime.strptime(date_str, '%Y-%m-%d')
        parsed_data['date'] = date_str
    except ValueError:
        errors.append("Date must be in YYYY-MM-DD format")
    
    # Validate category
    if not category or not category.strip():
        errors.append("Category cannot be empty")
    else:
        parsed_data['category'] = category.strip()
    
    # Validate amount
    try:
        amount = Decimal(amount_str)
        if amount <= 0:
            errors.append("Amount must be greater than zero")
        else:
            parsed_data['amount'] = str(amount)
    except (InvalidOperation, ValueError):
        errors.append("Amount must be a valid number")
    
    # Validate description (optional)
    parsed_data['description'] = description.strip() if description else ""
    
    if errors:
        return False, "; ".join(errors), None
    
    return True, None, parsed_data
