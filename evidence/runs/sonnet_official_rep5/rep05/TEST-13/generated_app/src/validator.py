from dataclasses import dataclass
from typing import List, Optional
from src.models import Transaction
from datetime import datetime


@dataclass
class ValidationResult:
    is_valid: bool
    errors: List[tuple]  # List of (field_name, error_message)


def validate_transaction(transaction: Transaction, row_number: int) -> ValidationResult:
    errors = []

    # Validate transaction_id
    if not transaction.transaction_id or not transaction.transaction_id.strip():
        errors.append(('transaction_id', 'Transaction ID is required'))

    # Validate timestamp
    if not transaction.timestamp or not transaction.timestamp.strip():
        errors.append(('timestamp', 'Timestamp is required'))
    else:
        try:
            datetime.fromisoformat(transaction.timestamp.replace('Z', '+00:00'))
        except ValueError:
            errors.append(('timestamp', 'Invalid timestamp format'))

    # Validate amount
    try:
        if transaction.amount <= 0:
            errors.append(('amount', 'Amount must be positive'))
    except (TypeError, ValueError):
        errors.append(('amount', 'Invalid amount value'))

    # Validate currency
    valid_currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CHF', 'CAD', 'AUD']
    if not transaction.currency or transaction.currency.upper() not in valid_currencies:
        errors.append(('currency', f'Currency must be one of {valid_currencies}'))

    # Validate sender
    if not transaction.sender or not transaction.sender.strip():
        errors.append(('sender', 'Sender is required'))

    # Validate receiver
    if not transaction.receiver or not transaction.receiver.strip():
        errors.append(('receiver', 'Receiver is required'))

    # Validate transaction_type
    valid_types = ['transfer', 'payment', 'withdrawal', 'deposit']
    if not transaction.transaction_type or transaction.transaction_type.lower() not in valid_types:
        errors.append(('transaction_type', f'Transaction type must be one of {valid_types}'))

    # Validate status
    valid_statuses = ['completed', 'pending', 'failed', 'cancelled']
    if not transaction.status or transaction.status.lower() not in valid_statuses:
        errors.append(('status', f'Status must be one of {valid_statuses}'))

    return ValidationResult(is_valid=len(errors) == 0, errors=errors)
