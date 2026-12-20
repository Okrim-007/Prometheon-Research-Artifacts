from datetime import datetime
from typing import List, Dict, Any
from src.database import get_connection


def validate_date(date_str: str) -> tuple[bool, str]:
    if not date_str:
        return False, "Date is required"
    
    formats = ['%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y', '%Y/%m/%d']
    for fmt in formats:
        try:
            datetime.strptime(date_str, fmt)
            return True, ""
        except ValueError:
            continue
    
    return False, f"Invalid date format: {date_str}"


def validate_amount(amount_str: str) -> tuple[bool, str]:
    if not amount_str:
        return False, "Amount is required"
    
    try:
        amount = float(amount_str)
        if amount == 0:
            return False, "Amount cannot be zero"
        return True, ""
    except ValueError:
        return False, f"Invalid amount format: {amount_str}"


def validate_account(account: str) -> tuple[bool, str]:
    if not account:
        return False, "Account is required"
    
    if len(account.strip()) == 0:
        return False, "Account cannot be empty"
    
    return True, ""


def validate_required_fields(transaction: Dict[str, Any]) -> List[tuple[str, str]]:
    errors = []
    
    if not transaction.get('transaction_id'):
        errors.append(('transaction_id', 'Transaction ID is required'))
    
    if not transaction.get('date'):
        errors.append(('date', 'Date is required'))
    
    if not transaction.get('amount'):
        errors.append(('amount', 'Amount is required'))
    
    if not transaction.get('account'):
        errors.append(('account', 'Account is required'))
    
    return errors


def validate_transaction(transaction: Dict[str, Any]) -> tuple[bool, List[tuple[str, str]]]:
    errors = []
    
    required_errors = validate_required_fields(transaction)
    errors.extend(required_errors)
    
    if transaction.get('date'):
        valid, msg = validate_date(transaction['date'])
        if not valid:
            errors.append(('date', msg))
    
    if transaction.get('amount'):
        valid, msg = validate_amount(transaction['amount'])
        if not valid:
            errors.append(('amount', msg))
    
    if transaction.get('account'):
        valid, msg = validate_account(transaction['account'])
        if not valid:
            errors.append(('account', msg))
    
    is_valid = len(errors) == 0
    
    if not is_valid:
        conn = get_connection()
        cursor = conn.cursor()
        timestamp = datetime.now().isoformat()
        
        for field_name, error_message in errors:
            cursor.execute("""
                INSERT INTO validation_errors (transaction_id, field_name, error_message, timestamp)
                VALUES (?, ?, ?, ?)
            """, (transaction.get('transaction_id', 'unknown'), field_name, error_message, timestamp))
        
        conn.commit()
    
    return is_valid, errors
