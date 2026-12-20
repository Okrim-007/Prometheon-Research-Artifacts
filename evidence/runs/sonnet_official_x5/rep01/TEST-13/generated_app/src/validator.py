from datetime import datetime
import re
from typing import List, Dict


class ValidationResult:
    """Container for validation results."""
    
    def __init__(self):
        self.is_valid = True
        self.errors: List[Dict[str, str]] = []
    
    def add_error(self, field_name: str, message: str, raw_value: str = None):
        """Add a validation error."""
        self.is_valid = False
        self.errors.append({
            'field_name': field_name,
            'message': message,
            'raw_value': raw_value
        })


def validate_transaction(transaction: dict, row_number: int) -> ValidationResult:
    """Validate a transaction record against compliance rules."""
    result = ValidationResult()
    
    # Validate transaction_id
    if 'transaction_id' not in transaction or not transaction['transaction_id']:
        result.add_error('transaction_id', 'Transaction ID is required', transaction.get('transaction_id', ''))
    elif not isinstance(transaction['transaction_id'], str) or len(transaction['transaction_id'].strip()) == 0:
        result.add_error('transaction_id', 'Transaction ID must be a non-empty string', str(transaction.get('transaction_id', '')))
    
    # Validate date format (YYYY-MM-DD)
    if 'date' not in transaction or not transaction['date']:
        result.add_error('date', 'Date is required', transaction.get('date', ''))
    else:
        date_pattern = r'^\d{4}-\d{2}-\d{2}$'
        if not re.match(date_pattern, str(transaction['date'])):
            result.add_error('date', 'Date must be in YYYY-MM-DD format', str(transaction['date']))
        else:
            # Validate it's a real date
            try:
                datetime.strptime(transaction['date'], '%Y-%m-%d')
            except ValueError:
                result.add_error('date', 'Date is not a valid calendar date', transaction['date'])
    
    # Validate amount (numeric)
    if 'amount' not in transaction:
        result.add_error('amount', 'Amount is required', '')
    else:
        try:
            amount = float(transaction['amount'])
            transaction['amount'] = amount  # Normalize to float
        except (ValueError, TypeError):
            result.add_error('amount', 'Amount must be a valid numeric value', str(transaction.get('amount', '')))
    
    # Validate account field presence
    if 'account' not in transaction or not transaction['account']:
        result.add_error('account', 'Account is required', transaction.get('account', ''))
    elif not isinstance(transaction['account'], str) or len(transaction['account'].strip()) == 0:
        result.add_error('account', 'Account must be a non-empty string', str(transaction.get('account', '')))
    
    return result
