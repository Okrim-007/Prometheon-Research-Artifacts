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
    if not transaction.account_number or not transaction.account_number.strip():
        errors.append(('MISSING_FIELD', 'account_number', 'Account number is required'))
    if transaction.amount is None:
        errors.append(('MISSING_FIELD', 'amount', 'Amount is required'))
    if not transaction.transaction_date or not transaction.transaction_date.strip():
        errors.append(('MISSING_FIELD', 'transaction_date', 'Transaction date is required'))
    return errors

def validate_amount(transaction):
    errors = []
    if transaction.amount is not None:
        try:
            amount = float(transaction.amount)
            if amount <= 0:
                errors.append(('INVALID_AMOUNT', 'amount', 'Amount must be greater than zero'))
            if amount > 999999999.99:
                errors.append(('INVALID_AMOUNT', 'amount', 'Amount exceeds maximum allowed value'))
        except (ValueError, TypeError):
            errors.append(('INVALID_AMOUNT', 'amount', 'Amount must be a valid number'))
    return errors

def validate_account_number(transaction):
    errors = []
    if transaction.account_number:
        if not re.match(r'^[A-Z0-9]{5,20}$', transaction.account_number.strip()):
            errors.append(('INVALID_FORMAT', 'account_number', 'Account number must be 5-20 alphanumeric characters'))
    return errors

def validate_date(transaction):
    errors = []
    if transaction.transaction_date:
        try:
            datetime.strptime(transaction.transaction_date.strip(), '%Y-%m-%d')
        except ValueError:
            errors.append(('INVALID_FORMAT', 'transaction_date', 'Date must be in YYYY-MM-DD format'))
    return errors
