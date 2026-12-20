from typing import List
from src.models import Transaction, ValidationError
from datetime import datetime
import re


class TransactionValidator:
    def __init__(self):
        self.valid_currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD']
        self.valid_transaction_types = ['debit', 'credit', 'transfer', 'payment', 'refund']


def validate_transaction(transaction: Transaction) -> List[ValidationError]:
    errors = []
    validator = TransactionValidator()

    # Validate transaction_id format (alphanumeric, dashes, underscores)
    if not re.match(r'^[a-zA-Z0-9_-]+$', transaction.transaction_id):
        errors.append(ValidationError(
            transaction_id=transaction.transaction_id,
            field_name='transaction_id',
            error_message='Transaction ID must contain only alphanumeric characters, dashes, and underscores',
            timestamp=datetime.now().isoformat()
        ))

    # Validate timestamp format (ISO 8601)
    try:
        datetime.fromisoformat(transaction.timestamp.replace('Z', '+00:00'))
    except ValueError:
        errors.append(ValidationError(
            transaction_id=transaction.transaction_id,
            field_name='timestamp',
            error_message='Timestamp must be in ISO 8601 format',
            timestamp=datetime.now().isoformat()
        ))

    # Validate amount (must be positive)
    if transaction.amount <= 0:
        errors.append(ValidationError(
            transaction_id=transaction.transaction_id,
            field_name='amount',
            error_message='Amount must be greater than zero',
            timestamp=datetime.now().isoformat()
        ))

    # Validate amount (reasonable range)
    if transaction.amount > 1000000000:
        errors.append(ValidationError(
            transaction_id=transaction.transaction_id,
            field_name='amount',
            error_message='Amount exceeds maximum allowed value',
            timestamp=datetime.now().isoformat()
        ))

    # Validate currency
    if transaction.currency not in validator.valid_currencies:
        errors.append(ValidationError(
            transaction_id=transaction.transaction_id,
            field_name='currency',
            error_message=f'Invalid currency. Must be one of: {", ".join(validator.valid_currencies)}',
            timestamp=datetime.now().isoformat()
        ))

    # Validate account_id format
    if not re.match(r'^[a-zA-Z0-9_-]+$', transaction.account_id):
        errors.append(ValidationError(
            transaction_id=transaction.transaction_id,
            field_name='account_id',
            error_message='Account ID must contain only alphanumeric characters, dashes, and underscores',
            timestamp=datetime.now().isoformat()
        ))

    # Validate transaction_type
    if transaction.transaction_type.lower() not in validator.valid_transaction_types:
        errors.append(ValidationError(
            transaction_id=transaction.transaction_id,
            field_name='transaction_type',
            error_message=f'Invalid transaction type. Must be one of: {", ".join(validator.valid_transaction_types)}',
            timestamp=datetime.now().isoformat()
        ))

    # Validate description length if present
    if transaction.description and len(transaction.description) > 500:
        errors.append(ValidationError(
            transaction_id=transaction.transaction_id,
            field_name='description',
            error_message='Description must not exceed 500 characters',
            timestamp=datetime.now().isoformat()
        ))

    return errors
