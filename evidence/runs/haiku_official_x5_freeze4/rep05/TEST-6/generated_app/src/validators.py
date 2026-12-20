from datetime import datetime
import re

def validate_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_amount(amount_str: str) -> bool:
    try:
        amount = float(amount_str)
        return amount > 0
    except ValueError:
        return False

def validate_category_name(name: str) -> bool:
    return len(name.strip()) > 0 and len(name.strip()) <= 50

def validate_description(desc: str) -> bool:
    return len(desc.strip()) > 0 and len(desc.strip()) <= 200
