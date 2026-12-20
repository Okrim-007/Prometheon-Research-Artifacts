from typing import List, Optional
from src.models import Transaction, ValidationError
from src.timestamp_util import get_current_timestamp


class TransactionValidator:
    """Validates transaction data according to business rules."""

    VALID_CURRENCIES = {"USD", "EUR", "GBP", "JPY", "CAD", "AUD"}
    VALID_TRANSACTION_TYPES = {"payment", "transfer", "withdrawal", "deposit"}
    VALID_STATUSES = {"pending", "completed", "failed", "cancelled"}

    def __init__(self):
        self.errors: List[ValidationError] = []

    def validate_transaction(self, transaction: Transaction) -> List[ValidationError]:
        """Validate a transaction and return list of validation errors."""
        self.errors = []
        transaction_id = transaction.transaction_id if hasattr(transaction, 'transaction_id') else "unknown"

        # Validate transaction_id
        if not transaction.transaction_id or not transaction.transaction_id.strip():
            self.errors.append(ValidationError(
                transaction_id=transaction_id,
                field_name="transaction_id",
                error_message="Transaction ID cannot be empty",
                timestamp=get_current_timestamp()
            ))

        # Validate timestamp
        if not transaction.timestamp or not transaction.timestamp.strip():
            self.errors.append(ValidationError(
                transaction_id=transaction_id,
                field_name="timestamp",
                error_message="Timestamp cannot be empty",
                timestamp=get_current_timestamp()
            ))

        # Validate amount
        if transaction.amount <= 0:
            self.errors.append(ValidationError(
                transaction_id=transaction_id,
                field_name="amount",
                error_message="Amount must be greater than zero",
                timestamp=get_current_timestamp()
            ))

        # Validate currency
        if transaction.currency not in self.VALID_CURRENCIES:
            self.errors.append(ValidationError(
                transaction_id=transaction_id,
                field_name="currency",
                error_message=f"Invalid currency. Must be one of {self.VALID_CURRENCIES}",
                timestamp=get_current_timestamp()
            ))

        # Validate sender
        if not transaction.sender or not transaction.sender.strip():
            self.errors.append(ValidationError(
                transaction_id=transaction_id,
                field_name="sender",
                error_message="Sender cannot be empty",
                timestamp=get_current_timestamp()
            ))

        # Validate receiver
        if not transaction.receiver or not transaction.receiver.strip():
            self.errors.append(ValidationError(
                transaction_id=transaction_id,
                field_name="receiver",
                error_message="Receiver cannot be empty",
                timestamp=get_current_timestamp()
            ))

        # Validate transaction_type
        if transaction.transaction_type not in self.VALID_TRANSACTION_TYPES:
            self.errors.append(ValidationError(
                transaction_id=transaction_id,
                field_name="transaction_type",
                error_message=f"Invalid transaction type. Must be one of {self.VALID_TRANSACTION_TYPES}",
                timestamp=get_current_timestamp()
            ))

        # Validate status
        if transaction.status not in self.VALID_STATUSES:
            self.errors.append(ValidationError(
                transaction_id=transaction_id,
                field_name="status",
                error_message=f"Invalid status. Must be one of {self.VALID_STATUSES}",
                timestamp=get_current_timestamp()
            ))

        return self.errors


def validate_transaction(transaction: Transaction) -> List[ValidationError]:
    """Convenience function to validate a transaction."""
    validator = TransactionValidator()
    return validator.validate_transaction(transaction)
