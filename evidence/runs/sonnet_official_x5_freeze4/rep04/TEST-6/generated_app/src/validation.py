from datetime import datetime
from decimal import Decimal, InvalidOperation

def validate_amount(amount_str):
    """Validate and convert amount string to Decimal.
    
    Returns:
        tuple: (is_valid, value_or_error_message)
    """
    try:
        amount = Decimal(amount_str)
        if amount <= 0:
            return False, "Amount must be greater than zero"
        return True, amount
    except (InvalidOperation, ValueError):
        return False, "Invalid amount format"

def validate_date(date_str):
    """Validate date string in YYYY-MM-DD format.
    
    Returns:
        tuple: (is_valid, value_or_error_message)
    """
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True, date_str
    except ValueError:
        return False, "Invalid date format. Use YYYY-MM-DD"

def validate_category(category):
    """Validate category string.
    
    Returns:
        tuple: (is_valid, value_or_error_message)
    """
    if not category or not category.strip():
        return False, "Category cannot be empty"
    if len(category) > 50:
        return False, "Category must be 50 characters or less"
    return True, category.strip()

def validate_description(description):
    """Validate description string.
    
    Returns:
        tuple: (is_valid, value_or_error_message)
    """
    if not description or not description.strip():
        return False, "Description cannot be empty"
    if len(description) > 200:
        return False, "Description must be 200 characters or less"
    return True, description.strip()
