import re
from datetime import datetime
from dataclasses import dataclass
from typing import List

@dataclass
class ValidationError:
    error_type: str
    error_message: str
    severity: str

@dataclass
class ValidationResult:
    is_valid: bool
    errors: List[ValidationError]

def validate_transaction(row_data: dict, row_number: int) -> ValidationResult:
    errors = []
    
    if not row_data.get('account_id') or not str(row_data.get('account_id')).strip():
        errors.append(ValidationError(
            error_type='MISSING_FIELD',
            error_message='account_id is required',
            severity='ERROR'
        ))
    else:
        account_id = str(row_data.get('account_id')).strip()
        if not re.match(r'^[A-Z0-9]{6,12}$', account_id):
            errors.append(ValidationError(
                error_type='INVALID_FORMAT',
                error_message=f'account_id must be 6-12 alphanumeric characters, got: {account_id}',
                severity='ERROR'
            ))
    
    if not row_data.get('amount'):
        errors.append(ValidationError(
            error_type='MISSING_FIELD',
            error_message='amount is required',
            severity='ERROR'
        ))
    else:
        try:
            amount = float(row_data.get('amount'))
            if amount <= 0:
                errors.append(ValidationError(
                    error_type='INVALID_VALUE',
                    error_message=f'amount must be positive, got: {amount}',
                    severity='ERROR'
                ))
        except (ValueError, TypeError):
            errors.append(ValidationError(
                error_type='INVALID_FORMAT',
                error_message=f'amount must be numeric, got: {row_data.get("amount")}',
                severity='ERROR'
            ))
    
    if not row_data.get('transaction_date') or not str(row_data.get('transaction_date')).strip():
        errors.append(ValidationError(
            error_type='MISSING_FIELD',
            error_message='transaction_date is required',
            severity='ERROR'
        ))
    else:
        date_str = str(row_data.get('transaction_date')).strip()
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            errors.append(ValidationError(
                error_type='INVALID_FORMAT',
                error_message=f'transaction_date must be YYYY-MM-DD format, got: {date_str}',
                severity='ERROR'
            ))
    
    return ValidationResult(
        is_valid=len(errors) == 0,
        errors=errors
    )
