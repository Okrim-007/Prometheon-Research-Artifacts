from datetime import datetime
from decimal import Decimal, InvalidOperation

def validate_expense_data(date_str, category, amount_str, description):
    """Validate expense data fields.
    
    Returns:
        tuple: (is_valid, error_message, parsed_data)
    """
    errors = []
    parsed_data = {}
    
    # Validate date
    try:
        parsed_date = datetime.fromisoformat(date_str)
        parsed_data['date'] = date_str
    except (ValueError, TypeError):
        errors.append("Invalid date format. Use YYYY-MM-DD.")
    
    # Validate category
    if not category or not category.strip():
        errors.append("Category cannot be empty.")
    else:
        parsed_data['category'] = category.strip()
    
    # Validate amount
    try:
        amount = Decimal(amount_str)
        if amount <= 0:
            errors.append("Amount must be greater than zero.")
        else:
            parsed_data['amount'] = str(amount)
    except (InvalidOperation, ValueError, TypeError):
        errors.append("Invalid amount. Must be a valid number.")
    
    # Description is optional
    parsed_data['description'] = description.strip() if description else ""
    
    if errors:
        return False, "; ".join(errors), None
    
    return True, "", parsed_data
