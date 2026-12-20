import re
from datetime import datetime
from src.models import ValidationError

def validate_transaction(transaction):
    errors = []
    errors.extend(check_required_fields(transaction))
    errors.extend(validate_amount(transaction))
    errors.extend(validate_account_number(transaction))
    errors.extend(validate_date(transaction))
    return errors

def check_required_fields(transaction):
    errors = []
    required_fields = ['account_number', 'amount', 'transaction_date']
    for field in required_fields:
        if not getattr(transaction, field, None):
            errors.append({
                'error_type': 'MISSING_FIELD',
                'field_name': field,
                'error_message': f'Required field {field} is missing'
            })
    return errors

def validate_amount(transaction):
    errors = []
    try:
        amount = float(transaction.amount)
        if amount <= 0:
            errors.append({
                'error_type': 'INVALID_AMOUNT',
                'field_name': 'amount',
                'error_message': 'Amount must be greater than 0'
            })
        if amount > 999999999.99:
            errors.append({
                'error_type': 'INVALID_AMOUNT',
                'field_name': 'amount',
                'error_message': 'Amount exceeds maximum allowed value'
            })
    except (ValueError, TypeError):
        errors.append({
            'error_type': 'INVALID_AMOUNT',
            'field_name': 'amount',
            'error_message': 'Amount must be a valid number'
        })
    return errors

def validate_account_number(transaction):
    errors = []
    account = str(transaction.account_number).strip()
    if not re.match(r'^[A-Z0-9]{8,20}$', account):
        errors.append({
            'error_type': 'INVALID_ACCOUNT',
            'field_name': 'account_number',
            'error_message': 'Account number must be 8-20 alphanumeric characters'
        })
    return errors

def validate_date(transaction):
    errors = []
    try:
        datetime.strptime(transaction.transaction_date, '%Y-%m-%d')
    except (ValueError, TypeError):
        errors.append({
            'error_type': 'INVALID_DATE',
            'field_name': 'transaction_date',
            'error_message': 'Transaction date must be in YYYY-MM-DD format'
        })
    return errors
