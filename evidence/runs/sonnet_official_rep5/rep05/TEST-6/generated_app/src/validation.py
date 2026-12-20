from datetime import datetime
from decimal import Decimal, InvalidOperation


def validate_amount(amount_str):
    """Validate and convert amount string to Decimal.
    
    Returns:
        Decimal: The validated amount
        
    Raises:
        ValueError: If amount is invalid
    """
    try:
        amount = Decimal(amount_str)
        if amount <= 0:
            raise ValueError("Amount must be positive")
        return amount
    except (InvalidOperation, ValueError) as e:
        raise ValueError(f"Invalid amount: {e}")


def validate_date(date_str):
    """Validate date string in YYYY-MM-DD format.
    
    Returns:
        str: The validated date string
        
    Raises:
        ValueError: If date format is invalid
    """
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD")


def validate_category(category):
    """Validate category string.
    
    Returns:
        str: The validated category
        
    Raises:
        ValueError: If category is empty
    """
    category = category.strip()
    if not category:
        raise ValueError("Category cannot be empty")
    return category
